"""
SchemeKart AI - Comprehensive Scheme Knowledge & Question-Answering Reasoning Engine
Provides in-depth, verified answers to any question about Indian Central & Tamil Nadu State welfare schemes.
Supports English, Tamil (தமிழ்), and Hindi (हिन्दी).
"""

from typing import Dict, Any, List
import re

# Comprehensive scheme-specific FAQs, rules, guidelines, and troubleshooting data
SCHEME_DEEP_KNOWLEDGE: Dict[str, Dict[str, Any]] = {
    # -------------------------------------------------------------------------
    # PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)
    # -------------------------------------------------------------------------
    "ind-agri-001": {
        "short_name": "PM-KISAN",
        "helpline": "155261 / 1800-115-526 / 011-24300606",
        "email": "pmkisan-ict@gov.in",
        "official_url": "https://pmkisan.gov.in/",
        "annual_amount": "₹6,000 per year",
        "installments": "3 equal installments of ₹2,000 every 4 months (Period 1: April-July, Period 2: August-November, Period 3: December-March)",
        "family_definition": "A farmer family comprises husband, wife, and minor children. Only ONE member per family can receive the benefit.",
        "exclusions": [
            "Institutional landholders (land owned by trusts, companies, religious bodies)",
            "Farmer families where any member is currently or formerly holding constitutional posts (Ministers, MPs, MLAs, Mayors, Chairpersons)",
            "Current or retired government servants / employees of Central/State Govt/PSUs/Autonomous bodies (except Multi-Tasking Staff / Class IV / Group D)",
            "All superannuated / retired pensioners with monthly pension of ₹10,000 or more (excluding Group D)",
            "All persons who paid Income Tax in the last assessment year",
            "Professionals: Doctors, Engineers, Lawyers, Chartered Accountants, and Architects registered with professional bodies and carrying on practice"
        ],
        "land_rules": {
            "ownership": "The farmer must own cultivable land registered in their name in the State Land Revenue records (Patta / Chitta in Tamil Nadu, Khasra / Khatauni in other states).",
            "tenant_farmers": "Tenant farmers, sharecroppers, and landless agricultural laborers are NOT eligible for PM-KISAN, as benefits are legally tied to land ownership.",
            "cut_off_date": "Land ownership must have been transferred on or before February 1, 2019. Land transferred after this date through purchase is ineligible for 5 years, except transfer through succession/inheritance upon death of landholder.",
            "joint_patta": "In cases of joint landholding (Joint Patta), all legal co-owners whose names appear in the land revenue record are eligible for ₹6,000/year each, provided they fulfill other eligibility conditions."
        },
        "registration_steps": [
            "Visit the official portal https://pmkisan.gov.in/",
            "Under 'Farmers Corner' on the right, click **'New Farmer Registration'**.",
            "Choose between **Rural Farmer Registration** (village/panchayat) or **Urban Farmer Registration** (town/municipality).",
            "Enter your 12-digit **Aadhaar Number**, Aadhaar-linked **Mobile Number**, and select your **State** (e.g. Tamil Nadu).",
            "Enter the displayed Captcha code and click **'Get OTP'**.",
            "Enter the 6-digit OTP sent to your Aadhaar-registered mobile phone.",
            "Fill in your demographic details: District, Sub-District (Taluk), Block, Village, and Farmer Personal Details (Category, Gender, Landholding Type).",
            "Enter Land Details: Survey Number, Khata/Patta Number, Land Registration Date, and upload a clear scanned PDF of your Patta/Chitta (under 200 KB).",
            "Submit the application and download/print your Application Reference Number for tracking."
        ],
        "ekyc_guide": {
            "mandatory": "Yes, eKYC is 100% MANDATORY for all registered PM-KISAN beneficiaries to receive DBT installments.",
            "methods": [
                "**1. OTP-based eKYC (Free & Instant):** Go to pmkisan.gov.in -> click 'eKYC' -> enter 12-digit Aadhaar -> enter OTP received on mobile linked to Aadhaar -> Submit.",
                "**2. Biometric eKYC (At CSC):** Visit any Common Service Centre (CSC) or e-Sevai centre and complete fingerprint/iris scan authentication.",
                "**3. Face Authentication via Mobile App:** Download official 'PM-KISAN' Mobile App from Google Play Store -> login via Aadhaar OTP -> complete face authentication using your phone camera."
            ]
        },
        "dbt_bank_rules": {
            "seeding": "Your bank account MUST be Aadhaar-seeded with NPCI (National Payments Corporation of India) mapping. Standard bank linking is not enough; it must be DBT enabled.",
            "pfms_rejection": "If your status shows 'FTO generated: No' or 'PFMS Rejection', visit your bank branch immediately and submit an 'Aadhaar DBT Seeding / NPCI Mandate Form', or open a zero-balance account with India Post Payments Bank (IPPB) which auto-activates DBT within 48 hours.",
            "joint_accounts": "Single savings bank accounts are strongly recommended. If using a joint account, the applicant must be the PRIMARY account holder."
        },
        "status_tracking": "Visit pmkisan.gov.in -> click **'Know Your Status'** on the right banner -> enter your Registration Number (or search by Aadhaar/Mobile) -> enter Captcha -> Get Data to view installment credit dates, bank account status, and eKYC completion.",
        "correction_guide": "To correct incorrect name spelling, Aadhaar number, or mobile number, go to pmkisan.gov.in -> click 'Updation of Self Registered Farmers' or 'Name Correction as per Aadhaar' under Farmers Corner."
    },

    # -------------------------------------------------------------------------
    # PRADHAN MANTRI MUDRA YOJANA (PMMY)
    # -------------------------------------------------------------------------
    "ind-biz-001": {
        "short_name": "PMMY MUDRA Loan",
        "helpline": "1800 180 1111 / 1800 11 0001 (National Toll-Free)",
        "official_url": "https://www.mudra.org.in/ or https://udyamimitra.in/",
        "categories": {
            "Shishu": "Loans up to ₹50,000 (ideal for starters, petty shops, street vendors, small artisans). Zero processing fees.",
            "Kishore": "Loans from ₹50,001 to ₹5,00,000 (for buying machinery, equipment, raw materials, or scaling inventory).",
            "Tarun": "Loans from ₹5,00,001 to ₹20,00,000 (expanded limit for established micro/small enterprises to expand operations)."
        },
        "collateral": "Strictly ZERO collateral or third-party guarantee required. Covered under Credit Guarantee Fund for Micro Units (CGFMU).",
        "interest_rates": "Competitive bank lending rates linked to RBI guidelines, typically ranging between 8.5% and 12% per annum depending on the bank and credit profile.",
        "tenure": "Repayment period usually from 3 to 5 years (extendable up to 7 years in specific capital investments) with a moratorium period of 3 to 6 months.",
        "eligibility": "Any Indian citizen above 18 years with a viable business plan for a non-farm income-generating activity in manufacturing, processing, trading, or service sectors.",
        "documents": [
            "Identity Proof (Aadhaar Card, Voter ID, PAN Card, or Passport)",
            "Proof of Residence (Electricity bill, Ration card, or Aadhaar)",
            "Business Enterprise Proof (Udyam Registration Certificate, Trade License, GST Registration if applicable)",
            "Project Report / Business Plan detailing proposed expenditure, machinery quotation, and revenue projections",
            "Bank Account Statement for the last 6 months (if existing account holder)",
            "2 passport-size photographs of the applicant"
        ],
        "application_mode": "Apply online through Udyamimitra Portal (udyamimitra.in) or visit any branch of Public Sector Banks, Private Banks, Regional Rural Banks (RRBs), or NBFCs."
    },

    # -------------------------------------------------------------------------
    # PM VISHWAKARMA SCHEME
    # -------------------------------------------------------------------------
    "ind-biz-002": {
        "short_name": "PM Vishwakarma",
        "helpline": "1800 267 7777 / 011-23061500",
        "official_url": "https://pmvishwakarma.gov.in/",
        "covered_trades": [
            "Carpenters (Suthar)", "Boat Makers", "Armourers", "Blacksmiths (Lohar)",
            "Hammer & Tool Kit Makers", "Locksmiths", "Sculptors (Moortikar/Stone carvers)",
            "Goldsmiths (Sonar)", "Potters (Kumhaar)", "Cobblers (Charmakar/Shoemakers)",
            "Masons (Raajmistri)", "Basket/Mat/Broom Makers", "Doll & Toy Makers (Traditional)",
            "Barbers (Naai)", "Garland Makers (Malakaar)", "Washermen (Dhobi)",
            "Tailors (Darzi)", "Fishing Net Makers"
        ],
        "key_benefits": [
            "**PM Vishwakarma Certificate & Digital ID Card:** Formal recognition as a verified artisan.",
            "**Skill Training:** 5 to 7 days Basic Skill Training + 15 days Advanced Training, with a **stipend of ₹500 per day**.",
            "**Toolkit Incentive:** Free financial grant of **₹15,000** credited directly via e-RUPI / DBT to purchase modern tools.",
            "**Collateral-Free Concessional Loans:** 1st Tranche up to **₹1,00,000** (18-month tenure) at just **5% concessional interest rate** (subsidized by Govt by 8%). Upon timely repayment, eligible for 2nd Tranche up to **₹2,00,000** (30-month tenure)."
        ],
        "family_restriction": "Strictly limited to ONE member per family.",
        "application_mode": "Visit nearest Common Service Centre (CSC) with Aadhaar Card, linked mobile, and bank passbook for biometric verification."
    },

    # -------------------------------------------------------------------------
    # AYUSHMAN BHARAT (AB-PMJAY)
    # -------------------------------------------------------------------------
    "ind-health-001": {
        "short_name": "Ayushman Bharat PM-JAY",
        "helpline": "14555 (Toll-Free 24x7 National Helpline)",
        "official_url": "https://beneficiary.nha.gov.in/",
        "coverage": "₹5,00,000 per family per year for secondary and tertiary care hospitalization across public and empaneled private hospitals.",
        "cashless": "Completely cashless and paperless treatment. Includes hospital stay, doctors' fees, surgery, medicines, diagnostic tests, ICU, and food.",
        "pre_existing": "All pre-existing diseases are covered from Day 1 of enrollment without any waiting period.",
        "hospital_days": "Covers medical expenses up to 3 days before admission and 15 days after discharge (including follow-up medicines).",
        "how_to_get_card": "Download 'Ayushman App' on Google Play Store or visit beneficiary.nha.gov.in -> login with mobile number -> verify Aadhaar OTP -> download your golden Ayushman Card instantly.",
        "cost": "100% Free of cost. Hospitals are legally prohibited from charging any fees to Ayushman Cardholders."
    },

    # -------------------------------------------------------------------------
    # PUDHUMAI PENN SCHEME (Tamil Nadu)
    # -------------------------------------------------------------------------
    "tn-edu-001": {
        "short_name": "Pudhumai Penn Scheme",
        "helpline": "1800 425 4444 (Social Welfare Dept) / CM Helpline 1100",
        "official_url": "https://umis.tn.gov.in/",
        "benefit_amount": "₹1,000 per month deposited directly into student's personal bank account till graduation/course completion.",
        "eligibility_rules": {
            "gender": "Female students only.",
            "schooling": "Must have studied continuously from Class 6 to 12 in Tamil Nadu Government schools (including Model schools, Adi Dravidar Welfare, Tribal Welfare, and Municipal/Corporation schools).",
            "higher_education": "Regular undergraduate degree (BA, BSc, BCom, BE/BTech, MBBS, Agriculture, Law, etc.), Diploma (Polytechnic), or ITI course in Tamil Nadu."
        },
        "exclusions": "Girl students who studied in private schools (even with RTE quota) or open schooling/distance education degrees are NOT eligible.",
        "application_mode": "Students do not apply through public open links. Applications are submitted exclusively by the **designated College Nodal Officer** through the institutional login on UMIS Portal (umis.tn.gov.in).",
        "documents": [
            "Aadhaar Card copy",
            "School Bonafide / Transfer Certificate confirming Class 6-12 Government School study",
            "College Bonafide Certificate with Roll/Admission Number",
            "Individual Bank Account Passbook seeded with Aadhaar"
        ]
    },

    # -------------------------------------------------------------------------
    # TAMIL PUDHALVAN SCHEME (Tamil Nadu)
    # -------------------------------------------------------------------------
    "tn-edu-002": {
        "short_name": "Tamil Pudhalvan Scheme",
        "helpline": "1100 (Tamil Nadu CM Helpline)",
        "official_url": "https://umis.tn.gov.in/",
        "benefit_amount": "₹1,000 per month deposited into the male student's bank account to support books, travel, and educational expenses.",
        "eligibility": "Male students who studied Classes 6 to 12 in Tamil Nadu Government schools (and Tamil medium in Government-aided schools) and enrolled in regular higher education.",
        "application_mode": "Through the designated College/Polytechnic Nodal Officer on UMIS Portal."
    },

    # -------------------------------------------------------------------------
    # KALAIGNAR KANAVU ILLAM (Tamil Nadu)
    # -------------------------------------------------------------------------
    "tn-hou-001": {
        "short_name": "Kalaignar Kanavu Illam",
        "helpline": "1100 (Rural Development Helpline)",
        "official_url": "https://tnrd.tn.gov.in/",
        "benefit_amount": "₹3,50,000 per house unit (including convergence funds) to construct a permanent concrete pucca house.",
        "target": "Replacing rural huts and thatched/kutcha houses with permanent concrete houses across Tamil Nadu.",
        "selection_mode": "Identified through a comprehensive door-to-door rural hut survey conducted by Village Panchayat and Block Development Office (BDO)."
    },

    # -------------------------------------------------------------------------
    # KALAIGNAR MAGALIR URIMAI THOGAI (KMUT)
    # -------------------------------------------------------------------------
    "tn-fam-001": {
        "short_name": "Kalaignar Magalir Urimai Thogai (KMUT)",
        "helpline": "1100 (Toll-Free Helpline)",
        "official_url": "https://kmut.tn.gov.in/",
        "benefit_amount": "₹1,000 per month deposited on the 15th of every month directly to female family heads.",
        "eligibility_thresholds": {
            "family_income": "Annual family income must be below ₹2,50,000.",
            "landholding": "Must hold less than 5 acres of wetland (Nanjai) OR less than 10 acres of dryland (Punjai).",
            "electricity": "Annual domestic electricity consumption must be less than 3,600 units."
        },
        "exclusions": "Income tax payees, GST registered business owners, permanent government employees/pensioners, elected representatives."
    },

    # -------------------------------------------------------------------------
    # CHIEF MINISTER'S COMPREHENSIVE HEALTH INSURANCE SCHEME (CMCHIS)
    # -------------------------------------------------------------------------
    "tn-health-001": {
        "short_name": "CMCHIS (Tamil Nadu)",
        "helpline": "1800 425 3993 (24x7 Toll-Free)",
        "official_url": "https://www.cmchistn.com/",
        "coverage": "Cashless hospitalization up to ₹5,00,000 per family per year for over 1,500 listed specialized treatments and surgeries in empaneled hospitals.",
        "eligibility": "Families listed in valid Tamil Nadu Smart Ration Card with annual income not exceeding ₹1,20,000.",
        "card_generation": "Visit District Kiosk at Collectorate or designated Taluk e-Sevai centre with Ration Card, Aadhaar, and Income Certificate."
    }
}


