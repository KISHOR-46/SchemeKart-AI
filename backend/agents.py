"""
SchemeKart AI - Multi-Agent Architecture
Coordinates:
- Agent 1: Need Understanding Agent
- Agent 2: Scheme Discovery Agent (Supports All-India / Central & State Schemes)
- Agent 3: Eligibility Agent
- Agent 4: Scheme Explanation Agent
- Agent 5: Application Guidance Agent
- SchemeApplicationAssistant: Interactive chatbot specialized in assisting users with a selected scheme
- MultiAgentOrchestrator: Coordinates pipeline
"""

from typing import List, Dict, Any, Optional
from schemes_db import VERIFIED_SCHEMES
from scheme_knowledge import scheme_knowledge_engine
import re

CATEGORY_KEYWORDS = {
    "education": [
        "college", "school", "student", "degree", "diploma", "engineering", "study", "fees", "books", "scholarship", "higher education", "hostel",
        "கல்வி", "படிப்பு", "மாணவர்", "மாணவி", "கல்லூரி", "பல்கலைக்கழகம்", "கல்வி உதவித்தொகை", "புத்தகம்",
        "शिक्षा", "स्कूल", "कॉलेज", "छात्र", "छात्रा", "छात्रवृत्ति", "डिग्री", "डिप्लोमा", "इंजीनियरिंग", "पढ़ाई"
    ],
    "agriculture": [
        "farmer", "farming", "crop", "agriculture", "tractor", "irrigation", "soil", "seeds", "uzhavan", "kisan", "flood", "drought", "harvest", "solar pump", "loss", "damage",
        "விவசாயி", "விவசாயம்", "வேளாண்மை", "பயிர்", "நிலம்", "கிசான்", "உழவன்", "பாசனம்", "பயிர் காப்பீடு", "மழை சேதம்", "வறட்சி", "சொட்டு நீர்",
        "किसान", "कृषि", "खेती", "फसल", "बीज", "सिंचाई", "खेत", "फसल बीमा", "सूखा", "बाढ़", "सौर पंप", "नुकसान", "मुआवजा"
    ],
    "business": [
        "business", "startup", "entrepreneur", "shop", "enterprise", "loan", "micro", "self-employed", "mudra", "vishwakarma", "artisan", "vendor", "street vendor", "hawker", "msme", "credit", "capital",
        "தொழில்", "வியாபாரம்", "சுயதொழில்", "முத்ரா", "விஸ்வகர்மா", "கடன்", "கைவினைஞர்", "சாலையோர வியாபாரி", "சிறு தொழில்",
        "व्यापार", "व्यवसाय", "ऋण", "लोन", "उद्यमी", "मुद्रा", "विश्वकर्मा", "कारीगर", "दुकान", "रेहड़ी", "ठेला", "स्ट्रीट वेंडर", "एमएसएमई"
    ],
    "family_welfare": [
        "family", "women", "mother", "magalir", "urimai", "household", "widow", "pension", "maternity", "pregnant", "girl child", "marriage", "bride", "gold", "child",
        "குடும்பம்", "பெண்", "மகளிர்", "உரிமை", "விதவை", "திருமணம்", "தங்கம்", "கர்ப்பிணி", "மகப்பேறு", "பெண் குழந்தை",
        "परिवार", "महिला", "माता", "विधवा", "पेंशन", "गर्भवती", "मातृत्व", "विवाह", "शादी", "बेटी", "सुकन्या", "सोने का सिक्का"
    ],
    "healthcare": [
        "health", "hospital", "medical", "treatment", "insurance", "doctor", "medicine", "maruthuvam", "ayushman", "accident", "emergency", "surgery", "dialysis", "card",
        "மருத்துவம்", "சிகிச்சை", "காப்பீடு", "ஆயுஷ்மான்", "விபத்து", "அவசர சிகிச்சை", "மருத்துவமனை", "மருந்து", "அறுவை சிகிச்சை",
        "स्वास्थ्य", "अस्पताल", "इलाज", "उपचार", "बीमा", "दवा", "डॉक्टर", "आयुष्मान", "दुर्घटना", "आपातकालीन", "सर्जरी"
    ],
    "housing": [
        "house", "home", "housing", "pucca", "hut", "illam", "kanavu", "roof", "awas", "solar", "rooftop", "electricity", "free units",
        "வீடு", "குடிசை", "மனை", "ஆவாஸ்", "கனவு இல்லம்", "சோலார்", "மின்சாரம்", "இலவச மின்சாரம்",
        "घर", "मकान", "आवास", "झोपड़ी", "पक्का मकान", "छत", "सोलर", "रूफटॉप", "बिजली", "मुफ्त बिजली"
    ],
    "social_security": [
        "pension", "old age", "elderly", "senior citizen", "disability", "differently abled", "handicap", "unorganized worker", "security", "destitute",
        "ஓய்வூதியம்", "முதியோர்", "மாற்றுத்திறனாளி", "ஆதரவற்ற", "ஊனம்", "அமைப்புசாரா தொழிலாளர்",
        "पेंशन", "वृद्धावस्था", "बुजुर्ग", "दिव्यांग", "विकलांग", "निराश्रित", "असंगठित श्रमिक", "सामाजिक सुरक्षा"
    ]
}

