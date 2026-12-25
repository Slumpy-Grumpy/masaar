import base64
import json
import logging
import os
import threading
from datetime import datetime, timezone
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from .analysis import OUTPUT_SCHEMA, SYSTEM_PROMPT, TEXT, demo_check, sanitize_ai_result
from .knowledge import LAST_REVIEWED, resources_for
from .security import SECURITY_HEADERS, RateLimiter, sniff_image_type

load_dotenv()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENVIRONMENT = os.getenv("MASAAR_ENV", "development").lower()
IS_PROD = ENVIRONMENT == "production"

# Never log message content or images. Only log event types.
log = logging.getLogger("masaar")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

app = FastAPI(
    title="MASAAR API",
    version="1.2.0",
    docs_url=None if IS_PROD else "/docs",
    redoc_url=None,
    openapi_url=None if IS_PROD else "/openapi.json",
)

allowed_origins = [o.strip() for o in os.getenv(
    "ALLOWED_ORIGINS", "http://127.0.0.1:8000,http://localhost:8000").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

MAX_TEXT = 12000
MAX_IMAGE = 5 * 1024 * 1024
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}
limiter = RateLimiter(
    max_requests=int(os.getenv("RATE_LIMIT_PER_MINUTE", "10")), window_seconds=60)

_client = None


def get_openai_client():
    """Create the OpenAI client once. The key is read only from the server environment."""
    global _client
    if _client is None:
        from openai import OpenAI
        _client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "").strip(),
                         timeout=float(os.getenv("OPENAI_TIMEOUT", "30")), max_retries=1)
    return _client


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    for name, value in SECURITY_HEADERS.items():
        response.headers.setdefault(name, value)
    if request.url.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store"
    return response


def error(status: int, code: str, message_en: str, message_ar: str, language: str):
    return JSONResponse(status_code=status, content={
        "error": code, "detail": message_ar if language == "ar" else message_en})


@app.get("/api/health")
def health():
    return {"status": "ok", "version": app.version,
            "ai_configured": bool(os.getenv("OPENAI_API_KEY", "").strip()),
            "knowledge_base_reviewed": LAST_REVIEWED}


@app.post("/api/analyze")
async def analyze(request: Request,
                  message: str = Form(""),
                  language: str = Form("en"),
                  screenshot: Optional[UploadFile] = File(None)):
    language = language if language in {"en", "ar"} else "en"
    client_ip = request.client.host if request.client else "unknown"
    if not limiter.allow(client_ip):
        return error(429, "rate_limited", "Too many checks. Please wait a minute and try again.",
                     "عدد كبير من الطلبات. انتظر دقيقة ثم حاول مرة أخرى.", language)

    message = (message or "").replace("\x00", "").strip()
    if len(message) > MAX_TEXT:
        return error(413, "text_too_long", "Message is too long. Maximum 12,000 characters.",
                     "الرسالة طويلة جداً. الحد الأقصى 12,000 حرف.", language)

    image_url = None
    if screenshot is not None and screenshot.filename:
        raw = await screenshot.read(MAX_IMAGE + 1)
        if len(raw) > MAX_IMAGE:
            return error(413, "image_too_large", "Image is too large. Maximum 5 MB.",
                         "حجم الصورة كبير جداً. الحد الأقصى 5 ميجابايت.", language)
        real_type = sniff_image_type(raw)
        if real_type not in ALLOWED_IMAGE_TYPES:
            return error(415, "bad_image", "Upload a real JPG, PNG or WEBP image.",
                         "ارفع صورة حقيقية بصيغة JPG أو PNG أو WEBP.", language)
        image_url = "data:{};base64,{}".format(real_type, base64.b64encode(raw).decode("ascii"))
        del raw

    if not message and not image_url:
        return error(400, "empty", "Add a message or screenshot first.",
                     "أضف رسالة أو لقطة شاشة أولاً.", language)

    t = TEXT[language]
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        result = demo_check(message, language, has_image=bool(image_url))
        result.update(engine="demo", notice=t["notice_demo"], language=language)
        result["resources"] = resources_for(result["category"], language, result["risk_level"])
        log.info("analysis engine=demo level=%s", result["risk_level"])
        return result

    user_text = ("Requested output language: " + ("Arabic" if language == "ar" else "English") +
                 "\n\n<untrusted_message>\n" +
                 (message or "[No message text supplied. Read and analyse the screenshot.]") +
                 "\n</untrusted_message>")
    content = [{"type": "text", "text": user_text}]
    if image_url:
        content.append({"type": "image_url", "image_url": {"url": image_url, "detail": "high"}})

    try:
        response = get_openai_client().chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.1,
            max_tokens=1200,
            response_format={"type": "json_schema", "json_schema": OUTPUT_SCHEMA},
            messages=[{"role": "system", "content": SYSTEM_PROMPT},
                      {"role": "user", "content": content}],
        )
        choice = response.choices[0]
        if getattr(choice.message, "refusal", None):
            raise ValueError("model refusal")
        raw_result = json.loads(choice.message.content or "{}")
    except Exception as exc:  # network errors, bad key, no credit, invalid JSON, refusal
        kind = type(exc).__name__
        log.warning("analysis engine=ai failed type=%s fallback=demo", kind)
        if os.getenv("AI_FALLBACK_TO_DEMO", "true").lower() != "true":
            return error(502, "ai_unavailable",
                         "The AI service is unavailable right now. Check the API key and try again.",
                         "خدمة الذكاء الاصطناعي غير متاحة حالياً. تحقق من مفتاح API وحاول مرة أخرى.", language)
        result = demo_check(message, language, has_image=bool(image_url))
        quota = kind in ("RateLimitError", "PermissionDeniedError", "AuthenticationError")
        result.update(engine="demo_fallback", language=language,
                      notice=t["notice_fallback_quota"] if quota else t["notice_fallback"])
        result["resources"] = resources_for(result["category"], language, result["risk_level"])
        return result

    result = sanitize_ai_result(raw_result, message, language)
    result.update(engine="ai", notice=t["notice_ai"], language=language)
    result["resources"] = resources_for(result["category"], language, result["risk_level"])
    log.info("analysis engine=ai level=%s floor=%s", result["risk_level"], result.get("floor_applied", False))
    return result


