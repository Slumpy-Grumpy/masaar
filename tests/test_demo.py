from backend.analysis import demo_check, detect_category, detect_signals


def test_job_fee_is_flagged():
    result = demo_check("They ask me to pay a registration fee before the job interview.", "en")
    assert result["risk_level"] in {"medium", "high"}
    assert result["indicators"]
    assert result["category"] == "job"


def test_no_evidence_is_uncertain_not_safe():
    result = demo_check("Hello, how are you?", "en")
    assert result["risk_level"] == "uncertain"
    assert result["if_already_shared"] == []


def test_arabic_response_has_arabic_headline():
    result = demo_check("رسالة عادية", "ar")
    assert result["headline"]


def test_arabic_bank_scam_is_high_and_in_arabic():
    result = demo_check("عميلنا العزيز، سيتم إيقاف حسابك البنكي خلال 24 ساعة. أرسل رمز التحقق فوراً", "ar")
    assert result["risk_level"] == "high"
    assert result["category"] == "bank_payment"
    # Indicators must be in Arabic, not English
    assert all(any("\u0600" <= ch <= "\u06ff" for ch in i["signal"]) for i in result["indicators"])


def test_english_bank_scam_is_high():
    result = demo_check("Your account will be suspended. Send your OTP immediately.", "en")
    assert result["risk_level"] == "high"
    assert "credentials" in detect_signals("Send your OTP")


def test_rental_deposit_before_viewing():
    text = "I am abroad so please transfer the deposit before viewing and I will courier the keys."
    result = demo_check(text, "en")
    assert result["risk_level"] == "high"
    assert detect_category("Studio apartment for rent, " + text) == "rental"


def test_delivery_small_fee_with_link():
    result = demo_check("Your parcel is on hold. Pay AED 2.50 at https://track-parcel-ae.info", "en")
    assert result["risk_level"] in {"medium", "high"}
    assert result["category"] == "delivery"


def test_image_only_demo_says_image_not_read():
    result = demo_check("", "en", has_image=True)
    assert result["risk_level"] == "uncertain"
    assert "screenshot was not read" in result["indicators"][0]["signal"]
