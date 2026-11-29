"use client";

import React, { createContext, useContext, useState, useEffect } from "react";

export type Language = "en" | "ta" | "hi";

interface LanguageContextType {
  lang: Language;
  setLang: (l: Language) => void;
  t: (key: string) => string;
}

const TRANSLATIONS: Record<Language, Record<string, string>> = {
  en: {
    // Brand & Scope
    brand_name: "SchemeKart AI",
    brand_scope_pill: "National & State",
    brand_tagline: "India & Tamil Nadu Welfare Discovery",
    badge_autonomous: "Autonomous Multi-Agent AI for Indian & Tamil Nadu Citizens",

    // Navigation
    nav_home: "Home",
    nav_discover: "AI Scheme Finder",
    nav_schemes: "Explore Schemes",
    nav_how_it_works: "How It Works",
    nav_about: "About",
    nav_find_schemes: "Find Schemes",
    nav_profile: "Citizen Profile",
    scope_all: "All",
    scope_central: "Central",
    scope_state: "Tamil Nadu",

    // Profile Page
    profile_badge: "Citizen Record",
    profile_title: "User Profile & Uploaded Proofs",
    profile_subtitle: "Manage your personal citizen information and verified government identity proofs securely.",
    profile_privacy_note: "100% Confidential: All personal details and uploaded files are stored locally in your browser storage.",
    profile_sec_user_details: "User Details",
    profile_sec_proofs: "Uploaded Proofs & Documents",
    profile_upload_cta: "Upload Proof Document",
    profile_select_type: "Select Document Type",
    profile_choose_file: "Choose File (PDF, JPG, PNG)",
    profile_no_proofs: "No proof documents uploaded yet. Upload your Aadhaar, Income Certificate, or Ration Card below.",
    profile_btn_save: "Save Profile Details",
    profile_saved_toast: "User details updated successfully!",
    profile_toast_upload: "Proof document uploaded successfully!",
    profile_toast_delete: "Document removed.",

    // Homepage Hero
    hero_title_1: "Tell Us What You Need.",
    hero_title_2: "We'll Help You Find the Right Government Schemes.",
    hero_subtitle: "Discover government schemes that match your needs, understand your eligibility, and get guided through the application process — all in one place.",
    hero_def_badge: "Government of India & Government of Tamil Nadu Welfare Gateway",
    hero_def_title: "Smart, Transparent Citizen Scheme Assistance",
    hero_def_subtitle: "SchemeKart AI is an autonomous citizen welfare discovery platform. We connect citizens across India and Tamil Nadu to authentic Central and State government schemes through multi-agent eligibility verification.",
    lets_start_card_title: "Ready to Find Your Eligible Schemes?",
    lets_start_card_subtitle: "Click below to begin your personalized session. Explain your situation or challenge, and our AI agents will instantly identify the exact schemes you qualify for.",
    btn_lets_start: "Let's Start — Launch AI Finder",
    btn_browse_schemes_alt: "Browse 32+ Schemes Directory",
    lets_start_feature_1: "100% Free & No Login Needed",
    lets_start_feature_2: "Instant Multi-Agent Audit",
    lets_start_feature_3: "Direct Official Govt Portals",
    workflow_badge: "End-to-End Workflow",
    workflow_title: "How SchemeKart Works for Citizens",
    workflow_subtitle: "From your natural language situation to authorized government portal completion in 4 transparent steps.",
    wf_step1_num: "01",
    wf_step1_title: "Express Your Situation",
    wf_step1_desc: "Speak or type your current need — whether farming assistance, small business loans, education support, or healthcare aid in English, தமிழ், or हिन्दी.",
    wf_step2_num: "02",
    wf_step2_title: "Multi-Agent Eligibility Audit",
    wf_step2_desc: "Specialized AI agents examine your profile, cross-reference Central and Tamil Nadu scheme rules, and determine matching programs with zero hallucination.",
    wf_step3_num: "03",
    wf_step3_title: "Ranked Schemes & Checklists",
    wf_step3_desc: "Receive clear, ranked scheme recommendations with subsidy amounts, eligibility criteria, and a ready-to-use document checklist.",
    wf_step4_num: "04",
    wf_step4_title: "Official Portal Application",
    wf_step4_desc: "Open the authorized government portal (.gov.in / .tn.gov.in) with our in-page AI assistant guiding you through every required field.",
    intake_placeholder: "Describe what kind of help or support you are looking for in plain words...",
    btn_voice: "Voice Input",
    btn_listening: "Listening...",
    btn_find_schemes: "Find Relevant Schemes",
    try_common_label: "Try these common requirements:",
    chip_edu: "“I need financial assistance for my college education.”",
    chip_agri: "“I am a farmer looking for government support.”",
    chip_biz: "“I want to start a small business.”",
    chip_family: "“I need financial support for my family.”",
    trust_guarantee: "Designed to help you discover government support using verified scheme information.",

    // Homepage Sections
    section_featured_title: "Explore Verified Schemes",
    section_featured_sub: "Transparent, verified citizen welfare schemes currently active in Central & Tamil Nadu.",
    section_how_title: "How SchemeKart AI Works",
    section_how_sub: "A 5-agent coordinated pipeline that understands your need and matches you with verified government programs.",
    btn_view_all_schemes: "View All Government Schemes",

    // Schemes Directory (/schemes)
    dir_badge: "Official Directory",
    dir_title: "Explore Government Schemes",
    dir_subtitle: "Browse authentic Central (All India) & Tamil Nadu schemes. Click “AI Application Guide” on any scheme to receive interactive step-by-step guidance.",
    search_placeholder: "Search by scheme name, keyword, or department...",
    all_schemes_count: "All Schemes",
    central_schemes_count: "Central",
    state_schemes_count: "Tamil Nadu",

    // Categories
    cat_all: "All Categories",
    cat_agriculture: "Agriculture & Farmers",
    cat_business: "MSME & Business Loans",
    cat_education: "Education & Scholarships",
    cat_healthcare: "Healthcare & Insurance",
    cat_family: "Family & Women Welfare",
    cat_housing: "Housing Assistance",

    // Scheme Card
    badge_central: "Central • All India",
    badge_state: "State • Tamil Nadu",
    label_verified: "Verified",
    label_requirements: "Requirements",
    label_less_details: "Less Details",
    label_required_docs: "Required Documents:",
    label_app_channel: "Application Channel:",
    btn_apply_portal: "Apply on Official Portal",
    btn_ai_guide: "AI Application Guide",
    btn_prepare_app: "Prepare Application",

    // Extension Notification Banner
    ext_banner_title: "AI Assistant on Official Govt Portals",
    ext_banner_badge: "Live On pmkisan.gov.in",
    ext_banner_desc: "Want the SchemeKart AI Copilot floating right on pmkisan.gov.in to guide your application in real time?",
    ext_banner_btn: "Activate On Official Portal ⚡",

    // Extension Modal
    ext_modal_title: "SchemeKart AI Copilot on Official Portals",
    ext_modal_sub: "Floating assistant directly on pmkisan.gov.in & government portals",
    ext_step1_title: "Open Chrome Extensions",
    ext_step1_desc: "In your Google Chrome address bar, open: chrome://extensions",
    ext_step2_title: "Turn On Developer Mode & Click “Load unpacked”",
    ext_step2_desc: "Toggle on Developer mode in the top-right corner, then click “Load unpacked” on the top-left.",
    ext_step3_title: "Select Extension Folder",
    ext_step3_desc: "Select this folder from your project:",
    btn_copy_path: "Copy Path",
    btn_copied: "Copied!",
    btn_launch_pmkisan: "Launch PM-KISAN Portal",

    // Chatbot Drawer
    chat_header_title: "AI Application Guide",
    chat_trust_ribbon: "Official Govt Portal Guidance • Zero Fees",
    chat_input_placeholder: "Ask any question about applying for this scheme...",
    chat_send: "Send",
    chat_loading: "Assistant is preparing step-by-step guidance...",

    // Discover Page (/discover)
    disc_badge: "Autonomous Multi-Agent AI",
    disc_title: "Discover Schemes Matching Your Needs",
    disc_subtitle: "Explain your situation. Our 5-agent AI pipeline will analyze your profile, match verified Central and Tamil Nadu schemes, and evaluate your eligibility in real time.",
    disc_analyzing: "Analyzing your requirements with 5 AI Agents...",
    disc_step1: "1. Need Understanding Agent: Extracting categories and profile",
    disc_step2: "2. Discovery Agent: Scanning verified Central & State databases",
    disc_step3: "3. Eligibility Agent: Evaluating income, age, land, and schooling criteria",
    disc_step4: "4. Explanation Agent: Formatting benefits and official department notices",
    disc_step5: "5. Guidance Agent: Building step-by-step official application roadmap",
    disc_results_found: "Verified Schemes Matching Your Profile",
    disc_clarify_title: "Follow-Up Questions to Personalize Eligibility",

    // Eligibility Badges
    status_eligible: "Eligible",
    status_potentially: "Potentially Eligible",
    status_not_eligible: "Not Eligible",
    status_insufficient: "More Info Needed",

    // Apply Gateway (/apply)
    apply_back: "Back to Schemes Directory",
    apply_badge: "Authorized Government Portal Redirection",
    apply_card_title: "Authorized Application Website",
    apply_btn_proceed: "Proceed to Official Government Portal",
    apply_security_alert: "Never submit government applications on third-party websites. Always verify that your browser address bar points to .gov.in or .nic.in.",
    apply_checklist_title: "Have These Ready Before Applying:",
    apply_chat_title: "Application Preparation Assistant",
    apply_chat_sub: "Ask questions before visiting the official site",

    // Footer
    footer_civic: "Civic Integrity Guarantee",
    footer_desc: "SchemeKart AI is an independent civic discovery utility. We do NOT collect Aadhaar OTPs, bank passwords, or payment credentials. Citizens are directed exclusively to authorized government portals.",
    footer_quick_links: "Quick Navigation",
    footer_official_sources: "Official Portals",
    footer_copyright: "© 2026 SchemeKart AI. Public Welfare Scheme Assistant for Central (India) & Tamil Nadu State.",
    footer_disclaimer: "All scheme information is verified against official departments. SchemeKart AI never charges fees."
  },

  ta: {
    // Brand & Scope
    brand_name: "SchemeKart AI",
    brand_scope_pill: "மத்திய & மாநில",
    brand_tagline: "இந்தியா & தமிழ்நாடு நலத்திட்டங்கள்",
    badge_autonomous: "தமிழ்நாடு மற்றும் இந்திய மக்களுக்கான பன்முக ஏஜென்ட் AI தளம்",

    // Navigation
    nav_home: "முகப்பு",
    nav_discover: "திட்டம் கண்டறிதல்",
    nav_schemes: "அரசுத் திட்டங்கள்",
    nav_how_it_works: "செயல்முறை",
    nav_about: "எங்களை பற்றி",
    nav_find_schemes: "திட்டங்களை தேடுக",
    nav_profile: "சுயவிவரம்",
    scope_all: "அனைத்தும்",
    scope_central: "மத்திய அரசு",
    scope_state: "தமிழ்நாடு",

    // Profile Page
    profile_badge: "குடிமக்கள் ஆவணம்",
    profile_title: "பயனர் விவரம் & பதிவேற்றிய சான்றிதழ்கள்",
    profile_subtitle: "உங்கள் தனிப்பட்ட விவரங்கள் மற்றும் சரிபார்க்கப்பட்ட அரசு அடையாள ஆவணங்களை பாதுகாப்பாக நிர்வகியுங்கள்.",
    profile_privacy_note: "100% பாதுகாப்பானது: உங்கள் அனைத்து விவரங்களும் ஆவணங்களும் உங்கள் உலாவியில் மட்டுமே (localStorage) சேமிக்கப்படுகிறது.",
    profile_sec_user_details: "பயனர் விவரங்கள்",
    profile_sec_proofs: "பதிவேற்றிய சான்றிதழ்கள் & ஆவணங்கள்",
    profile_upload_cta: "புதிய ஆவணத்தை பதிவேற்றவும்",
    profile_select_type: "ஆவண வகையை தேர்ந்தெடுக்கவும்",
    profile_choose_file: "கோப்பை தேர்ந்தெடுக்கவும் (PDF, JPG, PNG)",
    profile_no_proofs: "இதுவரை ஆவணங்கள் எதுவும் பதிவேற்றப்படவில்லை. ஆதார், வருமானச் சான்றிதழ் அல்லது குடும்ப அட்டையை பதிவேற்றவும்.",
    profile_btn_save: "விவரங்களை சேமி",
    profile_saved_toast: "பயனர் விவரங்கள் வெற்றிகரமாக சேமிக்கப்பட்டது!",
    profile_toast_upload: "சான்றிதழ் வெற்றிகரமாக பதிவேற்றப்பட்டது!",
    profile_toast_delete: "ஆவணம் நீக்கப்பட்டது.",

    // Homepage Hero
    hero_title_1: "உங்கள் தேவையை எங்களிடம் கூறுங்கள்.",
    hero_title_2: "உங்களுக்கு ஏற்ற அரசுத் திட்டங்களை கண்டறிவோம்.",
    hero_subtitle: "உங்கள் தேவைகளுக்குப் பொருந்தக்கூடிய அரசுத் திட்டங்களை அறிந்து, உங்கள் தகுதியை சரிபார்த்து, விண்ணப்பிக்கும் முழுமையான வழிகாட்டலைப் பெறுங்கள் — அனைத்தும் ஒரே இடத்தில்.",
    hero_def_badge: "இந்திய அரசு & தமிழ்நாடு அரசு நலத்திட்ட வழிகாட்டி",
    hero_def_title: "வெளிப்படையான மற்றும் புத்திசாலித்தனமான மக்கள் நலச்சேவை",
    hero_def_subtitle: "SchemeKart AI என்பது இந்திய மற்றும் தமிழ்நாடு மக்களுக்கான தன்னாட்சி நலத்திட்ட தளம். பன்முக ஏஜென்ட் AI தகுதி சரிபார்ப்பின் மூலம் தகுதியான மத்திய மற்றும் மாநில திட்டங்களுடன் பொதுமக்களை இணைக்கிறோம்.",
    lets_start_card_title: "உங்களுக்குரிய திட்டங்களை கண்டறிய தயாரா?",
    lets_start_card_subtitle: "உங்கள் திட்டத் தேடலை தொடங்க கீழே உள்ள பொத்தானை கிளிக் செய்யுங்கள். உங்கள் சூழ்நிலையை விவரியுங்கள், எங்கள் AI ஏஜென்ட்கள் நீங்கள் தகுதிபெறும் துல்லியமான திட்டங்களை உடனடியாக பரிந்துரைக்கும்.",
    btn_lets_start: "தொடங்கலாம் — AI திட்டம் கண்டறிதல்",
    btn_browse_schemes_alt: "32+ திட்டங்களின் பட்டியலை காண்க",
    lets_start_feature_1: "100% இலவசம் & உள்நுழைவு தேவையில்லை",
    lets_start_feature_2: "உடனடி பன்முக ஏஜென்ட் தணிக்கை",
    lets_start_feature_3: "நேரடி அதிகாரப்பூர்வ அரசு தளங்கள்",
    workflow_badge: "முழுமையான செயல்முறை",
    workflow_title: "SchemeKart AI செயல்படும் விதம்",
    workflow_subtitle: "உங்கள் அன்றாட மொழிப் பிரச்சினையிலிருந்து அதிகாரப்பூர்வ அரசு போர்ட்டலில் விண்ணப்பம் முடியும் வரையிலான 4 எளிய படிநிலைகள்.",
    wf_step1_num: "01",
    wf_step1_title: "உங்கள் தேவையை விவரியுங்கள்",
    wf_step1_desc: "விவசாய உதவி, குறுந்தொழில் கடன், கல்வி உதவித்தொகை அல்லது மருத்துவ சிகிச்சை — உங்கள் தேவையை தமிழ், ஆங்கிலம் அல்லது இந்தியில் குரல் அல்லது எழுத்து மூலம் பகிருங்கள்.",
    wf_step2_num: "02",
    wf_step2_title: "பன்முக AI தகுதி தணிக்கை",
    wf_step2_desc: "எங்களின் 5 சிறப்பு AI ஏஜென்ட்கள் உங்கள் விவரங்களை ஆராய்ந்து மத்திய மற்றும் தமிழ்நாடு திட்டங்களின் விதிகளுடன் சரிபார்க்கின்றன.",
    wf_step3_num: "03",
    wf_step3_title: "பொருத்தமான திட்டங்கள் & ஆவணப் பட்டியல்",
    wf_step3_desc: "உதவித்தொகை விவரங்கள், தகுதி வரம்புகள் மற்றும் தேவையான ஆவணங்களின் (ஆதார், வருமானச் சான்றிதழ், பட்டா) தெளிவான பட்டியலைப் பெறுங்கள்.",
    wf_step4_num: "04",
    wf_step4_title: "அதிகாரப்பூர்வ அரசு விண்ணப்பம்",
    wf_step4_desc: "அங்கீகரிக்கப்பட்ட அரசு போர்ட்டலை (.gov.in / .tn.gov.in) திறந்து, விண்ணப்பத்தை பூர்த்தி செய்ய எங்கள் நேரடி AI உதவியாளரின் வழிகாட்டலைப் பெறுங்கள்.",
    intake_placeholder: "உங்களுக்கு என்ன வகையான உதவி அல்லது நிதி ஆதரவு தேவை என்பதை எளிய வார்த்தைகளில் விளக்குங்கள்...",
    btn_voice: "குரல் பதிவு",
    btn_listening: "கேட்கிறது...",
    btn_find_schemes: "பொருத்தமான திட்டங்களை கண்டறி",
    try_common_label: "பொதுவான தேவைகளை தேர்ந்தெடுக்கலாம்:",
    chip_edu: "“எனது கல்லூரி படிப்புக்கு கல்வி உதவித்தொகை தேவை.”",
    chip_agri: "“நான் ஒரு விவசாயி, அரசாங்க நிதி உதவி தேவை.”",
    chip_biz: "“நான் புதிய சிறுதொழில் தொடங்க கடன் உதவி தேவை.”",
    chip_family: "“எனது குடும்பத்திற்கு மாதாந்திர உதவித்தொகை தேவை.”",
    trust_guarantee: "அங்கீகரிக்கப்பட்ட அரசாங்க தகவல்களின் அடிப்படையில் திட்டங்களை கண்டறிய வடிவமைக்கப்பட்டது.",

    // Homepage Sections
    section_featured_title: "சரிபார்க்கப்பட்ட அரசுத் திட்டங்கள்",
    section_featured_sub: "மத்திய அரசு மற்றும் தமிழ்நாட்டில் தற்போது செயல்பாட்டில் உள்ள வெளிப்படையான மக்கள் நலத்திட்டங்கள்.",
    section_how_title: "SchemeKart AI எவ்வாறு செயல்படுகிறது?",
    section_how_sub: "உங்கள் தேவையை ஆராய்ந்து அதிகாரப்பூர்வ திட்டங்களுடன் இணைக்கும் 5-ஏஜென்ட் AI கட்டமைப்பு.",
    btn_view_all_schemes: "அனைத்து அரசு திட்டங்களையும் பார்க்க",

    // Schemes Directory (/schemes)
    dir_badge: "அதிகாரப்பூர்வ தொகுப்பு",
    dir_title: "அரசுத் திட்டங்களை ஆராயுங்கள்",
    dir_subtitle: "மத்திய (அகில இந்தியா) மற்றும் தமிழ்நாடு அரசு திட்டங்களை பாருங்கள். விண்ணப்பிக்கும் படிநிலைகளை அறிய எந்தவொரு திட்டத்திலும் “AI வழிகாட்டி” கிளிக் செய்யவும்.",
    search_placeholder: "திட்டத்தின் பெயர், குறிச்சொல் அல்லது துறை வாரியாக தேடுங்கள்...",
    all_schemes_count: "அனைத்து திட்டங்கள்",
    central_schemes_count: "மத்திய அரசு",
    state_schemes_count: "தமிழ்நாடு",

    // Categories
    cat_all: "அனைத்து துறைகள்",
    cat_agriculture: "வேளாண்மை & விவசாயிகள்",
    cat_business: "குறுந்தொழில் & வணிகக் கடன்",
    cat_education: "கல்வி & உதவித்தொகை",
    cat_healthcare: "மருத்துவம் & காப்பீடு",
    cat_family: "மகளிர் & குடும்ப நலம்",
    cat_housing: "வீட்டு வசதி திட்டம்",

    // Scheme Card
    badge_central: "மத்திய அரசு • அகில இந்தியா",
    badge_state: "மாநில அரசு • தமிழ்நாடு",
    label_verified: "சரிபார்க்கப்பட்டது",
    label_requirements: "விவரங்கள்",
    label_less_details: "சுருக்குக",
    label_required_docs: "தேவையான ஆவணங்கள்:",
    label_app_channel: "விண்ணப்பிக்கும் முறை:",
    btn_apply_portal: "அதிகாரப்பூர்வ தளத்தில் விண்ணப்பிக்க",
    btn_ai_guide: "AI விண்ணப்ப வழிகாட்டி",
    btn_prepare_app: "விண்ணப்பிக்க தயார் செய்",

    // Extension Notification Banner
    ext_banner_title: "அரசு தளத்தில் நேரடி AI உதவியாளர்",
    ext_banner_badge: "pmkisan.gov.in தளத்தில் நேரலை",
    ext_banner_desc: "pmkisan.gov.in அதிகாரப்பூர்வ பக்கத்திலேயே தோன்றி உங்களுக்கு வழிகாட்ட SchemeKart AI உதவியாளரை இயக்க விரும்புகிறீர்களா?",
    ext_banner_btn: "அரசு தளத்தில் இயக்கு ⚡",

    // Extension Modal
    ext_modal_title: "அரசு தளங்களில் SchemeKart AI Copilot",
    ext_modal_sub: "pmkisan.gov.in மற்றும் அதிகாரப்பூர்வ அரசு தளங்களில் மிதக்கும் உதவியாளர்",
    ext_step1_title: "Chrome Extensions பக்கத்தை திறக்கவும்",
    ext_step1_desc: "கூகிள் குரோமில் chrome://extensions முகவரியை திறக்கவும்.",
    ext_step2_title: "Developer Mode இயக்கி “Load unpacked” கிளிக் செய்யவும்",
    ext_step2_desc: "மேல் வலதுபுறத்தில் Developer mode இயக்கி, மேல் இடதுபுறத்தில் உள்ள “Load unpacked” கிளிக் செய்யவும்.",
    ext_step3_title: "Extension கோப்புறையை தேர்ந்தெடுக்கவும்",
    ext_step3_desc: "உங்கள் கணினியில் உள்ள extension கோப்புறையை தேர்ந்தெடுக்கவும்:",
    btn_copy_path: "கோப்பு பாதையை நகலெடு",
    btn_copied: "நகலெடுக்கப்பட்டது!",
    btn_launch_pmkisan: "PM-KISAN தளத்தை திறக்க",

    // Chatbot Drawer
    chat_header_title: "AI விண்ணப்ப வழிகாட்டி",
    chat_trust_ribbon: "அதிகாரப்பூர்வ அரசு வழிகாட்டுதல் • கட்டணம் இல்லை",
    chat_input_placeholder: "இத்திட்டத்திற்கு விண்ணப்பிப்பது பற்றி கேளுங்கள்...",
    chat_send: "அனுப்பு",
    chat_loading: "உதவியாளர் வழிகாட்டலை தயார் செய்கிறது...",

    // Discover Page (/discover)
    disc_badge: "பன்முக AI கட்டமைப்பு",
    disc_title: "உங்களுக்கு பொருந்தும் திட்டங்களை கண்டறியுங்கள்",
    disc_subtitle: "உங்கள் சூழலை விளக்குங்கள். எங்கள் 5-ஏஜென்ட் AI தளம் உங்கள் தகுதியை ஆராய்ந்து மத்திய மற்றும் தமிழ்நாடு திட்டங்களை நிகழ்நேரத்தில் அடையாளம் காணும்.",
    disc_analyzing: "5 AI ஏஜென்ட்கள் மூலம் உங்கள் தேவைகள் ஆராயப்படுகின்றன...",
    disc_step1: "1. தேவை பகுப்பாய்வு ஏஜென்ட்: வகைப்பாடு மற்றும் விவரங்கள் பிரித்தெடுத்தல்",
    disc_step2: "2. திட்டம் கண்டறிதல் ஏஜென்ட்: மத்திய மற்றும் மாநில தரவுத்தளங்களை ஸ்கேன் செய்தல்",
    disc_step3: "3. தகுதி ஆய்வு ஏஜென்ட்: வருமானம், வயது, நிலம் மற்றும் கல்வி தகுதிகளை சரிபார்த்தல்",
    disc_step4: "4. விளக்க ஏஜென்ட்: பயன்கள் மற்றும் அரசு அறிவிப்புகளை வடிவமைத்தல்",
    disc_step5: "5. வழிகாட்டுதல் ஏஜென்ட்: விண்ணப்பிக்கும் படிநிலைகளை உருவாக்குதல்",
    disc_results_found: "உங்கள் தகுதிக்கு பொருந்தும் சரிபார்க்கப்பட்ட அரசு திட்டங்கள்",
    disc_clarify_title: "தகுதியை துல்லியமாக உறுதிப்படுத்த சில கூடுதல் கேள்விகள்",

    // Eligibility Badges
    status_eligible: "முழு தகுதியுடையவர்",
    status_potentially: "வாய்ப்புள்ளது",
    status_not_eligible: "தகுதி இல்லை",
    status_insufficient: "கூடுதல் தகவல் தேவை",

    // Apply Gateway (/apply)
    apply_back: "திட்டங்கள் பட்டியலுக்கு திரும்புக",
    apply_badge: "அங்கீகரிக்கப்பட்ட அரசாங்க தள இணைப்பு",
    apply_card_title: "அங்கீகரிக்கப்பட்ட விண்ணப்ப இணையதளம்",
    apply_btn_proceed: "அதிகாரப்பூர்வ அரசு போர்ட்டலுக்கு செல்க",
    apply_security_alert: "அரசு விண்ணப்பங்களை அங்கீகரிக்கப்படாத மூன்றாம் தரப்பு தளங்களில் சமர்ப்பிக்காதீர்கள். இணைய முகவரி .gov.in அல்லது .nic.in என முடிவதை உறுதிப்படுத்தவும்.",
    apply_checklist_title: "விண்ணப்பிக்கும் முன் வைத்திருக்க வேண்டியவை:",
    apply_chat_title: "விண்ணப்ப தயாரிப்பு AI உதவியாளர்",
    apply_chat_sub: "அதிகாரப்பூர்வ தளத்திற்கு செல்லும் முன் சந்தேகங்களை கேளுங்கள்",

    // Footer
    footer_civic: "மக்கள் சேவை உறுதிமொழி",
    footer_desc: "SchemeKart AI ஒரு சுயாதீன மக்கள் வழிகாட்டி தளமாகும். நாங்கள் ஆதார் OTP, வங்கி கடவுச்சொல் போன்றவற்றை சேகரிப்பதில்லை. பொதுமக்கள் நேரடியாக அரசு தளங்களுக்கு மட்டுமே அனுப்பப்படுகிறார்கள்.",
    footer_quick_links: "விரைவு இணைப்புகள்",
    footer_official_sources: "அரசு இணையதளங்கள்",
    footer_copyright: "© 2026 SchemeKart AI. மத்திய & தமிழ்நாடு அரசு மக்கள் நலத்திட்ட வழிகாட்டி.",
    footer_disclaimer: "அனைத்து தகவல்களும் அரசு துறைகளின் அடிப்படையில் சரிபார்க்கப்பட்டது. SchemeKart AI எந்த கட்டணமும் வசூலிப்பதில்லை."
  },

  hi: {
    // Brand & Scope
    brand_name: "SchemeKart AI",
    brand_scope_pill: "राष्ट्रीय एवं राज्य",
    brand_tagline: "भारत एवं तमिलनाडु कल्याणकारी योजना खोज",
    badge_autonomous: "भारतीय एवं तमिलनाडु नागरिकों के लिए स्वायत्त मल्टी-एजेंट एआई",

    // Navigation
    nav_home: "मुख्य पृष्ठ",
    nav_discover: "एआई योजना खोज",
    nav_schemes: "सरकारी योजनाएं",
    nav_how_it_works: "कार्यप्रणाली",
    nav_about: "हमारे बारे में",
    nav_find_schemes: "योजनाएं खोजें",
    nav_profile: "नागरिक प्रोफ़ाइल",
    scope_all: "सभी",
    scope_central: "केंद्र सरकार",
    scope_state: "तमिलनाडु",

    // Profile Page
    profile_badge: "नागरिक अभिलेख",
    profile_title: "उपयोगकर्ता प्रोफ़ाइल एवं अपलोड किए गए प्रमाण",
    profile_subtitle: "अपनी व्यक्तिगत जानकारी और सत्यापित सरकारी पहचान दस्तावेज़ों को सुरक्षित रूप से प्रबंधित करें।",
    profile_privacy_note: "100% गोपनीय: आपके सभी व्यक्तिगत विवरण और अपलोड किए गए दस्तावेज़ केवल आपके ब्राउज़र में सुरक्षित हैं।",
    profile_sec_user_details: "उपयोगकर्ता विवरण",
    profile_sec_proofs: "अपलोड किए गए प्रमाण एवं दस्तावेज़",
    profile_upload_cta: "प्रमाण दस्तावेज़ अपलोड करें",
    profile_select_type: "दस्तावेज़ का प्रकार चुनें",
    profile_choose_file: "फ़ाइल चुनें (PDF, JPG, PNG)",
    profile_no_proofs: "अभी तक कोई प्रमाण दस्तावेज़ अपलोड नहीं किया गया है। कृपया अपना आधार, आय प्रमाण पत्र या राशन कार्ड अपलोड करें।",
    profile_btn_save: "प्रोफ़ाइल विवरण सहेजें",
    profile_saved_toast: "उपयोगकर्ता विवरण सफलतापूर्वक सहेजा गया!",
    profile_toast_upload: "दस्तावेज़ सफलतापूर्वक अपलोड हो गया!",
    profile_toast_delete: "दस्तावेज़ हटा दिया गया।",

    // Homepage Hero
    hero_title_1: "अपनी आवश्यकता हमें बताएं।",
    hero_title_2: "हम आपको सही सरकारी योजनाएं ढूंढने में मदद करेंगे।",
    hero_subtitle: "अपनी जरूरतों से मेल खाने वाली सरकारी योजनाएं खोजें, अपनी पात्रता समझें, और आवेदन प्रक्रिया में चरण-दर-चरण मार्गदर्शन प्राप्त करें — सब एक ही स्थान पर।",
    hero_def_badge: "भारत सरकार एवं तमिलनाडु सरकार जनकल्याण मंच",
    hero_def_title: "पारदर्शी एवं आधुनिक नागरिक योजना सहायता",
    hero_def_subtitle: "SchemeKart AI एक स्वायत्त नागरिक कल्याण योजना खोज मंच है। हम मल्टी-एजेंट एआई पात्रता सत्यापन के माध्यम से भारत और तमिलनाडु के नागरिकों को प्रामाणिक केंद्रीय और राज्य सरकारी योजनाओं से जोड़ते हैं।",
    lets_start_card_title: "क्या आप पात्र योजनाएं खोजने के लिए तैयार हैं?",
    lets_start_card_subtitle: "अपनी व्यक्तिगत योजना खोज शुरू करने के लिए नीचे क्लिक करें। अपनी स्थिति या आवश्यकता बताएं, और हमारे एआई एजेंट तुरंत आपके लिए उपयुक्त योजनाओं की पहचान करेंगे।",
    btn_lets_start: "शुरू करें — एआई योजना खोजक",
    btn_browse_schemes_alt: "32+ सरकारी योजनाओं की सूची देखें",
    lets_start_feature_1: "100% निःशुल्क एवं बिना लॉगिन के",
    lets_start_feature_2: "त्वरित मल्टी-एजेंट ऑडिट",
    lets_start_feature_3: "सीधे आधिकारिक सरकारी पोर्टल",
    workflow_badge: "संपूर्ण कार्यप्रणाली",
    workflow_title: "नागरिकों के लिए SchemeKart कैसे काम करता है",
    workflow_subtitle: "अपनी आम बोलचाल में समस्या बताने से लेकर आधिकारिक सरकारी पोर्टल पर आवेदन पूर्ण होने तक के 4 पारदर्शी चरण।",
    wf_step1_num: "01",
    wf_step1_title: "अपनी स्थिति साझा करें",
    wf_step1_desc: "कृषि सहायता, छोटे व्यवसाय के लिए ऋण, कॉलेज शिक्षा या स्वास्थ्य खर्च — अपनी आवश्यकता हिंदी, தமிழ் या अंग्रेजी में बोलकर या लिखकर बताएं।",
    wf_step2_num: "02",
    wf_step2_title: "मल्टी-एजेंट पात्रता परीक्षण",
    wf_step2_desc: "हमारे 5 विशेषज्ञ एआई एजेंट आपके विवरण का विश्लेषण करते हैं और केंद्र व तमिलनाडु योजनाओं के आधिकारिक नियमों से मिलान करते हैं।",
    wf_step3_num: "03",
    wf_step3_title: "योजना सूची एवं आवश्यक दस्तावेज",
    wf_step3_desc: "आर्थिक सहायता राशि, पात्रता शर्तें और आवश्यक दस्तावेजों (आधार, आय प्रमाण पत्र, जमीन के कागजात) की स्पष्ट सूची प्राप्त करें।",
    wf_step4_num: "04",
    wf_step4_title: "आधिकारिक पोर्टल पर आवेदन",
    wf_step4_desc: "अधिकृत सरकारी पोर्टल (.gov.in / .tn.gov.in) पर जाएं और आवेदन प्रक्रिया पूरी होने तक हमारे इन-पेज एआई सहायक का मार्गदर्शन प्राप्त करें।",
    intake_placeholder: "सरल शब्दों में बताएं कि आपको किस प्रकार की सहायता या वित्तीय समर्थन की आवश्यकता है...",
    btn_voice: "आवाज से बताएं",
    btn_listening: "सुन रहे हैं...",
    btn_find_schemes: "संबंधित योजनाएं खोजें",
    try_common_label: "इन सामान्य आवश्यकताओं को चुन सकते हैं:",
    chip_edu: "“मुझे कॉलेज शिक्षा के लिए छात्रवृत्ति की आवश्यकता है।”",
    chip_agri: "“मैं एक किसान हूं, सरकारी सहायता की तलाश कर रहा हूं।”",
    chip_biz: "“मैं नया छोटा व्यवसाय शुरू करने के लिए ऋण चाहता हूं।”",
    chip_family: "“मुझे अपने परिवार के लिए वित्तीय सहायता चाहिए।”",
    trust_guarantee: "सत्यापित सरकारी जानकारियों के आधार पर सहायता खोजने के लिए तैयार किया गया।",

    // Homepage Sections
    section_featured_title: "सत्यापित सरकारी योजनाएं",
    section_featured_sub: "केंद्र एवं तमिलनाडु में वर्तमान में सक्रिय पारदर्शी एवं प्रामाणिक जन कल्याण योजनाएं।",
    section_how_title: "SchemeKart AI कैसे कार्य करता है?",
    section_how_sub: "5-एजेंट समन्वित पाइपलाइन जो आपकी जरूरत समझकर आपको आधिकारिक योजनाओं से जोड़ती है।",
    btn_view_all_schemes: "सभी सरकारी योजनाएं देखें",

    // Schemes Directory (/schemes)
    dir_badge: "आधिकारिक डायरेक्टरी",
    dir_title: "सरकारी योजनाओं को देखें",
    dir_subtitle: "प्रामाणिक केंद्रीय (अखिल भारतीय) एवं तमिलनाडु योजनाओं को ब्राउज़ करें। आवेदन प्रक्रिया समझने के लिए किसी भी योजना पर “एआई आवेदन गाइड” पर क्लिक करें।",
    search_placeholder: "योजना का नाम, कीवर्ड या विभाग से खोजें...",
    all_schemes_count: "सभी योजनाएं",
    central_schemes_count: "केंद्र सरकार",
    state_schemes_count: "तमिलनाडु",

    // Categories
    cat_all: "सभी श्रेणियां",
    cat_agriculture: "कृषि एवं किसान कल्याण",
    cat_business: "एमएसएमई एवं व्यापार ऋण",
    cat_education: "शिक्षा एवं छात्रवृत्ति",
    cat_healthcare: "स्वास्थ्य एवं बीमा",
    cat_family: "महिला एवं परिवार कल्याण",
    cat_housing: "आवास सहायता योजना",

    // Scheme Card
    badge_central: "केंद्र सरकार • अखिल भारत",
    badge_state: "राज्य सरकार • तमिलनाडु",
    label_verified: "सत्यापित",
    label_requirements: "विवरण",
    label_less_details: "कम विवरण",
    label_required_docs: "आवश्यक दस्तावेज:",
    label_app_channel: "आवेदन माध्यम:",
    btn_apply_portal: "आधिकारिक पोर्टल पर आवेदन करें",
    btn_ai_guide: "एआई आवेदन गाइड",
    btn_prepare_app: "आवेदन की तैयारी करें",

    // Extension Notification Banner
    ext_banner_title: "आधिकारिक सरकारी पोर्टल पर लाइव एआई सहायक",
    ext_banner_badge: "pmkisan.gov.in पर लाइव",
    ext_banner_desc: "क्या आप चाहते हैं कि SchemeKart AI सहायक सीधे pmkisan.gov.in पर तैरता हुआ दिखाई दे और वास्तविक समय में आवेदन में मदद करे?",
    ext_banner_btn: "आधिकारिक पोर्टल पर सक्रिय करें ⚡",

    // Extension Modal
    ext_modal_title: "आधिकारिक पोर्टल्स पर SchemeKart AI Copilot",
    ext_modal_sub: "pmkisan.gov.in एवं अन्य सरकारी पोर्टलों पर फ्लोटिंग सहायक",
    ext_step1_title: "Chrome Extensions खोलें",
    ext_step1_desc: "अपने क्रोम एड्रेस बार में खोलें: chrome://extensions",
    ext_step2_title: "Developer Mode चालू करें और “Load unpacked” पर क्लिक करें",
    ext_step2_desc: "ऊपर दाईं ओर Developer mode चालू करें, फिर ऊपर बाईं ओर “Load unpacked” पर क्लिक करें।",
    ext_step3_title: "Extension फ़ोल्डर चुनें",
    ext_step3_desc: "अपने कंप्यूटर से इस फ़ोल्डर को चुनें:",
    btn_copy_path: "पाथ कॉपी करें",
    btn_copied: "कॉपी हो गया!",
    btn_launch_pmkisan: "PM-KISAN पोर्टल खोलें",

    // Chatbot Drawer
    chat_header_title: "एआई आवेदन गाइड",
    chat_trust_ribbon: "आधिकारिक सरकारी मार्गदर्शन • शून्य शुल्क",
    chat_input_placeholder: "इस योजना में आवेदन के बारे में कोई भी प्रश्न पूछें...",
    chat_send: "भेजें",
    chat_loading: "सहायक चरण-दर-चरण मार्गदर्शन तैयार कर रहा है...",

    // Discover Page (/discover)
    disc_badge: "स्वायत्त मल्टी-एजेंट एआई",
    disc_title: "अपनी पात्रता अनुसार योजनाएं खोजें",
    disc_subtitle: "अपनी परिस्थिति बताएं। हमारी 5-एजेंट एआई पाइपलाइन आपकी पात्रता का विश्लेषण करेगी और केंद्रीय व तमिलनाडु योजनाओं की लाइव पहचान करेगी।",
    disc_analyzing: "5 एआई एजेंटों द्वारा आपकी जरूरतों का विश्लेषण किया जा रहा है...",
    disc_step1: "1. आवश्यकता विश्लेषण एजेंट: श्रेणियों और प्रोफाइल की पहचान",
    disc_step2: "2. योजना खोज एजेंट: केंद्रीय एवं राज्य डेटाबेस की स्कैनिंग",
    disc_step3: "3. पात्रता मूल्यांकन एजेंट: आय, आयु, भूमि और शिक्षा मानदंडों की जांच",
    disc_step4: "4. विवरण व्याख्या एजेंट: वित्तीय लाभों और आधिकारिक सूचनाओं का प्रारूपण",
    disc_step5: "5. आवेदन मार्गदर्शन एजेंट: आधिकारिक आवेदन चरणों का निर्माण",
    disc_results_found: "आपकी प्रोफाइल से मेल खाने वाली सत्यापित सरकारी योजनाएं",
    disc_clarify_title: "पात्रता को सटीक बनाने के लिए कुछ अतिरिक्त प्रश्न",

    // Eligibility Badges
    status_eligible: "पूर्ण पात्र",
    status_potentially: "संभावित पात्र",
    status_not_eligible: "पात्र नहीं",
    status_insufficient: "अधिक जानकारी आवश्यक",

    // Apply Gateway (/apply)
    apply_back: "योजना सूची पर वापस जाएं",
    apply_badge: "आधिकारिक सरकारी पोर्टल रीडायरेक्शन",
    apply_card_title: "अधिकृत आवेदन वेबसाइट",
    apply_btn_proceed: "आधिकारिक सरकारी पोर्टल पर जाएं",
    apply_security_alert: "कभी भी अनाधिकृत तृतीय-पक्ष वेबसाइटों पर सरकारी आवेदन जमा न करें। हमेशा सुनिश्चित करें कि वेबसाइट का पता .gov.in या .nic.in पर समाप्त होता है।",
    apply_checklist_title: "आवेदन से पहले ये दस्तावेज तैयार रखें:",
    apply_chat_title: "आवेदन तैयारी एआई सहायक",
    apply_chat_sub: "आधिकारिक साइट पर जाने से पहले अपने प्रश्न पूछें",

    // Footer
    footer_civic: "नागरिक अखंडता की गारंटी",
    footer_desc: "SchemeKart AI एक स्वतंत्र नागरिक खोज सेवा है। हम आधार ओटीपी, बैंक पासवर्ड आदि कभी एकत्र नहीं करते। नागरिकों को केवल अधिकृत सरकारी पोर्टलों पर निर्देशित किया जाता है।",
    footer_quick_links: "त्वरित नेविगेशन",
    footer_official_sources: "आधिकारिक सरकारी पोर्टल",
    footer_copyright: "© 2026 SchemeKart AI. केंद्र एवं तमिलनाडु राज्य जन कल्याण योजना सहायक।",
    footer_disclaimer: "सभी योजना जानकारी आधिकारिक विभागों से सत्यापित है। SchemeKart AI कभी कोई शुल्क नहीं लेता।"
  }
};

const LanguageContext = createContext<LanguageContextType>({
  lang: "en",
  setLang: () => {},
  t: (key: string) => key,
});

export function LanguageProvider({ children }: { children: React.ReactNode }) {
  const [lang, setLangState] = useState<Language>("en");

  useEffect(() => {
    try {
      const saved = (localStorage.getItem("schemekart_lang") || localStorage.getItem("schemesaathi_lang")) as Language;
      if (saved && (saved === "en" || saved === "ta" || saved === "hi")) {
        setLangState(saved);
      }
    } catch {
      // Storage access check
    }
  }, []);

  const setLang = (newLang: Language) => {
    setLangState(newLang);
    try {
      localStorage.setItem("schemekart_lang", newLang);
    } catch {
      // storage
    }
  };

  const t = (key: string): string => {
    return TRANSLATIONS[lang]?.[key] || TRANSLATIONS.en[key] || key;
  };

  return (
    <LanguageContext.Provider value={{ lang, setLang, t }}>
      {children}
    </LanguageContext.Provider>
  );
}

export function useLanguage() {
  return useContext(LanguageContext);
}