class IntelligentSchemeKnowledgeEngine:
    """
    Advanced semantic reasoning engine that understands citizen queries about schemes
    in English, தமிழ் (Tamil), and हिन्दी (Hindi), generating clean, structured briefs.
    """

    def generate_detailed_brief(
        self,
        scheme: Dict[str, Any],
        query: str,
        chat_history: List[Dict[str, str]],
        language: str = "en"
    ) -> Dict[str, Any]:
        q = query.strip()
        ql = q.lower()
        scheme_id = scheme.get("id", "ind-agri-001")
        deep = SCHEME_DEEP_KNOWLEDGE.get(scheme_id, {})

        is_tamil = language == "ta" or any("\u0b80" <= ch <= "\u0bff" for ch in q)
        is_hindi = language == "hi" or any("\u0900" <= ch <= "\u097f" for ch in q)
        target_lang = "ta" if is_tamil else "hi" if is_hindi else "en"

        # 1. Detect Intent / Topic
        intent = self._classify_intent(ql)

        # 2. Build Response Brief based on scheme, intent, and question specifics
        response_text, suggested_chips = self._synthesize_answer(
            scheme=scheme,
            deep=deep,
            query=q,
            intent=intent,
            target_lang=target_lang
        )

        display_name = scheme.get("name_hi" if target_lang == "hi" else "name_ta" if target_lang == "ta" else "name", scheme["name"])

        return {
            "scheme_id": scheme["id"],
            "scheme_name": display_name,
            "reply": response_text,
            "suggested_actions": suggested_chips,
            "official_portal": scheme.get("official_url", "")
        }

    def _classify_intent(self, ql: str) -> str:
        """Classify citizen query into precise operational intents in EN, TA, and HI."""
        if any(w in ql for w in ["ekyc", "kyc", "biometric", "face auth", "ஈகேஒய்சி", "கைரேகை", "ईकेवाईसी", "बायोमेट्रिक", "अंगूठा"]):
            return "ekyc"
        if any(w in ql for w in ["dbt", "bank", "npci", "pfms", "seeding", "money not credited", "account", "ifsc", "வங்கி", "பணம் வரவில்லை", "डीबीटी", "बैंक", "पैसा नहीं आया", "खाता"]):
            return "bank_dbt"
        if any(w in ql for w in ["not eligible", "who cannot", "exclusion", "exclude", "tax", "pensioner", "government job", "விதிவிலக்கு", "தகுதி இல்லாதவர்", "अपात्र", "टैक्स", "सरकारी नौकरी"]):
            return "exclusions"
        if any(w in ql for w in ["eligible", "eligibility", "qualify", "age limit", "income limit", "who can apply", "தகுதி", "யாருக்கு", "पात्रता", "योग्यता", "आयु सीमा"]):
            return "eligibility"
        if any(w in ql for w in ["document", "docs", "proof", "patta", "chitta", "certificate", "marksheet", "ration card", "ஆவணம்", "பட்டா", "दस्तावेज", "कागजात", "खसरा", "खतौनी"]):
            return "documents"
        if any(w in ql for w in ["step", "how to apply", "registration", "portal", "process", "online apply", "apply now", "விண்ணப்பிக்க", "பதிவு", "आवेदन कैसे करें", "पंजीकरण", "प्रक्रिया"]):
            return "application_steps"
        if any(w in ql for w in ["status", "installment", "track", "check payment", "know your status", "beneficiary", "நிலை", "தவணை", "स्थिति", "किस्त", "स्टेटस"]):
            return "status_tracking"
        if any(w in ql for w in ["edit", "correct", "update", "wrong name", "mistake", "spelling", "மாற்ற", "திருத்தம்", "सुधार", "नाम गलत", "संशोधन"]):
            return "corrections"
        if any(w in ql for w in ["tenant", "landless", "joint", "sharecropper", "land limit", "hectare", "acre", "நிலம்", "குத்தகை", "जमीन", "बटाईदार", "पट्टा"]):
            return "land_rules"
        if any(w in ql for w in ["fee", "cost", "charge", "free", "agent", "fraud", "scam", "கட்டணம்", "இலவசம்", "शुल्क", "फीस", "दलाल", "धोखाधड़ी"]):
            return "fees_safety"
        if any(w in ql for w in ["family", "husband", "wife", "father", "son", "daughter", "both", "குடும்பம்", "மனைவி", "परिवार", "पति", "पत्नी"]):
            return "family_rules"
        if any(w in ql for w in ["helpline", "phone", "toll free", "contact", "complaint", "grievance", "officer", "உதவி எண்", "தொடர்பு", "हेल्पलाइन", "संपर्क", "शिकायत", "फोन"]):
            return "helpline"
        if any(w in ql for w in ["benefit", "amount", "subsidy", "how much", "loan limit", "interest", "தொகை", "மானியம்", "लाभ", "राशि", "सब्सिडी", "कितना पैसा"]):
            return "benefits"

        return "general_overview"

    def _synthesize_answer(
        self,
        scheme: Dict[str, Any],
        deep: Dict[str, Any],
        query: str,
        intent: str,
        target_lang: str
    ) -> (str, List[str]):
        is_tamil = target_lang == "ta"
        is_hindi = target_lang == "hi"
        name = scheme.get("name_hi" if is_hindi else "name_ta" if is_tamil else "name", scheme.get("name", "Government Scheme"))
        url = scheme.get("official_url", "")
        dept = scheme.get("department", "Government Department")
        benefits = scheme.get("benefits_hi" if is_hindi else "benefits_ta" if is_tamil else "benefits", scheme.get("benefits", ""))
        docs = scheme.get("required_documents", [])
        rules = scheme.get("eligibility_rules", {})

        # ---------------------------------------------------------------------
        # 1. eKYC & BIOMETRIC AUTHENTICATION
        # ---------------------------------------------------------------------
        if intent == "ekyc":
            if is_hindi:
                reply = (
                    f"### 🔑 **{name} — ईकेवाईसी (eKYC) पूर्ण मार्गदर्शन**\n\n"
                    f"सरकारी योजना की किस्त आपके बैंक खाते में बिना किसी रुकावट के पाने के लिए **eKYC करना 100% अनिवार्य है**।\n\n"
                    f"#### **eKYC पूरा करने के 3 आसान तरीके:**\n"
                    f"1. **ओटीपी (OTP) आधारित ऑनलाइन eKYC (निःशुल्क एवं त्वरित):**\n"
                    f"   • आधिकारिक पोर्टल [{url}]({url}) पर जाएं।\n"
                    f"   • होमपेज पर दिए गए **'eKYC'** विकल्प पर क्लिक करें।\n"
                    f"   • अपना 12 अंकों का **आधार नंबर** दर्ज करें और Search पर क्लिक करें।\n"
                    f"   • आधार लिंक मोबाइल नंबर पर आए ओटीपी को दर्ज करके सबमिट करें।\n\n"
                    f"2. **बायोमेट्रिक फिंगरप्रिंट eKYC (सीएससी / जन सेवा केंद्र पर):**\n"
                    f"   • यदि आधार से मोबाइल नंबर लिंक नहीं है, तो नजदीकी कॉमन सर्विस सेंटर (CSC) पर बायोमेट्रिक द्वारा करवाएं।\n\n"
                    f"3. **फेस ऑथेंटिकेशन (Face Auth मोबाइल ऐप द्वारा):**\n"
                    f"   • प्ले स्टोर से आधिकारिक ऐप डाउनलोड कर मोबाइल कैमरे से चेहरा स्कैन करके भी eKYC कर सकते हैं।\n\n"
                    f"> 💡 **महत्वपूर्ण सूचना:** आधिकारिक सरकारी पोर्टल पर ऑनलाइन eKYC करना पूरी तरह से निःशुल्क है।"
                )
                chips = ["आवेदन के चरण", "बैंक डीबीटी समस्या", "किस्त स्थिति जांचें"]
            elif is_tamil:
                reply = (
                    f"### 🔑 **{name} — eKYC முழுமையான வழிகாட்டுதல்**\n\n"
                    f"அரசாங்க உதவித்தொகை உங்கள் வங்கிக் கணக்கிற்கு தடையின்றி வர **eKYC செய்வது 100% கட்டாயமாகும்**.\n\n"
                    f"#### **eKYC செய்ய 3 எளிய முறைகள்:**\n"
                    f"1. **மொபைல் OTP முறை (இலவசம் & உடனடி):**\n"
                    f"   • அதிகாரப்பூர்வ தளம் [{url}]({url}) செல்லவும்.\n"
                    f"   • முகப்பு பக்கத்தில் உள்ள **'eKYC'** பொத்தானை கிளிக் செய்யவும்.\n"
                    f"   • உங்கள் 12 இலக்க ஆதார் எண்ணை உள்ளிடவும்.\n"
                    f"   • ஆதார் இணைக்கப்பட்ட மொபைலுக்கு வரும் OTP-ஐ பதிவிட்டால் உடனே முடிந்துவிடும்.\n\n"
                    f"2. **கைரேகை / பயோமெட்ரிக் முறை (இ-சேவை / CSC மையம்):**\n"
                    f"   • மொபைல் எண் ஆதாருடன் இணைக்கப்படாதவர்கள் அருகில் உள்ள CSC அல்லது இ-சேவை மையத்திற்கு சென்று பயோமெட்ரிக் மூலம் முடிக்கலாம்.\n\n"
                    f"3. **முக அங்கீகார முறை (Face Auth App):**\n"
                    f"   • கூகிள் பிளே ஸ்டோரிலிருந்து அதிகாரப்பூர்வ செயலியை பதிவிறக்கம் செய்து மொபைல் கேமரா மூலமாகவே செய்யலாம்.\n\n"
                    f"> 💡 **முக்கிய அறிவுரை:** eKYC செய்ய அரசாங்க போர்ட்டலில் எந்தவித கட்டணமும் இல்லை."
                )
                chips = ["விண்ணப்பிக்கும் முறை", "வங்கி கணக்கு பிரச்சனை", "தவணை நிலையை பார்க்க"]
            else:
                reply = (
                    f"### 🔑 **eKYC Guidance for {name}**\n\n"
                    f"Completing eKYC is **100% MANDATORY** to avoid payment suspension and ensure Direct Benefit Transfer (DBT) into your bank account.\n\n"
                    f"#### **3 Ways to Complete eKYC:**\n"
                    f"1. **Online OTP Method (Free & Takes 60 Seconds):**\n"
                    f"   • Visit the official portal: [{url}]({url})\n"
                    f"   • Click on the **'eKYC'** button on the homepage.\n"
                    f"   • Enter your 12-digit **Aadhaar Number** and click Search.\n"
                    f"   • Enter the 4-digit mobile OTP, followed by the 6-digit Aadhaar OTP.\n"
                    f"   • You will see a green confirmation: *'eKYC is successfully submitted'*\n\n"
                    f"2. **Biometric eKYC (At CSC / e-Sevai Kiosks):**\n"
                    f"   • If your mobile number is not linked to Aadhaar, visit your nearest Common Service Centre (CSC) with your Aadhaar for fingerprint/iris scan.\n\n"
                    f"3. **Face Authentication via Official App:**\n"
                    f"   • Download the official PM-KISAN / Govt App -> scan your face using smartphone camera without any fingerprint scanner.\n\n"
                    f"> 🛡️ **Zero Fee Notice:** Online eKYC on official `.gov.in` websites is completely FREE."
                )
                chips = ["New Registration Steps", "Bank DBT / NPCI Seeding", "Check Installment Status"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 2. BANK, DBT, NPCI SEEDING & MONEY NOT CREDITED
        # ---------------------------------------------------------------------
        if intent == "bank_dbt":
            if is_hindi:
                reply = (
                    f"### 🏦 **बैंक खाता, आधार डीबीटी (DBT) सीडिंग एवं भुगतान समस्या का समाधान**\n\n"
                    f"यदि आपकी योजना की किस्त बैंक खाते में नहीं आई है, तो निम्नलिखित की जांच करें:\n\n"
                    f"#### **1. सामान्य बैंक लिंकिंग बनाम आधार डीबीटी सीडिंग (NPCI Mapping):**\n"
                    f"• केवल बैंक खाते में आधार लिंक होना सरकारी योजनाओं के लिए पर्याप्त नहीं है।\n"
                    f"• आपके खाते में **NPCI आधार डीबीटी मैपिंग** सक्रिय होनी चाहिए।\n"
                    f"• **समाधान:** अपनी बैंक शाखा में जाकर **'Aadhaar DBT Seeding / NPCI Mandate Form'** भरकर जमा करें।\n"
                    f"• **त्वरित विकल्प:** अपने नजदीकी डाकघर में **इंडिया पोस्ट पेमेंट्स बैंक (IPPB)** का शून्य बैलेंस खाता खोलें। यह 48 घंटे में स्वचालित रूप से डीबीटी सक्रिय कर देता है।\n\n"
                    f"#### **2. पीएफएमएस (PFMS) अस्वीकृति के कारण:**\n"
                    f"• खाता निष्क्रिय (Dormant) होना — इसे सक्रिय करने के लिए छोटा लेनदेन करें।\n"
                    f"• आधार और बैंक पासबुक में नाम की स्पेलिंग में अंतर।\n\n"
                    f"#### **3. स्थिति जांचें:**\n"
                    f"[{url}]({url}) पर जाकर **'Know Your Status'** में अपना FTO और PFMS स्टेटस देखें।"
                )
                chips = ["eKYC कैसे करें?", "नाम सुधार कैसे करें?", "हेल्पलाइन नंबर क्या है?"]
            elif is_tamil:
                reply = (
                    f"### 🏦 **வங்கி கணக்கு, ஆதார் DBT மற்றும் தவணை வராததற்கான தீர்வு**\n\n"
                    f"அரசாங்க நிதி உதவி உங்கள் கணக்கில் வரவில்லை என்றால், கீழ்கண்ட காரணங்களை சரிபார்க்கவும்:\n\n"
                    f"#### **1. ஆதார் DBT Seeding (NPCI Mapping) கட்டாயம்:**\n"
                    f"• வங்கிக் கணக்கில் ஆதார் இணைப்பது (Aadhaar Linking) வேறு, **ஆதார் DBT Seeding** வேறு.\n"
                    f"• உங்கள் வங்கி கிளைக்கு சென்று **'Aadhaar DBT / NPCI Mandate Form'** பூர்த்தி செய்து சமர்ப்பிக்க வேண்டும்.\n"
                    f"• மாற்று வழி: **இந்தியா போஸ்ட் பேமண்ட்ஸ் வங்கி (IPPB)**-ல் புதிய ஜீரோ பேலன்ஸ் கணக்கு தொடங்கினால் 48 மணி நேரத்தில் DBT தானாக ஆக்டிவேட் ஆகிவிடும்.\n\n"
                    f"#### **2. PFMS Rejection காரணங்கள்:**\n"
                    f"• வங்கி கணக்கு பல மாதங்களாக செயல்படாமல் இருத்தல் (Dormant Account).\n"
                    f"• ஆதார் பெயரும் வங்கி கணக்கு புத்தகத்தில் உள்ள பெயரும் எழுத்துப்பிழையுடன் இருத்தல்.\n"
                    f"• தவறான IFSC குறியீடு அல்லது கணக்கு எண்.\n\n"
                    f"#### **3. நிலையை அறிய:**\n"
                    f"[{url}]({url}) தளத்தில் **'Know Your Status'** சென்று உங்கள் FTO மற்றும் PFMS நிலையை சரிபார்க்கவும்."
                )
                chips = ["eKYC செய்வது எப்படி?", "பெயர் திருத்தம் செய்வது எப்படி?", "உதவி எண் என்ன?"]
            else:
                reply = (
                    f"### 🏦 **Bank Account, Aadhaar-DBT Seeding & Payment Troubleshooting**\n\n"
                    f"If your grant or installment has not been credited, here is the complete checklist to resolve it:\n\n"
                    f"#### **1. Aadhaar-DBT Seeding vs Simple Bank Linking:**\n"
                    f"• Linking your Aadhaar to a bank for KYC is NOT enough for government schemes.\n"
                    f"• Your account must be **NPCI DBT Mapped** (Direct Benefit Transfer enabled).\n"
                    f"• **How to fix:** Visit your bank branch and submit the **'Aadhaar DBT Seeding / NPCI Mandate Consent Form'**.\n"
                    f"• **Instant Alternative:** Open a zero-balance account with **India Post Payments Bank (IPPB)** at your local post office. IPPB accounts automatically seed Aadhaar DBT within 48 hours.\n\n"
                    f"#### **2. Common PFMS Rejection Codes & Fixes:**\n"
                    f"• **Inactive / Inoperative Account:** Deposit ₹100 or make a small transaction to activate dormant accounts.\n"
                    f"• **Name Mismatch:** Ensure the spelling in your bank passbook matches your Aadhaar letter-for-letter.\n"
                    f"• **Joint Accounts:** If using a joint account, you must be the primary account holder.\n\n"
                    f"#### **3. Check Your Live DBT Status:**\n"
                    f"Go to [{url}]({url}) -> Click **'Know Your Status'** -> inspect the *'FTO Processed'* and *'Payment Status'* rows."
                )
                chips = ["How to do eKYC?", "How to correct name/bank details?", "Check installment schedule"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 3. EXCLUSIONS & INELIGIBILITY (WHO CANNOT APPLY)
        # ---------------------------------------------------------------------
        if intent == "exclusions":
            ex_list = deep.get("exclusions", [
                "Institutional landholders / organizations",
                "Income tax payees in the previous assessment year",
                "Government employees (Central/State/PSU) excluding Group D staff",
                "Pensioners receiving monthly pension of ₹10,000 or more",
                "Professionals: Doctors, Engineers, Lawyers, Chartered Accountants"
            ])
            if is_hindi:
                reply = (
                    f"### ⚠️ **{name} — अपात्रता एवं छूट की शर्तें (कौन आवेदन नहीं कर सकता)**\n\n"
                    f"सरकारी परिचालन दिशानिर्देशों के अनुसार, निम्नलिखित श्रेणियों के लोग **पूरी तरह से अपात्र** हैं:\n\n"
                    f"• ❌ **आयकर दाता:** पिछले निर्धारण वर्ष में आयकर (Income Tax) दाखिल करने वाले व्यक्ति।\n"
                    f"• ❌ **सरकारी कर्मचारी/पेंशनभोगी:** सेवारत या सेवानिवृत्त सरकारी कर्मचारी तथा ₹10,000/माह से अधिक पेंशन पाने वाले पेंशनभोगी।\n"
                    f"• ❌ **पेशेवर:** पंजीकृत डॉक्टर, इंजीनियर, वकील, चार्टर्ड एकाउंटेंट।\n"
                    f"• ❌ **परिवार सीमा:** किसान कल्याण योजनाओं में लाभ केवल **प्रति परिवार एक सदस्य** (पति, पत्नी और नाबालिग बच्चे) को ही मिलता है।\n"
                    f"• ❌ **बटाईदार/भूमिहीन:** पीएम-किसान में आवेदक के नाम पर खेती योग्य जमीन का पट्टा होना अनिवार्य है।\n\n"
                    f"यदि आप इन श्रेणियों में नहीं आते हैं, तो आप आवेदन करने के पात्र हैं!"
                )
                chips = ["पात्रता की शर्तें", "आवश्यक दस्तावेज", "आवेदन कैसे करें?"]
            elif is_tamil:
                reply = (
                    f"### ⚠️ **{name} — தகுதி இல்லாதவர்கள் (விதிவிலக்குகள்)**\n\n"
                    f"கீழ்கண்ட பிரிவினர் இத்திட்டத்தின் கீழ் பயன்பெற **தகுதியற்றவர்கள்**:\n\n"
                )
                for ex in ex_list:
                    reply += f"• ❌ {ex}\n"
                reply += (
                    f"\n#### **கூடுதல் விதிமுறைகள்:**\n"
                    f"• **வருமான வரி செலுத்துவோர்:** முந்தைய மதிப்பீட்டு ஆண்டில் வருமான வரி செலுத்தியிருந்தால் தகுதி இல்லை.\n"
                    f"• **ஒரே குடும்பத்தில் இருவர்:** ஒரு விவசாய குடும்பத்திற்கு (கணவன், மனைவி, மைனர் குழந்தைகள்) ஒரு நபர் மட்டுமே பலன் பெற முடியும்.\n\n"
                    f"நீங்கள் இந்த விதிவிலக்குகளுக்குள் வராவிட்டால், தாராளமாக விண்ணப்பிக்கலாம்!"
                )
                chips = ["யாரெல்லாம் விண்ணப்பிக்கலாம்?", "தேவையான ஆவணங்கள்", "விண்ணப்பிக்கும் முறை"]
            else:
                reply = (
                    f"### ⚠️ **Ineligibility & Exclusion Criteria for {name}**\n\n"
                    f"According to official government operational guidelines, the following categories are **STRICTLY EXCLUDED**:\n\n"
                )
                for ex in ex_list:
                    reply += f"• ❌ **{ex}**\n"
                reply += (
                    f"\n#### **Key Operational Ineligibility Rules:**\n"
                    f"1. **Income Tax Assessment:** Any individual who filed income tax in the last assessment year cannot claim benefits.\n"
                    f"2. **Single Family Beneficiary:** For welfare schemes like PM-KISAN, the benefit is restricted to ONE individual per family unit (husband, wife, and minor children).\n"
                    f"3. **Tenant / Landless Cultivators:** Since PM-KISAN requires cultivable land title registered in the farmer's name, tenant farmers cannot apply.\n\n"
                    f"If you do NOT fall under any of these disqualifications, you are eligible to proceed!"
                )
                chips = ["Who is eligible?", "Mandatory documents list", "Step-by-step application"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 4. ELIGIBILITY CRITERIA
        # ---------------------------------------------------------------------
        if intent == "eligibility":
            if is_hindi:
                reply = (
                    f"### 📋 **{name} — आधिकारिक पात्रता मानदंड**\n\n"
                    f"इस योजना का लाभ प्राप्त करने के लिए निम्नलिखित योग्यताएं आवश्यक हैं:\n\n"
                )
                for k, v in rules.items():
                    reply += f"• **{k.replace('_', ' ').title()}:** {v}\n"
                reply += (
                    f"\nप्रशासित विभाग: **{dept}**\n"
                    f"आधिकारिक पोर्टल: [{url}]({url})"
                )
                chips = ["आवश्यक दस्तावेज", "आवेदन कैसे करें?", "अपात्र कौन हैं?"]
            elif is_tamil:
                reply = (
                    f"### 📋 **{name} — அதிகாரப்பூர்வ தகுதி வரம்புகள்**\n\n"
                    f"இத்திட்டத்திற்கு விண்ணப்பிக்க பூர்த்தி செய்ய வேண்டிய தகுதிகள்:\n\n"
                )
                for k, v in rules.items():
                    reply += f"• **{k.replace('_', ' ').title()}:** {v}\n"
                if "annual_amount" in deep:
                    reply += f"\n• **ஆண்டு உதவித்தொகை:** {deep['annual_amount']}"
                if "family_definition" in deep:
                    reply += f"\n• **குடும்ப வரம்பு:** {deep['family_definition']}"
                reply += f"\n\nஇந்த நிபந்தனைகள் பூர்த்தியாகிவிட்டால் உடனே விண்ணப்பிக்கலாம்."
                chips = ["தேவையான ஆவணங்கள்", "விண்ணப்பிக்கும் வழிமுறை", "கட்டணம் உள்ளதா?"]
            else:
                reply = (
                    f"### 📋 **Official Eligibility Criteria for {name}**\n\n"
                    f"To qualify for this scheme, you must meet the following verified parameters:\n\n"
                )
                for k, v in rules.items():
                    k_str = k.replace("_", " ").title()
                    v_str = ", ".join(str(x) for x in v) if isinstance(v, list) else str(v)
                    reply += f"• **{k_str}:** {v_str}\n"

                if "family_definition" in deep:
                    reply += f"• **Family Coverage:** {deep['family_definition']}\n"
                if "categories" in deep:
                    reply += "\n#### **Available Loan / Tier Categories:**\n"
                    for cat_k, cat_v in deep["categories"].items():
                        reply += f"• **{cat_k}:** {cat_v}\n"

                reply += (
                    f"\nAdministered by: **{dept}**\n"
                    f"Official Verification Source: [{url}]({url})"
                )
                chips = ["Required documents checklist", "Step-by-step application guide", "Who is excluded?"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 5. REQUIRED DOCUMENTS
        # ---------------------------------------------------------------------
        if intent == "documents":
            if is_hindi:
                reply = (
                    f"### 📄 **{name} — आवश्यक दस्तावेजों की सूची**\n\n"
                    f"आवेदन करने से पहले निम्नलिखित मूल दस्तावेज अपने पास तैयार रखें:\n\n"
                )
                for idx, doc in enumerate(docs, 1):
                    reply += f"{idx}. **{doc}**\n"
                reply += (
                    f"\n#### **महत्वपूर्ण डिजिटल निर्देश:**\n"
                    f"• जमीन के दस्तावेज (खसरा/खतौनी/पट्टा) स्पष्ट रूप से **200 KB से कम PDF प्रारूप** में होने चाहिए।\n"
                    f"• आधार कार्ड सक्रिय मोबाइल नंबर से जुड़ा होना चाहिए।\n"
                    f"• बैंक पासबुक आधार डीबीटी (DBT) से जुड़ी होनी चाहिए।"
                )
                chips = ["आवेदन कैसे करें?", "eKYC निर्देश", "क्या कोई शुल्क है?"]
            elif is_tamil:
                reply = (
                    f"### 📄 **{name} — தேவையான அனைத்து ஆவணங்கள்**\n\n"
                    f"விண்ணப்பிக்கும் முன் கீழ்கண்ட அசல் ஆவணங்களை தயார் நிலையில் வைத்திருக்கவும்:\n\n"
                )
                for idx, doc in enumerate(docs, 1):
                    reply += f"{idx}. **{doc}**\n"
                reply += (
                    f"\n#### **முக்கிய தொழில்நுட்ப வழிகாட்டுதல்கள்:**\n"
                    f"• இணையதளத்தில் பதிவேற்றம் செய்யும் நில ஆவணங்கள் (பட்டா/சிட்டா) **200 KB-க்குள் PDF வடிவத்தில்** இருக்க வேண்டும்.\n"
                    f"• ஆதார் அட்டையில் உள்ள பெயரும், வங்கி பாஸ்புக்கில் உள்ள பெயரும் எழுத்து மாறாமல் ஒரே மாதிரியாக இருக்க வேண்டும்.\n"
                    f"• செயலில் உள்ள மொபைல் எண் ஆதாருடன் இணைக்கப்பட்டிருக்க வேண்டும்."
                )
                chips = ["விண்ணப்பிக்கும் முறை", "eKYC செய்வது எப்படி?", "கட்டணம் உள்ளதா?"]
            else:
                reply = (
                    f"### 📄 **Official Document Checklist for {name}**\n\n"
                    f"Please keep the following verified documents ready before applying on the official portal:\n\n"
                )
                for idx, doc in enumerate(docs, 1):
                    reply += f"{idx}. **{doc}**\n"
                reply += (
                    f"\n#### **Upload Specifications & Digital Guidelines:**\n"
                    f"• **Land Records (Patta / Chitta / Revenue Record):** Scanned clearly in PDF format with file size strictly **under 200 KB**.\n"
                    f"• **Aadhaar Card:** Must be active and linked to an active mobile number to receive OTPs.\n"
                    f"• **Bank Passbook:** Must show Account Number, Account Holder Name, and IFSC clearly, and must be Aadhaar-DBT enabled.\n"
                    f"• **Name Consistency:** Ensure your name spelling across Aadhaar, Bank Passbook, and Land records matches exactly."
                )
                chips = ["Step-by-step application guide", "How to link Aadhaar-DBT?", "Am I eligible?"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 6. APPLICATION STEPS / WALKTHROUGH
        # ---------------------------------------------------------------------
        if intent == "application_steps":
            steps = deep.get("registration_steps", [
                f"Open the official portal: {url}",
                "Review eligibility and prepare required documents.",
                "Enter your Aadhaar Number and mobile for authentication.",
                "Fill in personal, demographic, and scheme-specific details.",
                "Upload required scanned documents in specified file size.",
                "Submit form and note down your Application Acknowledgment Receipt Number."
            ])
            if is_hindi:
                reply = (
                    f"### 🌾 **{name} — ऑनलाइन आवेदन के चरण-दर-चरण निर्देश**\n\n"
                    f"आधिकारिक पोर्टल [{url}]({url}) पर आवेदन करने की पूर्ण प्रक्रिया:\n\n"
                    f"1. आधिकारिक वेबसाइट [{url}]({url}) खोलें।\n"
                    f"2. होमपेज पर दिए गए **'New Farmer Registration'** (नया किसान पंजीकरण) पर क्लिक करें।\n"
                    f"3. **Rural** (ग्रामीण) या **Urban** (शहरी) किसान चुनें।\n"
                    f"4. अपना 12 अंकों का **आधार नंबर** और मोबाइल नंबर दर्ज करें, राज्य चुनें और Captcha भरें।\n"
                    f"5. **Get OTP** पर क्लिक करके प्राप्त ओटीपी दर्ज करें।\n"
                    f"6. अपना जिला, तहसील, ब्लॉक, गांव और जमीन का खसरा/खतौनी नंबर भरें।\n"
                    f"7. पट्टे की स्कैन की गई पीडीएफ फाइल (200 KB से कम) अपलोड करें और सबमिट करें।\n"
                    f"8. भविष्य के संदर्भ के लिए अपना **आवेदन संदर्भ नंबर (Registration Number)** सुरक्षित रख लें।"
                )
                chips = ["आवश्यक दस्तावेज", "स्थिति कैसे जांचें?", "हेल्पलाइन नंबर"]
            elif is_tamil:
                reply = (
                    f"### 🌾 **{name} — ஆன்லைனில் விண்ணப்பிக்கும் படிநிலை வழிகாட்டி**\n\n"
                    f"அதிகாரப்பூர்வ தளம் [{url}]({url}) மூலம் சுலபமாக விண்ணப்பிக்க பின்வரும் படிகளை பின்பற்றவும்:\n\n"
                )
                for idx, st in enumerate(steps, 1):
                    reply += f"{idx}. {st}\n"
                reply += (
                    f"\n#### **விண்ணப்பித்த பின் செய்ய வேண்டியவை:**\n"
                    f"• உங்கள் விண்ணப்ப எண்ணை (Application Reference Number) குறித்து வைத்துக்கொள்ளவும்.\n"
                    f"• இ-சேவை மையம் அல்லது கிராம நிர்வாக அலுவலர் (VAO) சரிபார்ப்புக்கு தயாராக இருக்கவும்."
                )
                chips = ["தேவையான ஆவணங்கள்", "eKYC செய்வது எப்படி?", "தவணை நிலையை பார்க்க"]
            else:
                reply = (
                    f"### 🌾 **Step-by-Step Application Walkthrough for {name}**\n\n"
                    f"Follow this verified operational procedure on the official government portal [{url}]({url}):\n\n"
                )
                for idx, st in enumerate(steps, 1):
                    reply += f"**Step {idx}:** {st}\n"
                reply += (
                    f"\n#### **Crucial Post-Submission Tips:**\n"
                    f"• Note down your **Application Acknowledgment Number** or print the submission receipt.\n"
                    f"• In rural schemes like PM-KISAN, your application is reviewed by the local Revenue/Agricultural Officer (VAO/Patwari) and Block Office before state approval.\n"
                    f"• Track your approval progress using the **'Status of Self Registered Farmer'** tab on the portal."
                )
                chips = ["Required documents checklist", "eKYC Instructions", "Check my status"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 7. STATUS TRACKING & INSTALLMENTS
        # ---------------------------------------------------------------------
        if intent == "status_tracking":
            if is_hindi:
                reply = (
                    f"### 🔍 **{name} — आवेदन और किस्त की स्थिति (Status) कैसे जांचें?**\n\n"
                    f"1. आधिकारिक वेबसाइट [{url}]({url}) पर जाएं।\n"
                    f"2. दाईं ओर दिए गए **'Know Your Status'** पर क्लिक करें।\n"
                    f"3. अपना **पंजीकरण नंबर (Registration Number)** और Captcha कोड दर्ज करें।\n"
                    f"4. **Get Data** पर क्लिक करें।\n\n"
                    f"#### **डैशबोर्ड पर मुख्य संकेत:**\n"
                    f"• **FTO Processed (Yes):** सरकार द्वारा राशि बैंक को भेजी जा चुकी है।\n"
                    f"• **Land Seeding (Yes):** जमीन के दस्तावेज सत्यापित हो चुके हैं।\n"
                    f"• **eKYC Status (Yes):** ईकेवाईसी पूर्ण है।"
                )
                chips = ["पैसा नहीं आया तो क्या करें?", "eKYC कैसे करें?", "आवेदन के चरण"]
            elif is_tamil:
                reply = (
                    f"### 🔍 **{name} — விண்ணப்பம் மற்றும் தவணை நிலையை அறிவது எப்படி?**\n\n"
                    f"உங்கள் விண்ணப்பத்தின் நிலை மற்றும் வங்கிக்கு பணம் அனுப்பப்பட்ட விவரங்களை அறிய:\n\n"
                    f"1. அதிகாரப்பூர்வ இணையதளம் [{url}]({url}) செல்லவும்.\n"
                    f"2. வலதுபுறத்தில் உள்ள **'Know Your Status'** (உங்கள் நிலையை அறிக) பொத்தானை கிளிக் செய்யவும்.\n"
                    f"3. உங்கள் **பதிவு எண் (Registration Number)** அல்லது ஆதார் எண்ணை உள்ளிடவும்.\n"
                    f"4. கேப்ட்சா குறியீட்டை உள்ளிட்டு **'Get Data'** கிளிக் செய்யவும்.\n\n"
                    f"#### **திரையில் நீங்கள் காணக்கூடிய முக்கிய விவரங்கள்:**\n"
                    f"• **FTO Processed (Yes/No):** 'Yes' என்றால் அரசு உங்கள் கணக்கிற்கு பணம் அனுப்ப ஒப்புதல் அளித்துவிட்டது.\n"
                    f"• **Payment Status:** எந்த வங்கிக் கணக்கில் எந்த தேதியில் தவணை தொகை வரவு வைக்கப்பட்டது என்ற விவரம்.\n"
                    f"• **Land Seeding (Yes/No):** உங்கள் நில ஆவணம் சரிபார்க்கப்பட்டுவிட்டதா என்ற தகவல்."
                )
                chips = ["பணம் வரவில்லை என்றால் என்ன செய்வது?", "eKYC செய்வது எப்படி?", "விண்ணப்ப படிநிலைகள்"]
            else:
                reply = (
                    f"### 🔍 **How to Track Application & Installment Status for {name}**\n\n"
                    f"You can verify your approval and DBT credit details directly on the portal in real time:\n\n"
                    f"#### **Step-by-Step Tracking:**\n"
                    f"1. Open the verified portal: [{url}]({url})\n"
                    f"2. Under Farmers Corner on the right, click **'Know Your Status'**.\n"
                    f"3. Enter your **Registration Number** (if forgotten, click *'Know your registration no.'* to retrieve it using your mobile or Aadhaar).\n"
                    f"4. Enter the Captcha and click **'Get OTP' / 'Get Data'**.\n\n"
                    f"#### **Key Indicators on the Dashboard:**\n"
                    f"• **FTO Generated (Fund Transfer Order):** If 'Yes', funds have been approved and transmitted to your bank.\n"
                    f"• **Land Seeding:** Must display green **'Yes'** (if 'No', submit land documents to your local block agricultural office).\n"
                    f"• **eKYC Status:** Must display green **'Yes'**.\n"
                    f"• **Aadhaar Bank Account Seeding Status:** Must display **'Yes'**."
                )
                chips = ["Bank DBT / NPCI Seeding issue", "How to complete eKYC?", "How to apply for new farmer?"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 8. CORRECTIONS & UPDATES
        # ---------------------------------------------------------------------
        if intent == "corrections":
            if is_hindi:
                reply = (
                    f"### ✏️ **{name} — नाम या विवरण में सुधार कैसे करें?**\n\n"
                    f"1. **आधार के अनुसार नाम सुधार:** पोर्टल पर 'Name Correction as per Aadhaar' पर क्लिक करें और आधार नंबर दर्ज करके सही नाम अपडेट करें।\n"
                    f"2. **मोबाइल या जमीन विवरण अपडेट:** 'Updation of Self Registered Farmers' पर जाकर आधार ओटीपी से लॉगिन करके विवरण संशोधित करें।\n"
                    f"3. **बैंक खाता बदलना:** बैंक खाता संख्या मैन्युअल रूप से बदलने की आवश्यकता नहीं होती; जिस बैंक में आप नया आधार डीबीटी सीडिंग कराएंगे, अगली किस्त उसी में आएगी।"
                )
                chips = ["बैंक डीबीटी समस्या", "eKYC कैसे करें?", "स्थिति जांचें"]
            elif is_tamil:
                reply = (
                    f"### ✏️ **{name} — தவறுகளை திருத்துவது / விவரங்களை மாற்றுவது எப்படி?**\n\n"
                    f"உங்கள் விண்ணப்பத்தில் பெயர் அல்லது விவரங்கள் தவறாக இருந்தால் சரிசெய்யும் முறை:\n\n"
                    f"1. **பெயர் திருத்தம் (Name Correction as per Aadhaar):**\n"
                    f"   • தளத்தில் 'Name Correction as per Aadhaar' கிளிக் செய்யவும்.\n"
                    f"   • உங்கள் ஆதார் எண் உள்ளிட்டு, ஆதார் அட்டையில் உள்ளவாறே பெயரை சரியாக மாற்றி சமர்ப்பிக்கவும்.\n\n"
                    f"2. **விண்ணப்ப விவரங்களை புதுப்பிக்க (Updation of Self Registered Farmers):**\n"
                    f"   • மொபைல் எண், நில விவரங்கள் அல்லது முகவரியை மாற்ற 'Updation of Self Registered Farmers' பகுதிக்கு செல்லவும்.\n"
                    f"   • ஆதார் OTP மூலம் லாகின் செய்து விவரங்களை திருத்தி சேமிக்கவும்.\n\n"
                    f"3. **வங்கி கணக்கு மாற்றம்:**\n"
                    f"   • வங்கி கணக்கு விவரங்கள் அரசு தளத்தில் கைமுறையாக மாற்றப்பட வேண்டியதில்லை; எந்த புதிய வங்கியில் ஆதார் DBT Seeding செய்கிறீர்களோ, அதற்கு அடுத்த தவணை தானாகவே சென்றுவிடும்."
                )
                chips = ["eKYC செய்வது எப்படி?", "வங்கி கணக்கு பிரச்சனை", "தவணை நிலையை பார்க்க"]
            else:
                reply = (
                    f"### ✏️ **How to Edit, Correct, or Update Details in {name}**\n\n"
                    f"If you have made a clerical error or need to update your registered information, follow these verified paths:\n\n"
                    f"#### **1. Correcting Name Spelling as per Aadhaar:**\n"
                    f"• Go to [{url}]({url}) -> Farmers Corner -> Click **'Name Correction as per Aadhaar'**.\n"
                    f"• Enter your 12-digit Aadhaar Number and Captcha.\n"
                    f"• Enter your name exactly as printed on your Aadhaar card and save.\n\n"
                    f"#### **2. Editing Land or Contact Details:**\n"
                    f"• Click **'Updation of Self Registered Farmers'** on the portal.\n"
                    f"• Authenticate via Aadhaar OTP.\n"
                    f"• Modify village, survey number, or mobile number, re-upload documents if required, and submit.\n\n"
                    f"#### **3. Changing Bank Account Number:**\n"
                    f"• Under the latest DBT framework, funds follow your active **Aadhaar-NPCI mapped bank account**.\n"
                    f"• If you open a new bank account or seed DBT with another bank (e.g. Post Office IPPB), the government system automatically updates the destination bank for your next installment."
                )
                chips = ["Aadhaar-DBT seeding guide", "Know Your Status", "Contact Helpline"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 9. LAND OWNERSHIP & PROPERTY RULES
        # ---------------------------------------------------------------------
        if intent == "land_rules":
            if is_hindi:
                reply = (
                    f"### 🌾 **{name} — भूमि स्वामित्व एवं पट्टा नियम**\n\n"
                    f"1. **संयुक्त पट्टा (Joint Landholding):** संयुक्त भूमि के मामले में, खतौनी में दर्ज प्रत्येक सह-मालिक को व्यक्तिगत रूप से ₹6,000/वर्ष का लाभ मिल सकता है।\n"
                    f"2. **बटाईदार/किरायेदार किसान:** केवल भूमि स्वामित्व वाले किसान ही पात्र हैं। पट्टे या मौखिक समझौते पर खेती करने वाले बटाईदार पात्र नहीं हैं।\n"
                    f"3. **पिता के नाम पर जमीन:** जब तक जमीन आधिकारिक रूप से आवेदक के नाम स्थानांतरित नहीं होती, तब तक बेटा/बेटी आवेदन नहीं कर सकते।\n"
                    f"4. **कट-ऑफ तिथि (01.02.2019):** 1 फरवरी 2019 के बाद खरीदी गई जमीन 5 साल तक अपात्र रहती है (विरासत में मिली जमीन को छोड़कर)।"
                )
                chips = ["आवेदन कैसे करें?", "आवश्यक दस्तावेज", "पात्रता की शर्तें"]
            elif is_tamil:
                reply = (
                    f"### 🌾 **{name} — நில உரிமை & பட்டா விதிமுறைகள்**\n\n"
                    f"நிலம் மற்றும் விவசாய தகுதி தொடர்பான முக்கிய விளக்கங்கள்:\n\n"
                    f"1. **கூட்டு பட்டா (Joint Patta):**\n"
                    f"   • நில உரிமை ஆவணத்தில் (பட்டா) பெயர் உள்ள அனைத்து கூட்டு விவசாயிகளும் தலா ₹6,000 பெற தனித்தனியாக விண்ணப்பிக்கலாம்.\n\n"
                    f"2. **குத்தகை விவசாயிகள் (Tenant Farmers):**\n"
                    f"   • PM-KISAN நில உரிமை உள்ள விவசாயிகளுக்கான திட்டம் என்பதால், சொந்தமாக நிலம் இல்லாத குத்தகை விவசாயிகள் விண்ணப்பிக்க இயலாது.\n\n"
                    f"3. **தந்தை பெயரில் நிலம் இருந்தால்:**\n"
                    f"   • நிலம் தந்தையின் பெயரில் இருக்கும் வரை மகன்/மகள் விண்ணப்பிக்க முடியாது. தந்தை காலமான பின் நில உரிமை உங்கள் பெயருக்கு மாற்றப்பட்ட பின்பே விண்ணப்பிக்க இயலும்.\n\n"
                    f"4. **நிலம் வாங்கிய தேதி வரம்பு:**\n"
                    f"   • பிப்ரவரி 1, 2019-க்கு முன் நில உரிமை மாற்றப்பட்டிருக்க வேண்டும். அதற்குப் பின் நிலம் வாங்கப்பட்டிருந்தால் 5 ஆண்டுகள் காத்திருக்க வேண்டும்."
                )
                chips = ["விண்ணப்பிக்கும் முறை", "தேவையான ஆவணங்கள்", "தகுதி இல்லாதவர் யார்?"]
            else:
                reply = (
                    f"### 🌾 **Land Ownership, Patta & Joint Title Rules for {name}**\n\n"
                    f"Here are the specific land criteria governing eligibility:\n\n"
                    f"#### **1. Joint Patta (Co-owned Agricultural Land):**\n"
                    f"• If land is owned jointly by brothers or family members, **every co-owner whose name is recorded in the official Land Revenue Record / Patta** can apply individually and receive ₹6,000/year, subject to satisfying personal eligibility rules.\n\n"
                    f"#### **2. Tenant & Landless Farmers:**\n"
                    f"• Tenant farmers, sharecroppers, and landless agricultural workers are **not eligible** for PM-KISAN, as legal title in government land records is required.\n\n"
                    f"#### **3. Land in Father's / Parents' Name:**\n"
                    f"• If land is registered in your father's name, you cannot apply. Only the registered landholder can apply. However, if land was inherited following the demise of the parent, you can apply by submitting succession/patta transfer documents.\n\n"
                    f"#### **4. Cut-Off Date (01.02.2019):**\n"
                    f"• Land purchased or transferred after **February 1, 2019** is ineligible for 5 years, unless acquired through legal succession/inheritance upon the death of the landholder."
                )
                chips = ["Required documents checklist", "Step-by-step registration", "Am I eligible?"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 10. FEES & SAFETY
        # ---------------------------------------------------------------------
        if intent == "fees_safety":
            if is_hindi:
                reply = (
                    f"### 🛡️ **आधिकारिक शुल्क नीति एवं धोखाधड़ी से बचाव**\n\n"
                    f"• **सरकारी आवेदन पूरी तरह निःशुल्क:** आधिकारिक वेबसाइट [{url}]({url}) पर ऑनलाइन आवेदन का कोई सरकारी शुल्क नहीं है।\n"
                    f"• **दलालों से सावधान:** योजना का पैसा दिलाने के नाम पर पैसे मांगने वाले किसी भी बिचौलिए को कोई भुगतान न करें।\n"
                    f"• **फर्जी लिंक से बचें:** व्हाट्सएप या एसएमएस पर आने वाले संदिग्ध लिंक पर क्लिक न करें। हमेशा सुनिश्चित करें कि वेबसाइट .gov.in या .nic.in पर समाप्त हो।"
                )
                chips = ["हेल्पलाइन नंबर", "आधिकारिक पोर्टल लिंक", "आवेदन के चरण"]
            elif is_tamil:
                reply = (
                    f"### 🛡️ **கட்டண விவரம் மற்றும் மோசடி எச்சரிக்கை**\n\n"
                    f"• **அரசு கட்டணம் முற்றிலும் இலவசம்:** அரசாங்கத்தின் அதிகாரப்பூர்வ இணையதளமான [{url}]({url}) மூலம் பதிவு செய்வது **100% இலவசம்**.\n"
                    f"• **CSC / இ-சேவை மைய கட்டணம்:** நீங்கள் பொது சேவை மையத்திற்கு (CSC) சென்று பயோமெட்ரிக் பதிவு செய்தால், அரசாங்கம் நிர்ணயித்த சேவை கட்டணம் அதிகபட்சமாக ₹15 முதல் ₹30 மட்டுமே.\n"
                    f"• **இடைத்தரகர்கள் எச்சரிக்கை:** உதவித்தொகை வாங்கி தருவதாக கூறி பணம் கேட்கும் நபர்களை நம்ப வேண்டாம்.\n"
                    f"• **போலி இணையதளங்கள் & SMS:** வாட்ஸ்அப் அல்லது SMS மூலம் வரும் போலி இணைப்புகளை கிளிக் செய்யாதீர்கள்."
                )
                chips = ["உதவி எண் என்ன?", "விண்ணப்பிக்கும் முறை", "தேவையான ஆவணங்கள்"]
            else:
                reply = (
                    f"### 🛡️ **Official Fee Policy & Cyber Safety Advisory for {name}**\n\n"
                    f"#### **Official Government Fee Policy:**\n"
                    f"• Applying online directly on the authorized government portal [{url}]({url}) is **100% FREE OF CHARGE**.\n"
                    f"• There are **ZERO application or processing fees** charged by the Government of India.\n"
                    f"• If applying via a Common Service Centre (CSC) or e-Sevai kiosk, the operator may charge a nominal government-capped service fee of ₹15 - ₹30 for scanning/biometric entry.\n\n"
                    f"#### **⚠️ Scam & Fraud Warning:**\n"
                    f"• Never pay processing fees, commission, or bribes to touts or unofficial agents.\n"
                    f"• Beware of fraudulent WhatsApp/SMS messages claiming *'Your PM-KISAN installment is blocked, click here to update Aadhaar'*. These are phishing scams.\n"
                    f"• Always check that the URL in your browser ends strictly with **`.gov.in`** or **`.nic.in`**."
                )
                chips = ["Official Portal Link", "How to track status?", "Helpline Contact"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 11. HELPLINE & GRIEVANCE REDRESSAL
        # ---------------------------------------------------------------------
        if intent == "helpline":
            helpline = deep.get("helpline", "1800-115-526 / CM Helpline 1100")
            email = deep.get("email", "pmkisan-ict@gov.in")
            if is_hindi:
                reply = (
                    f"### 📞 **{name} — आधिकारिक हेल्पलाइन और संपर्क विवरण**\n\n"
                    f"• **राष्ट्रीय टोल-फ्री नंबर:** **{helpline}**\n"
                    f"• **हेल्पडेस्क फोन नंबर:** **011-24300606**\n"
                    f"• **आधिकारिक ईमेल:** `{email}`\n"
                    f"• **राज्य सीएम हेल्पलाइन:** **1100** (24 घंटे सेवा)"
                )
                chips = ["किस्त स्थिति जांचें", "आवेदन कैसे करें?", "आवश्यक दस्तावेज"]
            elif is_tamil:
                reply = (
                    f"### 📞 **{name} — அதிகாரப்பூர்வ உதவி எண்கள் & தொடர்புகள்**\n\n"
                    f"• **இலவச கட்டணமில்லா தொலைபேசி எண் (Toll-Free):** **{helpline}**\n"
                    f"• **மின்னஞ்சல் முகவரி (Email):** {email}\n"
                    f"• **தமிழ்நாடு முதலமைச்சரின் உதவி மையம்:** 1100 (24 மணி நேர சேவை)\n"
                    f"• **நேரடி தொடர்பு:** உங்கள் வட்டார வேளாண்மை உதவி இயக்குநர் அலுவலகம் அல்லது மாவட்ட ஆட்சியர் அலுவலக உதவி மையம்."
                )
                chips = ["தவணை நிலையை பார்க்க", "வங்கி கணக்கு பிரச்சனை", "விண்ணப்பிக்கும் முறை"]
            else:
                reply = (
                    f"### 📞 **Official Helpline Numbers & Grievance Redressal for {name}**\n\n"
                    f"If you need official support or wish to lodge a complaint, contact these verified channels:\n\n"
                    f"• **Toll-Free National Helpline:** **{helpline}**\n"
                    f"• **Official Support Email:** `{email}`\n"
                    f"• **State CM Grievance Helpline (Tamil Nadu):** Dial **1100** (24x7)\n"
                    f"• **Online Helpdesk on Portal:** Visit [{url}]({url}) -> Farmers Corner -> Click **'Helpdesk - Query Form'** to register complaints with your Aadhaar or Registration Number.\n"
                    f"• **In-Person Office:** Visit your local Block Assistant Director of Agriculture (ADA) or Village Administrative Officer (VAO)."
                )
                chips = ["Know Your Status", "How to correct name?", "Required documents checklist"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 12. BENEFITS & ENTITLEMENTS
        # ---------------------------------------------------------------------
        if intent == "benefits":
            if is_hindi:
                reply = (
                    f"### 💰 **{name} — आधिकारिक वित्तीय लाभ एवं अनुदान**\n\n"
                    f"इस योजना के अंतर्गत मिलने वाले अधिकृत लाभ:\n\n"
                    f"**{benefits}**\n\n"
                    f"• **प्रशासित विभाग:** {dept}\n"
                    f"• **भुगतान माध्यम:** बिना किसी बिचौलिए के 100% प्रत्यक्ष लाभ अंतरण (DBT) सीधे लाभार्थी के बैंक खाते में।"
                )
                chips = ["पात्रता की शर्तें", "आवेदन के चरण", "आवश्यक दस्तावेज"]
            elif is_tamil:
                reply = (
                    f"### 💰 **{name} — திட்டத்தின் பலன்கள் & நிதி உதவி விவரம்**\n\n"
                    f"இத்திட்டத்தின் கீழ் வழங்கப்படும் உத்தியோகபூர்வ பலன்கள்:\n\n"
                    f"**{benefits}**\n\n"
                    f"• **நிர்வாகத் துறை:** {dept}\n"
                    f"• **நிதி வழங்கும் முறை:** எந்தவித இடைத்தரகரும் இன்றி முழு தொகையும் நேரடியாக பயனாளியின் வங்கிக் கணக்கிற்கு (DBT) மாற்றப்படுகிறது."
                )
                chips = ["தகுதி வரம்புகள்", "விண்ணப்பிக்கும் முறை", "தேவையான ஆவணங்கள்"]
            else:
                reply = (
                    f"### 💰 **Entitlements & Financial Benefits for {name}**\n\n"
                    f"The verified financial and welfare entitlements under this scheme are:\n\n"
                    f"**{benefits}**\n\n"
                )
                if "installments" in deep:
                    reply += f"• **Installment Structure:** {deep['installments']}\n"
                reply += (
                    f"\n• **Governing Department:** {dept}\n"
                    f"• **Disbursement Channel:** 100% Direct Benefit Transfer (DBT) directly into the beneficiary's Aadhaar-seeded bank account with zero middleman deduction."
                )
                chips = ["Am I eligible?", "How to apply step by step?", "Required documents checklist"]
            return reply, chips

        # ---------------------------------------------------------------------
        # 13. GENERAL OVERVIEW CATCH-ALL
        # ---------------------------------------------------------------------
        if is_hindi:
            reply = (
                f"### 🏛️ **{name} — विस्तृत मार्गदर्शिका**\n\n"
                f"आपके प्रश्न: *\"{query}\"*\n\n"
                f"**योजना के मुख्य तथ्य:**\n"
                f"• **मूल लाभ:** {benefits}\n"
                f"• **प्रशासित विभाग:** {dept}\n"
                f"• **आधिकारिक पोर्टल:** [{url}]({url})\n\n"
                f"#### **आवश्यक दस्तावेज:**\n"
            )
            for d in docs[:4]:
                reply += f"• {d}\n"
            reply += "\nविशिष्ट विवरण के लिए नीचे दिए गए विकल्पों में से चुनें।"
            chips = ["आवेदन के चरण", "पात्रता की शर्तें", "आवश्यक दस्तावेज", "eKYC कैसे करें?"]
        elif is_tamil:
            reply = (
                f"### 🏛️ **{name} — முழுமையான வழிகாட்டுதல்**\n\n"
                f"உங்கள் கேள்வி: *\"{query}\"*\n\n"
                f"**இத்திட்டத்தின் முக்கிய விவரங்கள்:**\n"
                f"• **பயன்கள்:** {benefits}\n"
                f"• **நிர்வாகம்:** {dept}\n"
                f"• **அதிகாரப்பூர்வ தளம்:** [{url}]({url})\n\n"
                f"#### **தேவையான ஆவணங்கள்:**\n"
            )
            for d in docs[:4]:
                reply += f"• {d}\n"
            reply += "\nவிண்ணப்பிக்க, தகுதி சரிபார்க்க அல்லது தவணை நிலையை அறிய பின்வரும் தலைப்புகளை தேர்ந்தெடுக்கவும்."
            chips = ["விண்ணப்பிக்கும் முறை", "தகுதி வரம்புகள்", "தேவையான ஆவணங்கள்", "eKYC செய்வது எப்படி?"]
        else:
            reply = (
                f"### 🏛️ **Comprehensive Brief: {name}**\n\n"
                f"Regarding your query: *\"{query}\"*\n\n"
                f"#### **Key Scheme Facts:**\n"
                f"• **Core Entitlement:** {benefits}\n"
                f"• **Nodal Department:** {dept}\n"
                f"• **Application Portal:** [{url}]({url})\n\n"
                f"#### **Required Documents Summary:**\n"
            )
            for d in docs[:4]:
                reply += f"• {d}\n"
            reply += "\nWhat specific aspect would you like further detail on?"
            chips = ["How to apply step by step", "Check required documents", "Am I eligible?", "How to complete eKYC?"]

        return reply, chips


scheme_knowledge_engine = IntelligentSchemeKnowledgeEngine()
