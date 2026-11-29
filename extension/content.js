// SchemeKart AI - Official Portal Floating Assistant Content Script
(function() {
  if (window.__schemekart_loaded) return;
  window.__schemekart_loaded = true;

  const host = window.location.hostname.toLowerCase();
  console.log("SchemeKart AI Portal Assistant initialized on:", host);

  let currentLang = "en"; // "en", "ta", or "hi"

  // Context intelligence based on the official portal domain
  let schemeId = "ind-agri-001";
  let portalTitle = "PM Kisan Samman Nidhi";
  let badgeColor = "#16a34a";

  if (host.includes("pmkisan")) {
    schemeId = "ind-agri-001";
    portalTitle = "PM-KISAN Portal";
  } else if (host.includes("mudra") || host.includes("udyamimitra")) {
    schemeId = "ind-biz-001";
    portalTitle = "MUDRA / Udyamimitra";
  } else if (host.includes("pudhumaipenn")) {
    schemeId = "tn-edu-001";
    portalTitle = "Pudhumai Penn Portal";
  } else if (host.includes("tnega") || host.includes("tn.gov.in")) {
    schemeId = "tn-hou-001";
    portalTitle = "Tamil Nadu e-Sevai / Portal";
  } else {
    portalTitle = host;
  }

  // Greetings and suggestions
  const getGreeting = (lang) => {
    if (lang === "hi") {
      if (host.includes("pmkisan")) {
        return `आधिकारिक <strong>PM-KISAN पोर्टल</strong> पर आपका स्वागत है!<br/><br/>मैं आपका <strong>SchemeKart AI सहायक</strong> हूँ। मैं सीधे इस आधिकारिक पृष्ठ पर आपकी सहायता के लिए उपस्थित हूँ।<br/><br/>👉 <strong>नया पंजीकरण:</strong> दाईं ओर नीले बॉक्स में <strong>"New Farmer Registration"</strong> पर क्लिक करें।<br/>👉 <strong>किस्त स्थिति जांचें:</strong> <strong>"Know Your Status"</strong> पर क्लिक करें।<br/>👉 <strong>अनिवार्य eKYC:</strong> आधार ओटीपी से तुरंत ई-केवाईसी पूर्ण करें।<br/><br/>आज मैं आपके आवेदन में किस प्रकार मदद कर सकता हूँ?`;
      }
      return `आधिकारिक <strong>${portalTitle}</strong> पोर्टल पर आपका स्वागत है। मैं आपका <strong>SchemeKart AI सहायक</strong> हूँ, जो आपको पंजीकरण और आवश्यक दस्तावेजों की पूरी प्रक्रिया में मार्गदर्शन करेगा।`;
    }

    if (lang === "ta") {
      if (host.includes("pmkisan")) {
        return `அதிகாரப்பூர்வ <strong>PM-KISAN வலைத்தளத்திற்கு</strong> வருக!<br/><br/>நான் உங்கள் <strong>SchemeKart AI வழிகாட்டி</strong>. இந்த அதிகாரப்பூர்வ பக்கத்திலேயே உங்களுக்கு உதவ வந்துள்ளேன்.<br/><br/>👉 <strong>புதிய விவசாயி பதிவு:</strong> பக்கத்தில் உள்ள நீல நிற <strong>"New Farmer Registration"</strong> பொத்தானை கிளிக் செய்யவும்.<br/>👉 <strong>தவணை நிலை அறிய:</strong> <strong>"Know Your Status"</strong> கிளிக் செய்யவும்.<br/>👉 <strong>eKYC கட்டாயம்:</strong> ஆதார் இணைக்கப்பட்ட மொபைல் மூலம் செய்யலாம்.<br/><br/>எந்த உதவி தேவைப்படுகிறது?`;
      }
      return `அதிகாரப்பூர்வ <strong>${portalTitle}</strong> பக்கத்திற்கு வருக. நான் உங்கள் <strong>SchemeKart AI வழிகாட்டி</strong>. இத்திட்டத்திற்கு விண்ணப்பிக்க நான் படிப்படியாக உங்களுக்கு உதவுகிறேன்.`;
    }

    if (host.includes("pmkisan")) {
      return `Welcome to the official <strong>PM-KISAN Portal</strong>!<br/><br/>I am your <strong>SchemeKart AI Copilot</strong> floating right here on this page.<br/><br/>👉 <strong>New to PM-KISAN?</strong> Look at the blue banner on the right: click <strong>"New Farmer Registration"</strong>.<br/>👉 <strong>Check Payment Installment?</strong> Click <strong>"Know Your Status"</strong>.<br/>👉 <strong>Mandatory eKYC:</strong> Complete eKYC using your Aadhaar OTP.<br/><br/>How can I guide your application today?`;
    } else if (host.includes("mudra")) {
      return `Welcome to the official <strong>MUDRA Portal</strong>!<br/><br/>I am your <strong>SchemeKart AI Copilot</strong> ready to guide your collateral-free business loan application under Shishu (up to ₹50,000), Kishore (up to ₹5L), or Tarun (up to ₹20L).`;
    }
    return `Welcome to the official <strong>${portalTitle}</strong>. I am your <strong>SchemeKart AI Assistant</strong> floating right on this authorized portal to guide you through registration, document submission, and eligibility verification.`;
  };

  const getQuickChips = (lang) => {
    if (lang === "hi") {
      return [
        "नया किसान पंजीकरण प्रक्रिया",
        "आवश्यक दस्तावेज",
        "eKYC कैसे करें?",
        "क्या कोई शुल्क लगता है?"
      ];
    }
    if (lang === "ta") {
      return [
        "விண்ணப்பிக்கும் முறை",
        "தேவையான ஆவணங்கள்",
        "eKYC செய்வது எப்படி?",
        "கட்டணம் உள்ளதா?"
      ];
    }
    return [
      "New Farmer Registration Steps",
      "What documents are needed?",
      "How to complete eKYC?",
      "Is there any application fee?"
    ];
  };

  const logoUrl = chrome.runtime ? chrome.runtime.getURL("logo.png") : "";

  // 1. Floating Trigger Pill (Bottom Right)
  const trigger = document.createElement("div");
  trigger.id = "schemekart-pill-trigger";
  trigger.innerHTML = `
    <div style="display:flex;align-items:center;gap:10px;background:linear-gradient(135deg, #0f2b48 0%, #0d9488 100%);color:#ffffff;padding:10px 16px;border-radius:50px;box-shadow:0 8px 30px rgba(15,43,72,0.4);font-family:system-ui,-apple-system,sans-serif;font-size:13px;font-weight:700;cursor:pointer;border:2px solid #5eead4;user-select:none;transition:all 0.25s ease;">
      <div style="width:24px;height:24px;border-radius:50%;background:#ffffff;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:1px;box-shadow:0 0 8px rgba(94,234,212,0.6);">
        <img src="${logoUrl}" alt="Logo" style="width:100%;height:100%;object-fit:contain;" />
      </div>
      <span>SchemeKart AI Copilot</span>
      <span style="background:rgba(255,255,255,0.2);color:#ffffff;font-size:10px;padding:2px 7px;border-radius:10px;font-weight:700;">ON PAGE</span>
    </div>
  `;
  Object.assign(trigger.style, {
    position: "fixed",
    bottom: "24px",
    right: "24px",
    zIndex: "2147483647",
    cursor: "pointer"
  });

  // 2. Chat Panel Window
  const panel = document.createElement("div");
  panel.id = "schemekart-ai-panel";
  panel.innerHTML = `
    <div style="width:390px;height:570px;background:#ffffff;border-radius:22px;box-shadow:0 20px 60px rgba(0,0,0,0.35);display:flex;flex-direction:column;overflow:hidden;border:1.5px solid #cbd5e1;font-family:system-ui,-apple-system,sans-serif;">
      
      <!-- Header -->
      <div style="background:#0f2b48;color:#ffffff;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;border-bottom:3px solid #0d9488;">
        <div style="display:flex;align-items:center;gap:10px;">
          <div style="width:32px;height:32px;background:#ffffff;border-radius:10px;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:2px;box-shadow:0 2px 6px rgba(0,0,0,0.2);">
            <img src="${logoUrl}" alt="Logo" style="width:100%;height:100%;object-fit:contain;" />
          </div>
          <div>
            <div style="font-weight:800;font-size:13px;line-height:1.2;display:flex;align-items:center;gap:6px;">
              SchemeKart AI
              <span style="background:#059669;color:#fff;font-size:9px;padding:1px 5px;border-radius:6px;">VERIFIED</span>
            </div>
            <div style="font-size:10px;color:#99f6e4;">Live on: ${host}</div>
          </div>
        </div>
        <div style="display:flex;align-items:center;gap:6px;">
          <button id="ss-lang-toggle" style="background:rgba(255,255,255,0.15);border:1px solid rgba(255,255,255,0.3);color:#fff;font-size:10px;font-weight:700;padding:3px 8px;border-radius:8px;cursor:pointer;">தமிழ்</button>
          <button id="ss-minimize-btn" style="background:transparent;border:none;color:#cbd5e1;font-size:18px;cursor:pointer;padding:2px 6px;">–</button>
          <button id="ss-close-btn" style="background:transparent;border:none;color:#cbd5e1;font-size:16px;cursor:pointer;padding:2px 6px;">✕</button>
        </div>
      </div>

      <!-- Government Portal Notice -->
      <div style="background:#ecfdf5;padding:7px 14px;border-bottom:1px solid #a7f3d0;font-size:11px;color:#065f46;display:flex;align-items:center;justify-content:space-between;font-weight:600;">
        <span>🛡️ Authorized Govt Application Guide</span>
        <span style="background:#d1fae5;padding:1px 6px;border-radius:6px;font-size:10px;">Zero Fee</span>
      </div>

      <!-- Messages Body -->
      <div id="ss-messages" style="flex:1;padding:14px;overflow-y:auto;background:#f8fafc;display:flex;flex-direction:column;gap:12px;font-size:12px;line-height:1.55;">
        <div id="ss-initial-greeting" style="background:#ffffff;border:1px solid #e2e8f0;border-radius:14px;padding:13px;box-shadow:0 2px 6px rgba(0,0,0,0.03);color:#1e293b;">
          ${getGreeting(currentLang)}
        </div>
      </div>

      <!-- Prompt Chips -->
      <div id="ss-chips-container" style="padding:6px 12px;background:#ffffff;border-top:1px solid #e2e8f0;display:flex;gap:6px;overflow-x:auto;">
        ${getQuickChips(currentLang).map(act => `<button class="ss-chip" data-q="${act}" style="white-space:nowrap;font-size:10.5px;font-weight:600;padding:5px 10px;border-radius:14px;border:1px solid #cbd5e1;background:#f8fafc;color:#1e293b;cursor:pointer;">${act}</button>`).join("")}
      </div>

      <!-- Chat Form -->
      <form id="ss-form" style="display:flex;padding:10px;border-top:1px solid #e2e8f0;background:#ffffff;gap:8px;">
        <input type="text" id="ss-input" placeholder="Ask SchemeKart about this page..." style="flex:1;padding:9px 12px;border:1px solid #cbd5e1;border-radius:12px;font-size:12px;outline:none;" />
        <button type="submit" style="background:#0f2b48;color:#ffffff;border:none;border-radius:12px;padding:9px 16px;font-weight:700;font-size:12px;cursor:pointer;">Send</button>
      </form>
    </div>
  `;

  Object.assign(panel.style, {
    position: "fixed",
    bottom: "80px",
    right: "24px",
    zIndex: "2147483647",
    display: "none"
  });

  // Keyframe for pulsing dot
  const styleEl = document.createElement("style");
  styleEl.textContent = `
    @keyframes ss-pulse {
      0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(74, 222, 128, 0.7); }
      70% { transform: scale(1.1); box-shadow: 0 0 0 8px rgba(74, 222, 128, 0); }
      100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(74, 222, 128, 0); }
    }
    .ss-chip:hover {
      background: #0f2b48 !important;
      color: #ffffff !important;
      border-color: #0f2b48 !important;
    }
  `;
  document.head.appendChild(styleEl);

  document.body.appendChild(trigger);
  document.body.appendChild(panel);

  // Auto-open panel on load after 1 second so citizen is immediately greeted!
  setTimeout(() => {
    panel.style.display = "block";
  }, 1000);

  // Toggle behavior
  trigger.addEventListener("click", () => {
    panel.style.display = panel.style.display === "none" ? "block" : "none";
  });
  panel.querySelector("#ss-close-btn").addEventListener("click", () => {
    panel.style.display = "none";
  });
  panel.querySelector("#ss-minimize-btn").addEventListener("click", () => {
    panel.style.display = "none";
  });

  // Language switch
  const langToggle = panel.querySelector("#ss-lang-toggle");
  langToggle.addEventListener("click", () => {
    if (currentLang === "en") {
      currentLang = "ta";
      langToggle.innerText = "हिन्दी";
    } else if (currentLang === "ta") {
      currentLang = "hi";
      langToggle.innerText = "English";
    } else {
      currentLang = "en";
      langToggle.innerText = "தமிழ்";
    }
    
    // Update greeting & chips
    panel.querySelector("#ss-initial-greeting").innerHTML = getGreeting(currentLang);
    const chipsCont = panel.querySelector("#ss-chips-container");
    chipsCont.innerHTML = getQuickChips(currentLang).map(act => `<button class="ss-chip" data-q="${act}" style="white-space:nowrap;font-size:10.5px;font-weight:600;padding:5px 10px;border-radius:14px;border:1px solid #cbd5e1;background:#f8fafc;color:#1e293b;cursor:pointer;">${act}</button>`).join("");
    bindChips();
  });

  const messagesCont = panel.querySelector("#ss-messages");
  const form = panel.querySelector("#ss-form");
  const input = panel.querySelector("#ss-input");

  function addMsg(sender, text) {
    const el = document.createElement("div");
    el.style.padding = "10px 14px";
    el.style.borderRadius = "14px";
    el.style.fontSize = "12px";
    el.style.lineHeight = "1.55";
    el.style.maxWidth = "88%";
    el.style.wordBreak = "break-word";

    if (sender === "user") {
      el.style.alignSelf = "flex-end";
      el.style.background = "#0f2b48";
      el.style.color = "#ffffff";
    } else {
      el.style.alignSelf = "flex-start";
      el.style.background = "#ffffff";
      el.style.border = "1px solid #cbd5e1";
      el.style.color = "#1e293b";
      el.style.boxShadow = "0 2px 4px rgba(0,0,0,0.03)";
    }

    el.innerHTML = text.replace(/\n/g, "<br/>").replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
    messagesCont.appendChild(el);
    messagesCont.scrollTop = messagesCont.scrollHeight;
  }

  // Fallback offline intelligence for instant zero-latency responses
  function getOfflineAnswer(q, lang) {
    const ql = q.toLowerCase();
    const isTa = lang === "ta" || /[\u0B80-\u0BFF]/.test(q);
    const isHi = lang === "hi" || /[\u0900-\u097F]/.test(q);

    // 1. Exclusions & Ineligibility (Who cannot apply, Tax, Govt jobs)
    if (ql.includes("tax") || ql.includes("not eligible") || ql.includes("who cannot") || ql.includes("exclusion") || ql.includes("pension") || ql.includes("doctor") || ql.includes("வரி") || ql.includes("தகுதி இல்லை") || ql.includes("टैक्स") || ql.includes("पात्र नहीं")) {
      if (isHi) {
        return "<strong>⚠️ अपात्रता एवं छूट (कौन आवेदन नहीं कर सकता):</strong><br/>• पिछले वित्तीय वर्ष में <strong>आयकर (Income Tax) भरने वाले</strong> व्यक्ति।<br/>• केंद्र या राज्य सरकार के कर्मचारी या ₹10,000 से अधिक मासिक पेंशनभोगी।<br/>• पंजीकृत डॉक्टर, इंजीनियर, वकील, चार्टर्ड अकाउंटेंट आदि पेशेवर।<br/>• <strong>एक परिवार, एक लाभ:</strong> पति, पत्नी या नाबालिग बच्चों में से केवल एक व्यक्ति ही पात्र है।";
      }
      if (isTa) {
        return "<strong>⚠️ தகுதி இல்லாதவர்கள் (விதிவிலக்குகள்):</strong><br/>• முந்தைய மதிப்பீட்டு ஆண்டில் <strong>வருமான வரி செலுத்தியவர்கள்</strong>.<br/>• அரசு ஊழியர்கள் (மத்திய/மாநில அரசு/பொதுத்துறை நிறுவனங்கள்).<br/>• மாதம் ₹10,000-க்கு மேல் ஓய்வூதியம் பெறும் ஓய்வூதியதாரர்கள்.<br/>• மருத்துவர்கள், பொறியாளர்கள், வழக்கறிஞர்கள், ஆடிட்டர்கள்.<br/>• ஒரே குடும்பத்தில் இருவர் (ஒரு விவசாய குடும்பத்திற்கு ஒருவருக்கு மட்டுமே பலன் உண்டு).";
      }
      return "<strong>⚠️ Ineligibility & Exclusions (Who CANNOT Apply):</strong><br/>• <strong>Income Tax Payees:</strong> Anyone who filed income tax in the last assessment year is excluded.<br/>• <strong>Government Employees / Pensioners:</strong> Serving or retired central/state govt staff, and pensioners receiving ₹10,000+/month.<br/>• <strong>Professionals:</strong> Practicing Doctors, Engineers, Lawyers, Chartered Accountants.<br/>• <strong>Family Limit:</strong> Benefit is strictly limited to <strong>ONE person per farmer family</strong> (husband, wife, minor children).";
    }

    // 2. Bank DBT / NPCI Seeding / Money Not Credited
    if (ql.includes("dbt") || ql.includes("npci") || ql.includes("bank") || ql.includes("seeding") || ql.includes("money") || ql.includes("credited") || ql.includes("pfms") || ql.includes("வங்கி") || ql.includes("பணம் வரவில்லை") || ql.includes("बैंक") || ql.includes("डीबीटी") || ql.includes("पैसा नहीं आया")) {
      if (isHi) {
        return "<strong>🏦 बैंक खाता एवं आधार-डीबीटी (DBT) समाधान:</strong><br/>• सरकारी सहायता राशि के लिए बैंक खाते में <strong>Aadhaar-DBT (NPCI) Seeding</strong> अनिवार्य है।<br/>• यदि किस्त का पैसा नहीं आ रहा, तो अपनी बैंक शाखा जाकर <strong>'Aadhaar DBT Mandate Form'</strong> जमा करें।<br/>• <strong>त्वरित समाधान:</strong> नजदीकी डाकघर में <strong>India Post Payments Bank (IPPB)</strong> में शून्य-बैलेंस खाता खुलवाएं, जहां 48 घंटे में डीबीटी स्वतः सक्रिय हो जाता है।";
      }
      if (isTa) {
        return "<strong>🏦 வங்கி கணக்கு & ஆதார் DBT தீர்வு:</strong><br/>• உங்கள் வங்கி கணக்கில் <strong>ஆதார் DBT Seeding (NPCI Mapping)</strong> செய்யப்பட்டிருக்க வேண்டும்.<br/>• தவணை பணம் வரவில்லை என்றால் வங்கிக்கு சென்று <strong>'Aadhaar DBT Mandate Form'</strong> சமர்ப்பிக்கவும்.<br/>• <strong>எளிய மாற்று வழி:</strong> அருகில் உள்ள தபால் நிலையத்தில் <strong>India Post Payments Bank (IPPB)</strong> கணக்கு தொடங்கினால் 48 மணி நேரத்தில் DBT தானாக சரியாகிவிடும்.";
      }
      return "<strong>🏦 Bank Account & Aadhaar-DBT Seeding Fix:</strong><br/>• Government funds require <strong>Aadhaar-DBT (NPCI) Seeding</strong>. Simple KYC linking is not enough.<br/>• <strong>To fix:</strong> Visit your bank branch and submit the 'Aadhaar DBT / NPCI Mandate Form'.<br/>• <strong>Instant Alternative:</strong> Open a zero-balance account with <strong>India Post Payments Bank (IPPB)</strong> at your local post office. IPPB auto-enables DBT within 48 hours.";
    }

    // 3. Land Rules (Tenant, Joint Patta, Father's land)
    if (ql.includes("tenant") || ql.includes("joint") || ql.includes("father") || ql.includes("patta") || ql.includes("acre") || ql.includes("நிலம்") || ql.includes("குத்தகை") || ql.includes("தந்தை") || ql.includes("जमीन") || ql.includes("खतौनी") || ql.includes("बटाईदार")) {
      if (isHi) {
        return "<strong>🌾 भूमि स्वामित्व एवं खतौनी नियम:</strong><br/>• <strong>संयुक्त खाता (Joint Patta):</strong> खतौनी में नाम दर्ज सभी सह-मालिक किसान अलग-अलग आवेदन कर ₹6,000 की सहायता प्राप्त कर सकते हैं।<br/>• <strong>बटाईदार/किराएदार:</strong> बिना भू-स्वामित्व वाले बटाईदार या किराएदार किसान इसके पात्र नहीं हैं।<br/>• <strong>पिता के नाम जमीन:</strong> जब तक जमीन पिता के नाम है, बेटा/बेटी आवेदन नहीं कर सकते। नाम नामांतरण (Mutation) होने के बाद ही आवेदन करें।";
      }
      if (isTa) {
        return "<strong>🌾 நில உரிமை & பட்டா விதிமுறைகள்:</strong><br/>• <strong>கூட்டு பட்டா (Joint Patta):</strong> பட்டாவில் பெயர் உள்ள அனைத்து விவசாயிகளும் தலா ₹6,000 பெற தனித்தனியாக விண்ணப்பிக்கலாம்.<br/>• <strong>குத்தகை விவசாயிகள்:</strong> சொந்த நிலம் இல்லாத குத்தகை விவசாயிகளுக்கு இத்திட்டம் பொருந்தாது.<br/>• <strong>தந்தை பெயரில் நிலம்:</strong> தந்தை பெயரில் நிலம் இருக்கும் வரை மகன்/மகள் விண்ணப்பிக்க இயலாது. நில உரிமை உங்கள் பெயருக்கு மாற்றப்பட்ட பின்பே விண்ணப்பிக்கலாம்.";
      }
      return "<strong>🌾 Land Ownership & Patta Guidelines:</strong><br/>• <strong>Joint Patta:</strong> All legal co-owners whose names appear in the official Land Revenue Record can apply individually.<br/>• <strong>Tenant Farmers:</strong> Tenant farmers and sharecroppers are not eligible; land title in the farmer's name is mandatory.<br/>• <strong>Parent's Name:</strong> You cannot apply if land is in your father's name until ownership is legally transferred to your name.";
    }

    // 4. Corrections (Name Mismatch, Update)
    if (ql.includes("edit") || ql.includes("correct") || ql.includes("update") || ql.includes("mistake") || ql.includes("spelling") || ql.includes("திருத்தம்") || ql.includes("மாற்ற") || ql.includes("सुधार") || ql.includes("नाम गलत")) {
      if (isHi) {
        return "<strong>✏️ नाम और विवरण में सुधार कैसे करें:</strong><br/>• <strong>नाम में सुधार:</strong> Farmers Corner में <strong>'Name Correction as per Aadhaar'</strong> पर क्लिक करके आधार अनुसार सही नाम दर्ज करें।<br/>• <strong>मोबाइल या जमीन अपडेट:</strong> <strong>'Updation of Self Registered Farmers'</strong> में जाकर आधार ओटीपी से लॉगिन कर विवरण संशोधित करें।";
      }
      if (isTa) {
        return "<strong>✏️ பெயர் மற்றும் விவரங்கள் திருத்துவது எப்படி:</strong><br/>1. தளத்தில் <strong>'Name Correction as per Aadhaar'</strong> சென்று ஆதாருக்கு ஏற்ப பெயர் எழுத்துக்களை திருத்தலாம்.<br/>2. நில விவரங்கள், முகவரி அல்லது தொலைபேசி எண்ணை மாற்ற <strong>'Updation of Self Registered Farmers'</strong> சென்று ஆதார் OTP மூலம் மாற்றலாம்.";
      }
      return "<strong>✏️ Correcting Errors & Updating Form:</strong><br/>• <strong>Name Spelling Mismatch:</strong> Click **'Name Correction as per Aadhaar'** under Farmers Corner and re-enter your name exactly as per Aadhaar.<br/>• <strong>Update Land or Mobile:</strong> Click **'Updation of Self Registered Farmers'** and login with Aadhaar OTP to modify details.";
    }

    // 5. Helpline
    if (ql.includes("helpline") || ql.includes("phone") || ql.includes("call") || ql.includes("contact") || ql.includes("உதவி எண்") || ql.includes("हेल्पलाइन") || ql.includes("नंबर")) {
      if (isHi) {
        return "<strong>📞 आधिकारिक हेल्पलाइन संपर्क:</strong><br/>• राष्ट्रीय टोल-फ्री नंबर: <strong>155261 / 1800-115-526</strong><br/>• हेल्पडेस्क फोन: <strong>011-24300606</strong><br/>• आधिकारिक ईमेल: pmkisan-ict@gov.in";
      }
      if (isTa) {
        return "<strong>📞 அதிகாரப்பூர்வ உதவி எண்கள்:</strong><br/>• PM-KISAN கட்டணமில்லா எண்: <strong>155261 / 1800-115-526</strong><br/>• தொலைபேசி எண்: <strong>011-24300606</strong><br/>• தமிழ்நாடு முதலமைச்சர் உதவி மையம்: <strong>1100</strong> (24x7)";
      }
      return "<strong>📞 Official Helpline Contacts:</strong><br/>• <strong>National Toll-Free:</strong> 155261 / 1800-115-526<br/>• <strong>Direct Helpdesk:</strong> 011-24300606<br/>• <strong>Email Support:</strong> pmkisan-ict@gov.in<br/>• <strong>State Helpline (Tamil Nadu):</strong> Dial 1100";
    }

    // 6. Registration Steps
    if (ql.includes("registration") || ql.includes("apply") || ql.includes("பதிவு") || ql.includes("விண்ணப்ப") || ql.includes("पंजीकरण") || ql.includes("आवेदन")) {
      if (isHi) {
        return "<strong>इस पोर्टल पर नया किसान पंजीकरण के चरण:</strong><br/>1. दाईं ओर नीले बॉक्स में <strong>'New Farmer Registration'</strong> पर क्लिक करें।<br/>2. <strong>Rural Farmer</strong> (ग्रामीण) या <strong>Urban Farmer</strong> (शहरी) चुनें।<br/>3. अपना 12 अंकों का <strong>आधार नंबर</strong> और मोबाइल नंबर दर्ज करें।<br/>4. राज्य चुनें और कैप्चा भरकर <strong>Get OTP</strong> पर क्लिक करें।<br/>5. ओटीपी दर्ज करके जिला, तहसील, गांव और खतौनी/जमीन का विवरण भरकर सबमिट करें।";
      }
      if (isTa) {
        return "<strong>PM-KISAN பதிவு செய்யும் வழிமுறைகள்:</strong><br/>1. வலதுபுறத்தில் உள்ள நீல நிற <strong>'New Farmer Registration'</strong> பொத்தானை கிளிக் செய்யவும்.<br/>2. <strong>Rural</strong> அல்லது <strong>Urban Farmer Registration</strong> தேர்ந்தெடுக்கவும்.<br/>3. உங்கள் 12 இலக்க <strong>ஆதார் எண்</strong> மற்றும் மொபைல் எண்ணை உள்ளிடவும்.<br/>4. தமிழ்நாடு (State) தேர்ந்தெடுத்து கேப்ட்சா உள்ளிடவும்.<br/>5. பெறப்பட்ட ஆதார் OTP உள்ளிட்டு நில ஆவணங்களை (பட்டா/சிட்டா) சமர்ப்பிக்கவும்.";
      }
      return "<strong>Step-by-step registration on this portal:</strong><br/>1. Click the blue <strong>'New Farmer Registration'</strong> button on the right banner.<br/>2. Select <strong>Rural Farmer</strong> (village) or <strong>Urban Farmer</strong>.<br/>3. Enter your 12-digit <strong>Aadhaar Number</strong> and Aadhaar-linked Mobile Number.<br/>4. Select State (e.g., Tamil Nadu) and enter the Captcha.<br/>5. Click <strong>Get OTP</strong> and enter the OTP received.<br/>6. Fill your District, Sub-District, Village, and Land Survey / Patta details, then submit.";
    }

    // 7. Documents Required
    if (ql.includes("document") || ql.includes("proof") || ql.includes("ஆவண") || ql.includes("दस्तावेज") || ql.includes("कागजात")) {
      if (isHi) {
        return "<strong>अनिवार्य आवश्यक दस्तावेज:</strong><br/>• <strong>आधार कार्ड</strong> (Aadhaar Card)<br/>• <strong>भूमि स्वामित्व प्रमाण:</strong> खतौनी / जमाबंदी नकल (200 KB से कम PDF)<br/>• <strong>बैंक पासबुक:</strong> आधार-डीबीटी सक्रिय (NPCI Seeding)<br/>• आधार से लिंक सक्रिय मोबाइल नंबर।";
      }
      if (isTa) {
        return "<strong>தேவையான ஆவணங்கள்:</strong><br/>• <strong>ஆதார் அட்டை</strong> (Aadhaar Card)<br/>• <strong>நில உரிமை ஆவணம்</strong> (பட்டா / சிட்டா நகல் 200KB PDF)<br/>• <strong>ஆதார் இணைக்கப்பட்ட வங்கி கணக்கு புத்தகம்</strong> (DBT Enabled)<br/>• செயலில் உள்ள மொபைல் எண்.";
      }
      return "<strong>Mandatory documents for this portal:</strong><br/>• <strong>Aadhaar Card</strong> of the landholding farmer.<br/>• <strong>Land Ownership Proof:</strong> Patta / Chitta document (PDF under 200 KB).<br/>• <strong>Bank Account Details:</strong> Bank passbook with Aadhaar-DBT (Direct Benefit Transfer) active.<br/>• Active Mobile Number linked to Aadhaar for OTP.";
    }

    // 8. eKYC
    if (ql.includes("ekyc") || ql.includes("kyc") || ql.includes("ईकेवाईसी")) {
      if (isHi) {
        return "<strong>eKYC पूर्ण करने की प्रक्रिया:</strong><br/>1. पोर्टल के मुख्य पृष्ठ पर <strong>'eKYC'</strong> विकल्प पर क्लिक करें।<br/>2. 12 अंकों का आधार नंबर दर्ज कर Search पर क्लिक करें।<br/>3. आधार-पंजीकृत मोबाइल नंबर दर्ज करें और प्राप्त ओटीपी डालें।<br/>4. सफल होने पर <strong>'eKYC is successfully submitted'</strong> संदेश दिखेगा।<br/>• बायोमेट्रिक ई-केवाईसी किसी भी सीएससी (CSC) केंद्र पर कराई जा सकती है।";
      }
      if (isTa) {
        return "<strong>eKYC செய்யும் முறை:</strong><br/>1. முகப்பு பக்கத்தில் உள்ள <strong>'eKYC'</strong> பொத்தானை கிளிக் செய்யவும்.<br/>2. உங்கள் ஆதார் எண்ணை உள்ளிட்டு 'Search' கொடுக்கவும்.<br/>3. உங்கள் மொபைலுக்கு வரும் OTP-ஐ உள்ளிட்டு சமர்ப்பித்தால் eKYC உடனடியாக முடிந்துவிடும்.<br/>• கைரேகை மூலம் செய்ய CSC அல்லது இ-சேவை மையத்திற்கு செல்லவும்.";
      }
      return "<strong>How to complete eKYC:</strong><br/>1. Click <strong>'eKYC'</strong> on this portal.<br/>2. Enter your 12-digit <strong>Aadhaar number</strong> and click Search.<br/>3. Enter your Aadhaar-registered mobile number.<br/>4. Enter the 4-digit mobile OTP, then the 6-digit Aadhaar OTP.<br/>5. You will see <strong>'eKYC is successfully submitted'</strong>.<br/>• Biometric eKYC can be done at any CSC or e-Sevai kiosk.";
    }

    // 9. Zero Fees
    if (ql.includes("fee") || ql.includes("cost") || ql.includes("charge") || ql.includes("கட்டண") || ql.includes("शुल्क") || ql.includes("फीस")) {
      if (isHi) {
        return "<strong>शून्य आवेदन शुल्क:</strong><br/>भारत सरकार के आधिकारिक पोर्टल <strong>pmkisan.gov.in</strong> पर आवेदन करना <strong>100% निःशुल्क</strong> है। किसी भी बिचौलिए को कोई शुल्क न दें।";
      }
      if (isTa) {
        return "<strong>கட்டணம் ஏதும் இல்லை:</strong><br/>அரசாங்கத்தின் <strong>PM-KISAN</strong> தளத்தில் விண்ணப்பிப்பது <strong>முற்றிலும் இலவசம்</strong>. இடைத்தரகர்களிடம் பணம் செலுத்த வேண்டாம்.";
      }
      return "<strong>Zero Application Fee:</strong><br/>Applying on official Government of India portals like <strong>pmkisan.gov.in</strong> is <strong>100% FREE</strong>. The government never charges any fees for PM-KISAN registration or eKYC.";
    }

    // 10. Status check
    if (ql.includes("status") || ql.includes("நிலை") || ql.includes("installment") || ql.includes("स्थिति") || ql.includes("किस्त")) {
      if (isHi) {
        return "<strong>किस्त की स्थिति जांचने के चरण:</strong><br/>1. दाईं ओर नीले बॉक्स में <strong>'Know Your Status'</strong> पर क्लिक करें।<br/>2. अपना पंजीकरण नंबर (Registration No.) और कैप्चा दर्ज करें।<br/>3. आपको प्राप्त किस्तों, बैंक डीबीटी अंतरण और पात्रता की पूरी स्थिति दिखाई देगी।";
      }
      if (isTa) {
        return "<strong>தவணை விவரங்களை அறிய:</strong><br/>வலதுபுறத்தில் உள்ள <strong>'Know Your Status'</strong> பொத்தானை கிளிக் செய்து, உங்கள் பதிவு எண் (Registration Number) மற்றும் கேப்ட்சாவை உள்ளிடவும்.";
      }
      return "<strong>Checking your installment status:</strong><br/>1. Click the blue <strong>'Know Your Status'</strong> button right below 'New Farmer Registration'.<br/>2. Enter your Registration Number and Captcha.<br/>3. You can see your payment status, DBT transfer date, and eligibility details.";
    }

    if (isHi) {
      return "मैं इस आधिकारिक पोर्टल पर आपकी सहायता के लिए तैयार हूँ। नया किसान पंजीकरण, आवश्यक दस्तावेज, eKYC, बैंक डीबीटी या किस्त की स्थिति के बारे में कोई भी प्रश्न पूछें।";
    }
    if (isTa) {
      return "நான் இத்தளத்தில் உங்களுக்கு உதவ தயாராக உள்ளேன். புதிய விவசாயி பதிவு, ஆவணங்கள், eKYC, வங்கி DBT அல்லது தவணை நிலை குறித்த எந்த கேள்வியையும் நீங்கள் கேட்கலாம்.";
    }
    return "I am active right on this official portal to answer any question about this scheme. Ask me about registration steps, required documents, eKYC verification, DBT bank issues, or eligibility exclusions!";
  }

  async function handleQuery(query) {
    const q = query || input.value.trim();
    if (!q) return;
    addMsg("user", q);
    if (!query) input.value = "";

    const loading = document.createElement("div");
    loading.style.fontSize = "11px";
    loading.style.color = "#64748b";
    loading.style.fontStyle = "italic";
    loading.innerText = currentLang === "ta" ? "பதிலை பெறுகிறது..." : "Analyzing portal instructions...";
    messagesCont.appendChild(loading);
    messagesCont.scrollTop = messagesCont.scrollHeight;

    // Check if background service worker is reachable via chrome.runtime
    let replied = false;

    if (typeof chrome !== "undefined" && chrome.runtime && chrome.runtime.sendMessage) {
      try {
        chrome.runtime.sendMessage(
          {
            action: "chat",
            scheme_id: schemeId,
            message: q,
            language: currentLang
          },
          (response) => {
            loading.remove();
            if (response && response.success && response.reply) {
              replied = true;
              addMsg("bot", response.reply);
            } else {
              // Graceful instant fallback
              addMsg("bot", getOfflineAnswer(q, currentLang));
            }
          }
        );
        return;
      } catch (e) {
        console.warn("Extension message error:", e);
      }
    }

    // Direct fallback if outside extension environment
    setTimeout(() => {
      loading.remove();
      if (!replied) {
        addMsg("bot", getOfflineAnswer(q, currentLang));
      }
    }, 400);
  }

  function bindChips() {
    panel.querySelectorAll(".ss-chip").forEach(chip => {
      chip.addEventListener("click", () => {
        handleQuery(chip.getAttribute("data-q"));
      });
    });
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    handleQuery();
  });

  bindChips();
})();