class NeedUnderstandingAgent:
    """Agent 1: Ingests user requirement, detects category, extracts demographic profile."""
    
    def analyze_need(self, user_text: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        text_lower = user_text.lower()
        context = context or {}
        
        detected_categories = []
        for cat, keywords in CATEGORY_KEYWORDS.items():
            if any(kw in text_lower for kw in keywords):
                detected_categories.append(cat)
                
        existing_category = context.get("category")
        if existing_category and existing_category not in detected_categories:
            detected_categories.append(existing_category)

        jurisdiction = context.get("jurisdiction", "All")
        if any(w in text_lower for w in ["central", "india", "national", "all india", "மத்திய அரசு", "केंद्र", "भारत सरकार"]):
            jurisdiction = "Central"
        elif any(w in text_lower for w in ["tamil nadu", "tamilnadu", "tn", "தமிழ்நாடு", "तमिलनाडु"]):
            jurisdiction = "State"

        gender = context.get("gender")
        if not gender:
            if any(w in text_lower for w in ["girl", "woman", "female", "she", "daughter", "mother", "wife", "bride", "widow", "பெண்", "மாணவி", "தாய்", "மனைவி", "விதவை", "महिला", "लड़की", "छात्रा", "माता", "पत्नी", "विधवा"]):
                gender = "female"
            elif any(w in text_lower for w in ["boy", "man", "male", "he", "son", "father", "husband", "ஆண்", "மாணவன்", "தந்தை", "கணவன்", "पुरुष", "लड़का", "छात्र", "पिता", "पति"]):
                gender = "male"
                
        is_gov_school = context.get("studied_in_govt_school")
        if is_gov_school is None:
            if any(w in text_lower for w in ["govt school", "government school", "அரசு பள்ளி", "सरकारी स्कूल"]):
                is_gov_school = True

        follow_up_needed = False
        follow_up_question = None
        follow_up_question_ta = None
        follow_up_question_hi = None
        follow_up_options = []

        if not detected_categories:
            follow_up_needed = True
            follow_up_question = "To help you find the exact government schemes you qualify for, could you select what area of support you need?"
            follow_up_question_ta = "நீங்கள் தகுதியான அரசு திட்டங்களை சரியாக கண்டறிய, உங்களுக்கு எந்த துறையில் உதவி தேவைப்படுகிறது என தேர்ந்தெடுக்கவும்:"
            follow_up_question_hi = "अपनी पात्रता अनुसार सटीक सरकारी योजनाएं खोजने के लिए कृपया अपनी आवश्यकता का मुख्य क्षेत्र चुनें:"
            follow_up_options = [
                {"label": "Education & Scholarships", "value": "education", "label_ta": "கல்வி மற்றும் கல்வி உதவித்தொகை", "label_hi": "शिक्षा एवं छात्रवृत्ति सहायता"},
                {"label": "Agriculture, Crop Loss & Solar Pump", "value": "agriculture", "label_ta": "விவசாயம், பயிர் காப்பீடு & சோலார் பம்பு", "label_hi": "कृषि, फसल बीमा एवं सोलर पंप"},
                {"label": "Business & Self-Employment Loans", "value": "business", "label_ta": "தொழில், முத்ரா & சுயதொழில் கடன்", "label_hi": "व्यवसाय एवं स्वरोजगार ऋण (मुद्रा/विश्वकर्मा)"},
                {"label": "Women, Family Welfare & Pensions", "value": "family_welfare", "label_ta": "மகளிர், குடும்ப நலன் & முதியோர் ஓய்வூதியம்", "label_hi": "महिला, परिवार कल्याण एवं पेंशन"},
                {"label": "Healthcare & Cashless Medical Aid", "value": "healthcare", "label_ta": "மருத்துவ காப்பீடு & அவசர சிகிச்சை", "label_hi": "स्वास्थ्य बीमा एवं आपातकालीन उपचार"},
                {"label": "Housing & PM Rooftop Solar", "value": "housing", "label_ta": "வீட்டு வசதி & சோலார் இலவச மின்சாரம்", "label_hi": "आवास एवं पीएम रूफटॉप सोलर बिजली"}
            ]
        elif len(detected_categories) == 1 and detected_categories[0] == "education" and not gender and jurisdiction == "State":
            follow_up_needed = True
            follow_up_question = "For Tamil Nadu higher education financial assistance, are you inquiring for a female student or male student?"
            follow_up_question_ta = "தமிழ்நாடு உயர்கல்வி உதவித்தொகைக்கு, மாணவிக்கா அல்லது மாணவருக்கா விண்ணப்பிக்கிறீர்கள்?"
            follow_up_question_hi = "तमिलनाडु उच्च शिक्षा वित्तीय सहायता के लिए, क्या आप छात्रा अथवा छात्र के लिए आवेदन कर रहे हैं?"
            follow_up_options = [
                {"label": "Female Student (Pudhumai Penn scheme: ₹1,000/mo)", "value": "female", "label_ta": "மாணவி (புதுமைப் பெண் திட்டம்: மாதம் ₹1,000)", "label_hi": "छात्रा (पुधुमई पेन योजना: ₹1,000/माह)"},
                {"label": "Male Student (Tamil Pudhalvan scheme: ₹1,000/mo)", "value": "male", "label_ta": "மாணவன் (தமிழ்ப் புதல்வன் திட்டம்: மாதம் ₹1,000)", "label_hi": "छात्र (तमिल पुधलवन योजना: ₹1,000/माह)"},
                {"label": "Central Sector Scholarship (All-India pathway: ₹12,000 - ₹20,000)", "value": "central_scholarship", "label_ta": "மத்திய அரசு கல்வி உதவித்தொகை (அனைத்து இந்திய)", "label_hi": "केंद्रीय छात्रवृत्ति (अखिल भारतीय: ₹12,000-₹20,000)"}
            ]

        return {
            "understood": True,
            "raw_text": user_text,
            "detected_categories": detected_categories,
            "profile_extracted": {
                "gender": gender,
                "studied_in_govt_school": is_gov_school,
                "jurisdiction_preference": jurisdiction,
                "state": "Tamil Nadu"
            },
            "follow_up_needed": follow_up_needed,
            "follow_up_question": follow_up_question,
            "follow_up_question_ta": follow_up_question_ta,
            "follow_up_question_hi": follow_up_question_hi,
            "follow_up_options": follow_up_options,
            "confidence_score": 0.95 if detected_categories else 0.40
        }


class SchemeDiscoveryAgent:
    """Agent 2: Searches verified Central (All-India) and State schemes."""
    
    def discover_schemes(self, need_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        categories = need_analysis.get("detected_categories", [])
        user_text = need_analysis.get("raw_text", "").lower()
        profile = need_analysis.get("profile_extracted", {})
        preferred_jurisdiction = profile.get("jurisdiction_preference", "All")
        
        matches = []
        for scheme in VERIFIED_SCHEMES:
            score = 0
            match_reasons = []
            
            scheme_jurisdiction = scheme.get("jurisdiction", "State")
            if preferred_jurisdiction != "All" and preferred_jurisdiction != scheme_jurisdiction:
                score -= 10
            elif preferred_jurisdiction == scheme_jurisdiction:
                score += 15

            scheme_cat = scheme.get("category", "")
            if scheme_cat in categories or (scheme_cat == "social_security" and ("family_welfare" in categories or "social_security" in categories)):
                score += 45
                match_reasons.append(f"Matches category: {scheme_cat.replace('_', ' ').capitalize()}")
            
            # Gender match rules
            rules = scheme.get("eligibility_rules", {})
            gender_rule = rules.get("gender")
            if gender_rule and profile.get("gender"):
                if profile.get("gender") in gender_rule:
                    score += 35
                    match_reasons.append(f"Tailored for {profile.get('gender')} applicants")
                else:
                    score -= 50

            # Government school rule
            if "prior_schooling" in rules and profile.get("studied_in_govt_school") is True:
                score += 30
                match_reasons.append("Eligible via Government School education background")

            scheme_id = scheme.get("id", "")
            scheme_name_lower = scheme.get("name", "").lower()
            scheme_name_ta = scheme.get("name_ta", "").lower()
            scheme_name_hi = scheme.get("name_hi", "").lower()

            # -----------------------------------------------------------------
            # Deep Problem / Symptom Intent Matching
            # -----------------------------------------------------------------
            # 1. Agriculture: Crop loss, insurance, flood, drought
            if any(t in user_text for t in ["crop loss", "damage", "flood", "rain", "drought", "cyclone", "pest", "insurance", "fasal bima", "பயிர் சேதம்", "வெள்ளம்", "காப்பீடு", "फसल बीमा", "नुकसान", "बाढ़", "सूखा"]):
                if scheme_id == "ind-agri-002":
                    score += 60
                    match_reasons.append("Direct match for Crop Insurance & Loss Compensation (PMFBY)")
                elif scheme_id in ["tn-agri-001", "tn-agri-002"]:
                    score += 30
                    match_reasons.append("Agricultural welfare & relief support in Tamil Nadu")

            # 2. Agriculture: Solar pumps & irrigation
            if any(t in user_text for t in ["solar pump", "solarize", "borewell", "kusum", "irrigation", "மோட்டார்", "சோலார் பம்பு", "பாசனம்", "सोलर पंप", "कुसुम"]):
                if scheme_id == "ind-agri-003":
                    score += 60
                    match_reasons.append("Direct match for Solar Agriculture Pump Subsidies (PM-KUSUM)")
                elif scheme_id == "tn-agri-001":
                    score += 35
                    match_reasons.append("Subsidized micro-irrigation and farm pumps in Tamil Nadu (KAVIADP)")

            # 3. Agriculture: Direct Farmer income / PM-KISAN
            if any(t in user_text for t in ["kisan", "pm-kisan", "pm kisan", "6000", "farmer income", "விவசாயி", "கிசான்", "किसान", "सम्मान निधि"]):
                if scheme_id == "ind-agri-001":
                    score += 55
                    match_reasons.append("Direct match for PM-KISAN Income Support")

            # 4. Street Vendors & Micro Credit
            if any(t in user_text for t in ["street vendor", "vendor", "hawker", "thela", "vegetable seller", "fruit seller", "tea stall", "svanidhi", "சாலையோர", "வியாபாரி", "रेहड़ी", "पटरी", "ठेला", "स्वनिधि"]):
                if scheme_id == "ind-biz-005":
                    score += 65
                    match_reasons.append("Direct match for Street Vendor Micro-Credit (PM SVANidhi)")
                elif scheme_id == "ind-biz-001":
                    score += 30
                    match_reasons.append("Micro-enterprise institutional loan (MUDRA)")

            # 5. Artisans & Traditional Craftspeople
            if any(t in user_text for t in ["artisan", "craftsperson", "carpenter", "blacksmith", "potter", "sculptor", "cobbler", "mason", "barber", "tailor", "vishwakarma", "விஸ்வகர்மா", "கைவினைஞர்", "தச்சர்", "கொல்லர்", "विश्वकर्मा", "कारीगर", "बढ़ई", "दर्जी", "कुम्हार"]):
                if scheme_id == "ind-biz-002":
                    score += 65
                    match_reasons.append("Direct match for Traditional Artisans & Toolkit Assistance (PM Vishwakarma)")

            # 6. MSME, Startup & First-Generation Business
            if any(t in user_text for t in ["mudra", "business loan", "small business", "கடன்", "தொழில் கடன்", "मुद्रा", "व्यापार लोन"]):
                if scheme_id == "ind-biz-001":
                    score += 50
                    match_reasons.append("Direct match for Pradhan Mantri MUDRA Yojana")
            if any(t in user_text for t in ["uyegp", "unemployed youth", "diploma holder", "இளைஞர் தொழில்", "बेरोजगार युवा"]):
                if scheme_id == "tn-biz-001":
                    score += 60
                    match_reasons.append("Direct match for Unemployed Youth Business Subsidy (UYEGP)")
            if any(t in user_text for t in ["needs", "first-generation", "first generation entrepreneur", "manufacturing enterprise", "புதிய தொழில்முனைவோர்", "नवीन उद्यमी"]):
                if scheme_id == "tn-biz-002":
                    score += 60
                    match_reasons.append("Direct match for First-Generation Entrepreneur Subsidy (NEEDS)")
            if any(t in user_text for t in ["pmegp", "kvic", "margin money", "35% subsidy", "रोजगार सृजन"]):
                if scheme_id == "ind-biz-003":
                    score += 60
                    match_reasons.append("Direct match for PMEGP Credit-Linked Subsidy")
            if any(t in user_text for t in ["stand up", "standup", "sc/st business", "woman entrepreneur loan", "1 crore"]):
                if scheme_id == "ind-biz-004":
                    score += 60
                    match_reasons.append("Direct match for Stand-Up India SC/ST & Women Enterprise Loan")

            # 7. Education: College / Higher Studies
            if any(t in user_text for t in ["pudhumai penn", "girl student college", "1000 for girl", "புதுமைப் பெண்", "புதும் பெண்", "पुधुमई पेन"]):
                if scheme_id == "tn-edu-001":
                    score += 65
                    match_reasons.append("Direct match for Pudhumai Penn College Girl Stipend")
            if any(t in user_text for t in ["tamil pudhalvan", "boy student college", "1000 for boy", "தமிழ்ப் புதல்வன்", "तमिल पुधलवन"]):
                if scheme_id == "tn-edu-002":
                    score += 65
                    match_reasons.append("Direct match for Tamil Pudhalvan Higher Education Support")
            if any(t in user_text for t in ["csss", "central sector scholarship", "college scholarship", "university scholarship", "கல்லூரி உதவித்தொகை", "कॉलेज छात्रवृत्ति"]):
                if scheme_id == "ind-edu-001":
                    score += 55
                    match_reasons.append("Direct match for Central Sector College Scholarship (CSSS)")
            if any(t in user_text for t in ["nmms", "nmmss", "merit scholarship", "class 8", "class 9", "class 10", "பள்ளி உதவித்தொகை", "एनएमएमएस"]):
                if scheme_id == "ind-edu-002":
                    score += 60
                    match_reasons.append("Direct match for National Means-cum-Merit School Scholarship (NMMSS)")
            if any(t in user_text for t in ["breakfast", "kaalai unavu", "primary school meal", "காலை உணவு", "நாश्தா"]):
                if scheme_id == "tn-edu-003":
                    score += 60
                    match_reasons.append("Direct match for Chief Minister's Breakfast Scheme")

            # 8. Healthcare: Accident Emergency, Doorstep Medicine & Insurance
            if any(t in user_text for t in ["accident", "road accident", "emergency", "48 hours", "nk48", "innuyir", "விபத்து", "நம்மை காக்கும் 48", "सड़क दुर्घटना", "इमरजेंसी"]):
                if scheme_id == "tn-health-002":
                    score += 70
                    match_reasons.append("Direct match for Free Accident Emergency Care (Innuyir Kaappom NK48)")
            if any(t in user_text for t in ["doorstep", "bp", "diabetes", "home medicine", "makkalai thedi", "மருந்து வீடு", "வீட்டிற்கே மருத்துவம்", "घर पर दवा"]):
                if scheme_id == "tn-health-003":
                    score += 65
                    match_reasons.append("Direct match for Doorstep Healthcare Delivery (Makkalai Thedi Maruthuvam)")
            if any(t in user_text for t in ["ayushman", "pmjay", "5 lakh", "500000", "ஆயுஷ்மான்", "आयुष्मान कार्ड"]):
                if scheme_id == "ind-health-001":
                    score += 55
                    match_reasons.append("Direct match for Ayushman Bharat (PM-JAY)")
            if any(t in user_text for t in ["cmchis", "chief minister health", "tn insurance", "முதலமைச்சர் காப்பீடு", "மருத்துவக் காப்பீடு"]):
                if scheme_id == "tn-health-001":
                    score += 55
                    match_reasons.append("Direct match for Chief Minister's Health Insurance (CMCHIS)")

            # 9. Housing & Clean Energy
            if any(t in user_text for t in ["rooftop solar", "solar panel", "free electricity", "surya ghar", "300 units", "சோலார் மின்சாரம்", "இலவச மின்சாரம்", "रूफटॉप सोलर", "सूर्य घर", "मुफ्त बिजली"]):
                if scheme_id == "ind-energy-001":
                    score += 70
                    match_reasons.append("Direct match for PM Surya Ghar Rooftop Solar & Free Electricity")
            if any(t in user_text for t in ["kanavu illam", "hut", "hut free", "concrete house", "3.50 lakh", "கனவு இல்லம்", "குடிசை", "कनावु इल्लम"]):
                if scheme_id == "tn-hou-001":
                    score += 65
                    match_reasons.append("Direct match for Kalaignar Kanavu Illam Concrete House Scheme")
            if any(t in user_text for t in ["pmay", "awas", "housing for all", "pucca house", "ஆவாஸ்", "வீடு கட்ட", "आवास योजना"]):
                if scheme_id == "ind-house-001":
                    score += 55
                    match_reasons.append("Direct match for Pradhan Mantri Awas Yojana (PMAY)")

            # 10. Social Security, Women, Pension & Vulnerable Groups
            if any(t in user_text for t in ["magalir urimai", "kmut", "1000 for woman", "family head", "மகளிர் உரிமை", "உரிமைத் தொகை", "महिला अधिकार"]):
                if scheme_id == "tn-fam-001":
                    score += 65
                    match_reasons.append("Direct match for Kalaignar Magalir Urimai Thogai (KMUT)")
            if any(t in user_text for t in ["widow", "destitute", "husband died", "widow pension", "விதவை", "விதவை ஓய்வூதியம்", "ஆதரவற்ற", "विधवा", "विधवा पेंशन"]):
                if scheme_id == "tn-sec-001":
                    score += 70
                    match_reasons.append("Direct match for Tamil Nadu Destitute Widow Pension Scheme")
            if any(t in user_text for t in ["disability", "disabled", "handicap", "differently abled", "maintenance allowance", "udid", "மாற்றுத்திறனாளி", "ஊனம்", "உதவித்தொகை", "दिव्यांग", "विकलांग", "भरण-पोषण"]):
                if scheme_id == "tn-sec-002":
                    score += 70
                    match_reasons.append("Direct match for Differently Abled Maintenance Allowance")
            if any(t in user_text for t in ["marriage assistance", "gold", "bride", "sovereign", "thirumanam", "தங்கம்", "திருமண உதவி", "பவுன்", "विवाह सहायता", "सोने का सिक्का", "शादी"]):
                if scheme_id == "tn-fam-002":
                    score += 70
                    match_reasons.append("Direct match for Moovalur Ramamirtham Marriage Assistance & 8g Gold Coin")
            if any(t in user_text for t in ["maternity", "pregnant", "pregnancy", "delivery", "nutrition kit", "picme", "மகப்பேறு", "கர்ப்பிணி", "பிரசவம்", "गर्भवती", "मातृत्व", "पोषण"]):
                if scheme_id == "tn-fam-003":
                    score += 70
                    match_reasons.append("Direct match for Dr. Muthulakshmi Reddy Maternity Benefit Scheme")
            if any(t in user_text for t in ["sukanya", "ssy", "girl child savings", "daughter savings", "செல்வ மகள்", "சுகன்யா", "सुकन्या समृद्धि", "बेटी बचत"]):
                if scheme_id == "ind-fam-001":
                    score += 65
                    match_reasons.append("Direct match for Sukanya Samriddhi Yojana (SSY)")
            if any(t in user_text for t in ["atal pension", "apy", "pension after 60", "unorganized pension", "அடல் ஓய்வூதியம்", "அமைப்புசாரா ஓய்வூதியம்", "अटल पेंशन"]):
                if scheme_id == "ind-sec-001":
                    score += 60
                    match_reasons.append("Direct match for Atal Pension Yojana (APY)")
            if any(t in user_text for t in ["shram yogi", "pm-sym", "pmsym", "maandhan", "3000 pension", "ஷ்ரம் யோகி", "श्रम योगी मानधन"]):
                if scheme_id == "ind-sec-002":
                    score += 60
                    match_reasons.append("Direct match for PM Shram Yogi Maandhan (PM-SYM)")

            # Generic token matching fallback
            for word in user_text.split():
                if len(word) >= 4 and (word in scheme_name_lower or word in scheme_name_ta or word in scheme_name_hi):
                    score += 8

            if score > 25:
                matches.append({
                    "scheme": scheme,
                    "relevance_score": score,
                    "match_reasons": match_reasons
                })
                
        matches.sort(key=lambda x: x["relevance_score"], reverse=True)
        return matches


class EligibilityAgent:
    """Agent 3: Evaluates eligibility conditions based on verifiable criteria."""
    
    def evaluate(self, scheme: Dict[str, Any], user_profile: Dict[str, Any]) -> Dict[str, Any]:
        rules = scheme.get("eligibility_rules", {})
        satisfied = []
        failed = []
        unknown = []
        
        if "gender" in rules:
            target_genders = rules["gender"]
            user_gender = user_profile.get("gender")
            if user_gender:
                if user_gender in target_genders:
                    satisfied.append(f"Beneficiary gender ({user_gender}) meets scheme criterion.")
                else:
                    failed.append(f"Scheme is designated exclusively for {', '.join(target_genders)} applicants.")
            else:
                unknown.append(f"Specific gender requirement: {', '.join(target_genders)}.")
                
        state_resident_rule = rules.get("state_resident")
        if state_resident_rule == "All India":
            satisfied.append("Open to eligible citizens across all States and Union Territories of India.")
        elif state_resident_rule == "Tamil Nadu":
            if user_profile.get("state") == "Tamil Nadu":
                satisfied.append("Applicant is a resident of Tamil Nadu.")
            else:
                unknown.append("Requires permanent residency in Tamil Nadu.")

        if "prior_schooling" in rules:
            if user_profile.get("studied_in_govt_school") is True:
                satisfied.append("Studied classes 6-12 in Government Schools.")
            elif user_profile.get("studied_in_govt_school") is False:
                failed.append("Requires completed schooling (classes 6-12) in Government Schools.")
            else:
                unknown.append("Requires 6th-12th standard education in Government Schools.")

        if failed:
            status = "Not Eligible"
            explanation = "One or more mandatory eligibility requirements are not satisfied."
        elif not unknown and satisfied:
            status = "Eligible"
            explanation = "All key verified conditions for this scheme are satisfied."
        elif satisfied and unknown:
            status = "Potentially Eligible"
            explanation = f"You meet key criteria ({len(satisfied)} satisfied), but additional verification is needed for: {', '.join(unknown)}."
        else:
            status = "Insufficient Information"
            explanation = "Additional personal details are needed to confirm eligibility against official guidelines."

        return {
            "status": status,
            "explanation": explanation,
            "satisfied_conditions": satisfied,
            "failed_conditions": failed,
            "unknown_conditions": unknown
        }


class SchemeExplanationAgent:
    """Agent 4: Delivers clean breakdown of benefits, criteria, and documentation."""
    
    def explain(self, scheme: Dict[str, Any], eligibility: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "scheme_id": scheme["id"],
            "jurisdiction": scheme.get("jurisdiction", "State"),
            "state": scheme.get("state", "Tamil Nadu"),
            "title": scheme["name"],
            "title_ta": scheme.get("name_ta", ""),
            "title_hi": scheme.get("name_hi", ""),
            "department": scheme["department"],
            "summary": scheme["description"],
            "summary_ta": scheme.get("description_ta", ""),
            "summary_hi": scheme.get("description_hi", ""),
            "financial_benefits": scheme["benefits"],
            "financial_benefits_ta": scheme.get("benefits_ta", ""),
            "financial_benefits_hi": scheme.get("benefits_hi", ""),
            "official_source": scheme["official_url"],
            "last_verified_on": scheme["last_verified"],
            "required_documents": scheme.get("required_documents", []),
            "key_conditions_summary": scheme.get("eligibility_rules", {}),
            "official_notice": f"SchemeKart AI provides verified guidance. Applications and benefit disbursals are processed directly by authorized {scheme.get('jurisdiction')} government portals."
        }


class ApplicationGuidanceAgent:
    """Agent 5: Outlines application walkthrough with official source links."""
    
    def generate_application_guide(self, scheme: Dict[str, Any]) -> Dict[str, Any]:
        steps = [
            {
                "step": 1,
                "title": "Document Verification",
                "instructions": f"Keep clear digital scans and physical copies ready: {', '.join(scheme.get('required_documents', []))}."
            },
            {
                "step": 2,
                "title": "Aadhaar & DBT Bank Seeding",
                "instructions": "Ensure your bank account is active, linked to Aadhaar, and enabled for Direct Benefit Transfer (DBT) / NPCI mapping."
            },
            {
                "step": 3,
                "title": "Official Portal Registration",
                "instructions": f"Visit the official application channel: {scheme['application_mode']}. Official URL: {scheme['official_url']}."
            },
            {
                "step": 4,
                "title": "Acknowledgement & Follow-up",
                "instructions": "Save your Application Reference Number / Acknowledgement Receipt for tracking and verification."
            }
        ]
        
        return {
            "scheme_id": scheme["id"],
            "official_portal_url": scheme["official_url"],
            "mode": scheme.get("application_mode", "Online / Authorized Portal"),
            "steps": steps,
            "safety_advisory": "Never share your Aadhaar OTP or bank login credentials on unverified third-party platforms. Always verify URLs end in .gov.in or .nic.in."
        }


class SchemeApplicationAssistant:
    """
    Dedicated Chatbot Agent for the Scheme page.
    Assists the citizen through every single step of applying for a specific open scheme,
    answering whatever question is asked about the scheme with clean, detailed briefs.
    """
    
    def respond_to_query(self, scheme_id: str, message: str, chat_history: List[Dict[str, str]], language: str = "en") -> Dict[str, Any]:
        # Lookup scheme
        target_scheme = None
        for s in VERIFIED_SCHEMES:
            if s["id"] == scheme_id or s["name"].lower() in message.lower() or s["id"] in message:
                target_scheme = s
                break
                
        if not target_scheme:
            # Fallback to first scheme
            target_scheme = VERIFIED_SCHEMES[0]

        return scheme_knowledge_engine.generate_detailed_brief(
            scheme=target_scheme,
            query=message,
            chat_history=chat_history,
            language=language
        )


class MultiAgentOrchestrator:
    """Coordinates the 5 agents into a seamless pipeline."""
    
    def __init__(self):
        self.need_agent = NeedUnderstandingAgent()
        self.discovery_agent = SchemeDiscoveryAgent()
        self.eligibility_agent = EligibilityAgent()
        self.explanation_agent = SchemeExplanationAgent()
        self.guidance_agent = ApplicationGuidanceAgent()
        self.assistant_agent = SchemeApplicationAssistant()

    def process_request(self, user_text: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        need_result = self.need_agent.analyze_need(user_text, context)
        
        if need_result["follow_up_needed"]:
            return {
                "status": "needs_clarification",
                "need_analysis": need_result,
                "follow_up": {
                    "question": need_result["follow_up_question"],
                    "options": need_result["follow_up_options"]
                },
                "discovered_schemes": []
            }
            
        matches = self.discovery_agent.discover_schemes(need_result)
        
        results = []
        for match in matches[:6]:
            scheme = match["scheme"]
            eligibility = self.eligibility_agent.evaluate(scheme, need_result["profile_extracted"])
            explanation = self.explanation_agent.explain(scheme, eligibility)
            guidance = self.guidance_agent.generate_application_guide(scheme)
            
            results.append({
                "scheme_id": scheme["id"],
                "jurisdiction": scheme.get("jurisdiction", "State"),
                "relevance_score": match["relevance_score"],
                "match_reasons": match["match_reasons"],
                "details": explanation,
                "eligibility": eligibility,
                "application_guide": guidance
            })
            
        return {
            "status": "completed",
            "need_analysis": need_result,
            "follow_up": None,
            "discovered_schemes": results,
            "total_matches": len(results)
        }
        
    def chat_scheme_guidance(self, scheme_id: str, message: str, chat_history: List[Dict[str, str]], language: str = "en") -> Dict[str, Any]:
        return self.assistant_agent.respond_to_query(scheme_id, message, chat_history, language)
