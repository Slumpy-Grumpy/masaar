"""Curated UAE safety resources.

Every entry here was checked against a public source on LAST_REVIEWED.
The AI model is never allowed to invent phone numbers or links: the backend
attaches entries from this list based on the detected category.

Before a public launch, re-check every entry against the official site and
update LAST_REVIEWED. Remove any entry you cannot confirm.
"""

LAST_REVIEWED = "2026-12-24"

RESOURCES = {
    "uae_report_overview": {
        "name": {"en": "UAE Government portal: how to report cybercrime",
                 "ar": "البوابة الرسمية لحكومة الإمارات: كيفية الإبلاغ عن الجرائم الإلكترونية"},
        "detail": {"en": "Official overview of reporting channels across the UAE.",
                   "ar": "نظرة رسمية على قنوات الإبلاغ في الإمارات."},
        "links": [{"type": "web", "label": "u.ae",
                   "value": "https://u.ae/en/information-and-services/justice-safety-and-the-law/cyber-safety-and-digital-security/report-cybercrimes-online"}],
        "emirate": "all",
        "source": "https://u.ae/en/information-and-services/justice-safety-and-the-law/cyber-safety-and-digital-security/report-cybercrimes-online",
    },
    "dubai_ecrime": {
        "name": {"en": "Dubai Police eCrime platform", "ar": "منصة الجرائم الإلكترونية - شرطة دبي"},
        "detail": {"en": "Report online fraud, phishing and identity theft in Dubai.",
                   "ar": "للإبلاغ عن الاحتيال الإلكتروني والتصيد وسرقة الهوية في دبي."},
        "links": [{"type": "web", "label": "ecrime.ae", "value": "https://www.ecrime.ae"},
                  {"type": "tel", "label": {"en": "901 (non-emergency)", "ar": "901 (لغير الطوارئ)"}, "value": "901"}],
        "emirate": "dubai",
        "source": "https://gulfnews.com/uae/crime/dubai-police-urge-public-to-report-online-extortion-use-e-crime-platform-1.2293357",
    },
    "abu_dhabi_aman": {
        "name": {"en": "Abu Dhabi Police Aman service", "ar": "خدمة أمان - شرطة أبوظبي"},
        "detail": {"en": "Report fraud attempts and suspicious online activity in Abu Dhabi.",
                   "ar": "للإبلاغ عن محاولات الاحتيال والأنشطة المشبوهة في أبوظبي."},
        "links": [{"type": "tel", "label": "8002626", "value": "8002626"},
                  {"type": "sms", "label": {"en": "SMS 2828", "ar": "رسالة نصية 2828"}, "value": "2828"},
                  {"type": "email", "label": "aman@adpolice.gov.ae", "value": "aman@adpolice.gov.ae"}],
        "emirate": "abu_dhabi",
        "source": "https://gulfnews.com/uae/crime/scam-alert-abu-dhabi-police-warn-against-traffic-fine-suspicious-link-1.500243502",
    },
    "cbuae_awareness": {
        "name": {"en": "Central Bank of the UAE fraud awareness (fraud.gov.ae)",
                 "ar": "منصة التوعية بالاحتيال - مصرف الإمارات المركزي (fraud.gov.ae)"},
        "detail": {"en": "Awareness only, not a reporting service. If money or card details were shared, call your bank using the number on the back of your card.",
                   "ar": "للتوعية فقط وليست جهة إبلاغ. إذا شاركت أموالاً أو بيانات بطاقتك، اتصل ببنكك على الرقم المطبوع خلف البطاقة."},
        "links": [{"type": "web", "label": "fraud.gov.ae", "value": "https://fraud.gov.ae"}],
        "emirate": "all",
        "source": "https://gulfnews.com/uae/uaes-five-biggest-financial-scams-how-fraudsters-target-your-money-1.500792733",
    },
    "tdra_spam": {
        "name": {"en": "TDRA: report unwanted marketing calls", "ar": "هيئة تنظيم الاتصالات: الإبلاغ عن مكالمات التسويق غير المرغوب فيها"},
        "detail": {"en": "Send the caller's number (05XXXXXXXX) by SMS to 2211.",
                   "ar": "أرسل رقم المتصل (05XXXXXXXX) برسالة نصية إلى 2211."},
        "links": [{"type": "sms", "label": {"en": "SMS 2211", "ar": "رسالة نصية 2211"}, "value": "2211"}],
        "emirate": "all",
        "source": "https://thenationalnews.com/news/uae/2026/08/06/dh19-million-in-fines-issued-and-9400-numbers-disconnected-for-telemarketing-violations",
    },
}

# Which resources to show for each category (most relevant first).
CATEGORY_RESOURCES = {
    "bank_payment": ["cbuae_awareness", "dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
    "job": ["dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
    "rental": ["dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
    "delivery": ["dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
    "shopping": ["dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
    "government": ["dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
    "prize_investment": ["cbuae_awareness", "dubai_ecrime", "abu_dhabi_aman"],
    "marketing_call": ["tdra_spam", "uae_report_overview"],
    "other": ["dubai_ecrime", "abu_dhabi_aman", "uae_report_overview"],
}


def resources_for(category: str, language: str, risk_level: str):
    """Return display-ready resources for a category, in the requested language."""
    if risk_level == "low":
        keys = ["uae_report_overview"]
    else:
        keys = CATEGORY_RESOURCES.get(category, CATEGORY_RESOURCES["other"])
    lang = "ar" if language == "ar" else "en"
    out = []
    for key in keys:
        item = RESOURCES[key]
        out.append({
            "id": key,
            "name": item["name"][lang],
            "detail": item["detail"][lang],
            "links": [dict(link, label=link["label"][lang] if isinstance(link["label"], dict) else link["label"])
                      for link in item["links"]],
            "emirate": item["emirate"],
            "source": item["source"],
            "last_reviewed": LAST_REVIEWED,
        })
    return out
