import json
import struct
import zlib
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from backend import main
from backend.analysis import sanitize_ai_result


def tiny_png():
    raw = b"\x00\xff\xff\xff"
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


@pytest.fixture(autouse=True)
def demo_mode(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    main.limiter.reset()
    main._client = None
    yield


@pytest.fixture
def client():
    return TestClient(main.app)


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["ai_configured"] is False


def test_home_and_security_headers(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "MASAAR" in r.text
    assert "script-src 'self'" in r.headers["content-security-policy"]
    assert r.headers["x-frame-options"] == "DENY"
    assert client.head("/").status_code == 200
    assert client.get("/static/app.js").status_code == 200


def test_demo_analysis_en_with_resources(client):
    r = client.post("/api/analyze", data={"message": "Pay AED 150 registration fee for the job interview", "language": "en"})
    body = r.json()
    assert r.status_code == 200
    assert body["engine"] == "demo"
    assert body["risk_level"] in {"medium", "high"}
    assert body["resources"] and body["resources"][0]["last_reviewed"]
    assert r.headers["cache-control"] == "no-store"


def test_demo_analysis_arabic_error_messages(client):
    r = client.post("/api/analyze", data={"message": "", "language": "ar"})
    assert r.status_code == 400
    assert "أضف" in r.json()["detail"]


def test_fake_image_rejected(client):
    r = client.post("/api/analyze", data={"language": "en"},
                    files={"screenshot": ("x.png", b"GIF89a not really png", "image/png")})
    assert r.status_code == 415


def test_real_png_accepted_in_demo(client):
    r = client.post("/api/analyze", data={"language": "en"},
                    files={"screenshot": ("x.png", tiny_png(), "image/png")})
    assert r.status_code == 200
    assert "screenshot was not read" in r.json()["indicators"][0]["signal"]


def test_image_too_large(client):
    big = b"\x89PNG\r\n\x1a\n" + b"0" * (main.MAX_IMAGE + 10)
    r = client.post("/api/analyze", data={"language": "en"}, files={"screenshot": ("x.png", big, "image/png")})
    assert r.status_code == 413


def test_text_too_long(client):
    r = client.post("/api/analyze", data={"message": "a" * 12001})
    assert r.status_code == 413


def test_rate_limit(client):
    codes = [client.post("/api/analyze", data={"message": "hello"}).status_code for _ in range(12)]
    assert 429 in codes


# ---------------- AI path with a fake OpenAI client ----------------
class FakeCompletions:
    def __init__(self, payload, raise_exc=None):
        self.payload, self.raise_exc, self.last_kwargs = payload, raise_exc, None

    def create(self, **kwargs):
        self.last_kwargs = kwargs
        if self.raise_exc:
            raise self.raise_exc
        msg = SimpleNamespace(content=json.dumps(self.payload), refusal=None)
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)])


def use_fake_ai(monkeypatch, payload, raise_exc=None):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    fake = FakeCompletions(payload, raise_exc)
    main._client = SimpleNamespace(chat=SimpleNamespace(completions=fake))
    return fake


AI_PAYLOAD = {
    "risk_level": "high", "category": "bank_payment",
    "headline": "This looks like a bank phishing attempt",
    "summary": "The message pressures you to share an OTP.",
    "indicators": [{"signal": "Asks for your OTP", "evidence": "Send your OTP"}],
    "next_steps": ["Call your bank on +971 4 123 4567 or visit www.fakebank.ae"],
    "if_already_shared": [], "limitations": "Sender not verified.",
}


def test_ai_path_success_and_contacts_stripped(client, monkeypatch):
    fake = use_fake_ai(monkeypatch, AI_PAYLOAD)
    r = client.post("/api/analyze", data={"message": "Send your OTP now", "language": "en"})
    body = r.json()
    assert r.status_code == 200 and body["engine"] == "ai"
    assert body["risk_level"] == "high"
    assert "+971" not in body["next_steps"][0] and "fakebank" not in body["next_steps"][0]
    assert body["if_already_shared"]  # filled in for high risk
    assert fake.last_kwargs["response_format"]["type"] == "json_schema"
    assert "<untrusted_message>" in fake.last_kwargs["messages"][1]["content"][0]["text"]


def test_ai_safety_floor(client, monkeypatch):
    payload = dict(AI_PAYLOAD, risk_level="low", headline="Looks fine")
    use_fake_ai(monkeypatch, payload)
    r = client.post("/api/analyze", data={"message": "Urgent: account suspended, send your OTP and card PIN", "language": "en"})
    body = r.json()
    assert body["risk_level"] == "medium"
    assert body["floor_applied"] is True


def test_ai_image_is_sent(client, monkeypatch):
    fake = use_fake_ai(monkeypatch, AI_PAYLOAD)
    r = client.post("/api/analyze", data={"language": "ar"}, files={"screenshot": ("x.png", tiny_png(), "image/png")})
    assert r.status_code == 200
    parts = fake.last_kwargs["messages"][1]["content"]
    assert parts[1]["image_url"]["url"].startswith("data:image/png;base64,")


def test_ai_failure_falls_back_to_demo(client, monkeypatch):
    use_fake_ai(monkeypatch, None, raise_exc=RuntimeError("network down"))
    r = client.post("/api/analyze", data={"message": "Send your OTP now", "language": "en"})
    assert r.status_code == 200
    assert r.json()["engine"] == "demo_fallback"
    assert r.json()["risk_level"] in {"medium", "high"}


def test_ai_failure_can_return_502(client, monkeypatch):
    monkeypatch.setenv("AI_FALLBACK_TO_DEMO", "false")
    use_fake_ai(monkeypatch, None, raise_exc=RuntimeError("network down"))
    r = client.post("/api/analyze", data={"message": "hello", "language": "en"})
    assert r.status_code == 502


def test_sanitize_bad_output():
    result = sanitize_ai_result({"risk_level": "SAFE!!", "indicators": "nope", "headline": 5}, "hello", "en")
    assert result["risk_level"] == "uncertain"
    assert result["indicators"] == []
    assert result["headline"]


def test_feedback_saved_without_message_text(client, tmp_path, monkeypatch):
    path = tmp_path / "fb.jsonl"
    monkeypatch.setattr(main, "FEEDBACK_FILE", str(path))
    r = client.post("/api/feedback", data={"vote": "down", "risk_level": "high", "category": "bank_payment",
                                           "engine": "demo", "language": "ar", "expected": "safe"})
    assert r.status_code == 200
    row = json.loads(path.read_text(encoding="utf-8").strip())
    assert row["vote"] == "down" and row["expected"] == "safe" and row["category"] == "bank_payment"
    assert set(row) == {"time", "vote", "risk_level", "category", "engine", "language", "expected"}


def test_feedback_rejects_bad_vote(client, tmp_path, monkeypatch):
    monkeypatch.setattr(main, "FEEDBACK_FILE", str(tmp_path / "fb.jsonl"))
    assert client.post("/api/feedback", data={"vote": "maybe"}).status_code == 400


def test_eval_set_rules_accuracy():
    from tests.evaluate import load, run_rules, score
    s = score(run_rules(load()))
    assert not s["false_negatives"] and not s["false_positives"]
