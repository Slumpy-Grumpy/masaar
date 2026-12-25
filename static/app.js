(function () {
  "use strict";

  var I18N = {
    en: {
      skip: "Skip to the checker", tagline: "Check before you act.", eyebrow: "Built for the UAE",
      heroTitle: "A second look before you click, pay or reply.",
      heroLead: "Paste a suspicious message or add a screenshot. MASAAR explains the warning signs and suggests safer next steps, in English or Arabic.",
      inputTitle: "What did you receive?",
      inputSub: "Paste it exactly as you got it. Remove your own name, ID and account numbers first.",
      placeholder: "Paste an SMS, WhatsApp message, email, job offer or listing here…",
      addShot: "Add screenshot", removeShot: "Remove screenshot", fileHint: "JPG, PNG or WEBP · max 5 MB",
      check: "Check with MASAAR", checking: "Checking…", tryExample: "Try an example:",
      exJob: "Job offer", exBank: "Bank SMS", exDelivery: "Delivery fee", exRental: "Rental deposit",
      privacy: "MASAAR does not save what you submit. Never paste passwords, OTPs, PINs or full card numbers.",
      resultTitle: "Your assessment", resultSub: "We explain the signals, not just a label.",
      emptyTitle: "Your assessment will appear here", emptySub: "Add a message or screenshot to get started.",
      fJob: "Job offers", fJobS: "Upfront fees and fake visas", fRent: "Rental listings", fRentS: "Deposits before viewing",
      fPay: "Bank & payments", fPayS: "OTP and card requests", fMsg: "SMS & WhatsApp", fMsgS: "Impersonation and phishing",
      footer1: "MASAAR · A UAE-first digital safety MVP",
      footer2: "Assessments are indicators, not proof. MASAAR does not verify senders, links or businesses.",
      high: "HIGH RISK", medium: "CAUTION", low: "FEW WARNING SIGNS", uncertain: "NOT ENOUGH INFO",
      signals: "Warning signs found", evidence: "From the message:", steps: "Safer next steps",
      already: "If you already paid or shared details", resources: "Official UAE channels",
      reviewed: "Contacts last reviewed ", fbQ: "Was this result right?", fbYes: "Yes", fbNo: "No", fbWas: "It was actually…", fbScam: "a scam", fbSafe: "safe", fbThanks: "Thanks! Your feedback helps MASAAR get better.", fbCopy: "Copy feedback to send", fbCopyHint: "Copy this and send it to the person who shared MASAAR with you:", newCheck: "Check another", copy: "Copy result", copied: "Copied",
      empty: "Add a message or screenshot first.", tooBig: "Image is larger than 5 MB.",
      badType: "Please choose a JPG, PNG or WEBP image.",
      network: "Could not reach MASAAR. Check that the server is running.",
      engineAi: "AI analysis on", engineDemo: "Demo mode",
      cat: { job: "Job offer", rental: "Rental", bank_payment: "Bank or payment", delivery: "Delivery",
             shopping: "Online shopping", government: "Government / fines", prize_investment: "Prize or investment",
             marketing_call: "Marketing call", other: "General message" },
      examples: {
        job: "Congratulations! You are shortlisted for a Sales Executive job in Dubai, salary AED 9,000. Pay AED 350 registration fee today to confirm your interview. Contact us on WhatsApp only.",
        bank: "Dear customer, your bank account will be suspended within 24 hours. Send your OTP and card PIN to verify your account immediately: www.secure-bank-verify.top",
        delivery: "Your parcel is on hold due to unpaid customs. Pay AED 2.50 at https://track-parcel-ae.info to release your delivery today.",
        rental: "Studio in Al Barsha AED 2,500/month. I am abroad so please transfer the deposit before viewing and I will courier the keys."
      }
    },
    ar: {
      skip: "انتقل إلى أداة الفحص", tagline: "تحقّق قبل أن تتصرّف.", eyebrow: "مصمّم للإمارات",
      heroTitle: "نظرة ثانية قبل أن تنقر أو تدفع أو ترد.",
      heroLead: "الصق رسالة مشبوهة أو أضف لقطة شاشة. يشرح لك مسار العلامات التحذيرية ويقترح خطوات أكثر أماناً، بالعربية أو الإنجليزية.",
      inputTitle: "ماذا وصلك؟",
      inputSub: "الصقها كما وصلتك. احذف اسمك ورقم هويتك وأرقام حساباتك أولاً.",
      placeholder: "الصق هنا رسالة نصية أو واتساب أو بريداً إلكترونياً أو عرض عمل أو إعلاناً…",
      addShot: "إضافة لقطة شاشة", removeShot: "إزالة لقطة الشاشة", fileHint: "JPG أو PNG أو WEBP · بحد أقصى 5 ميجابايت",
      check: "افحص مع مسار", checking: "جارٍ الفحص…", tryExample: "جرّب مثالاً:",
      exJob: "عرض عمل", exBank: "رسالة بنك", exDelivery: "رسوم توصيل", exRental: "عربون إيجار",
      privacy: "لا يحفظ مسار ما ترسله. لا تلصق أبداً كلمات المرور أو رموز التحقق أو الرقم السري أو رقم البطاقة كاملاً.",
      resultTitle: "التقييم", resultSub: "نشرح لك المؤشرات، وليس مجرد تصنيف.",
      emptyTitle: "سيظهر التقييم هنا", emptySub: "أضف رسالة أو لقطة شاشة للبدء.",
      fJob: "عروض العمل", fJobS: "الرسوم المسبقة والتأشيرات المزيفة", fRent: "إعلانات الإيجار", fRentS: "العربون قبل المعاينة",
      fPay: "البنوك والمدفوعات", fPayS: "طلبات رموز التحقق والبطاقات", fMsg: "الرسائل وواتساب", fMsgS: "انتحال الهوية والتصيد",
      footer1: "مسار · نموذج أولي للسلامة الرقمية مصمّم للإمارات",
      footer2: "التقييمات مؤشرات وليست دليلاً. لا يتحقق مسار من المرسلين أو الروابط أو الشركات.",
      high: "مخاطر مرتفعة", medium: "تنبيه", low: "علامات تحذيرية قليلة", uncertain: "معلومات غير كافية",
      signals: "العلامات التحذيرية", evidence: "من الرسالة:", steps: "خطوات أكثر أماناً",
      already: "إذا كنت قد دفعت أو شاركت بياناتك", resources: "قنوات رسمية في الإمارات",
      reviewed: "آخر مراجعة لجهات الاتصال ", fbQ: "هل كانت النتيجة صحيحة؟", fbYes: "نعم", fbNo: "لا", fbWas: "في الحقيقة كانت…", fbScam: "احتيالاً", fbSafe: "آمنة", fbThanks: "شكراً! ملاحظاتك تساعد مسار على التحسن.", fbCopy: "انسخ الملاحظات لإرسالها", fbCopyHint: "انسخ هذا وأرسله للشخص الذي شارك معك مسار:", newCheck: "فحص رسالة أخرى", copy: "نسخ النتيجة", copied: "تم النسخ",
      empty: "أضف رسالة أو لقطة شاشة أولاً.", tooBig: "حجم الصورة أكبر من 5 ميجابايت.",
      badType: "اختر صورة بصيغة JPG أو PNG أو WEBP.",
      network: "تعذّر الوصول إلى مسار. تأكد من تشغيل الخادم.",
      engineAi: "التحليل بالذكاء الاصطناعي مفعّل", engineDemo: "الوضع التجريبي",
      cat: { job: "عرض عمل", rental: "إيجار", bank_payment: "بنك أو دفع", delivery: "توصيل",
             shopping: "تسوق إلكتروني", government: "جهات حكومية / مخالفات", prize_investment: "جائزة أو استثمار",
             marketing_call: "مكالمة تسويقية", other: "رسالة عامة" },
      examples: {
        job: "مبروك! تم اختيارك لوظيفة مندوب مبيعات في دبي براتب 9,000 درهم. ادفع رسوم تسجيل 350 درهم اليوم لتأكيد المقابلة. تواصل معنا عبر واتساب فقط.",
        bank: "عميلنا العزيز، سيتم إيقاف حسابك البنكي خلال 24 ساعة. أرسل رمز التحقق والرقم السري للبطاقة فوراً لتحديث بياناتك.",
        delivery: "شحنتك معلقة بسبب رسوم الجمارك. ادفع 2.50 درهم عبر الرابط https://track-parcel-ae.info لإطلاق الشحنة اليوم.",
        rental: "استوديو في البرشاء 2,500 درهم شهرياً. المالك خارج الدولة، يرجى تحويل العربون قبل المعاينة وسنرسل المفاتيح."
      }
    }
  };

  var MAX_IMAGE = 5 * 1024 * 1024;
  var lang = "en";
  var file = null;
  var lastResult = null;
  var $ = function (id) { return document.getElementById(id); };
  var t = function (key) { return I18N[lang][key]; };

  function el(tag, attrs, children) {
    var node = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === "text") node.textContent = attrs[k];
      else if (k === "class") node.className = attrs[k];
      else node.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) { if (c) node.appendChild(c); });
    return node;
  }

  function applyLanguage() {
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
    document.querySelectorAll("[data-i18n]").forEach(function (n) {
      var v = t(n.getAttribute("data-i18n")); if (v) n.textContent = v;
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach(function (n) {
      n.placeholder = t(n.getAttribute("data-i18n-placeholder"));
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (n) {
      n.setAttribute("aria-label", t(n.getAttribute("data-i18n-aria")));
    });
    var btn = $("langBtn");
    btn.textContent = lang === "en" ? "عربي" : "English";
    btn.setAttribute("lang", lang === "en" ? "ar" : "en");
    document.title = lang === "ar" ? "مسار — تحقّق قبل أن تتصرّف" : "MASAAR — Check before you act";
    updateEnginePill();
    if (lastResult) render(lastResult);
  }

  var engineAi = null;
  function updateEnginePill() {
    var pill = $("enginePill");
    if (engineAi === null) { pill.hidden = true; return; }
    pill.hidden = false;
    pill.textContent = engineAi ? t("engineAi") : t("engineDemo");
    pill.className = "pill" + (engineAi ? "" : " demo");
  }

  function showToast(msg) { var n = $("toast"); n.textContent = msg; n.hidden = false; }
  function hideToast() { $("toast").hidden = true; }

  function setFile(f) {
    file = f;
    $("fileChip").hidden = !f;
    $("fileHint").hidden = !!f;
    $("fileName").textContent = f ? f.name : "";
    if (!f) $("image").value = "";
  }

  function safeHref(link) {
    var v = String(link.value || "");
    if (link.type === "web" && /^https:\/\//.test(v)) return v;
    if (link.type === "tel" && /^[0-9+]+$/.test(v)) return "tel:" + v;
    if (link.type === "sms" && /^[0-9+]+$/.test(v)) return "sms:" + v;
    if (link.type === "email" && /^[^@\s]+@[^@\s]+$/.test(v)) return "mailto:" + v;
    return null;
  }


  function feedbackBlock(data, level) {
    var box = el("div", { class: "feedback" });
    var q = el("span", { class: "fb-q", text: t("fbQ") });
    var yes = el("button", { class: "btn btn-ghost fb-btn", type: "button", "aria-label": t("fbYes") }, [el("span", { text: "👍 " + t("fbYes") })]);
    var no = el("button", { class: "btn btn-ghost fb-btn", type: "button", "aria-label": t("fbNo") }, [el("span", { text: "👎 " + t("fbNo") })]);
    box.appendChild(q); box.appendChild(yes); box.appendChild(no);

    function done(vote, expected) {
      box.textContent = "";
      box.appendChild(el("span", { class: "fb-q", text: t("fbThanks") }));
      var payload = { vote: vote, risk_level: level, category: data.category || "other",
                      engine: data.engine || "demo", language: lang, expected: expected || "" };
      if (window.MASAAR_DEMO) {
        var summary = "MASAAR feedback: " + (vote === "up" ? "👍 right" : "👎 wrong") +
          " | result: " + level + " | type: " + payload.category +
          (expected ? " | it was actually: " + expected : "") + " | lang: " + lang;
        box.appendChild(el("p", { class: "hint", text: t("fbCopyHint") }));
        box.appendChild(el("p", { class: "fb-summary", text: summary }));
        var copy = el("button", { class: "btn btn-ghost", type: "button", text: t("fbCopy") });
        copy.addEventListener("click", function () {
          if (navigator.clipboard) navigator.clipboard.writeText(summary).then(function () { copy.textContent = t("copied"); }, function () {});
        });
        box.appendChild(copy);
        return;
      }
      var fd = new FormData();
      Object.keys(payload).forEach(function (k) { fd.append(k, payload[k]); });
      fetch("/api/feedback", { method: "POST", body: fd }).catch(function () {});
    }
    yes.addEventListener("click", function () { done("up"); });
    no.addEventListener("click", function () {
      box.textContent = "";
      box.appendChild(el("span", { class: "fb-q", text: t("fbWas") }));
      var scam = el("button", { class: "btn btn-ghost fb-btn", type: "button", text: t("fbScam") });
      var safe = el("button", { class: "btn btn-ghost fb-btn", type: "button", text: t("fbSafe") });
      scam.addEventListener("click", function () { done("down", "scam"); });
      safe.addEventListener("click", function () { done("down", "safe"); });
      box.appendChild(scam); box.appendChild(safe);
    });
    return box;
  }

  function render(data) {
    lastResult = data;
    var level = ["high", "medium", "low", "uncertain"].indexOf(data.risk_level) >= 0 ? data.risk_level : "uncertain";
    var root = $("result");
    root.textContent = "";

    var meter = el("div", { class: "meter", "aria-hidden": "true" }, [el("i"), el("i"), el("i"), el("i")]);
    var top = el("div", { class: "verdict-top" }, [
      el("span", { class: "badge" }, [el("span", { class: "dot" }), el("span", { text: t(level) })]),
      el("span", { class: "category", text: (t("cat")[data.category] || t("cat").other) })
    ]);
    root.appendChild(el("div", { class: "verdict " + level }, [
      top, meter,
      el("h3", { text: data.headline || "" }),
      data.summary ? el("p", { text: data.summary }) : null
    ]));

    var signals = (data.indicators || []).filter(function (s) { return s && (s.signal || typeof s === "string"); });
    if (signals.length) {
      var ul = el("ul", { class: "signals" });
      signals.forEach(function (s) {
        var item = typeof s === "string" ? { signal: s } : s;
        var li = el("li", null, [el("span", { text: item.signal })]);
        if (item.evidence) li.appendChild(el("q", { text: item.evidence }));
        ul.appendChild(li);
      });
      root.appendChild(el("div", { class: "block" }, [el("h4", { text: t("signals") }), ul]));
    }

    if ((data.next_steps || []).length) {
      var ol = el("ol", { class: "steps" });
      data.next_steps.forEach(function (s) { ol.appendChild(el("li", { text: s })); });
      root.appendChild(el("div", { class: "block" }, [el("h4", { text: t("steps") }), ol]));
    }

    if ((data.if_already_shared || []).length) {
      var ul2 = el("ul", { class: "steps" });
      data.if_already_shared.forEach(function (s) { ul2.appendChild(el("li", { text: s })); });
      root.appendChild(el("div", { class: "block already" }, [el("h4", { text: t("already") }), ul2]));
    }

    if ((data.resources || []).length) {
      var box = el("div", { class: "resources" });
      data.resources.forEach(function (r) {
        var links = el("div", { class: "links" });
        (r.links || []).forEach(function (lk) {
          var href = safeHref(lk);
          if (href) links.appendChild(el("a", { href: href, text: lk.label, target: lk.type === "web" ? "_blank" : "_self", rel: "noopener noreferrer" }));
        });
        box.appendChild(el("div", { class: "resource" }, [el("b", { text: r.name }), el("span", { text: r.detail }), links]));
      });
      var reviewed = data.resources[0].last_reviewed;
      root.appendChild(el("div", { class: "block" }, [
        el("h4", { text: t("resources") }), box,
        reviewed ? el("div", { class: "reviewed", text: t("reviewed") + reviewed }) : null
      ]));
    }

    root.appendChild(el("p", { class: "limits", text: [data.limitations, data.notice].filter(Boolean).join(" ") }));

    var copyBtn = el("button", { class: "btn btn-ghost", type: "button", text: t("copy") });
    copyBtn.addEventListener("click", function () {
      var lines = [t(level) + ": " + (data.headline || ""), data.summary || ""];
      signals.forEach(function (s) { lines.push("• " + (s.signal || s)); });
      (data.next_steps || []).forEach(function (s, i) { lines.push((i + 1) + ". " + s); });
      if (navigator.clipboard) navigator.clipboard.writeText(lines.join("\n")).then(function () { copyBtn.textContent = t("copied"); });
    });
    var againBtn = el("button", { class: "btn btn-ghost", type: "button", text: t("newCheck") });
    againBtn.addEventListener("click", function () {
      $("message").value = ""; $("message").dispatchEvent(new Event("input")); setFile(null);
      lastResult = null; resetResult(); $("message").focus();
    });
    root.appendChild(feedbackBlock(data, level));
    root.appendChild(el("div", { class: "result-actions" }, [copyBtn, againBtn]));
  }

  var emptyHtml = null;
  function resetResult() {
    $("result").innerHTML = emptyHtml;
    applyStatic($("result"));
  }
  function applyStatic(scope) {
    scope.querySelectorAll("[data-i18n]").forEach(function (n) { n.textContent = t(n.getAttribute("data-i18n")); });
  }

  function setLoading(on) {
    var btn = $("checkBtn");
    btn.disabled = on;
    btn.textContent = "";
    if (on) btn.appendChild(el("span", { class: "spinner", "aria-hidden": "true" }));
    btn.appendChild(el("span", { id: "checkLabel", text: on ? t("checking") : t("check") }));
  }

  function check() {
    var message = $("message").value.trim();
    if (!message && !file) { showToast(t("empty")); return; }
    hideToast();
    setLoading(true);
    var fd = new FormData();
    fd.append("message", message);
    fd.append("language", lang);
    if (file) fd.append("screenshot", file);
    fetch("/api/analyze", { method: "POST", body: fd })
      .then(function (r) {
        return r.text().then(function (txt) {
          var data = null; try { data = JSON.parse(txt); } catch (e) { /* not JSON */ }
          if (!r.ok) throw new Error((data && data.detail) || ("HTTP " + r.status));
          if (!data) throw new Error(t("network"));
          return data;
        });
      })
      .then(function (data) { render(data); if (window.innerWidth < 860) $("result").scrollIntoView({ behavior: "smooth", block: "start" }); })
      .catch(function (e) { showToast(e && e.message && e.message !== "Failed to fetch" ? e.message : t("network")); })
      .then(function () { setLoading(false); });
  }

  document.addEventListener("DOMContentLoaded", function () {
    emptyHtml = $("result").innerHTML;
    $("langBtn").addEventListener("click", function () { lang = lang === "en" ? "ar" : "en"; applyLanguage(); });
    $("message").addEventListener("input", function () {
      $("charCount").textContent = $("message").value.length.toLocaleString("en") + " / 12,000";
    });
    $("message").addEventListener("keydown", function (e) { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") check(); });
    $("image").addEventListener("change", function (e) {
      var f = e.target.files && e.target.files[0];
      if (!f) { setFile(null); return; }
      if (["image/png", "image/jpeg", "image/webp"].indexOf(f.type) < 0) { showToast(t("badType")); setFile(null); return; }
      if (f.size > MAX_IMAGE) { showToast(t("tooBig")); setFile(null); return; }
      hideToast(); setFile(f);
    });
    $("removeFile").addEventListener("click", function () { setFile(null); });
    document.querySelectorAll("[data-example]").forEach(function (b) {
      b.addEventListener("click", function () {
        $("message").value = t("examples")[b.getAttribute("data-example")];
        $("message").dispatchEvent(new Event("input"));
        $("message").focus();
      });
    });
    $("checkBtn").addEventListener("click", check);
    fetch("/api/health").then(function (r) { return r.json(); })
      .then(function (h) { engineAi = !!h.ai_configured; updateEnginePill(); })
      .catch(function () { /* ignore */ });
    applyLanguage();
  });
})();
