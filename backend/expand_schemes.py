# -*- coding: utf-8 -*-
"""
Expands SchemeKart AI verified schemes database with comprehensive Central (Government of India)
and State welfare schemes across all ministries and domains.
"""

from typing import List, Dict, Any

NEW_ALL_INDIA_SCHEMES: List[Dict[str, Any]] = [
    # -------------------------------------------------------------------------
    # FINANCIAL INCLUSION & SOCIAL INSURANCE
    # -------------------------------------------------------------------------
    {
        "id": "ind-fin-001",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Jan Dhan Yojana (PMJDY)",
        "name_ta": "பிரதம மந்திரி ஜன் தன் திட்டம் (PMJDY)",
        "name_hi": "प्रधानमंत्री जन धन योजना (पीएमजेडीवाई)",
        "category": "family_welfare",
        "department": "Department of Financial Services, Ministry of Finance, Government of India",
        "description": "National Mission for Financial Inclusion to ensure access to financial services, namely, basic savings & deposit accounts, remittance, credit, insurance, pension in an affordable manner.",
        "description_ta": "அனைத்து இந்திய குடிமக்களுக்கும் ஜீரோ பேலன்ஸ் வங்கி கணக்கு, இலவச ரூபே டெபிட் கார்டு மற்றும் ₹2 லட்சம் விபத்து காப்பீடு வழங்கும் தேசிய நிதி உள்ளடக்கல் திட்டம்.",
        "description_hi": "प्रत्येक परिवार के लिए बैंकिंग सेवाओं तक सार्वभौमिक पहुंच सुनिश्चित करने हेतु शून्य शेष बचत बैंक खाता, मुफ्त रूपे डेबिट कार्ड और ₹2 लाख तक दुर्घटना बीमा कवर प्रदान करने वाला राष्ट्रीय मिशन।",
        "benefits": "Zero minimum balance requirement, free RuPay debit card with ₹2,00,000 accidental insurance cover, and overdraft facility up to ₹10,000 for eligible account holders.",
        "benefits_ta": "குறைந்தபட்ச இருப்பு தேவையில்லை, ₹2,00,000 விபத்து காப்பீட்டுடன் கூடிய இலவச ரூபே கார்டு, மற்றும் ₹10,000 வரை ஓவர் டிராஃப்ட் (OD) வசதி.",
        "benefits_hi": "शून्य न्यूनतम शेष राशि, ₹2,00,000 दुर्घटना बीमा कवर वाला निःशुल्क रूपे डेबिट कार्ड और पात्र खाताधारकों को ₹10,000 तक ओवरड्राफ्ट सुविधा।",
        "official_url": "https://pmjdy.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "citizenship": "Indian Citizen",
            "age": "10 years and above",
            "account_status": "No existing bank account at the time of opening"
        },
        "required_documents": [
            "Aadhaar Card",
            "Voter ID / Driving License / PAN Card / NREGA Job Card (if Aadhaar not available)",
            "Passport-sized photograph"
        ],
        "application_mode": "Offline at any Commercial Bank Branch, Regional Rural Bank (RRB), or Bank Mitra (CSC)"
    },
    {
        "id": "ind-sec-003",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)",
        "name_ta": "பிரதம மந்திரி ஜீவன் ஜோதி பீமா திட்டம் (PMJJBY)",
        "name_hi": "प्रधानमंत्री जीवन ज्योति बीमा योजना (पीएमजेजेबीवाई)",
        "category": "family_welfare",
        "department": "Ministry of Finance, Government of India",
        "description": "One-year renewable life insurance scheme offering ₹2 Lakh coverage for death due to any reason, at an affordable annual premium of ₹436.",
        "description_ta": "ஆண்டுக்கு வெறும் ₹436 பிரீமியத்தில் எந்தக் காரணத்தினால் ஏற்படும் மரணத்திற்கும் ₹2,00,000 ஆயுள் காப்பீட்டு நிதி வழங்கும் மத்திய அரசு திட்டம்.",
        "description_hi": "मात्र ₹436 के वार्षिक प्रीमियम पर किसी भी कारण से मृत्यु होने पर नामांकित व्यक्ति को ₹2 लाख का जीवन बीमा कवर प्रदान करने वाली केंद्र सरकार की योजना।",
        "benefits": "₹2,00,000 paid to the nominee upon the insured member's death due to any cause.",
        "benefits_ta": "எந்தக் காரணத்தினால் மரணம் நேரிட்டாலும் நாமினிக்கு ₹2,00,000 இழப்பீடு தொகை வழங்கப்படுகிறது.",
        "benefits_hi": "किसी भी कारण से बीमित सदस्य की मृत्यु होने पर नॉमिनी को ₹2,00,000 की वित्तीय सहायता।",
        "official_url": "https://jansuraksha.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "18 to 50 years",
            "bank_account": "Individual savings bank account with auto-debit consent",
            "aadhaar_link": "Aadhaar primary KYC for the bank account"
        },
        "required_documents": [
            "Aadhaar Card",
            "Bank Passbook / Savings Account details",
            "Auto-debit mandate consent form",
            "Nominee details with Aadhaar"
        ],
        "application_mode": "Online net banking or offline consent form at your savings bank branch"
    },
    {
        "id": "ind-sec-004",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Suraksha Bima Yojana (PMSBY)",
        "name_ta": "பிரதம மந்திரி சுரக்ஷா பீமா திட்டம் (PMSBY)",
        "name_hi": "प्रधानमंत्री सुरक्षा बीमा योजना (पीएमएसबीवाई)",
        "category": "family_welfare",
        "department": "Ministry of Finance, Government of India",
        "description": "Most affordable accident insurance scheme providing ₹2 Lakh cover for accidental death or permanent total disability for an annual premium of just ₹20.",
        "description_ta": "ஆண்டுக்கு வெறும் ₹20 பிரீமியத்தில் விபத்து மரணம் அல்லது முழு ஊனத்திற்கு ₹2 லட்சம் இழப்பீடு வழங்கும் விபத்து காப்பீட்டு திட்டம்.",
        "description_hi": "मात्र ₹20 प्रति वर्ष के प्रीमियम पर दुर्घटना में मृत्यु या पूर्ण स्थायी विकलांगता पर ₹2 लाख तथा आंशिक विकलांगता पर ₹1 लाख का दुर्घटना बीमा कवर।",
        "benefits": "₹2,00,000 for accidental death or total permanent disability; ₹1,00,000 for permanent partial disability.",
        "benefits_ta": "விபத்து மரணம் அல்லது முழு ஊனத்திற்கு ₹2,00,000; பகுதி ஊனத்திற்கு ₹1,00,000 காப்பீடு தொகை.",
        "benefits_hi": "दुर्घटना में मृत्यु/पूर्ण विकलांगता पर ₹2 लाख; आंशिक स्थायी विकलांगता पर ₹1 लाख।",
        "official_url": "https://jansuraksha.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "18 to 70 years",
            "bank_account": "Savings bank account with auto-debit facility enabled"
        },
        "required_documents": [
            "Aadhaar Card",
            "Bank Savings Account details",
            "Nominee details and KYC"
        ],
        "application_mode": "Through net banking, mobile banking app, or bank branch submission"
    },
    {
        "id": "ind-fam-005",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Mahila Samman Savings Certificate (MSSC)",
        "name_ta": "மகிளா சம்மான் சேமிப்புச் சான்றிதழ் (MSSC)",
        "name_hi": "महिला सम्मान बचत प्रमाण पत्र (एमएसएससी)",
        "category": "family_welfare",
        "department": "Department of Economic Affairs, Ministry of Finance, Government of India",
        "description": "Small savings scheme exclusively for women and girl children offering an attractive guaranteed interest rate of 7.5% per annum for a 2-year tenure.",
        "description_ta": "பெண்கள் மற்றும் பெண் குழந்தைகளுக்காக 7.5% உத்தரவாத வட்டி விகிதத்தில் 2 ஆண்டு சிறுசேமிப்பு திட்டம்.",
        "description_hi": "महिलाओं एवं बालिकाओं के वित्तीय सशक्तिकरण हेतु 7.5% की उच्च निश्चित ब्याज दर के साथ 2 वर्ष की अवधि वाली विशेष लघु बचत योजना।",
        "benefits": "Fixed 7.5% compound interest compounded quarterly, partial withdrawal allowed up to 40% of eligible balance after 1 year.",
        "benefits_ta": "ஆண்டுக்கு 7.5% கூட்டு வட்டி, ஒரு வருடத்திற்குப் பிறகு 40% வரை பணத்தை எடுத்துக்கொள்ளும் வசதி.",
        "benefits_hi": "7.5% वार्षिक निश्चित त्रैमासिक चक्रवृद्धि ब्याज, एक वर्ष बाद 40% तक आंशिक निकासी की सुविधा।",
        "official_url": "https://www.indiapost.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "gender": "Female (Women or minor girl opened by guardian)",
            "deposit_limit": "Minimum ₹1,000 up to Maximum ₹2,00,000",
            "tenure": "2 years"
        },
        "required_documents": [
            "Aadhaar Card of the applicant/guardian",
            "PAN Card",
            "Passport photograph",
            "Birth certificate (in case of minor girl child)"
        ],
        "application_mode": "All Department of Posts (Post Offices) and designated Authorized Public/Private Banks"
    },

    # -------------------------------------------------------------------------
    # FOOD SECURITY & PUBLIC DISTRIBUTION
    # -------------------------------------------------------------------------
    {
        "id": "ind-food-001",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Garib Kalyan Anna Yojana (PMGKAY)",
        "name_ta": "பிரதம மந்திரி கரிப் கல்யாண் அன்ன யோஜனா (PMGKAY)",
        "name_hi": "प्रधानमंत्री गरीब कल्याण अन्न योजना (पीएमजीकेएवाई)",
        "category": "family_welfare",
        "department": "Department of Food and Public Distribution, Ministry of Consumer Affairs, Government of India",
        "description": "World's largest food security scheme providing 5 kg free food grains per person per month to over 81.35 crore Antyodaya and Priority Household beneficiaries.",
        "description_ta": "81 கோடிக்கும் அதிகமான ஏழை மற்றும் முன்னுரிமை குடும்ப அட்டைதாரர்களுக்கு நபர் ஒருவருக்கு மாதம் 5 கிலோ இலவச உணவு தானியங்கள் வழங்கும் தேசிய உணவு பாதுகாப்பு திட்டம்.",
        "description_hi": "राष्ट्रीय खाद्य सुरक्षा अधिनियम (NFSA) के तहत 81.35 करोड़ से अधिक गरीबों को प्रति व्यक्ति प्रति माह 5 किलोग्राम मुफ्त खाद्यान्न (चावल/गेहूं) प्रदान करने वाली योजना।",
        "benefits": "5 kg free food grains (rice/wheat/coarse grains) per person per month for Priority Households (PHH), and 35 kg per family per month for Antyodaya Anna Yojana (AAY) families.",
        "benefits_ta": "முன்னுரிமை குடும்ப அட்டைதாரர்களுக்கு நபர் ஒருவருக்கு மாதம் 5 கிலோ இலவச அரிசி/கோதுமை; அந்தியோதயா குடும்பங்களுக்கு மாதம் 35 கிலோ இலவச தானியங்கள்.",
        "benefits_hi": "प्राथमिकता वाले परिवारों को प्रति व्यक्ति 5 किलोग्राम तथा अंत्योदय परिवारों को प्रति परिवार 35 किलोग्राम मुफ्त खाद्यान्न हर महीने।",
        "official_url": "https://dfpd.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "ration_card": "Valid PHH (Priority Household) or AAY (Antyodaya Anna Yojana) Ration Card holder under NFSA",
            "biometric": "Aadhaar e-KYC biometric authenticated at Fair Price Shop (FPS)"
        },
        "required_documents": [
            "Ration Card / Smart Card",
            "Aadhaar Card linked to Ration Card members",
            "Biometric fingerprint / iris / OTP authentication at Fair Price Shop"
        ],
        "application_mode": "Automatic entitlement at any Fair Price Shop across India via e-PoS device"
    },
    {
        "id": "ind-food-002",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "One Nation One Ration Card (ONORC)",
        "name_ta": "ஒரே நாடு ஒரே குடும்ப அட்டை திட்டம் (ONORC)",
        "name_hi": "एक राष्ट्र एक राशन कार्ड योजना (ओएनओआरसी)",
        "category": "family_welfare",
        "department": "Department of Food & Public Distribution, Government of India",
        "description": "Nationwide ration portability scheme enabling migrant workers and beneficiaries to access their subsidized or free food grains from any Fair Price Shop in India using biometric e-PoS.",
        "description_ta": "புலம்பெயர்ந்த தொழிலாளர்கள் மற்றும் குடிமக்கள் இந்தியாவிலுள்ள எந்தவொரு ரேஷன் கடையிலும் தங்களது ரேஷன் பொருட்களை பயோமெட்ரிக் மூலம் பெற்றுக்கொள்ளும் போர்ட்டபிலிட்டி திட்டம்.",
        "description_hi": "प्रवासी श्रमिकों एवं नागरिकों को देश के किसी भी राज्य/जिले की उचित मूल्य दुकान (FPS) से बायोमेट्रिक प्रमाणीकरण द्वारा अपना राशन प्राप्त करने की अंतर-राज्यीय सुविधा।",
        "benefits": "Complete inter-state and intra-state portability of food grains entitlement across all 36 States and Union Territories without changing the existing ration card.",
        "benefits_ta": "குடும்ப அட்டை மாற்றாமலேயே இந்தியாவின் 36 மாநிலங்கள் மற்றும் யூனியன் பிரதேசங்களில் உள்ள எந்த நியாயவிலைக் கடையிலும் பொருட்கள் பெறலாம்.",
        "benefits_hi": "राशन कार्ड बदले बिना पूरे देश में कहीं भी राशन प्राप्त करने की पूर्ण सुविधा।",
        "official_url": "https://nfsa.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "beneficiary": "Any NFSA Ration Card holder with Aadhaar seeded family members"
        },
        "required_documents": [
            "National NFSA Ration Card number / Smart Card",
            "Aadhaar Card of the family member collecting grains"
        ],
        "application_mode": "Walk into any Fair Price Shop equipped with e-PoS in any State and authenticate via fingerprint/iris"
    },
    {
        "id": "ind-food-003",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Antyodaya Anna Yojana (AAY)",
        "name_ta": "அந்தியோதயா அன்ன யோஜனா திட்டம் (AAY)",
        "name_hi": "अंत्योदय अन्न योजना (एएवाई)",
        "category": "family_welfare",
        "department": "Department of Food & Public Distribution, Ministry of Consumer Affairs, Government of India",
        "description": "Targeted welfare scheme catering to the poorest of the poor households, ensuring 35 kg of food grains per month per family completely free under the expanded PMGKAY mandate.",
        "description_ta": "மிகவும் பின்தங்கிய ஏழைக் குடும்பங்களுக்கு மாதம் 35 கிலோ உணவு தானியங்களை இலவசமாக வழங்கும் திட்டம்.",
        "description_hi": "अति निर्धन परिवारों को अत्यधिक रियायती/मुफ्त दरों पर प्रति माह प्रति परिवार 35 किलोग्राम खाद्यान्न उपलब्ध कराने वाली योजना।",
        "benefits": "Guaranteed 35 kg of food grains per family per month free of cost.",
        "benefits_ta": "குடும்பத்திற்கு மாதம் 35 கிலோ உணவு தானியங்கள் இலவசமாக விநியோகம்.",
        "benefits_hi": "प्रति परिवार प्रति माह 35 किलो खाद्यान्न पूर्णतः निःशुल्क।",
        "official_url": "https://dfpd.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "income": "Poorest families identified by State Rural/Urban Civil Supplies Department",
            "priority": "Landless agricultural laborers, marginal farmers, rural artisans, widows, terminally ill persons, destitute elders"
        },
        "required_documents": [
            "AAY Ration Card (Yellow/Special Card)",
            "Aadhaar Card of all family members",
            "Income certificate / BPL certificate from competent revenue authority"
        ],
        "application_mode": "Offline application through Taluk Civil Supplies Office / Gram Panchayat Village Administration"
    },

    # -------------------------------------------------------------------------
    # EMPLOYMENT, LIVELIHOOD & SKILL MISSIONS
    # -------------------------------------------------------------------------
    {
        "id": "ind-emp-001",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA)",
        "name_ta": "மகாத்மா காந்தி தேசிய ஊரக வேலை உறுதித் திட்டம் (MGNREGA - 100 நாள் வேலை)",
        "name_hi": "महात्मा गांधी राष्ट्रीय ग्रामीण रोजगार गारंटी अधिनियम (मनरेगा)",
        "category": "business",
        "department": "Ministry of Rural Development, Government of India",
        "description": "Legal guarantee providing at least 100 days of unskilled manual wage employment in every financial year to every rural household whose adult members volunteer to do unskilled manual work.",
        "description_ta": "கிராமப்புற குடும்பங்களில் வயது வந்த நபர்களுக்கு நிதியாண்டில் குறைந்தபட்சம் 100 நாட்கள் ஊதியத்துடன் கூடிய உடலுழைப்பு வேலை வாய்ப்பை உத்தரவாதம் செய்யும் சட்டம்.",
        "description_hi": "ग्रामीण परिवारों के वयस्क सदस्यों को प्रत्येक वित्तीय वर्ष में कम से कम 100 दिनों के अकुशल श्रम कार्य और प्रत्यक्ष बैंक खाते में न्यूनतम दैनिक मजदूरी की कानूनी गारंटी।",
        "benefits": "Statutory guaranteed employment within 15 days of demand; statutory daily wage credited directly to bank account via DBT; unemployment allowance if work is not provided within 15 days.",
        "benefits_ta": "15 நாட்களுக்குள் வேலை வாய்ப்பு, வங்கிக் கணக்கில் நேரடி தினசரி கூலி மற்றும் வேலை வழங்காவிட்டால் வேலையின்மை உதவித்தொகை.",
        "benefits_hi": "मांग करने के 15 दिनों के भीतर काम की गारंटी, डीबीटी से दैनिक मजदूरी और काम न मिलने पर बेरोजगारी भत्ता।",
        "official_url": "https://nrega.nic.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "residence": "Rural area resident",
            "age": "18 years and above",
            "willingness": "Willing to do unskilled manual labour"
        },
        "required_documents": [
            "Aadhaar Card",
            "Passport photograph of adult members",
            "Bank / Post Office account passbook seeded with Aadhaar",
            "Proof of residence in Gram Panchayat"
        ],
        "application_mode": "Apply for Job Card at local Gram Panchayat Office or Common Service Centre (CSC)"
    },
    {
        "id": "ind-emp-002",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Deendayal Antyodaya Yojana - National Rural Livelihoods Mission (DAY-NRLM)",
        "name_ta": "தீன்தயாள் அந்தியோதயா யோஜனா - தேசிய ஊரக வாழ்வாதார இயக்கம் (NRLM - மகளிர் சுயஉதவிக்குழுக்கள்)",
        "name_hi": "दीनदयाल अंत्योदय योजना - राष्ट्रीय ग्रामीण आजीविका मिशन (डीएवाई-एनआरएलएम)",
        "category": "business",
        "department": "Ministry of Rural Development, Government of India",
        "description": "Poverty alleviation initiative mobilizing rural women into Self Help Groups (SHGs) and federations, providing revolving funds, community investment support, and collateral-free bank credit up to ₹20 Lakh.",
        "description_ta": "கிராமப்புற பெண்களை சுயஉதவிக் குழுக்களாக ஒருங்கிணைத்து, சுழல் நிதி, சமூக முதலீட்டு நிதி மற்றும் ₹20 லட்சம் வரை பிணையில்லா குறைந்த வட்டி கடன் வழங்கும் வாழ்வாதார இயக்கம்.",
        "description_hi": "ग्रामीण निर्धन महिलाओं को स्वयं सहायता समूहों (SHG) में संगठित कर आजीविका संवर्धन, रिवाल्विंग फंड और ₹20 लाख तक संपार्श्विक-मुक्त (बिना गारंटी) ऋण सहायता।",
        "benefits": "Revolving Fund of ₹15,000, Community Investment Fund (CIF), interest subvention on bank loans up to ₹3 Lakh at 7% p.a., and collateral-free bank loans up to ₹20 Lakh for SHGs.",
        "benefits_ta": "சுயஉதவி குழுக்களுக்கு ₹15,000 சுழல் நிதி, 7% வட்டி மானியம், மற்றும் ₹20 லட்சம் வரை பிணையற்ற வங்கி கடனுதவி.",
        "benefits_hi": "एसएचजी के लिए ₹15,000 रिवाल्विंग फंड, ₹3 लाख तक के ऋण पर ब्याज अनुदान (7% दर) और ₹20 लाख तक संपार्श्विक-मुक्त ऋण।",
        "official_url": "https://aajeevika.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "membership": "Member of a registered Women Self Help Group (SHG) in rural village",
            "panchasutra": "SHG practicing Panchasutra (Regular meetings, savings, inter-loaning, timely repayment, record keeping)"
        },
        "required_documents": [
            "Aadhaar Card of members",
            "SHG Resolution Book / Minutes",
            "SHG Bank Account Passbook",
            "Grading Certificate from Village Poverty Reduction Committee (VPRC) / Block Mission Management Unit"
        ],
        "application_mode": "Through local Gram Panchayat, Panchayat Level Federation (PLF), or Block Development Office (BDO)"
    },
    {
        "id": "ind-emp-003",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY 4.0)",
        "name_ta": "பிரதம மந்திரி கௌஷல் விகாஸ் திட்டம் (PMKVY 4.0 - திறன் மேம்பாட்டு பயிற்சி)",
        "name_hi": "प्रधानमंत्री कौशल विकास योजना (पीएमकेवीवाई 4.0)",
        "category": "business",
        "department": "Ministry of Skill Development and Entrepreneurship (MSDE), Government of India",
        "description": "Flagship skill certification scheme offering free industry-aligned technical skill training, assessment, National Skill Qualification Framework (NSQF) certification, and placement assistance for Indian youth.",
        "description_ta": "இளைஞர்களுக்கு இலவச நவீன தொழில்நுட்ப திறன் பயிற்சி, அரசு சான்றிதழ் மற்றும் வேலைவாய்ப்பு வழிகாட்டுதல் வழங்கும் திட்டம்.",
        "description_hi": "भारतीय युवाओं को उद्योग-उन्मुख कौशल प्रशिक्षण, निःशुल्क एनएसक्यूएफ प्रमाणन, मौद्रिक प्रोत्साहन और रोजगार के अवसर उपलब्ध कराने वाला कौशल मिशन।",
        "benefits": "100% free training courses across 40+ sectors, government recognized NSQF skill certificate, placement support, and monetary reward up to ₹8,000 upon successful completion.",
        "benefits_ta": "முழுமையான இலவச திறன் பயிற்சி, மத்திய அரசு சான்றிதழ், உதவித்தொகை மற்றும் வேலைவாய்ப்பு ஏற்பாடுகள்.",
        "benefits_hi": "निःशुल्क तकनीकी प्रशिक्षण, राष्ट्रीय प्रमाण पत्र, यात्रा व भोजन भत्ता और रोजगार प्लेसमेंट सहायता।",
        "official_url": "https://www.pmkvyofficial.org/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "15 to 45 years",
            "education": "School/College dropouts, unemployed youth, or individuals seeking upskilling/reskilling"
        },
        "required_documents": [
            "Aadhaar Card",
            "Educational qualification certificates",
            "Bank account passbook seeded with Aadhaar",
            "Passport photograph"
        ],
        "application_mode": "Online enrolment at Skill India Digital Hub (skillindiadigital.gov.in) or nearest Pradhan Mantri Kaushal Kendra (PMKK)"
    },
    {
        "id": "ind-emp-004",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "National Apprenticeship Promotion Scheme (NAPS)",
        "name_ta": "தேசிய தொழிற்பழகுநர் ஊக்குவிப்புத் திட்டம் (NAPS - பயிற்சி மற்றும் உதவித்தொகை)",
        "name_hi": "राष्ट्रीय शिक्षुता संवर्धन योजना (एनएपीएस)",
        "category": "business",
        "department": "Ministry of Skill Development & Entrepreneurship, Government of India",
        "description": "Promotes apprenticeship training in industries by directly reimbursing 25% of prescribed stipend up to ₹1,500 per month per apprentice directly into the candidate's bank account via DBT.",
        "description_ta": "தொழிற்சாலைகளில் நேரடி தொழிற்பயிற்சி பெற்று மாதம் ₹1,500 வரை அரசு உதவித்தொகை மற்றும் நிறுவன சம்பளம் பெறும் திட்டம்.",
        "description_hi": "उद्योगों में युवाओं को अप्रेंटिसशिप प्रशिक्षण तथा केंद्र सरकार द्वारा निर्धारित वजीफे का 25% (अधिकतम ₹1,500 प्रति माह) सीधे बैंक खाते में प्रदान करने की योजना।",
        "benefits": "Monthly stipend during apprenticeship, industry on-the-job training, and National Apprenticeship Certificate (NAC).",
        "benefits_ta": "மாதாந்திர உதவித்தொகை, நேரடி தொழிற்சாலை பயிற்சி மற்றும் மத்திய அரசு தொழிற்பழகுநர் சான்றிதழ்.",
        "benefits_hi": "मासिक वजीफा (स्टाइपेंड), ऑन-द-जॉब ट्रेनिंग और नेशनल अप्रेंटिसशिप सर्टिफिकेट।",
        "official_url": "https://www.apprenticeshipindia.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "Minimum 14 years (18 years for hazardous industries)",
            "education": "Passed 5th, 8th, 10th, 12th, ITI, Diploma, or Graduate depending on trade"
        },
        "required_documents": [
            "Aadhaar Card",
            "Educational marksheet / ITI Certificate",
            "Bank passbook copy with IFSC",
            "Passport photo"
        ],
        "application_mode": "Online registration at apprenticeshipindia.gov.in"
    },

    # -------------------------------------------------------------------------
    # ENERGY, SANITATION & CLEAN INFRASTRUCTURE
    # -------------------------------------------------------------------------
    {
        "id": "ind-energy-002",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Ujjwala Yojana (PMUY - Ujjwala 2.0)",
        "name_ta": "பிரதம மந்திரி உஜ்வாலா திட்டம் 2.0 (இலவச எல்பிஜி கேஸ் இணைப்பு)",
        "name_hi": "प्रधानमंत्री उज्ज्वला योजना 2.0 (पीएमयूवाई)",
        "category": "housing",
        "department": "Ministry of Petroleum and Natural Gas, Government of India",
        "description": "Provides deposit-free LPG gas connections to adult women from poor and underprivileged households, along with a free first cylinder, free hotplate stove, and targeted subsidy of ₹300 per refill.",
        "description_ta": "ஏழை குடும்பங்களைச் சேர்ந்த பெண்களுக்கு வைப்புத்தொகையற்ற இலவச சமையல் எரிவாயு (LPG) இணைப்பு, இலவச முதல் சிலிண்டர் மற்றும் அடுப்பு வழங்கும் திட்டம்.",
        "description_hi": "निर्धन परिवारों की वयस्क महिलाओं को बिना किसी अग्रिम सुरक्षा राशि के मुफ्त एलपीजी गैस कनेक्शन, पहला भरा हुआ गैस सिलेंडर, चूल्हा और ₹300 प्रति सिलेंडर सब्सिडी।",
        "benefits": "Free LPG connection with ₹1,600 financial support, free first refill cylinder, free gas stove, and ongoing direct targeted subsidy of ₹300 per 14.2 kg domestic refill.",
        "benefits_ta": "முற்றிலும் இலவச எல்பிஜி இணைப்பு, முதல் சிலிண்டர் மற்றும் அடுப்பு இலவசம், சிலிண்டர் ரீஃபில்லுக்கு ₹300 நேரடி வங்கி மானியம்.",
        "benefits_hi": "निःशुल्क गैस कनेक्शन, पहला सिलेंडर व चूल्हा मुफ्त, तथा प्रत्येक रिफिल पर ₹300 की लक्षित सब्सिडी।",
        "official_url": "https://www.pmuy.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "applicant": "Adult woman (aged 18+) from BPL / SC / ST / PMAY / AAY / Most Backward / Forest dweller / Island household",
            "existing_connection": "No existing LPG connection in the same household"
        },
        "required_documents": [
            "Aadhaar Card of the adult woman applicant",
            "Ration Card / proof of family composition",
            "Aadhaar of all adult family members residing together",
            "Bank Account Passbook (Aadhaar linked)",
            "Self-declaration / proof of address"
        ],
        "application_mode": "Online application at pmuy.gov.in or submission at nearest Indane / Bharatgas / HP Gas distributor"
    },
    {
        "id": "ind-infra-001",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Jal Jeevan Mission (Har Ghar Jal)",
        "name_ta": "ஜல் ஜீவன் இயக்கம் (ஹர் கர் ஜல் - வீட்டு குடிநீர் குழாய் இணைப்பு)",
        "name_hi": "जल जीवन मिशन (हर घर जल)",
        "category": "housing",
        "department": "Department of Drinking Water and Sanitation, Ministry of Jal Shakti, Government of India",
        "description": "National flagship program dedicated to providing every rural household in India with a Functional Household Tap Connection (FHTC) delivering 55 litres of potable drinking water per capita per day.",
        "description_ta": "இந்தியாவின் அனைத்து ஊரக வீடுகளுக்கும் நாள் ஒன்றுக்கு நபர் ஒருவருக்கு 55 லிட்டர் பாதுகாப்பான குடிநீரை வழங்கும் குழாய் இணைப்பு திட்டம்.",
        "description_hi": "देश के प्रत्येक ग्रामीण परिवार को नल से शुद्ध पेयजल की आपूर्ति (55 लीटर प्रति व्यक्ति प्रतिदिन) सुनिश्चित करने वाला राष्ट्रीय मिशन।",
        "benefits": "Free household tap water connection delivering treated, clean potable water on a regular basis directly at home.",
        "benefits_ta": "வீட்டிற்கே பாதுகாக்கப்பட்ட குடிநீர் வழங்கும் இலவச குடிநீர் குழாய் இணைப்பு.",
        "benefits_hi": "प्रत्येक ग्रामीण घर में नियमित शुद्ध पेयजल हेतु क्रियाशील नल कनेक्शन।",
        "official_url": "https://jaljeevanmission.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "residence": "Any rural household lacking a functional tap water connection"
        },
        "required_documents": [
            "Aadhaar Card",
            "Proof of residence / Village House Tax receipt",
            "Gram Panchayat verification"
        ],
        "application_mode": "Implemented village-wide by Gram Panchayat / Village Water & Sanitation Committee (VWSC)"
    },
    {
        "id": "ind-infra-002",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Swachh Bharat Mission - Gramin (SBM-G Phase II)",
        "name_ta": "தூய்மை இந்தியா இயக்கம் - ஊரகம் (தனிநபர் கழிப்பறை மானியத் திட்டம்)",
        "name_hi": "स्वच्छ भारत मिशन - ग्रामीण (एसबीएम-जी)",
        "category": "housing",
        "department": "Ministry of Jal Shakti, Government of India",
        "description": "Provides financial incentive of ₹12,000 for the construction of Individual Household Latrines (IHHL) for eligible rural households to sustain Open Defecation Free (ODF Plus) status.",
        "description_ta": "கிராமப்புற வீடுகளில் தனிநபர் கழிப்பறை கட்டுவதற்கு ₹12,000 நேரடி அரசு மானியம் வழங்கும் திட்டம்.",
        "description_hi": "खुले में शौच से मुक्ति (ओडीएफ प्लस) बनाए रखने हेतु पात्र ग्रामीण परिवारों को व्यक्तिगत घरेलू शौचालय (IHHL) निर्माण के लिए ₹12,000 की वित्तीय सहायता।",
        "benefits": "₹12,000 direct cash incentive paid via DBT in installments upon photographic geotagged verification of latrine construction.",
        "benefits_ta": "கழிப்பறை கட்டுவதற்கு ₹12,000 நேரடி வங்கி மானிய உதவி.",
        "benefits_hi": "व्यक्तिगत शौचालय निर्माण के लिए ₹12,000 की प्रोत्साहन राशि डीबीटी द्वारा।",
        "official_url": "https://sbm.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "residence": "Rural households without an existing toilet facility",
            "category": "BPL, SC, ST, Small & Marginal farmers, Landless laborers, Women-headed households"
        },
        "required_documents": [
            "Aadhaar Card",
            "Bank Passbook copy with clear IFSC",
            "Ration Card",
            "Photograph of the applicant in front of the constructed toilet with geotag"
        ],
        "application_mode": "Online self-registration at sbm.gov.in or application via Village Panchayat Secretary / BDO"
    },

    # -------------------------------------------------------------------------
    # HEALTHCARE, MATERNITY & MEDICAL SECURITY
    # -------------------------------------------------------------------------
    {
        "id": "ind-health-002",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Matru Vandana Yojana (PMMVY 2.0)",
        "name_ta": "பிரதம மந்திரி மாத்ரு வந்தனா திட்டம் (PMMVY - கர்ப்பிணி பெண்கள் நிதியுதவி)",
        "name_hi": "प्रधानमंत्री मातृ वंदना योजना (पीएमएमवीवाई 2.0)",
        "category": "healthcare",
        "department": "Ministry of Women and Child Development, Government of India",
        "description": "Direct maternity cash benefit scheme providing ₹5,000 for the first child and ₹6,000 for the second child (if girl child) to pregnant women and lactating mothers for health and nutrition.",
        "description_ta": "கர்ப்பிணிப் பெண்களுக்கு ஊட்டச்சத்து மற்றும் சுகாதார மேம்பாட்டிற்காக ₹5,000 (மற்றும் பெண் குழந்தையாக இருந்தால் ₹6,000) நேரடி வங்கி மானியம் வழங்கும் தாய்மை நலத்திட்டம்.",
        "description_hi": "गर्भवती महिलाओं और स्तनपान कराने वाली माताओं को बेहतर पोषण एवं स्वास्थ्य जांच हेतु पहले बच्चे पर ₹5,000 और दूसरी कन्या संतान पर ₹6,000 की नकद वित्तीय सहायता।",
        "benefits": "₹5,000 in two installments for the first live birth, and ₹6,000 in a single installment for the second live birth if the newborn is a girl child.",
        "benefits_ta": "முதல் பிரசவத்திற்கு ₹5,000 மற்றும் இரண்டாவது குழந்தை பெண் குழந்தையாகப் பிறந்தால் ₹6,000 நேரடி வங்கிப் பரிமாற்றம்.",
        "benefits_hi": "प्रथम जीवित शिशु पर ₹5,000 (दो किस्तों में) तथा दूसरी संतान बालिका होने पर ₹6,000 की एकमुश्त सहायता।",
        "official_url": "https://pmmvy.wcd.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "applicant": "Pregnant Women and Lactating Mothers (PW&LM) aged 19 years and above",
            "exclusions": "Women in regular employment with Central/State Govt or PSUs receiving similar paid benefits"
        },
        "required_documents": [
            "Mother-Child Protection (MCP / RCH) Card with ANC registration details",
            "Aadhaar Card of the pregnant woman and husband",
            "Aadhaar-seeded bank account passbook",
            "Child Birth Certificate (for 2nd installment and 2nd girl child)"
        ],
        "application_mode": "Online at pmmvy.wcd.gov.in or through local Anganwadi Centre (AWC) / Primary Health Centre (PHC)"
    },
    {
        "id": "ind-health-003",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Janani Suraksha Yojana (JSY)",
        "name_ta": "ஜனனி சுரக்ஷா திட்டம் (JSY - அரசு மருத்துவமனை பிரசவ நிதியுதவி)",
        "name_hi": "जननी सुरक्षा योजना (जेएसवाई)",
        "category": "healthcare",
        "department": "Ministry of Health and Family Welfare, Government of India",
        "description": "Safe motherhood intervention under National Health Mission promoting institutional delivery among poor pregnant women with cash assistance up to ₹1,400 in rural areas and ₹1,000 in urban areas.",
        "description_ta": "தாய்-சேய் மரண விகிதத்தைக் குறைக்க அரசு மருத்துவமனைகளில் பிரசவம் பார்க்கும் பெண்களுக்கு ஊக்கத்தொகை வழங்கும் திட்டம்.",
        "description_hi": "संस्थागत प्रसव को बढ़ावा देकर मातृ एवं शिशु मृत्यु दर को कम करने हेतु ग्रामीण क्षेत्रों में ₹1,400 और शहरी क्षेत्रों में ₹1,000 की नकद सहायता।",
        "benefits": "Cash incentive of ₹1,400 (Rural) / ₹1,000 (Urban) given directly to the mother, along with free transport via 102/108 ambulance.",
        "benefits_ta": "கிராமப்புற பெண்களுக்கு ₹1,400, நகர்ப்புற பெண்களுக்கு ₹1,000 நேரடி உதவித்தொகை மற்றும் இலவச ஆம்புலன்ஸ் போக்குவரத்து.",
        "benefits_hi": "ग्रामीण प्रसूताओं को ₹1,400 व शहरी प्रसूताओं को ₹1,000 की आर्थिक मदद तथा निःशुल्क एम्बुलेंस सेवा।",
        "official_url": "https://nhm.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "delivery": "Institutional delivery in Government Hospital, PHC, CHC, or accredited private hospital",
            "target": "All pregnant women in Low Performing States (LPS); BPL/SC/ST pregnant women in High Performing States"
        },
        "required_documents": [
            "Maternal and Child Protection (MCP) card",
            "Aadhaar Card",
            "BPL Card / Ration Card",
            "Bank passbook details",
            "Discharge slip / Institutional delivery certificate"
        ],
        "application_mode": "Facilitated by ASHA / ANM at the public healthcare facility at the time of delivery"
    },
    {
        "id": "ind-health-004",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP)",
        "name_ta": "பிரதம மந்திரி பாரதிய மக்கள் மருந்தகம் (ஜன ஔஷதி - 50% முதல் 90% மலிவு விலை மருந்துகள்)",
        "name_hi": "प्रधानमंत्री भारतीय जनऔषधि परियोजना (पीएमबीजेपी)",
        "category": "healthcare",
        "department": "Pharmaceuticals & Medical Devices Bureau of India (PMBI), Ministry of Chemicals and Fertilizers",
        "description": "Provides high-quality generic medicines, surgical items, and sanitary pads at 50% to 90% lower prices than branded medicines through dedicated Jan Aushadhi Kendras across India.",
        "description_ta": "உயர்தர ஜெனரிக் மருந்துகள், மருத்துவ உபகரணங்கள் மற்றும் சானிட்டரி நாப்கின்களை 50% முதல் 90% வரை மிகக் குறைந்த விலையில் வழங்கும் மக்கள் மருந்தக திட்டம்.",
        "description_hi": "ब्रांडेड दवाओं की तुलना में 50% से 90% तक कम कीमत पर उच्च गुणवत्ता वाली जेनेरिक दवाएं और ₹1 में सैनिटरी पैड उपलब्ध कराने वाले जन औषधि केंद्र।",
        "benefits": "Access to 2,000+ quality generic medicines and 300+ surgical items at 50% to 90% discount, Suvidha biodegradable sanitary napkins at ₹1 per pad.",
        "benefits_ta": "2,000-க்கும் மேற்பட்ட தரமான மருந்துகள் 50-90% தள்ளுபடி விலையில்; ₹1-க்கு தரமான சானிடரி நாப்கின்கள்.",
        "benefits_hi": "2,000+ आवश्यक दवाइयां 50% से 90% तक सस्ती तथा मात्र ₹1 में सुविधा सैनिटरी नैपकिन।",
        "official_url": "https://janaushadhi.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "access": "Open to all Indian citizens with a valid doctor's prescription"
        },
        "required_documents": [
            "Valid Doctor's Prescription (Rx)",
            "No special document required for over-the-counter wellness products"
        ],
        "application_mode": "Walk into any of the 10,000+ Jan Aushadhi Kendras across India or search medicines via Jan Aushadhi Sugam App"
    },
    {
        "id": "ind-health-005",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Ni-kshay Poshan Yojana (PM TB Mukt Bharat Abhiyaan)",
        "name_ta": "நி-க்ஷய் போஷன் திட்டம் (காசநோய் ஊட்டச்சத்து நிதியுதவி)",
        "name_hi": "निक्षय पोषण योजना (टीबी मुक्त भारत अभियान)",
        "category": "healthcare",
        "department": "Central TB Division, Ministry of Health and Family Welfare, Government of India",
        "description": "Direct Benefit Transfer (DBT) scheme providing ₹500 to ₹1,000 per month financial nutritional support to all notified Tuberculosis (TB) patients for the entire duration of treatment.",
        "description_ta": "காசநோயால் பாதிக்கப்பட்ட நபர்களுக்கு சிகிச்சை காலம் முழுவதும் ஊட்டச்சத்து உணவுக்காக மாதம் ₹500 முதல் ₹1,000 வரை நேரடி வங்கி உதவி வழங்கும் திட்டம்.",
        "description_hi": "सभी अधिसूचित टीबी रोगियों को उपचार की पूरी अवधि के दौरान पौष्टिक आहार हेतु प्रति माह ₹500 से ₹1,000 की प्रत्यक्ष वित्तीय सहायता (डीबीटी द्वारा)।",
        "benefits": "Monthly nutritional cash allowance credited directly to patient's bank account till completion of treatment, along with free anti-TB medicines and diagnostic tests.",
        "benefits_ta": "சிகிச்சை முடியும் வரை மாதம் ₹500 - ₹1,000 ஊட்டச்சத்து நிதியுதவி மற்றும் இலவச பரிசோதனைகள், மாத்திரைகள்.",
        "benefits_hi": "उपचार पूर्ण होने तक मासिक पोषण भत्ता और संपूर्ण निःशुल्क दवाएं व जांच।",
        "official_url": "https://www.nikshay.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "patient": "All Tuberculosis (TB) patients registered and notified on the official Ni-kshay portal"
        },
        "required_documents": [
            "Aadhaar Card",
            "Bank passbook details seeded with Aadhaar",
            "Ni-kshay ID generated by treating doctor / government health centre"
        ],
        "application_mode": "Automatic enrolment upon diagnosis at any Government/Private Hospital through Ni-kshay portal"
    },
    {
        "id": "ind-health-007",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Ayushman Bharat Digital Mission (ABHA - Ayushman Bharat Health Account)",
        "name_ta": "ஆயுஷ்மான் பாரத் டிஜிட்டல் மிஷன் (ABHA - டிஜிட்டல் மருத்துவ அடையாள அட்டை)",
        "name_hi": "आयुष्मान भारत डिजिटल मिशन (आभा - स्वास्थ्य खाता)",
        "category": "healthcare",
        "department": "National Health Authority (NHA), Ministry of Health and Family Welfare, Government of India",
        "description": "Provides every Indian citizen with a unique 14-digit ABHA Health ID to store, access, and share electronic health records, prescriptions, and lab reports seamlessly with hospitals and doctors across India.",
        "description_ta": "அனைத்து இந்திய குடிமக்களுக்கும் 14-இலக்க டிஜிட்டல் ஹெல்த் ஐடி கார்டு (ABHA) வழங்கி, மருத்துவ ஆவணங்களை பாதுகாப்பாக ஆன்லைனில் நிர்வகிக்கும் திட்டம்.",
        "description_hi": "प्रत्येक नागरिक के लिए 14-अंकीय विशिष्ट स्वास्थ्य पहचान संख्या (आभा कार्ड) जिसके माध्यम से सभी मेडिकल रिकॉर्ड, टेस्ट रिपोर्ट और नुस्खे डिजिटल रूप से सुरक्षित रखे जा सकते हैं।",
        "benefits": "Paperless medical history, instant OPD registration via scan-and-share at hospitals, seamless access to diagnostic records across healthcare providers in India.",
        "benefits_ta": "மருத்துவமனைகளில் வரிசையில் நிற்காமல் உடனடி ஓபிடி பதிவு, முழுமையான காகிதமற்ற டிஜிட்டல் மருத்துவ வரலாறு.",
        "benefits_hi": "अस्पतालों में त्वरित क्यूआर पंजीकरण, पेपरलेस मेडिकल हिस्ट्री और सभी रिपोर्ट ऑनलाइन एक्सेस।",
        "official_url": "https://abha.abdm.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "citizenship": "All Indian Citizens of all age groups"
        },
        "required_documents": [
            "Aadhaar Card (with OTP linked mobile number) or Driving License"
        ],
        "application_mode": "Instant 1-minute digital self-generation at abha.abdm.gov.in or ABHA mobile app"
    },

    # -------------------------------------------------------------------------
    # SOCIAL SECURITY, SENIOR CITIZENS & PENSIONS (NSAP)
    # -------------------------------------------------------------------------
    {
        "id": "ind-sec-005",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Indira Gandhi National Old Age Pension Scheme (IGNOAPS)",
        "name_ta": "இந்திரா காந்தி தேசிய முதியோர் ஓய்வூதியத் திட்டம் (IGNOAPS - மூத்த குடிமக்கள் ஓய்வூதியம்)",
        "name_hi": "इंदिरा गांधी राष्ट्रीय वृद्धावस्था पेंशन योजना (आईजीएनओएपीएस)",
        "category": "family_welfare",
        "department": "National Social Assistance Programme (NSAP), Ministry of Rural Development, Government of India",
        "description": "Non-contributory pension scheme under NSAP providing monthly financial pension support to elderly citizens living Below Poverty Line (BPL).",
        "description_ta": "வறுமைக் கோட்டிற்கு கீழ் வாழும் 60 வயதுக்கு மேற்பட்ட முதியவர்களுக்கு மாதாந்திர உதவித்தொகை வழங்கும் தேசிய சமூகப் பாதுகாப்பு திட்டம்.",
        "description_hi": "बीपीएल श्रेणी के 60 वर्ष या उससे अधिक आयु के वरिष्ठ नागरिकों को सम्मानजनक जीवन यापन हेतु नियमित मासिक पेंशन प्रदान करने वाली राष्ट्रीय योजना।",
        "benefits": "Monthly pension (augmented with State Government contribution, e.g. ₹1,000 to ₹1,500/month in most states) credited directly to bank account via DBT.",
        "benefits_ta": "ஒவ்வொரு மாதமும் வங்கிக் கணக்கில் நேரடியாக வரவு வைக்கப்படும் முதியோர் மாதாந்திர ஓய்வூதியம்.",
        "benefits_hi": "वरिष्ठ नागरिकों को जीवन भर प्रत्येक माह सीधे बैंक खाते में मासिक पेंशन राशि।",
        "official_url": "https://nsap.nic.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "60 years and above",
            "income": "Belonging to a household living Below Poverty Line (BPL)"
        },
        "required_documents": [
            "Aadhaar Card / Voter ID as Age proof",
            "BPL Ration Card / Income Certificate from Revenue Tahsildar",
            "Bank / Post office passbook copy seeded with Aadhaar",
            "Passport photo"
        ],
        "application_mode": "Online at nsap.nic.in or offline at Block Development Office (BDO) / Taluk Revenue Office"
    },
    {
        "id": "ind-sec-006",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Indira Gandhi National Widow Pension Scheme (IGNWPS)",
        "name_ta": "இந்திரா காந்தி தேசிய விதவை ஓய்வூதியத் திட்டம் (IGNWPS)",
        "name_hi": "इंदिरा गांधी राष्ट्रीय विधवा पेंशन योजना (आईजीएनडब्ल्यूपीएस)",
        "category": "family_welfare",
        "department": "National Social Assistance Programme (NSAP), Ministry of Rural Development, Government of India",
        "description": "Social security pension scheme providing monthly financial sustenance to destitute widows living Below Poverty Line (BPL) aged 40 years and above.",
        "description_ta": "வறுமைக் கோட்டிற்கு கீழ் வாழும் 40 வயதுக்கு மேற்பட்ட விதவைப் பெண்களுக்கு மாதாந்திர ஓய்வூதியம் வழங்கும் திட்டம்.",
        "description_hi": "बीपीएल श्रेणी की 40 वर्ष या उससे अधिक आयु की निराश्रित विधवा महिलाओं को आर्थिक सुरक्षा प्रदान करने वाली मासिक पेंशन योजना।",
        "benefits": "Monthly pension credited directly via DBT to support livelihood and dignified survival.",
        "benefits_ta": "மாதாந்திர விதவை ஓய்வூதியம் வங்கி மூலம் நேரடியாக வழங்கப்படுகிறது.",
        "benefits_hi": "प्रति माह निश्चित पेंशन राशि सीधे लाभार्थी के बैंक खाते में।",
        "official_url": "https://nsap.nic.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "40 years and above",
            "status": "Widow living Below Poverty Line (BPL)"
        },
        "required_documents": [
            "Death Certificate of husband",
            "Aadhaar Card of the applicant",
            "BPL Card / Income Certificate",
            "Bank passbook details"
        ],
        "application_mode": "Through Taluk Office / Social Welfare Department / e-Sevai / CSC"
    },
    {
        "id": "ind-sec-007",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Indira Gandhi National Disability Pension Scheme (IGNDPS)",
        "name_ta": "இந்திரா காந்தி தேசிய மாற்றுத்திறனாளிகள் ஓய்வூதியத் திட்டம் (IGNDPS)",
        "name_hi": "इंदिरा गांधी राष्ट्रीय दिव्यांगता पेंशन योजना (आईजीएनडीपीएस)",
        "category": "family_welfare",
        "department": "Ministry of Rural Development, Government of India",
        "description": "Provides monthly pension support to persons with severe or multiple disabilities (80% and above disability or dwarfism) living Below Poverty Line (BPL).",
        "description_ta": "80% மற்றும் அதற்கு மேற்பட்ட கடுமையான மாற்றுத்திறன் கொண்ட ஏழை நபர்களுக்கு மாதாந்திர உதவித்தொகை வழங்கும் திட்டம்.",
        "description_hi": "80% या उससे अधिक गंभीर दिव्यांगता अथवा बहु-दिव्यांगता वाले बीपीएल परिवारों के व्यक्तियों को मासिक पेंशन सहायता।",
        "benefits": "Monthly pension credited to bank account, augmented by State Government maintenance allowances.",
        "benefits_ta": "கடுமையான மாற்றுத்திறனாளிகளுக்கு வாழ்நாள் முழுவதும் மாதாந்திர பராமரிப்பு ஓய்வூதியம்.",
        "benefits_hi": "गंभीर दिव्यांगजनों को नियमित मासिक पेंशन और सामाजिक सुरक्षा।",
        "official_url": "https://nsap.nic.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "18 years and above",
            "disability": "Severe disability (80% and above) certified by Medical Board",
            "income": "Below Poverty Line (BPL) household"
        },
        "required_documents": [
            "Unique Disability ID (UDID) Card / Medical Board Disability Certificate",
            "Aadhaar Card",
            "BPL Card / Income Certificate",
            "Bank Account Passbook"
        ],
        "application_mode": "District Social Welfare Office / District Differently Abled Welfare Office (DDAWO) or nsap.nic.in"
    },
    {
        "id": "ind-sec-009",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Rashtriya Vayoshri Yojana (RVY)",
        "name_ta": "ராஷ்ட்ரிய வயோஸ்ரீ யோஜனா (முதியோருக்கான இலவச உதவிக் கருவிகள் திட்டம்)",
        "name_hi": "राष्ट्रीय वयोश्री योजना (आरवीवाई)",
        "category": "family_welfare",
        "department": "Department of Social Justice and Empowerment, Government of India",
        "description": "Provides free physical aids and assisted-living devices (hearing aids, wheelchairs, walkers, spectacles, dentures) to Senior Citizens belonging to BPL category suffering from age-related disabilities.",
        "description_ta": "வயது முதிர்வினால் குறைபாடுகள் உள்ள ஏழை முதியவர்களுக்கு இலவச சக்கர நாற்காலி, செவிப்புலன் கருவிகள், கண் கண்ணாடிகள் மற்றும் ஊன்றுகோல் வழங்கும் திட்டம்.",
        "description_hi": "बीपीएल श्रेणी के वरिष्ठ नागरिकों को उम्र संबंधी शारीरिक दुर्बलताओं के समाधान हेतु मुफ्त श्रवण यंत्र, व्हीलचेयर, वॉकर, चश्मा और कृत्रिम दांत प्रदान करने वाली योजना।",
        "benefits": "100% free distribution of customized assistive living devices manufactured by ALIMCO.",
        "benefits_ta": "சக்கர நாற்காலி, காது கேட்கும் கருவி, நடை வண்டி, பற்கள் மற்றும் கண்ணாடிகள் முற்றிலும் இலவசமாக வழங்கப்படுகின்றன.",
        "benefits_hi": "उच्च गुणवत्ता वाले आधुनिक सहायक उपकरण निःशुल्क प्रदान किए जाते हैं।",
        "official_url": "https://socialjustice.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "60 years and above",
            "income": "Below Poverty Line (BPL) or monthly income under ₹15,000",
            "condition": "Suffering from any age-related physical impairment"
        },
        "required_documents": [
            "Aadhaar Card as Age proof",
            "BPL Card / Income Certificate / Old Age Pension Book",
            "Medical assessment certificate from Doctor"
        ],
        "application_mode": "Through District Assessment Camps conducted by ALIMCO / District Social Welfare Officer"
    },

    # -------------------------------------------------------------------------
    # EDUCATION & NATIONAL SCHOLARSHIPS
    # -------------------------------------------------------------------------
    {
        "id": "ind-edu-003",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "PM POSHAN (Pradhan Mantri Poshan Shakti Nirman - Mid-Day Meal)",
        "name_ta": "பிரதம மந்திரி போஷன் திட்டம் (மதிய உணவுத் திட்டம்)",
        "name_hi": "पीएम पोषण योजना (मध्याह्न भोजन योजना)",
        "category": "education",
        "department": "Department of School Education and Literacy, Ministry of Education, Government of India",
        "description": "Provides one hot cooked nutritious meal every school day to all children studying in Classes 1 to 8 in Government, Local Body, and Government-Aided schools across India.",
        "description_ta": "அரசு மற்றும் அரசு உதவிபெறும் பள்ளிகளில் 1 முதல் 8-ஆம் வகுப்பு வரை பயிலும் அனைத்து குழந்தைகளுக்கும் இலவச சத்தான மதிய உணவு வழங்கும் திட்டம்.",
        "description_hi": "कक्षा 1 से 8 तक के सभी स्कूली बच्चों को प्रतिदिन पौष्टिक गर्म पका हुआ मध्याह्न भोजन उपलब्ध कराने वाली राष्ट्रीय योजना।",
        "benefits": "Free daily hot cooked meal providing at least 450 calories & 12g protein (Primary) and 700 calories & 20g protein (Upper Primary).",
        "benefits_ta": "தினசரி இலவச சத்துணவு மற்றும் ஊட்டச்சத்து பரிசோதனைகள்.",
        "benefits_hi": "नियमित निःशुल्क संतुलित भोजन और बच्चों के पोषण स्तर में सुधार।",
        "official_url": "https://pmposhan.education.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "student": "Enrolled in Class 1 to 8 in Government or Government-Aided Schools"
        },
        "required_documents": [
            "School admission record / Student ID (APAAR ID)"
        ],
        "application_mode": "Automatic entitlement upon admission in any Government / Aided school"
    },
    {
        "id": "ind-edu-004",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Samagra Shiksha Abhiyan",
        "name_ta": "சமக்ர சிக்ஷா அபியான் (அனைவருக்கும் சமமான ஒருங்கிணைந்த பள்ளி கல்வி)",
        "name_hi": "समग्र शिक्षा अभियान",
        "category": "education",
        "department": "Ministry of Education, Government of India",
        "description": "Overarching programme for school education from pre-school to class 12, ensuring inclusive and equitable quality education with free textbooks, uniforms, and smart classrooms.",
        "description_ta": "பள்ளிக் குழந்தைகளுக்கான இலவச பாடப்புத்தகங்கள், சீருடைகள் மற்றும் கல்வி வசதிகளை உத்தரவாதம் செய்யும் ஒருங்கிணைந்த திட்டம்.",
        "description_hi": "प्री-स्कूल से कक्षा 12वीं तक सभी बच्चों के लिए समावेशी और गुणवत्तापूर्ण स्कूली शिक्षा, मुफ्त पाठ्यपुस्तकें और वर्दी उपलब्ध कराने वाला अभियान।",
        "benefits": "Free textbooks, two sets of free uniforms up to class 8, special transport facility, and Kasturba Gandhi Balika Vidyalaya (KGBV) residential schooling.",
        "benefits_ta": "இலவச பாடநூல்கள், சீருடைகள், விடுதி வசதிகள் மற்றும் ஸ்மார்ட் வகுப்பறைகள்.",
        "benefits_hi": "निःशुल्क पाठ्यपुस्तकें, यूनिफॉर्म, बालिका छात्रावास और डिजिटल क्लासरूम सुविधा।",
        "official_url": "https://samagra.education.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "beneficiary": "Children aged 4 to 18 years studying in government and aided schools"
        },
        "required_documents": [
            "Student enrollment record / Aadhaar Card"
        ],
        "application_mode": "Provided automatically across all Government Schools in India"
    },
    {
        "id": "ind-edu-005",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Post-Matric Scholarship for SC & ST Students",
        "name_ta": "பட்டியலின (SC/ST) மாணவர்களுக்கான மெட்ரிக்குலேஷனுக்கு பிந்தைய கல்வி உதவித்தொகை",
        "name_hi": "अनुसूचित जाति एवं जनजाति पोस्ट-मैट्रिक छात्रवृत्ति योजना",
        "category": "education",
        "department": "Ministry of Social Justice and Empowerment / Ministry of Tribal Affairs, Government of India",
        "description": "Provides full non-refundable compulsory course fee reimbursement and monthly maintenance allowance to SC/ST students pursuing post-matriculation or higher education.",
        "description_ta": "பத்தாம் வகுப்பு முடித்து கல்லூரி, பாலிடெக்னிக், மருத்துவம், பொறியியல் பயிலும் SC/ST மாணவர்களுக்கு முழுக் கல்விக் கட்டணம் மற்றும் பராமரிப்புத் தொகை வழங்கும் திட்டம்.",
        "description_hi": "10वीं के बाद उच्च शिक्षा (डिप्लोमा, स्नातक, स्नातकोत्तर, इंजीनियरिंग, मेडिकल) में अध्ययनरत एससी/एसटी छात्रों को पूरी शिक्षण फीस और मासिक रखरखाव भत्ता।",
        "benefits": "100% academic fees reimbursed directly to institution/student, plus annual maintenance allowance up to ₹13,500 credited via DBT.",
        "benefits_ta": "100% கல்விக் கட்டண தள்ளுபடி மற்றும் மாதாந்திர பராமரிப்பு உதவித்தொகை.",
        "benefits_hi": "पूरी कॉलेज फीस प्रतिपूर्ति और ₹13,500 तक वार्षिक भत्ता सीधे बैंक खाते में।",
        "official_url": "https://scholarships.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "category": "Scheduled Caste (SC) or Scheduled Tribe (ST)",
            "income": "Annual family income not exceeding ₹2,50,000 per annum",
            "education": "Post-Matric (Class 11 onwards, ITI, Diploma, Degree, PG, Professional Courses)"
        },
        "required_documents": [
            "Aadhaar Card",
            "Community / Caste Certificate",
            "Income Certificate issued by Revenue Authority",
            "Previous Class Marksheet",
            "Current Year College Fee Receipt & Bonafide Certificate",
            "Aadhaar seeded bank account passbook"
        ],
        "application_mode": "Online application on National Scholarship Portal (scholarships.gov.in) or State Scholarship Portal"
    },
    {
        "id": "ind-edu-006",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Post-Matric Scholarship for OBC / EBC / DNT Students",
        "name_ta": "இதர பிற்படுத்தப்பட்ட (OBC/EBC) மாணவர்களுக்கான போஸ்ட்-மெட்ரிக் கல்வி உதவித்தொகை",
        "name_hi": "ओबीसी/ईबीसी/डीएनटी पोस्ट-मैट्रिक छात्रवृत्ति योजना (पीएम-यशस्वी)",
        "category": "education",
        "department": "Ministry of Social Justice and Empowerment, Government of India",
        "description": "Financial assistance scheme under PM-YASASVI covering academic fees and maintenance allowance for OBC, Economically Backward Class (EBC), and DNT students pursuing higher studies.",
        "description_ta": "கல்லூரி மற்றும் உயர்கல்வி பயிலும் இதர பிற்படுத்தப்பட்ட (OBC/EBC) மாணவர்களுக்கான கல்வி கட்டண மானியம்.",
        "description_hi": "उच्च शिक्षा प्राप्त कर रहे अन्य पिछड़ा वर्ग (ओबीसी) एवं आर्थिक रूप से पिछड़े छात्रों हेतु शिक्षण शुल्क और मासिक वजीफा।",
        "benefits": "Annual maintenance allowance and full tuition fee support paid directly via DBT.",
        "benefits_ta": "கல்வி கட்டண ஆதரவு மற்றும் வருடாந்திர கல்வி உதவித்தொகை.",
        "benefits_hi": "वार्षिक शिक्षण भत्ता और फीस सहायता।",
        "official_url": "https://scholarships.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "category": "OBC / EBC / DNT",
            "income": "Annual family income not exceeding ₹2,50,000 per annum"
        },
        "required_documents": [
            "Aadhaar Card",
            "OBC / Caste Certificate",
            "Income Certificate",
            "College Bonafide & Fee Structure",
            "Bank Passbook"
        ],
        "application_mode": "Online submission on the National Scholarship Portal (NSP)"
    },

    # -------------------------------------------------------------------------
    # AGRICULTURE, IRRIGATION & FARMER SERVICES
    # -------------------------------------------------------------------------
    {
        "id": "ind-agri-004",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Kisan Credit Card (KCC) Scheme",
        "name_ta": "கிசான் கிரெடிட் கார்டு திட்டம் (KCC - விவசாயிகளுக்கான குறைந்த வட்டி கடன் அட்டை)",
        "name_hi": "किसान क्रेडिट कार्ड योजना (केसीसी)",
        "category": "agriculture",
        "department": "Department of Agriculture & Farmers Welfare / RBI / NABARD",
        "description": "Provides farmers, dairy farmers, and fishermen with timely, adequate credit for agricultural inputs (seeds, fertilizers, pesticides), cultivation expenses, and post-harvest needs at an effective subsidized interest rate of just 4% per annum.",
        "description_ta": "விவசாயிகள் மற்றும் கால்நடை வளர்ப்போருக்கு ஆண்டுக்கு வெறும் 4% குறைந்த வட்டியில் உரிய நேரத்தில் கடன் வழங்கும் அட்டை திட்டம்.",
        "description_hi": "किसानों, पशुपालकों एवं मत्स्य पालकों को फसल बुवाई, खाद, बीज व कृषि उपकरणों हेतु मात्र 4% की प्रभावी ब्याज दर पर रियायती संस्थागत ऋण।",
        "benefits": "Short-term crop loans up to ₹3,00,000 at 7% p.a., reduced to effective 4% p.a. with prompt repayment incentive (3% subvention); collateral-free limit up to ₹1,60,000.",
        "benefits_ta": "₹3 லட்சம் வரை பயிர்க் கடனுக்கு வெறும் 4% வட்டி; ₹1.60 லட்சம் வரை எவ்வித பிணையமும் தேவையில்லை.",
        "benefits_hi": "समय पर भुगतान करने पर मात्र 4% वार्षिक ब्याज पर ₹3 लाख तक का कृषि ऋण; ₹1.60 लाख तक बिना गारंटी ऋण।",
        "official_url": "https://agricoop.nic.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "occupation": ["Farmer", "Owner Cultivator", "Tenant Farmer", "Sharecropper", "Dairy Farmer", "Fisherman"],
            "age": "18 to 75 years"
        },
        "required_documents": [
            "Aadhaar Card / Voter ID",
            "Land ownership record / Patta / Chitta / Land Revenue record",
            "Crop cultivation certificate / cropping pattern details",
            "Bank passbook copy"
        ],
        "application_mode": "Online at PM-KISAN portal, any Commercial Bank, Cooperative Bank, or CSC"
    },
    {
        "id": "ind-agri-005",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Soil Health Card Scheme",
        "name_ta": "மண் வள அட்டை திட்டம் (Soil Health Card)",
        "name_hi": "मृदा स्वास्थ्य कार्ड योजना (सॉइल हेल्थ कार्ड)",
        "category": "agriculture",
        "department": "Ministry of Agriculture and Farmers Welfare, Government of India",
        "description": "Issues customized Soil Health Cards to all farmers across India every 3 years containing nutrient status of their soil (12 parameters) and customized dosage recommendations for fertilizers to reduce cost and increase yield.",
        "description_ta": "விவசாயிகளின் விளைநில மண் பரிசோதனை செய்யப்பட்டு, உர பயன்பாட்டை சீரமைத்து மகசூலை அதிகரிக்க உதவும் மண் வள அட்டை திட்டம்.",
        "description_hi": "किसानों की भूमि की मिट्टी के 12 मुख्य पोषक तत्वों की जांच कर उपयुक्त खाद व उर्वरकों के संतुलित उपयोग की वैज्ञानिक सलाह देने वाला कार्ड।",
        "benefits": "Free soil testing and scientific report recommending exact fertilizer doses, saving up to 25% on fertilizer expenses and boosting crop yield by 10-15%.",
        "benefits_ta": "இலவச மண் பரிசோதனை அறிக்கை மற்றும் உரச் செலவை 25% வரை குறைக்கும் வழிகாட்டுதல்.",
        "benefits_hi": "निःशुल्क मिट्टी परीक्षण और उर्वरक लागत में 25% तक की बचत।",
        "official_url": "https://soilhealth.dac.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "land": "All farmers holding cultivable agricultural land in India"
        },
        "required_documents": [
            "Aadhaar Card",
            "Patta / Land Survey Number details",
            "Mobile number"
        ],
        "application_mode": "Through local Assistant Director of Agriculture (ADA) / Soil Testing Laboratories / Village Agricultural Officer"
    },
    {
        "id": "ind-agri-006",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Pradhan Mantri Krishi Sinchayee Yojana (PMKSY - Per Drop More Crop)",
        "name_ta": "பிரதம மந்திரி கிருஷி சிஞ்சாயீ திட்டம் (PMKSY - சொட்டு நீர் பாசன மானியத் திட்டம்)",
        "name_hi": "प्रधानमंत्री कृषि सिंचाई योजना (पीएमकेएसवाई - प्रति बूंद अधिक फसल)",
        "category": "agriculture",
        "department": "Department of Agriculture and Farmers Welfare, Government of India",
        "description": "Promotes micro-irrigation technologies (drip and sprinkler irrigation) to enhance water use efficiency in agriculture, providing up to 55% to 100% subsidy for small, marginal, and other farmers.",
        "description_ta": "நீர் பற்றாக்குறையை சமாளிக்க சொட்டு நீர் மற்றும் தெளிப்பு நீர் பாசன கருவிகளுக்கு 55% முதல் 100% வரை அரசு மானியம் வழங்கும் திட்டம்.",
        "description_hi": "खेतों में सूक्ष्म सिंचाई (ड्रिप एवं स्प्रिंकलर सिस्टम) लगाने हेतु छोटे व सीमांत किसानों को 55% तक तथा राज्य सरकारों द्वारा अतिरिक्त सब्सिडी।",
        "benefits": "Up to 55% Central subsidy (increased up to 100% in states like Tamil Nadu for small & marginal farmers) for installing drip & sprinkler irrigation systems.",
        "benefits_ta": "சிறு, குறு விவசாயிகளுக்கு 100% வரை முழு மானியத்தில் சொட்டு நீர் பாசனக் கருவிகள் நிறுவுதல்.",
        "benefits_hi": "ड्रिप और स्प्रिंकलर लगाने पर 55% से 100% तक सरकारी अनुदान।",
        "official_url": "https://pmksy.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "landholding": "Cultivable land with an assured water source (well, borewell, or canal)",
            "priority": "Small & marginal farmers, women farmers, SC/ST farmers"
        },
        "required_documents": [
            "Aadhaar Card",
            "Patta / Chitta / Land ownership records",
            "Field map / FMB sketch",
            "Bank passbook details",
            "Water and power availability certificate"
        ],
        "application_mode": "Online at State Horticulture / Agriculture Portal or nearest Block Horticulture Office"
    },
    {
        "id": "ind-agri-007",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "PM Kisan Maandhan Yojana (PM-KMY)",
        "name_ta": "பிரதம மந்திரி கிசான் மாந்தன் திட்டம் (விவசாயிகளுக்கான ஓய்வூதியம்)",
        "name_hi": "प्रधानमंत्री किसान मानधन योजना (पीएम-केएमवाई)",
        "category": "agriculture",
        "department": "Ministry of Agriculture & Farmers Welfare, in partnership with LIC of India",
        "description": "Voluntary contributory pension scheme ensuring old-age social security of ₹3,000 guaranteed monthly pension to small and marginal farmers upon attaining the age of 60 years.",
        "description_ta": "சிறு மற்றும் குறு விவசாயிகளுக்கு 60 வயது பூர்த்தியடைந்தவுடன் மாதம் ₹3,000 உத்தரவாத ஓய்வூதியம் வழங்கும் திட்டம்.",
        "description_hi": "छोटे एवं सीमांत किसानों को 60 वर्ष की आयु के बाद ₹3,000 की मासिक निश्चित पेंशन प्रदान करने वाली स्वैच्छिक अंशदायी पेंशन योजना।",
        "benefits": "Guaranteed minimum monthly pension of ₹3,000 for life; 50% family pension for spouse upon pensioner's demise; equal 50:50 matching contribution by Central Government.",
        "benefits_ta": "வாழ்நாள் முழுவதும் மாதம் ₹3,000 உத்தரவாத ஓய்வூதியம், மத்திய அரசின் சமபங்கு பங்களிப்பு.",
        "benefits_hi": "जीवन भर ₹3,000 प्रति माह सुनिश्चित पेंशन तथा सरकार द्वारा 50% बराबर अंशदान।",
        "official_url": "https://maandhan.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "age": "18 to 40 years",
            "land": "Small and marginal farmers owning cultivable land up to 2 hectares (5 acres)"
        },
        "required_documents": [
            "Aadhaar Card",
            "Savings Bank Account Passbook",
            "Land Patta / Land ownership documents"
        ],
        "application_mode": "Self-enrollment at maandhan.in or through any Common Service Centre (CSC) Village Level Entrepreneur"
    },
    {
        "id": "ind-agri-008",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "National Agriculture Market (e-NAM)",
        "name_ta": "தேசிய வேளாண் சந்தை (e-NAM - மின்னணு சந்தை தளம்)",
        "name_hi": "राष्ट्रीय कृषि बाजार (ई-नाम)",
        "category": "agriculture",
        "department": "Small Farmers Agribusiness Consortium (SFAC), Ministry of Agriculture, Government of India",
        "description": "Pan-India electronic trading portal networking physical APMC mandis to create a unified national market for agricultural commodities, ensuring competitive prices and direct online payment to farmers.",
        "description_ta": "விவசாயிகள் தங்களது விளைபொருட்களை இடைத்தரகர்களின்றி நாடு முழுவதும் உள்ள வர்த்தகர்களுக்கு அதிக விலைக்கு விற்க உதவும் இணையதள சந்தை.",
        "description_hi": "देश भर की कृषि उपज मंडियों को एकीकृत कर किसानों को अपनी उपज का ऑनलाइन पारदर्शी व्यापार व सर्वोत्तम मूल्य दिलाने वाला राष्ट्रीय पोर्टल।",
        "benefits": "Direct electronic payment into farmer's bank account, transparent online bidding, accurate digital assaying/quality testing, access to buyers nationwide.",
        "benefits_ta": "நேரடி இணையதள ஏலம், தர பரிசோதனை மற்றும் வங்கிக் கணக்கில் இடைத்தரகர்களின்றி உடனடி பணப் பரிமாற்றம்.",
        "benefits_hi": "पारदर्शी ई-नीलामी और सीधे बैंक खाते में ऑनलाइन भुगतान।",
        "official_url": "https://enam.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "applicant": "Any farmer, Farmer Producer Organization (FPO), or agricultural trader in India"
        },
        "required_documents": [
            "Aadhaar Card",
            "Bank passbook with IFSC code",
            "Land ownership record / Certificate from Village Officer",
            "Mobile number"
        ],
        "application_mode": "Online registration at enam.gov.in or registration at nearest e-NAM regulated APMC mandi"
    },

    # -------------------------------------------------------------------------
    # TRIBAL, MINORITY & VULNERABLE GROUPS
    # -------------------------------------------------------------------------
    {
        "id": "ind-tribal-001",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "PM-JANMAN (Pradhan Mantri Janjati Adivasi Nyaya Maha Abhiyan)",
        "name_ta": "பிரதம மந்திரி ஜன்மன் திட்டம் (PM-JANMAN - பழங்குடியினர் விரிவான மேம்பாட்டு திட்டம்)",
        "name_hi": "पीएम-जनमन (प्रधानमंत्री जनजाति आदिवासी न्याय महाअभियान)",
        "category": "housing",
        "department": "Ministry of Tribal Affairs, Government of India",
        "description": "Comprehensive ₹24,000 Crore mission dedicated to the socio-economic transformation of Particularly Vulnerable Tribal Groups (PVTGs) providing pucca housing, tap water, roads, solar electricity, and mobile medical clinics.",
        "description_ta": "மிகவும் பின்தங்கிய பழங்குடியின மக்களுக்கு கான்கிரீட் வீடுகள், சாலை வசதி, குடிநீர் மற்றும் சோலார் மின்சாரம் வழங்கும் ₹24,000 கோடி பிரம்மாண்ட திட்டம்.",
        "description_hi": "विशेष रूप से कमजोर जनजातीय समूहों (PVTG) के समग्र विकास हेतु ₹24,000 करोड़ का महाअभियान, जिसमें पक्के आवास, स्वच्छ जल, बिजली और स्वास्थ्य सुविधाएं शामिल हैं।",
        "benefits": "Free permanent pucca house under PMAY, electricity connection, all-weather road connectivity, community water systems, and mobile health units.",
        "benefits_ta": "இலவச கான்கிரீட் வீடு, குடிநீர் இணைப்பு, சோலார் மின்சாரம் மற்றும் மருத்துவ வசதிகள்.",
        "benefits_hi": "निःशुल्क पक्का मकान, नल से जल, पक्की सड़क और स्वास्थ्य व शिक्षा केंद्र।",
        "official_url": "https://tribal.nic.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "category": "Identified Particularly Vulnerable Tribal Group (PVTG) community member"
        },
        "required_documents": [
            "Aadhaar Card",
            "ST / PVTG Community Certificate",
            "Voter ID / Ration Card"
        ],
        "application_mode": "Facilitated through Special District Tribal Welfare Camps and Village Gram Sabhas"
    },
    {
        "id": "ind-tribal-002",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Van Dhan Vikas Yojana (VDVY - Tribal Livelihoods)",
        "name_ta": "வன் தன் விகாஸ் திட்டம் (பழங்குடியினர் வன உற்பத்தி மேம்பாட்டு திட்டம்)",
        "name_hi": "वन धन विकास योजना (वीडीवीवाई)",
        "category": "business",
        "department": "TRIFED, Ministry of Tribal Affairs, Government of India",
        "description": "Livelihood initiative for tribal gatherers and artisans to harness the wealth of forests, forming Van Dhan SHGs to add value to Minor Forest Produce (MFP) and sell directly at fair prices.",
        "description_ta": "பழங்குடியினர் சேகரிக்கும் வனப் பொருட்களுக்கு மதிப்புக் கூட்டி நல்ல விலைக்கு விற்பனை செய்ய உதவும் திட்டம்.",
        "description_hi": "जनजातीय वन उपज संग्राहकों को संगठित कर वन धन विकास केंद्रों के माध्यम से वन उत्पादों के मूल्य संवर्धन और आजीविका वृद्धि की योजना।",
        "benefits": "₹15 Lakh grant per Van Dhan Vikas Kendra for processing infrastructure, tools, training, and direct market linkage via TRIFED.",
        "benefits_ta": "பழங்குடி குழுக்களுக்கு ₹15 லட்சம் வரை செயலாக்க உள்கட்டமைப்பு மானியம் மற்றும் நேரடி விற்பனை வாய்ப்பு.",
        "benefits_hi": "प्रोसेसिंग उपकरण, कौशल प्रशिक्षण और उचित मूल्य पर बिक्री की सुविधा।",
        "official_url": "https://trifed.tribal.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "community": "Tribal gatherers, forest produce collectors, and traditional artisans"
        },
        "required_documents": [
            "Aadhaar Card",
            "ST Community Certificate",
            "Van Dhan SHG membership details",
            "Bank passbook"
        ],
        "application_mode": "Through District Collector / District Forest Officer (DFO) and TRIFED Regional Office"
    },
    {
        "id": "ind-tribal-003",
        "jurisdiction": "Central",
        "state": "All India",
        "name": "Eklavya Model Residential Schools (EMRS)",
        "name_ta": "ஏகலைவா மாதிரி உண்டு உறைவிடப் பள்ளிகள் (EMRS)",
        "name_hi": "एकलव्य मॉडल आवासीय विद्यालय (ईएमआरएस)",
        "category": "education",
        "department": "National Education Society for Tribal Students (NESTS), Ministry of Tribal Affairs",
        "description": "Fully funded residential schools providing high-quality free education from Class 6 to 12 along with boarding, lodging, uniforms, books, and sports training to talented Scheduled Tribe (ST) students in remote areas.",
        "description_ta": "பழங்குடியின மாணவர்களுக்கு 6 முதல் 12-ஆம் வகுப்பு வரை முற்றிலும் இலவச தங்கும் விடுதி, உணவு, சீருடை மற்றும் சிபிஎஸ்இ கல்வி வழங்கும் மாதிரி பள்ளிகள்.",
        "description_hi": "दूरदराज के क्षेत्रों के प्रतिभाशाली अनुसूचित जनजाति (एसटी) छात्रों को कक्षा 6 से 12 तक निःशुल्क आवासीय सीबीएसई शिक्षा, भोजन व खेल सुविधाएं प्रदान करने वाले स्कूल।",
        "benefits": "100% free CBSE education, accommodation, nutritious food, school uniforms, medical care, and specialized coaching for competitive exams (JEE, NEET).",
        "benefits_ta": "100% இலவச உண்டு உறைவிட கல்வி, உணவு, சீருடைகள் மற்றும் நீட்/ஜேஇஇ நுழைவுத் தேர்வு பயிற்சிகள்.",
        "benefits_hi": "पूर्णतः निःशुल्क आवासीय शिक्षा, भोजन, किताबें, कपड़े और जेईई/नीट कोचिंग।",
        "official_url": "https://emrs.tribal.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "category": "Scheduled Tribe (ST) students",
            "entry": "Admission in Class 6 via National Eklavya Selection Entrance Test"
        },
        "required_documents": [
            "Aadhaar Card of student",
            "ST Community Certificate",
            "Class 5 passed marksheet",
            "Passport size photos"
        ],
        "application_mode": "Online application at emrs.tribal.gov.in before entrance exam dates"
    },

    # -------------------------------------------------------------------------
    # STATE WELFARE INITIATIVES ACROSS MAJOR STATES
    # -------------------------------------------------------------------------
    {
        "id": "tn-trans-001",
        "jurisdiction": "State",
        "state": "Tamil Nadu",
        "name": "Vidiyal Payanam - Free Bus Travel Scheme for Women",
        "name_ta": "விடியல் பயணம் - மகளிர் இலவச பேருந்துப் பயணத் திட்டம்",
        "name_hi": "विदियाल पयनम - महिलाओं के लिए निःशुल्क बस यात्रा योजना (तमिलनाडु)",
        "category": "family_welfare",
        "department": "Transport Department, Government of Tamil Nadu",
        "description": "Revolutionary welfare initiative granting zero-fare free bus travel to all women, trans persons, and persons with disabilities across all State Transport Corporation ordinary town/city buses in Tamil Nadu.",
        "description_ta": "தமிழ்நாட்டில் உள்ள அனைத்து அரசு சாதாரண கட்டண நகரப் பேருந்துகளில் பெண்கள், திருநங்கையர் மற்றும் மாற்றுத்திறனாளிகள் முற்றிலும் கட்டணமின்றி இலவசமாக பயணிக்கும் திட்டம்.",
        "description_hi": "तमिलनाडु राज्य के सभी साधारण नगर बसों में महिलाओं, ट्रांसजेंडर और दिव्यांगजनों को असीमित निःशुल्क बस यात्रा की ऐतिहासिक योजना।",
        "benefits": "100% free travel across all government ordinary town buses in Tamil Nadu, saving an average of ₹800 to ₹1,200 per month for every working woman.",
        "benefits_ta": "அனைத்து அரசு சாதாரண நகரப் பேருந்துகளிலும் 100% இலவசப் பயணம்; மாதம் ₹1,000 வரை பணச் சேமிப்பு.",
        "benefits_hi": "साधारण सरकारी बसों में असीमित मुफ्त सफर, जिससे हर कामकाजी महिला को ₹1,000 तक की मासिक बचत।",
        "official_url": "https://www.tn.gov.in/department/30",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "gender": "All Women, Transgender persons, and Persons with Disabilities (with one accompanying escort for severe disability)",
            "geography": "Within Tamil Nadu State Transport ordinary town service routes"
        },
        "required_documents": [
            "No prior pass required for women; valid ID for transgender or differently-abled certificate"
        ],
        "application_mode": "Direct boarding in ordinary fare town buses (marked with pink front board / 'Vidiyal Payanam' board)"
    },
    {
        "id": "ka-fam-001",
        "jurisdiction": "State",
        "state": "Karnataka",
        "name": "Gruha Lakshmi Scheme (Karnataka)",
        "name_ta": "கிரஹ லக்ஷ்மி திட்டம் (கர்நாடகா - குடும்பத் தலைவிகளுக்கு மாதம் ₹2,000)",
        "name_hi": "गृह लक्ष्मी योजना (कर्नाटक - महिला मुखिया को ₹2,000 प्रति माह)",
        "category": "family_welfare",
        "department": "Department of Women & Child Development, Government of Karnataka",
        "description": "Flagship guarantee scheme providing ₹2,000 monthly financial assistance directly into the bank accounts of woman heads of household holding Antyodaya, BPL, or APL ration cards in Karnataka.",
        "description_ta": "கர்நாடகாவில் உள்ள குடும்பத் தலைவி பெண்களுக்கு மாதம் ₹2,000 நேரடி வங்கி நிதி உதவி வழங்கும் திட்டம்.",
        "description_hi": "कर्नाटक सरकार द्वारा बीपीएल/अंत्योदय/एपीएल राशन कार्ड धारक परिवारों की महिला मुखिया को प्रति माह ₹2,000 की वित्तीय सहायता।",
        "benefits": "₹2,000 per month credited directly to the woman head's Aadhaar-seeded bank account.",
        "benefits_ta": "மாதந்தோறும் ₹2,000 வங்கி கணக்கில் நேரடி வரவு.",
        "benefits_hi": "प्रत्येक माह ₹2,000 सीधे बैंक खाते में हस्तांतरित।",
        "official_url": "https://sevasindhu.karnataka.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "state_resident": "Karnataka",
            "role": "Identified woman head of the family in the ration card",
            "exclusion": "Applicant or husband must not be an income tax or GST payer"
        },
        "required_documents": [
            "Aadhaar Card of the woman head and husband",
            "Ration Card (APL/BPL/AAY)",
            "Aadhaar-linked bank account details",
            "Mobile number linked to Aadhaar"
        ],
        "application_mode": "Online at Seva Sindhu portal or offline at Grama One, Karnataka One, or Bangalore One centres"
    },
    {
        "id": "mh-fam-001",
        "jurisdiction": "State",
        "state": "Maharashtra",
        "name": "Mukhyamantri Majhi Ladki Bahin Yojana (Maharashtra)",
        "name_ta": "முதலமைச்சர் माझी லட்கி பஹின் திட்டம் (மகாராஷ்டிரா - பெண்களுக்கு மாதம் ₹1,500)",
        "name_hi": "मुख्यमंत्री माझी लाडकी बहिन योजना (महाराष्ट्र)",
        "category": "family_welfare",
        "department": "Women and Child Development Department, Government of Maharashtra",
        "description": "Direct financial assistance scheme providing ₹1,500 per month to eligible women aged 21 to 65 years in Maharashtra to foster independence and health.",
        "description_ta": "மகாராஷ்டிராவில் உள்ள 21 முதல் 65 வயது வரையிலான பெண்களுக்கு மாதம் ₹1,500 நிதியுதவி வழங்கும் திட்டம்.",
        "description_hi": "महाराष्ट्र में 21 से 65 वर्ष आयु वर्ग की पात्र महिलाओं के आर्थिक स्वावलंबन हेतु ₹1,500 प्रति माह सीधे बैंक खाते में देने वाली योजना।",
        "benefits": "₹1,500 per month credited via DBT directly to eligible women.",
        "benefits_ta": "மாதந்தோறும் ₹1,500 வங்கிக் கணக்கில் நேரடி வரவு.",
        "benefits_hi": "प्रति माह ₹1,500 की नकद वित्तीय सहायता।",
        "official_url": "https://ladkibahin.maharashtra.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "state_resident": "Maharashtra",
            "age": "21 to 65 years",
            "income": "Annual family income not exceeding ₹2,50,000"
        },
        "required_documents": [
            "Aadhaar Card",
            "Domicile / Birth Certificate of Maharashtra",
            "Ration Card",
            "Income Certificate (under ₹2.5 Lakh)",
            "Aadhaar seeded bank account passbook"
        ],
        "application_mode": "Online via Nari Shakti Doot App / portal or offline at Anganwadi / Setu Kendra"
    },
    {
        "id": "ap-agri-001",
        "jurisdiction": "State",
        "state": "Andhra Pradesh",
        "name": "Annadata Sukhibhava / YSR Rythu Bharosa (Andhra Pradesh)",
        "name_ta": "அன்னதாதா சுகீபவ / ரைத்து பரோசா திட்டம் (ஆந்திரப் பிரதேசம் - விவசாயிகளுக்கு ஆண்டுக்கு ₹20,000)",
        "name_hi": "अन्नदाता सुखीभव / वाईएसआर रायथु भरोसा (आंध्र प्रदेश)",
        "category": "agriculture",
        "department": "Agriculture & Cooperation Department, Government of Andhra Pradesh",
        "description": "Income support initiative for farmer families in Andhra Pradesh, providing comprehensive financial assistance of up to ₹20,000 per year per farmer family.",
        "description_ta": "ஆந்திர மாநிலத்தில் விவசாய குடும்பங்களுக்கு ஆண்டுதோறும் ₹20,000 வரை நிதி உதவி வழங்கும் விவசாய நலத்திட்டம்.",
        "description_hi": "आंध्र प्रदेश के किसान परिवारों को कृषि लागत हेतु प्रति वर्ष ₹20,000 तक की वित्तीय सहायता प्रदान करने वाली योजना।",
        "benefits": "Direct income support paid in seasonal installments for seed, fertilizer, and crop cultivation expenses.",
        "benefits_ta": "பயிர் சாகுபடிக்காக ஆண்டுதோறும் ₹20,000 வரை நேரடி வங்கி உதவி.",
        "benefits_hi": "प्रत्यक्ष बैंक अंतरण के माध्यम से ₹20,000 तक का वार्षिक कृषि अनुदान।",
        "official_url": "https://ysrrythubharosa.ap.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "state_resident": "Andhra Pradesh",
            "occupation": ["Farmer", "Landowner", "Tenant Farmer", "ROFR Cultivator"]
        },
        "required_documents": [
            "Aadhaar Card",
            "Pattadar Passbook / 1-B Record",
            "Crop Cultivator Rights Card (CCRC) for tenant farmers",
            "Bank passbook details"
        ],
        "application_mode": "Through local Rythu Bharosa Kendras (RBKs) / Village Secretariats"
    },
    {
        "id": "up-fam-001",
        "jurisdiction": "State",
        "state": "Uttar Pradesh",
        "name": "Mukhyamantri Kanya Sumangala Yojana (Uttar Pradesh)",
        "name_ta": "முதலமைச்சர் கன்யா சுமங்கலா திட்டம் (உத்தரப் பிரதேசம் - பெண் குழந்தைகளுக்கு ₹25,000)",
        "name_hi": "मुख्यमंत्री कन्या सुमंगला योजना (उत्तर प्रदेश)",
        "category": "family_welfare",
        "department": "Women and Child Development Department, Government of Uttar Pradesh",
        "description": "Conditional cash transfer scheme in Uttar Pradesh providing up to ₹25,000 in six milestones from birth to higher education graduation for the girl child.",
        "description_ta": "பெண் குழந்தைகளின் பிறப்பு முதல் கல்லூரி படிப்பு வரை ஆறு கட்டங்களாக ₹25,000 வரை வழங்கும் திட்டம்.",
        "description_hi": "उत्तर प्रदेश में बालिकाओं को जन्म से लेकर स्नातक तक की शिक्षा हेतु 6 चरणों में कुल ₹25,000 की वित्तीय सहायता।",
        "benefits": "Total ₹25,000 financial assistance delivered in 6 stages (Birth, Vaccination, Class 1, Class 6, Class 9, and Degree admission).",
        "benefits_ta": "பெண் குழந்தையின் படிப்பு மற்றும் பாதுகாப்பிற்கு ₹25,000 நேரடி உதவித்தொகை.",
        "benefits_hi": "बालिका के जन्म से लेकर स्नातक तक ₹25,000 की चरणबद्ध वित्तीय मदद।",
        "official_url": "https://mksy.up.gov.in/",
        "last_verified": "2026-03-01",
        "eligibility_rules": {
            "state_resident": "Uttar Pradesh resident for at least 5 years",
            "income": "Annual family income not exceeding ₹3,00,000",
            "limit": "Maximum two girl children per family"
        },
        "required_documents": [
            "Aadhaar Card of girl child and parents",
            "Birth Certificate of girl child",
            "Income certificate and Domicile Certificate",
            "School / College admission certificate",
            "Bank account passbook"
        ],
        "application_mode": "Online submission on mksy.up.gov.in or Block Development Office"
    }
]