FEEDBACK_FILE = os.getenv("FEEDBACK_FILE", os.path.join(ROOT, "data", "feedback.jsonl"))
_feedback_lock = threading.Lock()
_VALID = {"vote": {"up", "down"}, "risk_level": {"high", "medium", "low", "uncertain"},
          "engine": {"ai", "demo", "demo_fallback"}, "language": {"en", "ar"}}
_CATEGORIES = {"job", "rental", "bank_payment", "delivery", "shopping", "government",
               "prize_investment", "marketing_call", "other"}


@app.post("/api/feedback")
async def feedback(request: Request,
                   vote: str = Form(...), risk_level: str = Form("uncertain"),
                   category: str = Form("other"), engine: str = Form("demo"),
                   language: str = Form("en"), expected: str = Form("")):
    """Save a thumbs up/down. Only labels are stored, never the message text."""
    client_ip = request.client.host if request.client else "unknown"
    if not limiter.allow("fb:" + client_ip):
        return error(429, "rate_limited", "Too many requests.", "عدد كبير من الطلبات.", language)
    row = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "vote": vote if vote in _VALID["vote"] else None,
        "risk_level": risk_level if risk_level in _VALID["risk_level"] else "uncertain",
        "category": category if category in _CATEGORIES else "other",
        "engine": engine if engine in _VALID["engine"] else "demo",
        "language": language if language in _VALID["language"] else "en",
        # what the user thinks it should have been: "scam" / "safe" / ""
        "expected": expected if expected in {"scam", "safe"} else "",
    }
    if not row["vote"]:
        return error(400, "bad_vote", "Invalid feedback.", "ملاحظات غير صالحة.", language)
    os.makedirs(os.path.dirname(FEEDBACK_FILE), exist_ok=True)
    with _feedback_lock, open(FEEDBACK_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(row) + "\n")
    return {"ok": True}


app.mount("/static", StaticFiles(directory=os.path.join(ROOT, "static")), name="static")


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return FileResponse(os.path.join(ROOT, "static", "favicon.svg"), media_type="image/svg+xml")


@app.api_route("/", methods=["GET", "HEAD"])
def home():
    return FileResponse(os.path.join(ROOT, "index.html"))
