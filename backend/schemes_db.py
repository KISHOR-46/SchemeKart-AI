"""
Verified Government Schemes Database:
Contains verified Central (Government of India / All India) and State (Tamil Nadu, Karnataka, Maharashtra, AP, UP) schemes.
Supports English, Tamil (தமிழ்), and Hindi (हिन्दी).
Adheres strictly to official department sources, verified dates, and authentic criteria.
"""

from typing import List, Dict, Any

VERIFIED_SCHEMES: List[Dict[str, Any]] = [   {   'id': 'ind-agri-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)',
        'name_ta': 'பிரதம மந்திரி கிசான் சம்மான் நிதி (PM-KISAN)',
        'name_hi': 'प्रधानमंत्री किसान सम्मान निधि (पीएम-किसान)',
        'category': 'agriculture',
        'department': 'Ministry of Agriculture & Farmers Welfare, Government '
                      'of India',
        'description': 'Income support of ₹6,000 per year in three equal '
                       '4-monthly installments of ₹2,000 directly into bank '
                       'accounts of all landholding farmers families.',
        'description_ta': 'விவசாய குடும்பங்களுக்கு ஆண்டுக்கு ₹6,000 நிதியுதவி '
                          '(ரூ.2,000 வீதம் 3 தவணைகளில்) வழங்கும் மத்திய அரசு '
                          'திட்டம்.',
        'description_hi': 'सभी भूमिधारक किसान परिवारों के बैंक खातों में '
                          'प्रत्यक्ष लाभ अंतरण (DBT) के माध्यम से ₹6,000 प्रति '
                          'वर्ष (₹2,000 की 3 समान किस्तों में) की वित्तीय '
                          'सहायता।',
        'benefits': '₹6,000 per annum paid directly to bank accounts via DBT '
                    'in 3 equal installments of ₹2,000.',
        'benefits_ta': 'ஆண்டுக்கு ₹6,000 (3 தவணைகளில் ₹2,000 வீதம் நேரடி வங்கி '
                       'பரிமாற்றம்).',
        'benefits_hi': 'प्रति वर्ष ₹6,000 (₹2,000 की 3 किस्तों में सीधे बैंक '
                       'खाते में डीबीटी द्वारा)।',
        'official_url': 'https://pmkisan.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': ['farmer'],
                                 'landholding': 'Cultivable landholding in the '
                                                "applicant's name",
                                 'excluded': 'Institutional landholders, '
                                             'income tax payees, and '
                                             'constitutional post holders',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Land ownership records / Patta / Land '
                                  'revenue records',
                                  'Active Bank Account seeded with Aadhaar and '
                                  'NPCI DBT enabled',
                                  'Mobile number linked to Aadhaar'],
        'application_mode': 'Online self-registration at pmkisan.gov.in or '
                            'Common Service Centres (CSC)'},
    {   'id': 'ind-agri-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Fasal Bima Yojana (PMFBY)',
        'name_ta': 'பிரதம மந்திரி பயிர் காப்பீட்டுத் திட்டம் (PMFBY)',
        'name_hi': 'प्रधानमंत्री फसल बीमा योजना (पीएमएफबीवाई)',
        'category': 'agriculture',
        'department': 'Ministry of Agriculture & Farmers Welfare, Government '
                      'of India',
        'description': 'Comprehensive crop insurance scheme protecting farmers '
                       'against financial loss caused by natural calamities, '
                       'unseasonal rain, pests, drought, and cyclonic floods.',
        'description_ta': 'இயற்கை பேரிடர், வெள்ளம், வறட்சி மற்றும் பூச்சி '
                          'தாக்குதலால் ஏற்படும் பயிர் சேதங்களுக்கு முழு '
                          'இழப்பீடு வழங்கும் பயிர் காப்பீட்டு திட்டம்.',
        'description_hi': 'सूखा, बाढ़, कीट और बेमौसम बारिश जैसी प्राकृतिक '
                          'आपदाओं से फसल नुकसान होने पर किसानों को व्यापक बीमा '
                          'सुरक्षा एवं त्वरित वित्तीय मुआवजा।',
        'benefits': 'Comprehensive risk coverage with lowest farmer premium: '
                    '2% for Kharif crops, 1.5% for Rabi crops, and 5% for '
                    'commercial/horticultural crops; full balance subsidized '
                    'by Govt.',
        'benefits_ta': 'குறைந்த பிரீமியம்: காரிஃப் பயிர்களுக்கு 2%, ரபி '
                       'பயிர்களுக்கு 1.5%, வணிகப் பயிர்களுக்கு 5%; மீதி முழு '
                       'தொகையை அரசே செலுத்துகிறது.',
        'benefits_hi': 'न्यूनतम प्रीमियम दरें: खरीफ के लिए 2%, रबी के लिए '
                       '1.5%, बागवानी फसलों के लिए 5%; शेष संपूर्ण प्रीमियम '
                       'सरकार वहन करती है।',
        'official_url': 'https://pmfby.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': [   'farmer',
                                                   'sharecropper',
                                                   'tenant farmer'],
                                 'crops': 'Notified food crops, oilseeds, or '
                                          'commercial horticultural crops',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Land Patta / Chitta or Valid Tenancy '
                                  'Agreement',
                                  'Sowing Certificate (Vithaippu Saandrithazh) '
                                  'issued by VAO / Agriculture Officer',
                                  'Bank Passbook copy with IFSC'],
        'application_mode': 'Online at pmfby.gov.in, National Crop Insurance '
                            'Portal, Commercial Banks, or Primary Agricultural '
                            'Cooperative Credit Societies (PACCS)'},
    {   'id': 'ind-agri-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'PM-KUSUM (Pradhan Mantri Kisan Urja Suraksha evam Utthaan '
                'Mahabhiyan)',
        'name_ta': 'பிஎம்-குசும் திட்டம் (விவசாய சோலார் பம்பு மானியம்)',
        'name_hi': 'पीएम-कुसुम योजना (सौर ऊर्जा पंप सब्सिडी)',
        'category': 'agriculture',
        'department': 'Ministry of New and Renewable Energy (MNRE), Government '
                      'of India',
        'description': 'Subsidies up to 60% for farmers to install standalone '
                       'off-grid solar agricultural water pumps and solarize '
                       'existing grid-connected electric pump sets.',
        'description_ta': 'விவசாய நிலங்களில் 60% வரை அரசு மானியத்துடன் '
                          'பாசனத்திற்கான சோலார் மின் மோட்டார் பம்புகள் '
                          'அமைக்கும் திட்டம்.',
        'description_hi': 'किसानों को सिंचाई के लिए 60% तक सरकारी अनुदान पर '
                          'सौर ऊर्जा संचालित वाटर पंप (Solar Pumps) लगाने और '
                          'अतिरिक्त बिजली ग्रिड को बेचने की सुविधा।',
        'benefits': '60% government subsidy (30% Central + 30% State) for '
                    'installing 3HP to 10HP solar agricultural pumps + bank '
                    'loans for 30% of project cost; farmer pays only 10%.',
        'benefits_ta': '60% மானியம் (30% மத்திய அரசு + 30% மாநில அரசு) + 30% '
                       'வங்கிக் கடன்; விவசாயி 10% மட்டும் செலுத்தினால் '
                       'போதுமானது.',
        'benefits_hi': '60% सरकारी सब्सिडी (30% केंद्र + 30% राज्य) + 30% बैंक '
                       'ऋण; किसान को मात्र 10% लागत वहन करनी होती है।',
        'official_url': 'https://pmkusum.mnre.gov.in/',
        'last_verified': '2026-02-28',
        'eligibility_rules': {   'occupation': [   'farmer',
                                                   'group of farmers',
                                                   'panchayat',
                                                   'cooperative'],
                                 'landholding': 'Cultivable land with '
                                                'available water source '
                                                '(borewell/open well)',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Land Patta / Chitta document',
                                  'Water Source Certificate / Well proof',
                                  'Bank Account Details'],
        'application_mode': 'Online through State Nodal Agency (e.g. TEDA / '
                            'Agricultural Engineering Dept in TN) or '
                            'pmkusum.mnre.gov.in'},
    {   'id': 'tn-agri-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Kalaignarin All Village Integrated Agriculture Development '
                'Programme (KAVIADP)',
        'name_ta': 'கலைஞரின் அனைத்து கிராம ஒருங்கிணைந்த வேளாண் வளர்ச்சித் '
                   'திட்டம்',
        'name_hi': 'कलैग्नारिन समग्र ग्रामीण कृषि विकास कार्यक्रम '
                   '(केएवीआईएडीपी)',
        'category': 'agriculture',
        'department': 'Agriculture and Farmers Welfare Department, Government '
                      'of Tamil Nadu',
        'description': 'Comprehensive agricultural transformation program '
                       'converting fallow lands into cultivable land, '
                       'providing micro-irrigation subsidies, high-yield '
                       'seeds, and farm mechanization.',
        'description_ta': 'கிராமங்களில் தரிசு நிலங்களை விளைநிலங்களாக '
                          'மாற்றுதல், சொட்டு நீர் பாசன மானியம், மற்றும் மானிய '
                          'விலையில் வேளாண் உபகரணங்கள் வழங்கும் திட்டம்.',
        'description_hi': 'परती भूमि को कृषि योग्य बनाना, सूक्ष्म सिंचाई पर '
                          '100% तक अनुदान, बीज वितरण और रियायती कृषि उपकरण '
                          'उपलब्ध कराना।',
        'benefits': 'Free soil health testing, 100% subsidy on '
                    'micro-irrigation for small/marginal farmers, certified '
                    'seeds, organic input kits, and farm machinery support.',
        'benefits_ta': 'மண் பரிசோதனை, சிறு/குறு விவசாயிகளுக்கு 100% சொட்டு '
                       'நீர் பாசன மானியம், மானியத்தில் விதை மற்றும் வேளாண் '
                       'கருவிகள்.',
        'benefits_hi': 'निःशुल्क मृदा स्वास्थ्य परीक्षण, लघु/सीमांत किसानों को '
                       'सूक्ष्म सिंचाई पर 100% सब्सिडी, उन्नत बीज व कृषि '
                       'यंत्र।',
        'official_url': 'https://agritech.tnau.ac.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': [   'farmer',
                                                   'agricultural laborer'],
                                 'landholding': 'Owns agricultural land or '
                                                'cultivates in designated '
                                                'village panchayats',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Patta / Chitta copy of agricultural land',
                                  'Aadhaar Card',
                                  'Farmer Registration ID / Uzhavan App '
                                  'Profile',
                                  'Bank Account Passbook'],
        'application_mode': 'Through Uzhavan Mobile App or Local Block '
                            'Assistant Director of Agriculture office'},
    {   'id': 'tn-agri-002',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': "Chief Minister's Uzhavar Pathukappu Thittam (CMUPT)",
        'name_ta': 'முதலமைச்சரின் உழவர் பாதுகாப்புத் திட்டம்',
        'name_hi': 'मुख्यमंत्री किसान सुरक्षा योजना (तमिलनाडु)',
        'category': 'agriculture',
        'department': 'Revenue and Disaster Management Department, Government '
                      'of Tamil Nadu',
        'description': 'Comprehensive social security umbrella providing '
                       'accident relief, natural death assistance, educational '
                       "assistance for farmers' children, marriage grants, and "
                       'old age pension.',
        'description_ta': 'விவசாயிகள் மற்றும் விவசாய தொழிலாளர்களுக்கு விபத்து '
                          'நிவாரணம், இயற்கை மரண உதவி, குழந்தைகள் கல்வி '
                          'உதவித்தொகை மற்றும் முதியோர் ஓய்வூதியம் வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'तमिलनाडु के किसानों एवं कृषि श्रमिकों को दुर्घटना '
                          'बीमा (₹1 लाख तक), प्राकृतिक मृत्यु सहायता, बच्चों '
                          'के लिए शिक्षा छात्रवृत्ति, विवाह अनुदान एवं पेंशन।',
        'benefits': 'Accident death relief up to ₹1,00,000, funeral assistance '
                    'of ₹2,500, marriage assistance of ₹8,000 to ₹10,000, '
                    'education aid up to ₹50,000 for higher studies, and '
                    '₹1,000/month Old Age Pension.',
        'benefits_ta': 'விபத்து மரண இழப்பீடு ₹1,00,000, ஈமச்சடங்கு உதவி '
                       '₹2,500, திருமண உதவி ₹8,000-₹10,000, கல்வி உதவி மற்றும் '
                       'மாதம் ₹1,000 முதியோர் ஓய்வூதியம்.',
        'benefits_hi': 'दुर्घटना मृत्यु पर ₹1 लाख, अंत्येष्टि सहायता ₹2,500, '
                       'विवाह सहायता ₹10,000, उच्च शिक्षा सहायता एवं ₹1,000 '
                       'प्रतिमाह वृद्धावस्था पेंशन।',
        'official_url': 'https://www.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': [   'farmer',
                                                   'small farmer',
                                                   'marginal farmer',
                                                   'agricultural laborer'],
                                 'age_min': 18,
                                 'age_max': 65,
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Uzhavar Pathukappu Thittam Membership '
                                  'Identity Card',
                                  'Aadhaar Card',
                                  'Patta / Chitta or Agricultural Laborer '
                                  'Certificate from VAO',
                                  'Bank Account Passbook'],
        'application_mode': 'Special Tahsildar (Uzhavar Pathukappu Thittam) at '
                            'Taluk Office or e-Sevai centre'},
    {   'id': 'ind-biz-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Mudra Yojana (PMMY)',
        'name_ta': 'பிரதம மந்திரி முத்ரா திட்டம் (PMMY)',
        'name_hi': 'प्रधानमंत्री मुद्रा योजना (पीएमएमवाई)',
        'category': 'business',
        'department': 'Department of Financial Services, Ministry of Finance, '
                      'Government of India',
        'description': 'Collateral-free institutional credit up to ₹20 Lakhs '
                       'to micro and small non-corporate, non-farm enterprises '
                       'under Shishu, Kishore, and Tarun categories.',
        'description_ta': 'குறு மற்றும் சிறு வணிகங்களுக்கு பிணையில்லா கடன் '
                          '(ரூ.50,000 முதல் ரூ.20 லட்சம் வரை) வழங்கும் மத்திய '
                          'அரசு திட்டம்.',
        'description_hi': 'शिशु, किशोर और तरुण श्रेणियों के तहत सूक्ष्म और लघु '
                          'गैर-कॉर्पोरेट, गैर-कृषि उद्यमों को ₹20 लाख तक का '
                          'संपार्श्विक-मुक्त (बिना गारंटी) ऋण।',
        'benefits': 'Collateral-free loans: Shishu (up to ₹50,000), Kishore '
                    '(₹50,001 to ₹5 Lakhs), Tarun (₹5 Lakhs to ₹20 Lakhs) at '
                    'reasonable bank interest rates.',
        'benefits_ta': 'பிணையில்லா கடன்: சிசு (ரூ.50,000 வரை), கிஷோர் (ரூ.5 '
                       'லட்சம் வரை), தருண் (ரூ.20 லட்சம் வரை).',
        'benefits_hi': 'बिना गारंटी ऋण: शिशु (₹50,000 तक), किशोर (₹5 लाख तक), '
                       'तरुण (₹20 लाख तक)।',
        'official_url': 'https://www.mudra.org.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'applicant_type': [   'small business owner',
                                                       'entrepreneur',
                                                       'artisan',
                                                       'shopkeeper',
                                                       'trader'],
                                 'sector': 'Non-farm manufacturing, trading, '
                                           'or service enterprise',
                                 'min_age': 18,
                                 'state_resident': 'All India'},
        'required_documents': [   'Proof of Identity (Aadhaar / Voter ID / PAN '
                                  'Card)',
                                  'Proof of Residence',
                                  'Business registration / Trade license / '
                                  'Udyam Registration Certificate',
                                  'Project report & Quotation of '
                                  'machinery/items to be purchased',
                                  'Bank statement for last 6 months'],
        'application_mode': 'Online through Udyamimitra portal '
                            '(udyamimitra.in) or any Public/Private Sector '
                            'Bank'},
    {   'id': 'ind-biz-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'PM Vishwakarma Scheme',
        'name_ta': 'பிஎம் விஸ்வகர்மா திட்டம்',
        'name_hi': 'पीएम विश्वकर्मा योजना',
        'category': 'business',
        'department': 'Ministry of Micro, Small and Medium Enterprises (MSME), '
                      'Government of India',
        'description': 'Holistic support to traditional artisans and '
                       'craftspeople including PM Vishwakarma Certificate & '
                       'ID, skill training, ₹15,000 toolkit incentive, and '
                       'collateral-free enterprise loans up to ₹3 Lakhs.',
        'description_ta': 'பாரம்பரிய கைவினைஞர்களுக்கு ரூ.15,000 உபகரண உதவி '
                          'மற்றும் ரூ.3 லட்சம் வரை குறைந்த வட்டி கடன் வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'पारंपरिक कारीगरों और शिल्पकारों को पीएम विश्वकर्मा '
                          'प्रमाण पत्र, कौशल प्रशिक्षण, ₹15,000 टूलकिट अनुदान '
                          'और 5% रियायती ब्याज पर ₹3 लाख तक का ऋण।',
        'benefits': '₹15,000 toolkit grant + Basic and advanced training with '
                    '₹500/day stipend + Enterprise loans up to ₹3,00,000 at '
                    'concessional 5% interest.',
        'benefits_ta': 'ரூ.15,000 இலவச உபகரண உதவி, நாள் ஒன்றுக்கு ரூ.500 '
                       'உதவித்தொகையுடன் பயிற்சி, 5% வட்டியில் ரூ.3 லட்சம் '
                       'கடன்.',
        'benefits_hi': '₹15,000 टूलकिट अनुदान, ₹500 प्रतिदिन स्टाइपेंड के साथ '
                       'प्रशिक्षण एवं मात्र 5% ब्याज पर ₹3 लाख तक ऋण।',
        'official_url': 'https://pmvishwakarma.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': [   'artisan',
                                                   'craftsperson',
                                                   'carpenter',
                                                   'blacksmith',
                                                   'potter',
                                                   'sculptor',
                                                   'cobbler',
                                                   'mason',
                                                   'barber',
                                                   'tailor'],
                                 'min_age': 18,
                                 'family_limit': 'One member per family',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Mobile number linked to Aadhaar',
                                  'Bank Account details',
                                  'Ration Card / Family details'],
        'application_mode': 'Biometric registration at nearest Common Service '
                            'Centre (CSC) on pmvishwakarma.gov.in'},
    {   'id': 'ind-biz-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': "Prime Minister's Employment Generation Programme (PMEGP)",
        'name_ta': 'பிரதமரின் வேலைவாய்ப்பு உருவாக்கும் திட்டம் (PMEGP)',
        'name_hi': 'प्रधानमंत्री रोजगार सृजन कार्यक्रम (पीएमईजीपी)',
        'category': 'business',
        'department': 'Ministry of MSME & Khadi and Village Industries '
                      'Commission (KVIC), Government of India',
        'description': 'Major credit-linked subsidy program providing '
                       'financial assistance to set up new micro-enterprises '
                       'in manufacturing and service sectors with central '
                       'government subsidies up to 35%.',
        'description_ta': 'புதிய உற்பத்தி மற்றும் சேவை நிறுவனங்கள் தொடங்க '
                          'மத்திய அரசு 35% வரை மானியம் வழங்கும் கடன் திட்டம்.',
        'description_hi': 'विनिर्माण और सेवा क्षेत्र में नए सूक्ष्म उद्यम '
                          'स्थापित करने के लिए केंद्र सरकार द्वारा 15% से 35% '
                          'तक सब्सिडी युक्त बैंक ऋण योजना।',
        'benefits': 'Project cost up to ₹50 Lakhs for manufacturing and ₹20 '
                    'Lakhs for service sector; government margin money subsidy '
                    'of 25% (Urban) to 35% (Rural/Special Categories).',
        'benefits_ta': 'உற்பத்திக்கு ரூ.50 லட்சம், சேவைக்கு ரூ.20 லட்சம் வரை '
                       'திட்ட மதிப்பீடு; 25% முதல் 35% வரை அரசு மானியம்.',
        'benefits_hi': 'विनिर्माण में ₹50 लाख और सेवा में ₹20 लाख तक परियोजना '
                       'लागत; 25% से 35% तक सरकारी सब्सिडी।',
        'official_url': 'https://www.kviconline.gov.in/pmegpeportal/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'min_age': 18,
                                 'qualification': 'At least 8th standard pass '
                                                  'for projects above ₹10 '
                                                  'Lakhs (manufacturing) / ₹5 '
                                                  'Lakhs (service)',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card & PAN Card',
                                  'Educational Qualification Certificate (8th '
                                  '/ 10th / Degree)',
                                  'Detailed Project Report (DPR)',
                                  'Community / Caste Certificate (for 35% '
                                  'special category subsidy)',
                                  'Rural Area Certificate from local '
                                  'authority'],
        'application_mode': 'Online application on KVIC e-Portal '
                            '(kviconline.gov.in/pmegpeportal)'},
    {   'id': 'ind-biz-004',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Stand-Up India Scheme',
        'name_ta': 'ஸ்டாண்ட்-அப் இந்தியா திட்டம்',
        'name_hi': 'स्टैंड-अप इंडिया योजना',
        'category': 'business',
        'department': 'Department of Financial Services, Ministry of Finance, '
                      'Government of India',
        'description': 'Bank loans between ₹10 Lakhs and ₹1 Crore to at least '
                       'one Scheduled Caste (SC) or Scheduled Tribe (ST) '
                       'borrower and at least one Woman borrower per bank '
                       'branch for greenfield enterprises.',
        'description_ta': 'பட்டியலின (SC/ST) மற்றும் பெண் தொழில்முனைவோர் புதிய '
                          'தொழில் தொடங்க ரூ.10 லட்சம் முதல் ரூ.1 கோடி வரை '
                          'வங்கிக் கடன் வழங்கும் திட்டம்.',
        'description_hi': 'अनुसूचित जाति (SC), अनुसूचित जनजाति (ST) एवं महिला '
                          'उद्यमियों को ग्रीनफील्ड उद्यम स्थापित करने हेतु ₹10 '
                          'लाख से ₹1 करोड़ तक का बैंक ऋण।',
        'benefits': 'Composite loan (term loan and working capital) between '
                    '₹10 Lakhs and ₹100 Lakhs covering up to 85% of project '
                    'cost with repayment tenure up to 7 years.',
        'benefits_ta': 'ரூ.10 லட்சம் முதல் ரூ.1 கோடி வரை வணிக கடன், திட்ட '
                       'மதிப்பீட்டில் 85% வரை நிதி உதவி, 7 ஆண்டுகள் திருப்பிச் '
                       'செலுத்தும் காலம்.',
        'benefits_hi': '₹10 लाख से ₹1 करोड़ तक कंपोजिट लोन, परियोजना लागत का '
                       '85% तक वित्तपोषण एवं 7 वर्ष की पुनर्भुगतान अवधि।',
        'official_url': 'https://www.standupmitra.in/',
        'last_verified': '2026-02-28',
        'eligibility_rules': {   'category_or_gender': 'SC / ST or Woman '
                                                       'entrepreneur',
                                 'min_age': 18,
                                 'nature_of_enterprise': 'Greenfield '
                                                         'enterprise in '
                                                         'manufacturing, '
                                                         'services, or trading '
                                                         'sector',
                                 'state_resident': 'All India'},
        'required_documents': [   'Proof of Identity & Address (Aadhaar / '
                                  'Passport / Voter ID)',
                                  'Caste Certificate (for SC/ST applicants)',
                                  'Detailed Project Report with business '
                                  'quotations',
                                  'Company incorporation documents / '
                                  'Partnership deed (if applicable)'],
        'application_mode': 'Online via Stand-Up Mitra portal '
                            '(standupmitra.in) or directly at any Scheduled '
                            'Commercial Bank branch'},
    {   'id': 'ind-biz-005',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': "PM SVANidhi (PM Street Vendor's AtmaNirbhar Nidhi)",
        'name_ta': 'பிஎம் ஸ்வநிதி (சாலையோர வியாபாரிகள் சுயசார்பு நிதி)',
        'name_hi': 'पीएम स्वनिधि (स्ट्रीट वेंडर्स आत्मनिर्भर निधि)',
        'category': 'business',
        'department': 'Ministry of Housing and Urban Affairs (MoHUA), '
                      'Government of India',
        'description': 'Special micro-credit facility providing affordable, '
                       'collateral-free working capital loans of ₹10,000, '
                       '₹20,000, and ₹50,000 with a 7% interest subsidy to '
                       'urban and peri-urban street vendors.',
        'description_ta': 'சாலையோர சிறு வியாபாரிகளுக்கு ரூ.10,000, ரூ.20,000 '
                          'மற்றும் ரூ.50,000 பிணையில்லா குறைந்த வட்டி நடைமுறை '
                          'மூலதன கடன் திட்டம்.',
        'description_hi': 'सड़क किनारे रेहड़ी-पटरी विक्रेताओं (स्ट्रीट '
                          'वेंडर्स) को व्यवसाय विस्तार हेतु ₹10,000, ₹20,000 '
                          'और ₹50,000 का संपार्श्विक-मुक्त ऋण व 7% ब्याज '
                          'सब्सिडी।',
        'benefits': '1st tranche: ₹10,000; 2nd tranche on timely repayment: '
                    '₹20,000; 3rd tranche: ₹50,000. 7% interest subsidy '
                    'credited directly to bank account + up to ₹1,200 annual '
                    'cashback on digital transactions.',
        'benefits_ta': '1-வது தவணை: ரூ.10,000, 2-வது தவணை: ரூ.20,000, 3-வது '
                       'தவணை: ரூ.50,000. 7% வட்டி மானியம் + டிஜிட்டல் '
                       'பரிவர்த்தனைகளுக்கு கேஷ்பேக்.',
        'benefits_hi': 'प्रथम किस्त: ₹10,000, द्वितीय किस्त: ₹20,000, तृतीय '
                       'किस्त: ₹50,000; समय पर भुगतान पर 7% ब्याज सब्सिडी और '
                       'डिजिटल कैशबैक।',
        'official_url': 'https://pmsvanidhi.mohua.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': [   'street vendor',
                                                   'hawker',
                                                   'thelawala',
                                                   'fruits/vegetable seller',
                                                   'tea stall owner'],
                                 'area': 'Urban, semi-urban, or rural vendor '
                                         'vending in urban boundaries',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card linked to Mobile Number',
                                  'Certificate of Vending (CoV) / Identity '
                                  'Card issued by Urban Local Body (ULB) / '
                                  'Town Vending Committee (TVC) or Letter of '
                                  'Recommendation (LoR)',
                                  'Bank Account Passbook'],
        'application_mode': 'Online at pmsvanidhi.mohua.gov.in, via PM '
                            'SVANidhi Mobile App, or at Common Service Centres '
                            '(CSC)'},
    {   'id': 'tn-biz-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Unemployed Youth Employment Generation Programme (UYEGP)',
        'name_ta': 'வேலைவாய்ப்பற்ற இளைஞர்களுக்கான வேலைவாய்ப்பு உருவாக்கும் '
                   'திட்டம் (UYEGP)',
        'name_hi': 'बेरोजगार युवा रोजगार सृजन कार्यक्रम (यूवाईईजीपी)',
        'category': 'business',
        'department': 'Micro, Small and Medium Enterprises (MSME) Department, '
                      'Government of Tamil Nadu / DIC',
        'description': 'Subsidy-linked loan scheme to help educated unemployed '
                       'youths start micro-enterprises in manufacturing, '
                       'service, or business sectors.',
        'description_ta': 'வேலைவாய்ப்பற்ற படித்த இளைஞர்கள் குறுந்தொழில் தொடங்க '
                          'மானியத்துடன் கூடிய வங்கிக் கடன் திட்டம்.',
        'description_hi': 'शिक्षित बेरोजगार युवाओं को विनिर्माण, सेवा या '
                          'व्यापार में सूक्ष्म उद्यम शुरू करने हेतु 25% सरकारी '
                          'सब्सिडी युक्त बैंक ऋण योजना।',
        'benefits': 'Loan up to ₹15 Lakhs for manufacturing, ₹5 Lakhs for '
                    'service, ₹5 Lakhs for business with government subsidy of '
                    '25% (up to ₹1.25 Lakhs).',
        'benefits_ta': 'உற்பத்திக்கு ரூ.15 லட்சம் வரை, சேவை மற்றும் '
                       'வணிகத்திற்கு ரூ.5 லட்சம் வரை கடன்; 25% அரசு மானியம்.',
        'benefits_hi': 'विनिर्माण में ₹15 लाख, सेवा/व्यापार में ₹5 लाख तक ऋण; '
                       '25% सरकारी सब्सिडी।',
        'official_url': 'https://www.msmeonline.tn.gov.in/uyegp/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age_min': 18,
                                 'age_max': 45,
                                 'min_qualification': 'Pass in 8th Standard',
                                 'annual_family_income_max': 500000,
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Educational Qualification Certificate (8th '
                                  '/ 10th / 12th / Degree)',
                                  'Community Certificate',
                                  'Nativity / Residence Certificate',
                                  'Detailed Project Report (DPR) / Cost '
                                  'estimate for proposed business',
                                  'Aadhaar Card'],
        'application_mode': 'Online submission via msmeonline.tn.gov.in/uyegp '
                            'followed by District Industries Centre (DIC) '
                            'interview'},
    {   'id': 'tn-biz-002',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'New Entrepreneur-cum-Enterprise Development Scheme (NEEDS)',
        'name_ta': 'புதிய தொழில்முனைவோர் மற்றும் தொழில் நிறுவன மேம்பாட்டு '
                   'திட்டம் (NEEDS)',
        'name_hi': 'नवीन उद्यमी एवं उद्यम विकास योजना (नीड्स)',
        'category': 'business',
        'department': 'MSME Department, Government of Tamil Nadu',
        'description': 'Assists first-generation educated entrepreneurs to set '
                       'up new manufacturing or service enterprises with '
                       'capital subsidy and interest subvention.',
        'description_ta': 'முதல் தலைமுறை தொழில்முனைவோர் புதிய உற்பத்தி மற்றும் '
                          'சேவை நிறுவனங்களை தொடங்க 25% மானியத்துடன் கூடிய கடன் '
                          'உதவி.',
        'description_hi': 'प्रथम पीढ़ी के शिक्षित उद्यमियों को नए विनिर्माण या '
                          'सेवा उद्यम शुरू करने के लिए 25% पूंजीगत सब्सिडी '
                          '(₹75 लाख तक) तथा 3% ब्याज छूट।',
        'benefits': '25% capital subsidy on project cost (up to ₹75 Lakhs) and '
                    '3% interest subvention for projects sized between ₹10 '
                    'Lakhs and ₹5 Crores.',
        'benefits_ta': 'திட்ட மதிப்பீட்டில் 25% மானியம் (ரூ.75 லட்சம் வரை) '
                       'மற்றும் 3% வட்டி குறைப்பு சலுகை.',
        'benefits_hi': 'परियोजना लागत पर 25% पूंजीगत सब्सिडी (अधिकतम ₹75 लाख) '
                       'एवं 3% ब्याज छूट।',
        'official_url': 'https://www.msmeonline.tn.gov.in/needs/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age_min': 21,
                                 'age_max': 45,
                                 'applicant_type': [   'first-generation '
                                                       'entrepreneur'],
                                 'education': 'Degree / Diploma / ITI / '
                                              'Vocational Certificate holder',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Degree / Diploma Certificate',
                                  'Detailed Project Report (DPR) with '
                                  'machinery quotations',
                                  'Land / Building document or Lease agreement',
                                  'Community & Nativity Certificates',
                                  'Aadhaar & PAN Card'],
        'application_mode': 'Online application via msmeonline.tn.gov.in/needs '
                            'followed by District Screening Committee '
                            'interview'},
    {   'id': 'ind-edu-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Central Sector Scheme of Scholarships for College and '
                'University Students (CSSS)',
        'name_ta': 'மத்திய அரசு கல்லூரி மற்றும் பல்கலைக்கழக மாணவர் கல்வி '
                   'உதவித்தொகை திட்டம் (CSSS)',
        'name_hi': 'कॉलेज और विश्वविद्यालय के छात्रों के लिए केंद्रीय क्षेत्र '
                   'छात्रवृत्ति योजना (सीएसएसएस)',
        'category': 'education',
        'department': 'Department of Higher Education, Ministry of Education, '
                      'Government of India',
        'description': 'Scholarships for meritorious students from low-income '
                       'families pursuing regular graduate and post-graduate '
                       'courses in colleges and universities.',
        'description_ta': 'பல்கலைக்கழக மற்றும் கல்லூரி மாணவர்களுக்கு '
                          'ஆண்டுதோறும் ₹12,000 முதல் ₹20,000 வரை உதவித்தொகை '
                          'வழங்கும் மத்திய அரசு திட்டம்.',
        'description_hi': 'कॉलेजों और विश्वविद्यालयों में नियमित स्नातक और '
                          'स्नातकोत्तर पाठ्यक्रम कर रहे कम आय वाले मेधावी '
                          'छात्रों के लिए वार्षिक छात्रवृत्ति।',
        'benefits': '₹12,000 per annum at graduation level for the first 3 '
                    'years and ₹20,000 per annum at post-graduation level '
                    'directly into bank account via DBT.',
        'benefits_ta': 'இளங்கலை பட்டப்படிப்பிற்கு ஆண்டுக்கு ₹12,000 (3 '
                       'ஆண்டுகள்) மற்றும் முதுகலை படிப்பிற்கு ஆண்டுக்கு '
                       '₹20,000 உதவித்தொகை.',
        'benefits_hi': 'स्नातक स्तर पर प्रथम 3 वर्षों हेतु ₹12,000 प्रति वर्ष '
                       'तथा स्नातकोत्तर स्तर पर ₹20,000 प्रति वर्ष प्रत्यक्ष '
                       'बैंक अंतरण।',
        'official_url': 'https://scholarships.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'education_level': [   'undergraduate',
                                                        'postgraduate',
                                                        'college'],
                                 'marks_threshold': 'Above 80th percentile in '
                                                    'relevant stream in Class '
                                                    '12th board examination',
                                 'annual_family_income_max': 450000,
                                 'state_resident': 'All India'},
        'required_documents': [   'Class 12th Board Marksheet',
                                  'Income Certificate issued by competent '
                                  'Revenue Authority',
                                  'College Bonafide Certificate / Admission '
                                  'Fee Receipt',
                                  'Aadhaar Card linked to Bank Account'],
        'application_mode': 'Online application through National Scholarship '
                            'Portal (scholarships.gov.in)'},
    {   'id': 'ind-edu-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'National Means-cum-Merit Scholarship Scheme (NMMSS)',
        'name_ta': 'தேசிய வருவாய்வழி மற்றும் தகுதிப் படிப்புதவித் தொகை திட்டம் '
                   '(NMMSS)',
        'name_hi': 'राष्ट्रीय साधन-सह-योग्यता छात्रवृत्ति योजना (एनएमएमएसएस)',
        'category': 'education',
        'department': 'Department of School Education & Literacy, Ministry of '
                      'Education, Government of India',
        'description': 'Financial assistance to meritorious students of '
                       'economically weaker sections to arrest their drop out '
                       'at class 8 and encourage them to continue education up '
                       'to class 12.',
        'description_ta': 'பொருளாதாரத்தில் பின்தங்கிய ஏழை எளிய மாணவர்கள் '
                          'பள்ளிப் படிப்பை இடைநிற்றல் இன்றி 12-ம் வகுப்பு வரை '
                          'தொடர ஆண்டுக்கு ₹12,000 உதவித்தொகை வழங்கும் திட்டம்.',
        'description_hi': 'आर्थिक रूप से कमजोर वर्ग के मेधावी विद्यार्थियों को '
                          'कक्षा 8 के बाद पढ़ाई छोड़ने से रोकने और कक्षा 12 तक '
                          'शिक्षा जारी रखने हेतु ₹12,000 वार्षिक छात्रवृत्ति।',
        'benefits': '₹12,000 per annum (₹1,000 per month) from Class 9 to '
                    "Class 12 disbursed directly to students' bank accounts "
                    'via Public Financial Management System (PFMS).',
        'benefits_ta': '9-ம் வகுப்பு முதல் 12-ம் வகுப்பு வரை ஆண்டுக்கு ₹12,000 '
                       '(மாதம் ₹1,000 வீதம்) நேரடி வங்கி பரிமாற்றம்.',
        'benefits_hi': 'कक्षा 9 से 12 तक ₹12,000 प्रति वर्ष (₹1,000 प्रति माह) '
                       'डीबीटी के माध्यम से सीधे छात्र के बैंक खाते में।',
        'official_url': 'https://scholarships.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'education_level': [   'school student',
                                                        'class 8 pass',
                                                        'classes 9 to 12'],
                                 'school_type': 'Government, Local Body, or '
                                                'Government-aided school',
                                 'exam_passed': 'Selection in State level '
                                                'NMMSS examination',
                                 'annual_family_income_max': 350000,
                                 'state_resident': 'All India'},
        'required_documents': [   'Class 7th / 8th Marksheet',
                                  'NMMSS Hall Ticket / Selection Certificate',
                                  'Income Certificate (Income not exceeding '
                                  '₹3,50,000 per annum)',
                                  'Aadhaar Card and Student Bank Account '
                                  'details'],
        'application_mode': 'Online registration through National Scholarship '
                            'Portal (scholarships.gov.in)'},
    {   'id': 'tn-edu-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Pudhumai Penn Scheme (Moovalur Ramamirtham Ammaiyar Higher '
                'Education Assurance Scheme)',
        'name_ta': 'புதுமைப் பெண் திட்டம் (மூவலூர் ராமாமிர்தம் அம்மையார்)',
        'name_hi': 'पुधुमई पेन योजना (मूवलूर रामामिरथम अम्मैयार उच्च शिक्षा '
                   'योजना)',
        'category': 'education',
        'department': 'Social Welfare and Women Empowerment Department, '
                      'Government of Tamil Nadu',
        'description': 'Financial assistance of ₹1,000 per month directly '
                       'deposited to bank accounts of girl students pursuing '
                       'higher education until completion.',
        'description_ta': 'அரசுப் பள்ளிகளில் படித்து உயர்கல்வி பயிலும் '
                          'மாணவிகளுக்கு மாதம் ₹1,000 நிதியுதவி வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'कक्षा 6 से 12 तक सरकारी स्कूलों में पढ़कर उच्च '
                          'शिक्षा (कॉलेज/डिप्लोमा/आईटीआई) प्राप्त करने वाली '
                          'छात्राओं को ₹1,000 प्रति माह की वित्तीय सहायता।',
        'benefits': '₹1,000 per month through direct bank transfer until the '
                    'completion of degree/diploma/ITI course.',
        'benefits_ta': 'பட்டப்படிப்பு அல்லது டிப்ளமோ முடியும் வரை மாதம் ₹1,000 '
                       'வங்கி கணக்கில் செலுத்தப்படும்.',
        'benefits_hi': 'डिग्री या डिप्लोमा पूर्ण होने तक ₹1,000 प्रति माह सीधे '
                       'बैंक खाते में प्रदान किया जाता है।',
        'official_url': 'https://umis.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': ['female'],
                                 'education_level': [   'undergraduate',
                                                        'diploma',
                                                        'iti',
                                                        'college'],
                                 'prior_schooling': 'Must have studied in '
                                                    'Government Schools from '
                                                    '6th to 12th standard in '
                                                    'Tamil Nadu',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Aadhaar Card',
                                  '10th & 12th Marksheets / School Study '
                                  'Certificate (classes 6 to 12 in Govt '
                                  'School)',
                                  'College Bonafide Certificate / Admission '
                                  'confirmation',
                                  'Active Bank Account Passbook seeded with '
                                  'Aadhaar'],
        'application_mode': 'Online through College Nodal Officer via UMIS '
                            'Higher Education Portal (umis.tn.gov.in)'},
    {   'id': 'tn-edu-002',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Tamil Pudhalvan Scheme',
        'name_ta': 'தமிழ்ப் புதல்வன் திட்டம்',
        'name_hi': 'तमिल पुधलवन योजना',
        'category': 'education',
        'department': 'Higher Education Department, Government of Tamil Nadu',
        'description': 'Financial aid of ₹1,000 per month for male students '
                       'from government schools pursuing higher education '
                       '(college/polytechnic/engineering/arts/science).',
        'description_ta': 'அரசுப் பள்ளிகளில் 6 முதல் 12-ம் வகுப்பு வரை படித்து '
                          'உயர்கல்வி சேரும் மாணவர்களுக்கு மாதம் ₹1,000 '
                          'வழங்கும் திட்டம்.',
        'description_hi': 'सरकारी स्कूलों से 6वीं से 12वीं तक पढ़ाई कर उच्च '
                          'शिक्षा में प्रवेश लेने वाले छात्रों को किताबें और '
                          'स्टेशनरी खरीदने हेतु ₹1,000 प्रति माह की सहायता।',
        'benefits': "₹1,000 per month deposited into the student's bank "
                    'account to purchase textbooks, notebooks, and learning '
                    'materials.',
        'benefits_ta': 'கல்லூரி படிப்பு முடியும் வரை புத்தகங்கள் மற்றும் கல்வி '
                       'உபகரணங்கள் வாங்க மாதம் ₹1,000 உதவித்தொகை.',
        'benefits_hi': 'उच्च शिक्षा पूर्ण होने तक किताबें व अध्ययन सामग्री '
                       'खरीदने हेतु ₹1,000 प्रति माह छात्रवृत्ति।',
        'official_url': 'https://umis.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': ['male'],
                                 'education_level': [   'undergraduate',
                                                        'diploma',
                                                        'iti',
                                                        'college',
                                                        'engineering'],
                                 'prior_schooling': 'Studied 6th to 12th '
                                                    'standard in Government or '
                                                    'Govt-aided (Tamil medium) '
                                                    'schools in Tamil Nadu',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Aadhaar Card',
                                  'Govt School Study Certificate (Classes '
                                  '6-12)',
                                  'College Identity Card / Bonafide '
                                  'Certificate',
                                  'Bank Account linked to Aadhaar'],
        'application_mode': 'Applied through designated College Nodal Officers '
                            'on UMIS Portal (umis.tn.gov.in)'},
    {   'id': 'tn-edu-003',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': "Chief Minister's Breakfast Scheme (Mudhalvarin Kaalai Unavu "
                'Thittam)',
        'name_ta': 'முதலமைச்சரின் காலை உணவுத் திட்டம்',
        'name_hi': 'मुख्यमंत्री नाश्ता योजना (मुधलवरिन कलई उनवु थित्तम)',
        'category': 'education',
        'department': 'Social Welfare and Women Empowerment & School Education '
                      'Dept, Government of Tamil Nadu',
        'description': 'Pioneering state program providing free hot, '
                       'nutritious, wholesome morning breakfast to all primary '
                       'school students studying in classes 1 to 5 in '
                       'government schools.',
        'description_ta': 'அரசு தொடக்கப் பள்ளிகளில் 1 முதல் 5-ம் வகுப்பு வரை '
                          'பயிலும் அனைத்து குழந்தைகளுக்கும் இலவச சூடான சத்தான '
                          'காலை உணவு வழங்கும் திட்டம்.',
        'description_hi': 'तमिलनाडु के सभी सरकारी प्राथमिक विद्यालयों में '
                          'कक्षा 1 से 5 तक पढ़ने वाले सभी बच्चों को निःशुल्क '
                          'पौष्टिक गर्म नाश्ता प्रदान करने की योजना।',
        'benefits': 'Nutritious cooked morning meal (Pongal, Kichadi, Rava '
                    'Upma, Sambar, Vegetable Pulao) served every school '
                    'working day to eliminate classroom hunger and boost '
                    'attendance.',
        'benefits_ta': 'பள்ளி வேலை நாட்களில் சூடான ஊட்டச்சத்து நிறைந்த காலை '
                       'உணவு (பொங்கல், கிச்சடி, உப்புமா, சாம்பார்) இலவசமாக '
                       'வழங்கப்படுகிறது.',
        'benefits_hi': 'विद्यालय दिवसों में प्रतिदिन पौष्टिक नाश्ता निःशुल्क '
                       'उपलब्ध कराया जाता है।',
        'official_url': 'https://www.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'education_level': [   'primary school '
                                                        'student',
                                                        'class 1 to 5'],
                                 'school_type': 'Government Primary School in '
                                                'Tamil Nadu',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Government Primary School Student Admission '
                                  'Register Record / EMIS Number'],
        'application_mode': 'Universal automatic enrollment in all Government '
                            'Primary Schools across Tamil Nadu'},
    {   'id': 'ind-health-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)',
        'name_ta': 'ஆயுஷ்மான் பாரத் - பிரதம மந்திரி ஜன் ஆரோக்கிய திட்டம் '
                   '(AB-PMJAY)',
        'name_hi': 'आयुष्मान भारत - प्रधानमंत्री जन आरोग्य योजना '
                   '(एबी-पीएमजेएवाई)',
        'category': 'healthcare',
        'department': 'National Health Authority (NHA), Ministry of Health & '
                      'Family Welfare, Government of India',
        'description': "World's largest government-funded healthcare assurance "
                       'scheme offering health cover of ₹5 Lakhs per family '
                       'per year for secondary and tertiary care '
                       'hospitalization.',
        'description_ta': 'ஏழை எளிய குடும்பங்களுக்கு ஆண்டுக்கு ₹5 லட்சம் வரை '
                          'கட்டணமில்லா மருத்துவ சிகிச்சை வழங்கும் மத்திய அரசு '
                          'காப்பீட்டு திட்டம்.',
        'description_hi': 'द्वितीयक और तृतीयक अस्पताल में भर्ती के लिए प्रति '
                          'परिवार प्रति वर्ष ₹5 लाख का कैशलेस स्वास्थ्य बीमा '
                          'कवर।',
        'benefits': 'Cashless and paperless access to healthcare services up '
                    'to ₹5,00,000 per family per year in empaneled public and '
                    'private hospitals across India.',
        'benefits_ta': 'ஆண்டுக்கு ₹5 லட்சம் வரை இந்தியா முழுவதும் உள்ள அரசு '
                       'மற்றும் தனியார் மருத்துவமனைகளில் கட்டணமில்லா பணமில்லா '
                       'சிகிச்சை.',
        'benefits_hi': 'प्रति परिवार प्रति वर्ष ₹5 लाख तक का कैशलेस अस्पताल '
                       'उपचार देश भर के पैनलबद्ध सरकारी और निजी अस्पतालों में।',
        'official_url': 'https://beneficiary.nha.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'socio_economic': 'Identified deprived rural '
                                                   'and urban occupational '
                                                   'categories under SECC 2011 '
                                                   'or NFSA ration card',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Ration Card / PMJAY Family ID',
                                  'Mobile number'],
        'application_mode': 'Verification & Ayushman Card generation via '
                            'beneficiary.nha.gov.in or nearest hospital kiosk'},
    {   'id': 'tn-health-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': "Chief Minister's Comprehensive Health Insurance Scheme "
                '(CMCHIS)',
        'name_ta': 'முதலமைச்சரின் விரிவான மருத்துவக் காப்பீட்டுத் திட்டம் '
                   '(CMCHIS)',
        'name_hi': 'मुख्यमंत्री व्यापक स्वास्थ्य बीमा योजना (सीएमसीएचआईएस)',
        'category': 'healthcare',
        'department': 'Health and Family Welfare Department, Government of '
                      'Tamil Nadu',
        'description': 'Health insurance coverage up to ₹5 Lakhs per family '
                       'per year for inpatient care, specialized surgeries, '
                       'and diagnostic procedures in empaneled hospitals.',
        'description_ta': 'ஏழை குடும்பங்களுக்கு ஆண்டுக்கு ₹5 லட்சம் வரை '
                          'கட்டணமில்லா மருத்துவ சிகிச்சை வழங்கும் காப்பீட்டு '
                          'திட்டம்.',
        'description_hi': 'सरकारी एवं निजी सूचीबद्ध अस्पतालों में प्रति परिवार '
                          'प्रति वर्ष ₹5 लाख तक का कैशलेस अस्पताल उपचार कवर।',
        'benefits': 'Cashless hospital care up to ₹5,00,000 per family per '
                    'year covering 1,090 medical and surgical procedures '
                    'across Tamil Nadu.',
        'benefits_ta': 'ஆண்டுக்கு ₹5 லட்சம் வரை அரசு மற்றும் தனியார் '
                       'மருத்துவமனைகளில் பணமில்லா சிகிச்சை.',
        'benefits_hi': 'प्रति परिवार प्रति वर्ष ₹5 लाख तक का कैशलेस अस्पताल '
                       'उपचार।',
        'official_url': 'https://www.cmchistn.com/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'annual_family_income_max': 120000,
                                 'ration_card': 'Valid Tamil Nadu Smart Ration '
                                                'Card',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Tamil Nadu Smart Family Card (Ration Card)',
                                  'Income Certificate (Annual family income '
                                  'below ₹1,20,000)',
                                  'Aadhaar Card of family members',
                                  'Village Administrative Officer (VAO) '
                                  'Certificate'],
        'application_mode': 'Smart Card generation at District Collectorate '
                            'Kiosk or Taluk e-Sevai centre'},
    {   'id': 'tn-health-002',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Innuyir Kaappom Thittam - Nammai Kaakkum 48 (NK48)',
        'name_ta': 'இன்னுயிர் காப்போம் திட்டம் - நம்மை காக்கும் 48',
        'name_hi': 'इन्नुयिर काप्पोम योजना - नम्मई काक्कुम 48 (सड़क दुर्घटना '
                   'आपातकालीन उपचार)',
        'category': 'healthcare',
        'department': 'Health and Family Welfare Department, Government of '
                      'Tamil Nadu',
        'description': 'First-of-its-kind emergency life-saving initiative '
                       'providing 100% cashless medical treatment up to '
                       '₹1,00,000 for the first 48 hours for any road traffic '
                       'accident victim, regardless of nationality or ration '
                       'card.',
        'description_ta': 'சாலை விபத்தில் சிக்குபவர்களுக்கு முதல் 48 மணி '
                          'நேரத்திற்கான அவசர சிகிச்சை கட்டணமின்றி ரூ.1 லட்சம் '
                          'வரை இலவசமாக வழங்கும் திட்டம்.',
        'description_hi': 'तमिलनाडु में सड़क दुर्घटना के शिकार किसी भी व्यक्ति '
                          'को पहले 48 घंटों में ₹1 लाख तक का 100% निःशुल्क '
                          'आपातकालीन जीवन रक्षक चिकित्सा उपचार।',
        'benefits': 'Free emergency stabilization, surgical interventions, and '
                    'critical ICU care up to ₹1,00,000 across 680+ empaneled '
                    'government and private network hospitals across Tamil '
                    'Nadu.',
        'benefits_ta': 'முதல் 48 மணி நேர அவசர சிகிச்சைக்கு ரூ.1 லட்சம் வரை '
                       'அரசு மற்றும் தனியார் மருத்துவமனைகளில் முழுமையான இலவச '
                       'சிகிச்சை.',
        'benefits_hi': 'पहले 48 घंटों में ₹1 लाख तक का संपूर्ण आपातकालीन उपचार '
                       'निःशुल्क उपलब्ध।',
        'official_url': 'https://cmchistn.com/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'incident': 'Any individual who meets with a '
                                             'road traffic accident within the '
                                             'territory of Tamil Nadu',
                                 'ration_card_required': False,
                                 'state_resident': 'Anyone in Tamil Nadu '
                                                   '(residents, tourists, and '
                                                   'other state citizens)'},
        'required_documents': [   'No prior documentation required at time of '
                                  'admission; treated on emergency basis'],
        'application_mode': 'Instant emergency admission through 108 Ambulance '
                            'service or direct walk-in to empaneled hospital'},
    {   'id': 'tn-health-003',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Makkalai Thedi Maruthuvam (MTM)',
        'name_ta': 'மக்களைத் தேடி மருத்துவம்',
        'name_hi': 'मक्कलाई थेडी मारुथुवम (घर-द्वार स्वास्थ्य सेवा योजना)',
        'category': 'healthcare',
        'department': 'Department of Public Health and Preventive Medicine, '
                      'Government of Tamil Nadu',
        'description': 'Pioneering community healthcare program delivering '
                       'essential non-communicable disease (NCD) medications, '
                       'hypertension/diabetes screening, and palliative care '
                       "directly to citizens' doorsteps.",
        'description_ta': 'முதியவர்கள் மற்றும் நோயாளிகளின் வீடுகளுக்கே '
                          'நேரடியாக சென்று இரத்த அழுத்தம், சர்க்கரை நோய் '
                          'பரிசோதனை செய்து இலவச மாத்திரைகள் வழங்கும் திட்டம்.',
        'description_hi': 'उच्च रक्तचाप और मधुमेह जैसी पुरानी बीमारियों की '
                          'दवाएं, फिजियोथेरेपी और उपशामक देखभाल सीधे बुजुर्गों '
                          'एवं ग्रामीण नागरिकों के घर तक पहुंचाना।',
        'benefits': 'Free monthly supply of hypertension and diabetes '
                    'medicines delivered at home, portable peritoneal dialysis '
                    'support, physiotherapy, and elderly medical monitoring.',
        'benefits_ta': 'இரத்த அழுத்தம், நீரிழிவு நோய் மாத்திரைகள் மாதந்தோறும் '
                       'வீட்டிற்கே வந்து இலவசமாக வழங்கப்படுகிறது.',
        'benefits_hi': 'बीपी और शुगर की दवाइयां हर महीने निःशुल्क घर पर '
                       'पहुंचाई जाती हैं।',
        'official_url': 'https://tnhealth.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'health_condition': 'Patients aged 45+ or '
                                                     'bedridden/differently-abled '
                                                     'requiring regular '
                                                     'maintenance medication '
                                                     'for hypertension, '
                                                     'diabetes, or palliative '
                                                     'care',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Aadhaar Card',
                                  'Medical Prescription / Hospital Discharge '
                                  'Summary',
                                  'Ration Card'],
        'application_mode': 'Enrolled by field Women Health Volunteers (WHVs) '
                            'visiting homes or at local Primary Health Centres '
                            '(PHC)'},
    {   'id': 'ind-house-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Awas Yojana - Gramin & Urban (PMAY)',
        'name_ta': 'பிரதம மந்திரி ஆவாஸ் திட்டம் (PMAY)',
        'name_hi': 'प्रधानमंत्री आवास योजना - ग्रामीण एवं शहरी (पीएमएवाई)',
        'category': 'housing',
        'department': 'Ministry of Housing and Urban Affairs & Ministry of '
                      'Rural Development, Government of India',
        'description': 'Financial assistance to homeless and houseless '
                       'families living in kutcha/dilapidated houses to build '
                       'pucca houses with basic amenities.',
        'description_ta': 'வீடற்ற மற்றும் குடிசை வீடுகளில் வசிக்கும் '
                          'மக்களுக்கு கான்கிரீட் வீடு கட்ட நிதியுதவி வழங்கும் '
                          'மத்திய திட்டம்.',
        'description_hi': 'कच्चे/जीर्ण-शीर्ण घरों में रहने वाले बेघर और '
                          'जरूरतमंद परिवारों को बुनियादी सुविधाओं से युक्त '
                          'पक्का मकान बनाने के लिए वित्तीय सहायता।',
        'benefits': 'Financial assistance of ₹1.20 Lakhs to ₹2.50 Lakhs '
                    'directly disbursed in construction progress milestones + '
                    'toilet grant under SBM.',
        'benefits_ta': 'கான்கிரீட் வீடு கட்ட ரூ.1.20 லட்சம் முதல் ரூ.2.50 '
                       'லட்சம் வரை தவணை முறையில் வங்கி கணக்கில் நிதியுதவி.',
        'benefits_hi': 'पक्का मकान निर्माण हेतु ₹1.20 लाख से ₹2.50 लाख तक '
                       'चरणबद्ध वित्तीय सहायता।',
        'official_url': 'https://pmaymis.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'housing_status': 'Must not own a pucca house '
                                                   'anywhere in India',
                                 'annual_family_income_max': 300000,
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Bank Account Passbook (DBT enabled)',
                                  'Land Patta / Site document',
                                  'MGNREGA Job Card (if applicable for rural)'],
        'application_mode': 'Through Gram Sabha Gramin Survey or PMAY-Urban '
                            'portal (pmaymis.gov.in)'},
    {   'id': 'ind-energy-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'PM Surya Ghar: Muft Bijli Yojana',
        'name_ta': 'பிஎம் சூர்யா கர்: இலவச மின்சார திட்டம் (வீட்டு சோலார் '
                   'மானியம்)',
        'name_hi': 'पीएम सूर्य घर: मुफ्त बिजली योजना (रूफटॉप सोलर)',
        'category': 'housing',
        'department': 'Ministry of New and Renewable Energy (MNRE), Government '
                      'of India',
        'description': 'Massive rooftop solar initiative providing up to '
                       '₹78,000 direct central capital subsidy for residential '
                       'rooftop solar installations, delivering up to 300 '
                       'units of free electricity every month.',
        'description_ta': 'வீடுகளின் மேற்கூரையில் சோலார் பேனல் அமைத்து மாதம் '
                          '300 யூனிட் வரை இலவச மின்சாரம் பெற ரூ.78,000 வரை '
                          'அரசு மானியம் வழங்கும் திட்டம்.',
        'description_hi': 'आवासीय मकानों की छतों पर सोलर सिस्टम लगाने के लिए '
                          '₹78,000 तक की प्रत्यक्ष सरकारी सब्सिडी एवं प्रति '
                          'माह 300 यूनिट तक मुफ्त बिजली।',
        'benefits': 'Subsidy: ₹30,000 for 1kW system, ₹60,000 for 2kW system, '
                    'and ₹78,000 for 3kW or larger systems + zero electricity '
                    'bills up to 300 units + net metering income from DISCOM.',
        'benefits_ta': '1kW அமைப்பிற்கு ₹30,000, 2kW அமைப்பிற்கு ₹60,000, 3kW '
                       'அமைப்பிற்கு ₹78,000 அரசு மானியம் + மாதம் 300 யூனிட் '
                       'வரை இலவச மின்சாரம்.',
        'benefits_hi': '1 किलोवाट पर ₹30,000, 2 किलोवाट पर ₹60,000 तथा 3 '
                       'किलोवाट या अधिक पर ₹78,000 सीधी सब्सिडी + हर महीने 300 '
                       'यूनिट तक मुफ्त बिजली।',
        'official_url': 'https://pmsuryaghar.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'residence': 'Owns a residential house with '
                                              'suitable shadow-free roof space',
                                 'electricity_connection': 'Valid active '
                                                           'domestic '
                                                           'electricity '
                                                           'connection in the '
                                                           "applicant's name",
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Latest Domestic Electricity Bill',
                                  'Bank Passbook copy with IFSC (for direct '
                                  'subsidy deposit)',
                                  'Roof ownership proof / Tax receipt'],
        'application_mode': 'Online national portal at pmsuryaghar.gov.in'},
    {   'id': 'tn-hou-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Kalaignar Kanavu Illam Scheme',
        'name_ta': 'கலைஞர் கனவு இல்லம் திட்டம்',
        'name_hi': 'कलैग्नार कनावु इल्लम (ड्रीम होम) योजना',
        'category': 'housing',
        'department': 'Rural Development and Panchayat Raj Department, '
                      'Government of Tamil Nadu',
        'description': 'Mission to make rural Tamil Nadu hut-free by providing '
                       'unit cost of ₹3.50 Lakhs per house to replace huts '
                       'with concrete pucca houses.',
        'description_ta': 'கிராமப்புறங்களில் குடிசை வீடுகளை மாற்றி கான்கிரீட் '
                          'நிரந்தர வீடுகள் கட்ட தலா ₹3.50 லட்சம் வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'ग्रामीण तमिलनाडु को झोपड़ी-मुक्त बनाने हेतु प्रति '
                          'घर ₹3.50 लाख की सहायता से पक्के कंक्रीट मकान का '
                          'निर्माण।',
        'benefits': '₹3,50,000 per house unit for construction of permanent '
                    'concrete house.',
        'benefits_ta': 'நிரந்தர கான்கிரீட் வீடு கட்ட ஒரு வீட்டிற்கு ₹3,50,000 '
                       'நிதியுதவி.',
        'benefits_hi': 'पक्के कंक्रीट घर के निर्माण हेतु ₹3,50,000 प्रति आवास '
                       'इकाई सहायता।',
        'official_url': 'https://tnrd.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'housing_status': 'Currently residing in a '
                                                   'thatched roof or kutcha '
                                                   'hut in rural areas',
                                 'landholding': 'Owns house site patta or '
                                                'registered title',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'House site Patta / Title deed in '
                                  "applicant's name",
                                  'Aadhaar Card',
                                  'Ration Card',
                                  'Bank Passbook seeded with Aadhaar DBT',
                                  'Photograph of existing kutcha hut'],
        'application_mode': 'Selection through Rural Hut Survey conducted by '
                            'Village Panchayat and Block Development Office '
                            '(BDO)'},
    {   'id': 'tn-fam-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Kalaignar Magalir Urimai Thogai (KMUT)',
        'name_ta': 'கலைஞர் மகளிர் உரிமைத் திட்டம் (KMUT)',
        'name_hi': 'कलैग्नार महिला अधिकार योजना (केएमयूटी)',
        'category': 'family_welfare',
        'department': 'Special Programme Implementation Department & Revenue '
                      'Department, Government of Tamil Nadu',
        'description': 'Monthly basic income grant of ₹1,000 to female heads '
                       'of eligible low-income families across Tamil Nadu.',
        'description_ta': 'தமிழ்நாட்டில் தகுதியான குடும்பங்களின் பெண் '
                          'தலைவர்களுக்கு மாதம் ₹1,000 வழங்கும் உரிமைத் தொகை '
                          'திட்டம்.',
        'description_hi': 'तमिलनाडु के पात्र कम आय वाले परिवारों की महिला '
                          'मुखियाओं को ₹1,000 प्रति माह की बुनियादी आय सहायता।',
        'benefits': '₹1,000 per month deposited directly into the bank '
                    'accounts of female heads of eligible families.',
        'benefits_ta': 'தகுதியான குடும்பத் தலைவிகளுக்கு மாதம் ₹1,000 நேரடி '
                       'வங்கி வரவு.',
        'benefits_hi': 'महिला मुखिया के बैंक खाते में ₹1,000 प्रतिमाह '
                       'प्रत्यक्ष अंतरण।',
        'official_url': 'https://kmut.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': ['female'],
                                 'role': 'Female Head of the Family',
                                 'annual_family_income_max': 250000,
                                 'landholding_wetland_max_acres': 5,
                                 'landholding_dryland_max_acres': 10,
                                 'electricity_annual_max_units': 3600,
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Tamil Nadu Smart Ration Card (Family Card)',
                                  'Aadhaar Card of the female family head',
                                  'Bank Account Passbook (Aadhaar linked)',
                                  'Electricity Consumer Number'],
        'application_mode': 'Through special enrollment camps organized by '
                            'Revenue Department and e-Sevai centres'},
    {   'id': 'ind-sec-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Atal Pension Yojana (APY)',
        'name_ta': 'அடல் ஓய்வூதியத் திட்டம் (APY)',
        'name_hi': 'अटल पेंशन योजना (एपीवाई)',
        'category': 'social_security',
        'department': 'Pension Fund Regulatory and Development Authority '
                      '(PFRDA), Ministry of Finance, Government of India',
        'description': 'Government-guaranteed pension scheme for workers in '
                       'the unorganized sector, ensuring a lifelong guaranteed '
                       'monthly pension of ₹1,000 to ₹5,000 from age 60.',
        'description_ta': 'அமைப்புசாரா தொழிலாளர்களுக்கு 60 வயதுக்கு பின் மாதம் '
                          '₹1,000 முதல் ₹5,000 வரை அரசு உத்தரவாத ஓய்வூதியம் '
                          'வழங்கும் திட்டம்.',
        'description_hi': 'असंगठित क्षेत्र के कामगारों के लिए सरकार द्वारा '
                          'गारंटीकृत मासिक पेंशन योजना (60 वर्ष की आयु से '
                          '₹1,000 से ₹5,000 तक आजीवन पेंशन)।',
        'benefits': 'Guaranteed minimum monthly pension of ₹1,000, ₹2,000, '
                    '₹3,000, ₹4,000, or ₹5,000 after reaching 60 years + '
                    "spouse pension on subscriber's demise + return of pension "
                    'corpus to nominee.',
        'benefits_ta': '60 வயதிற்குப் பின் மாதம் ₹1,000 முதல் ₹5,000 வரை '
                       'உத்தரவாத ஓய்வூதியம் + மனைவிக்கும் ஓய்வூதியம் + '
                       'வாரிசுதாரருக்கு மொத்தத் தொகை.',
        'benefits_hi': '60 वर्ष के उपरांत ₹1,000 से ₹5,000 तक गारंटीकृत मासिक '
                       'पेंशन + जीवनसाथी को पेंशन + नॉमिनी को पूरी संचित राशि '
                       'की वापसी।',
        'official_url': 'https://enps.nsdl.com/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age_min': 18,
                                 'age_max': 40,
                                 'tax_status': 'Must not be an Income Tax '
                                               'payee',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Savings Bank Account / Post Office Savings '
                                  'Account with auto-debit facility',
                                  'Mobile number'],
        'application_mode': 'Online through Net Banking or visit any '
                            'Commercial Bank branch / Post Office'},
    {   'id': 'ind-sec-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Shram Yogi Maandhan (PM-SYM)',
        'name_ta': 'பிரதம மந்திரி ஷ்ரம் யோகி மாந்தன் (அமைப்புசாரா தொழிலாளர் '
                   'ஓய்வூதியம்)',
        'name_hi': 'प्रधानमंत्री श्रम योगी मानधन योजना (पीएम-एसवाईएम)',
        'category': 'social_security',
        'department': 'Ministry of Labour and Employment, Government of India',
        'description': 'Old age protection pension scheme for unorganized '
                       'workers (home-based workers, street vendors, mid-day '
                       'meal workers, head loaders, brick kiln workers, '
                       'cobblers, rag pickers, domestic workers, rickshaw '
                       'pullers).',
        'description_ta': 'மாத வருமானம் ₹15,000-க்கு குறைவாக உள்ள அமைப்புசாரா '
                          'தொழிலாளர்களுக்கு 60 வயதிற்குப் பின் மாதம் ₹3,000 '
                          'ஓய்வூதியம் வழங்கும் திட்டம்.',
        'description_hi': 'असंगठित क्षेत्र के श्रमिकों (मासिक आय ≤ ₹15,000) को '
                          '60 वर्ष की आयु के बाद ₹3,000 प्रति माह की सुनिश्चित '
                          'पेंशन।',
        'benefits': 'Assured monthly pension of ₹3,000 after attaining 60 '
                    'years of age. 50% monthly contribution matched equally by '
                    'the Central Government.',
        'benefits_ta': '60 வயதிற்குப் பின் மாதம் ₹3,000 உறுதிசெய்யப்பட்ட '
                       'ஓய்வூதியம்; நீங்கள் செலுத்தும் சந்தா தொகைக்கு இணையாக '
                       'மத்திய அரசும் 50% தொகையை செலுத்தும்.',
        'benefits_hi': '60 वर्ष की आयु के पश्चात ₹3,000 प्रति माह सुनिश्चित '
                       'पेंशन; 50% अंशदान लाभार्थी एवं 50% केंद्र सरकार '
                       'द्वारा।',
        'official_url': 'https://maandhan.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age_min': 18,
                                 'age_max': 40,
                                 'monthly_income_max': 15000,
                                 'excluded': 'Members of EPFO / ESIC / NPS or '
                                             'Income Tax payees',
                                 'state_resident': 'All India'},
        'required_documents': [   'Aadhaar Card',
                                  'Savings Bank Account Passbook / Jan Dhan '
                                  'Account with IFSC',
                                  'Mobile phone'],
        'application_mode': 'Self-enrollment at maandhan.in or biometric '
                            'enrollment at nearest Common Service Centre '
                            '(CSC)'},
    {   'id': 'ind-fam-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Sukanya Samriddhi Yojana (SSY)',
        'name_ta': 'செல்வ மகள் சேமிப்பு திட்டம் (சுகன்யா சம்ரிதி யோஜனா)',
        'name_hi': 'सुकन्या समृद्धि योजना (एसएसवाई)',
        'category': 'family_welfare',
        'department': 'Department of Posts & Ministry of Finance, Government '
                      'of India',
        'description': 'High-interest, tax-free small deposit savings scheme '
                       'for girl children launched under Beti Bachao Beti '
                       'Padhao campaign to secure their higher education and '
                       'marriage expenses.',
        'description_ta': 'பெண் குழந்தைகளின் உயர்கல்வி மற்றும் திருமண '
                          'எதிர்காலத்திற்காக அதிக வட்டி விகிதத்துடன் கூடிய '
                          'மத்திய அரசு சேமிப்பு திட்டம்.',
        'description_hi': 'बेटियों के उज्ज्वल भविष्य, उच्च शिक्षा एवं विवाह के '
                          'लिए सर्वोच्च सरकारी ब्याज दर (8.2%) व 100% कर-मुक्त '
                          'बचत योजना।',
        'benefits': 'Attractive 8.2% annual compounded interest, triple tax '
                    'exemption under Section 80C (EEE status), partial '
                    'withdrawal at age 18 for higher education, and complete '
                    'maturity at age 21.',
        'benefits_ta': 'ஆண்டுக்கு 8.2% வட்டி, வருமான வரி விலக்கு (80C), 18 '
                       'வயதில் உயர்கல்விக்காக 50% வரை திரும்பப்பெறும் வசதி.',
        'benefits_hi': '8.2% वार्षिक चक्रवृद्धि ब्याज, धारा 80C के तहत पूर्ण '
                       'कर-मुक्ति, 18 वर्ष की आयु में 50% निकासी की सुविधा।',
        'official_url': 'https://www.indiapost.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': ['female'],
                                 'age_max': 10,
                                 'account_limit': 'Maximum two accounts per '
                                                  'family (one for each girl '
                                                  'child)',
                                 'state_resident': 'All India'},
        'required_documents': [   'Birth Certificate of the girl child',
                                  'Identity Proof of Parent/Guardian (Aadhaar '
                                  '/ PAN)',
                                  'Address Proof of Parent/Guardian',
                                  'Passport-size photographs'],
        'application_mode': 'Opened at any Post Office or Authorized '
                            'Commercial Bank branch'},
    {   'id': 'tn-fam-002',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Moovalur Ramamirtham Ammaiyar Memorial Marriage Assistance '
                'Scheme',
        'name_ta': 'மூவலூர் ராமாமிர்தம் அம்மையார் நினைவு திருமண நிதியுதவி '
                   'திட்டம்',
        'name_hi': 'मूवलूर रामामिरथम अम्मैयार विवाह सहायता योजना (तमिलनाडु)',
        'category': 'family_welfare',
        'department': 'Social Welfare and Women Empowerment Department, '
                      'Government of Tamil Nadu',
        'description': 'Financial assistance along with an 8-gram (1 '
                       'Sovereign) 22-carat gold coin for poor brides to help '
                       'low-income parents get their educated daughters '
                       'married.',
        'description_ta': 'ஏழை குடும்பங்களைச் சேர்ந்த படித்த பெண்களின் '
                          'திருமணத்திற்கு ₹25,000 முதல் ₹50,000 வரை '
                          'நிதியுதவியுடன் 8 கிராம் (1 பவுன்) தங்க நாணயம் '
                          'வழங்கும் திட்டம்.',
        'description_hi': 'गरीब परिवारों की शिक्षित बेटियों के विवाह हेतु '
                          '₹25,000 से ₹50,000 नकद सहायता तथा मंगलसूत्र हेतु 8 '
                          'ग्राम (1 संप्रभु) 22-कैरेट सोने का सिक्का।',
        'benefits': 'Scheme I (10th pass): ₹25,000 + 8-gram gold coin; Scheme '
                    'II (Degree/Diploma holders): ₹50,000 + 8-gram gold coin '
                    "deposited directly into bride's bank account.",
        'benefits_ta': 'திட்டம் 1 (10-ம் வகுப்பு தேர்ச்சி): ₹25,000 + 8 கிராம் '
                       'தங்க நாணயம்; திட்டம் 2 (பட்டதாரி/டிப்ளமோ): ₹50,000 + 8 '
                       'கிராம் தங்க நாணயம்.',
        'benefits_hi': 'योजना 1 (10वीं पास): ₹25,000 + 8 ग्राम सोने का सिक्का; '
                       'योजना 2 (स्नातक/डिप्लोमा): ₹50,000 + 8 ग्राम सोने का '
                       'सिक्का।',
        'official_url': 'https://www.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': ['female'],
                                 'age_min': 18,
                                 'annual_family_income_max': 72000,
                                 'education': 'Pass in 10th standard (for '
                                              'Scheme 1) or Degree/Diploma '
                                              '(for Scheme 2)',
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'Wedding Invitation Card',
                                  'Age Certificate of Bride (10th mark sheet / '
                                  'Transfer certificate)',
                                  'Income Certificate issued by Revenue '
                                  'Authority (below ₹72,000)',
                                  'Educational Qualification Certificate',
                                  'Community Certificate & Ration Card'],
        'application_mode': 'Online through e-Sevai centres or submit to '
                            'District Social Welfare Officer (DSWO) at least '
                            '40 days before marriage'},
    {   'id': 'tn-fam-003',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Dr. Muthulakshmi Reddy Maternity Benefit Scheme',
        'name_ta': 'டாக்டர் முத்துலட்சுமி ரெட்டி மகப்பேறு நிதியுதவி திட்டம்',
        'name_hi': 'डॉ. मुथुलक्ष्मी रेड्डी मातृत्व लाभ योजना',
        'category': 'family_welfare',
        'department': 'Public Health and Preventive Medicine, Government of '
                      'Tamil Nadu',
        'description': 'Comprehensive maternity financial aid of ₹18,000 in '
                       'cash and maternal nutritional kits to poor pregnant '
                       'women delivered in 5 distinct pregnancy milestones.',
        'description_ta': 'கர்ப்பிணி தாய்மார்களுக்கு ₹18,000 மதிப்பிலான '
                          'நிதியுதவி மற்றும் ஊட்டச்சத்து பெட்டகங்களை 5 '
                          'தவணைகளில் வழங்கும் மகப்பேறு நலத்திட்டம்.',
        'description_hi': 'गरीब गर्भवती माताओं को ₹18,000 का वित्तीय लाभ (नकद '
                          'राशि एवं पोषक आहार किट) 5 चरणों में प्रदान करने '
                          'वाली योजना।',
        'benefits': '₹14,000 direct bank cash transfer across 5 pregnancy and '
                    'post-natal milestones + 2 nutrition kits worth ₹4,000 '
                    'containing health mix, iron tonic, dates, and maternal '
                    'protein supplements.',
        'benefits_ta': '5 தவணைகளில் ₹14,000 ரொக்க உதவி + ₹4,000 மதிப்பிலான 2 '
                       'தாய்-சேய் ஊட்டச்சத்து பெட்டகங்கள்.',
        'benefits_hi': '5 किस्तों में ₹14,000 नकद सहायता + ₹4,000 मूल्य की 2 '
                       'पौष्टिक आहार किट।',
        'official_url': 'https://picme.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'beneficiary': 'Pregnant mothers living Below '
                                                'Poverty Line (BPL)',
                                 'parity': 'Applicable for first two '
                                           'deliveries',
                                 'age_min': 19,
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'RCH ID / PICME Registration Number',
                                  'Aadhaar Card',
                                  'Bank Passbook seeded with Aadhaar',
                                  'Mother-Child Health Card (MCP Card)'],
        'application_mode': 'Registration at nearest Village Health Nurse '
                            '(VHN) / Primary Health Centre (PHC) via PICME '
                            'portal (picme.tn.gov.in)'},
    {   'id': 'tn-sec-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Tamil Nadu Destitute Widow Pension Scheme',
        'name_ta': 'தமிழ்நாடு ஆதரவற்ற விதவை ஓய்வூதியத் திட்டம்',
        'name_hi': 'तमिलनाडु निराश्रित विधवा पेंशन योजना',
        'category': 'social_security',
        'department': 'Revenue and Disaster Management Department (Social '
                      'Security Schemes), Government of Tamil Nadu',
        'description': 'Lifelong monthly pension of ₹1,200 deposited directly '
                       'into bank accounts of destitute widows who have no '
                       'source of independent income or family support.',
        'description_ta': 'வருமான ஆதரவு இல்லாத ஏழை மற்றும் ஆதரவற்ற '
                          'விதவைகளுக்கு மாதம் ₹1,200 ஓய்வூதியம் வழங்கும் சமூக '
                          'பாதுகாப்பு திட்டம்.',
        'description_hi': 'आजीविका का कोई स्वतंत्र स्रोत न रखने वाली निराश्रित '
                          'विधवा महिलाओं को ₹1,200 प्रति माह की जीवनपर्यंत '
                          'पेंशन।',
        'benefits': "₹1,200 per month deposited directly into the widow's bank "
                    'account + free rice through PDS + free saree / dhotis on '
                    'Pongal and Deepavali festivals.',
        'benefits_ta': 'மாதம் ₹1,200 நேரடி வங்கி வரவு + இலவச அரிசி + பண்டிகைக் '
                       'காலங்களில் இலவச வேஷ்டி, சேலை.',
        'benefits_hi': 'प्रति माह ₹1,200 की पेंशन + सार्वजनिक वितरण प्रणाली '
                       'द्वारा निःशुल्क राशन व वस्त्र।',
        'official_url': 'https://www.tnega.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'marital_status': 'Widowed',
                                 'economic_status': 'Destitute with no '
                                                    'independent income or '
                                                    'valuable property',
                                 'age_min': 18,
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   "Husband's Death Certificate",
                                  'Destitute Widow Certificate issued by '
                                  'Tahsildar / Revenue Authority',
                                  'Aadhaar Card & Smart Ration Card',
                                  'Bank Account Passbook'],
        'application_mode': 'Applied through local e-Sevai Centre or Taluk '
                            'Social Security Tahsildar office'},
    {   'id': 'tn-sec-002',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Differently Abled Maintenance Allowance Scheme',
        'name_ta': 'மாற்றுத்திறனாளிகள் பராமரிப்பு உதவித்தொகை திட்டம்',
        'name_hi': 'दिव्यांगजन भरण-पोषण भत्ता योजना (तमिलनाडु)',
        'category': 'social_security',
        'department': 'Welfare of Differently Abled Persons Department, '
                      'Government of Tamil Nadu',
        'description': 'Monthly maintenance allowance of ₹2,000 provided to '
                       'severely disabled persons with 40% or above benchmark '
                       'disability who cannot earn an independent livelihood.',
        'description_ta': 'கடுமையான உடல் ஊனம், மனநலம் குன்றிய மற்றும் '
                          'மாற்றுத்திறனாளிகளுக்கு மாதம் ₹2,000 பராமரிப்பு '
                          'உதவித்தொகை வழங்கும் திட்டம்.',
        'description_hi': '40% या उससे अधिक विकलांगता वाले गंभीर दिव्यांगजनों '
                          'को सम्मानजनक जीवनयापन हेतु ₹2,000 प्रति माह '
                          'भरण-पोषण भत्ता।',
        'benefits': '₹2,000 per month deposited directly into the '
                    "beneficiary's bank account via DBT + free assistive "
                    'appliances (wheelchairs, hearing aids, tricycles) + free '
                    'bus travel pass.',
        'benefits_ta': 'மாதம் ₹2,000 பராமரிப்பு உதவித்தொகை + இலவச சக்கர '
                       'நாற்காலி மற்றும் உபகரணங்கள் + இலவச அரசு பேருந்து பயண '
                       'அட்டை.',
        'benefits_hi': 'प्रति माह ₹2,000 भरण-पोषण भत्ता + निःशुल्क सहायक उपकरण '
                       '(व्हीलचेयर आदि) + निःशुल्क बस यात्रा पास।',
        'official_url': 'https://www.scd.tn.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'disability_percentage': 'Disability of 40% '
                                                          'or above certified '
                                                          'by competent '
                                                          'Medical Board',
                                 'disability_types': [   'mental retardation',
                                                         'locomotor disability',
                                                         'cerebral palsy',
                                                         'muscular dystrophy',
                                                         'multiple '
                                                         'disabilities',
                                                         'autism'],
                                 'state_resident': 'Tamil Nadu'},
        'required_documents': [   'National Disability ID Card (UDID) or State '
                                  'Differently Abled Welfare Identity Card',
                                  'Medical Disability Certificate with '
                                  'photograph stating percentage',
                                  'Aadhaar Card & Ration Card',
                                  'Bank Account Passbook'],
        'application_mode': 'District Differently Abled Welfare Office (DDAWO) '
                            'or local e-Sevai Centre'},
    {   'id': 'ind-fin-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Jan Dhan Yojana (PMJDY)',
        'name_ta': 'பிரதம மந்திரி ஜன் தன் திட்டம் (PMJDY)',
        'name_hi': 'प्रधानमंत्री जन धन योजना (पीएमजेडीवाई)',
        'category': 'family_welfare',
        'department': 'Department of Financial Services, Ministry of Finance, '
                      'Government of India',
        'description': 'National Mission for Financial Inclusion to ensure '
                       'access to financial services, namely, basic savings & '
                       'deposit accounts, remittance, credit, insurance, '
                       'pension in an affordable manner.',
        'description_ta': 'அனைத்து இந்திய குடிமக்களுக்கும் ஜீரோ பேலன்ஸ் வங்கி '
                          'கணக்கு, இலவச ரூபே டெபிட் கார்டு மற்றும் ₹2 லட்சம் '
                          'விபத்து காப்பீடு வழங்கும் தேசிய நிதி உள்ளடக்கல் '
                          'திட்டம்.',
        'description_hi': 'प्रत्येक परिवार के लिए बैंकिंग सेवाओं तक सार्वभौमिक '
                          'पहुंच सुनिश्चित करने हेतु शून्य शेष बचत बैंक खाता, '
                          'मुफ्त रूपे डेबिट कार्ड और ₹2 लाख तक दुर्घटना बीमा '
                          'कवर प्रदान करने वाला राष्ट्रीय मिशन।',
        'benefits': 'Zero minimum balance requirement, free RuPay debit card '
                    'with ₹2,00,000 accidental insurance cover, and overdraft '
                    'facility up to ₹10,000 for eligible account holders.',
        'benefits_ta': 'குறைந்தபட்ச இருப்பு தேவையில்லை, ₹2,00,000 விபத்து '
                       'காப்பீட்டுடன் கூடிய இலவச ரூபே கார்டு, மற்றும் ₹10,000 '
                       'வரை ஓவர் டிராஃப்ட் (OD) வசதி.',
        'benefits_hi': 'शून्य न्यूनतम शेष राशि, ₹2,00,000 दुर्घटना बीमा कवर '
                       'वाला निःशुल्क रूपे डेबिट कार्ड और पात्र खाताधारकों को '
                       '₹10,000 तक ओवरड्राफ्ट सुविधा।',
        'official_url': 'https://pmjdy.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'citizenship': 'Indian Citizen',
                                 'age': '10 years and above',
                                 'account_status': 'No existing bank account '
                                                   'at the time of opening'},
        'required_documents': [   'Aadhaar Card',
                                  'Voter ID / Driving License / PAN Card / '
                                  'NREGA Job Card (if Aadhaar not available)',
                                  'Passport-sized photograph'],
        'application_mode': 'Offline at any Commercial Bank Branch, Regional '
                            'Rural Bank (RRB), or Bank Mitra (CSC)'},
    {   'id': 'ind-sec-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)',
        'name_ta': 'பிரதம மந்திரி ஜீவன் ஜோதி பீமா திட்டம் (PMJJBY)',
        'name_hi': 'प्रधानमंत्री जीवन ज्योति बीमा योजना (पीएमजेजेबीवाई)',
        'category': 'family_welfare',
        'department': 'Ministry of Finance, Government of India',
        'description': 'One-year renewable life insurance scheme offering ₹2 '
                       'Lakh coverage for death due to any reason, at an '
                       'affordable annual premium of ₹436.',
        'description_ta': 'ஆண்டுக்கு வெறும் ₹436 பிரீமியத்தில் எந்தக் '
                          'காரணத்தினால் ஏற்படும் மரணத்திற்கும் ₹2,00,000 ஆயுள் '
                          'காப்பீட்டு நிதி வழங்கும் மத்திய அரசு திட்டம்.',
        'description_hi': 'मात्र ₹436 के वार्षिक प्रीमियम पर किसी भी कारण से '
                          'मृत्यु होने पर नामांकित व्यक्ति को ₹2 लाख का जीवन '
                          'बीमा कवर प्रदान करने वाली केंद्र सरकार की योजना।',
        'benefits': "₹2,00,000 paid to the nominee upon the insured member's "
                    'death due to any cause.',
        'benefits_ta': 'எந்தக் காரணத்தினால் மரணம் நேரிட்டாலும் நாமினிக்கு '
                       '₹2,00,000 இழப்பீடு தொகை வழங்கப்படுகிறது.',
        'benefits_hi': 'किसी भी कारण से बीमित सदस्य की मृत्यु होने पर नॉमिनी '
                       'को ₹2,00,000 की वित्तीय सहायता।',
        'official_url': 'https://jansuraksha.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '18 to 50 years',
                                 'bank_account': 'Individual savings bank '
                                                 'account with auto-debit '
                                                 'consent',
                                 'aadhaar_link': 'Aadhaar primary KYC for the '
                                                 'bank account'},
        'required_documents': [   'Aadhaar Card',
                                  'Bank Passbook / Savings Account details',
                                  'Auto-debit mandate consent form',
                                  'Nominee details with Aadhaar'],
        'application_mode': 'Online net banking or offline consent form at '
                            'your savings bank branch'},
    {   'id': 'ind-sec-004',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Suraksha Bima Yojana (PMSBY)',
        'name_ta': 'பிரதம மந்திரி சுரக்ஷா பீமா திட்டம் (PMSBY)',
        'name_hi': 'प्रधानमंत्री सुरक्षा बीमा योजना (पीएमएसबीवाई)',
        'category': 'family_welfare',
        'department': 'Ministry of Finance, Government of India',
        'description': 'Most affordable accident insurance scheme providing ₹2 '
                       'Lakh cover for accidental death or permanent total '
                       'disability for an annual premium of just ₹20.',
        'description_ta': 'ஆண்டுக்கு வெறும் ₹20 பிரீமியத்தில் விபத்து மரணம் '
                          'அல்லது முழு ஊனத்திற்கு ₹2 லட்சம் இழப்பீடு வழங்கும் '
                          'விபத்து காப்பீட்டு திட்டம்.',
        'description_hi': 'मात्र ₹20 प्रति वर्ष के प्रीमियम पर दुर्घटना में '
                          'मृत्यु या पूर्ण स्थायी विकलांगता पर ₹2 लाख तथा '
                          'आंशिक विकलांगता पर ₹1 लाख का दुर्घटना बीमा कवर।',
        'benefits': '₹2,00,000 for accidental death or total permanent '
                    'disability; ₹1,00,000 for permanent partial disability.',
        'benefits_ta': 'விபத்து மரணம் அல்லது முழு ஊனத்திற்கு ₹2,00,000; பகுதி '
                       'ஊனத்திற்கு ₹1,00,000 காப்பீடு தொகை.',
        'benefits_hi': 'दुर्घटना में मृत्यु/पूर्ण विकलांगता पर ₹2 लाख; आंशिक '
                       'स्थायी विकलांगता पर ₹1 लाख।',
        'official_url': 'https://jansuraksha.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '18 to 70 years',
                                 'bank_account': 'Savings bank account with '
                                                 'auto-debit facility enabled'},
        'required_documents': [   'Aadhaar Card',
                                  'Bank Savings Account details',
                                  'Nominee details and KYC'],
        'application_mode': 'Through net banking, mobile banking app, or bank '
                            'branch submission'},
    {   'id': 'ind-fam-005',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Mahila Samman Savings Certificate (MSSC)',
        'name_ta': 'மகிளா சம்மான் சேமிப்புச் சான்றிதழ் (MSSC)',
        'name_hi': 'महिला सम्मान बचत प्रमाण पत्र (एमएसएससी)',
        'category': 'family_welfare',
        'department': 'Department of Economic Affairs, Ministry of Finance, '
                      'Government of India',
        'description': 'Small savings scheme exclusively for women and girl '
                       'children offering an attractive guaranteed interest '
                       'rate of 7.5% per annum for a 2-year tenure.',
        'description_ta': 'பெண்கள் மற்றும் பெண் குழந்தைகளுக்காக 7.5% உத்தரவாத '
                          'வட்டி விகிதத்தில் 2 ஆண்டு சிறுசேமிப்பு திட்டம்.',
        'description_hi': 'महिलाओं एवं बालिकाओं के वित्तीय सशक्तिकरण हेतु 7.5% '
                          'की उच्च निश्चित ब्याज दर के साथ 2 वर्ष की अवधि वाली '
                          'विशेष लघु बचत योजना।',
        'benefits': 'Fixed 7.5% compound interest compounded quarterly, '
                    'partial withdrawal allowed up to 40% of eligible balance '
                    'after 1 year.',
        'benefits_ta': 'ஆண்டுக்கு 7.5% கூட்டு வட்டி, ஒரு வருடத்திற்குப் பிறகு '
                       '40% வரை பணத்தை எடுத்துக்கொள்ளும் வசதி.',
        'benefits_hi': '7.5% वार्षिक निश्चित त्रैमासिक चक्रवृद्धि ब्याज, एक '
                       'वर्ष बाद 40% तक आंशिक निकासी की सुविधा।',
        'official_url': 'https://www.indiapost.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': 'Female (Women or minor girl opened '
                                           'by guardian)',
                                 'deposit_limit': 'Minimum ₹1,000 up to '
                                                  'Maximum ₹2,00,000',
                                 'tenure': '2 years'},
        'required_documents': [   'Aadhaar Card of the applicant/guardian',
                                  'PAN Card',
                                  'Passport photograph',
                                  'Birth certificate (in case of minor girl '
                                  'child)'],
        'application_mode': 'All Department of Posts (Post Offices) and '
                            'designated Authorized Public/Private Banks'},
    {   'id': 'ind-food-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Garib Kalyan Anna Yojana (PMGKAY)',
        'name_ta': 'பிரதம மந்திரி கரிப் கல்யாண் அன்ன யோஜனா (PMGKAY)',
        'name_hi': 'प्रधानमंत्री गरीब कल्याण अन्न योजना (पीएमजीकेएवाई)',
        'category': 'family_welfare',
        'department': 'Department of Food and Public Distribution, Ministry of '
                      'Consumer Affairs, Government of India',
        'description': "World's largest food security scheme providing 5 kg "
                       'free food grains per person per month to over 81.35 '
                       'crore Antyodaya and Priority Household beneficiaries.',
        'description_ta': '81 கோடிக்கும் அதிகமான ஏழை மற்றும் முன்னுரிமை '
                          'குடும்ப அட்டைதாரர்களுக்கு நபர் ஒருவருக்கு மாதம் 5 '
                          'கிலோ இலவச உணவு தானியங்கள் வழங்கும் தேசிய உணவு '
                          'பாதுகாப்பு திட்டம்.',
        'description_hi': 'राष्ट्रीय खाद्य सुरक्षा अधिनियम (NFSA) के तहत 81.35 '
                          'करोड़ से अधिक गरीबों को प्रति व्यक्ति प्रति माह 5 '
                          'किलोग्राम मुफ्त खाद्यान्न (चावल/गेहूं) प्रदान करने '
                          'वाली योजना।',
        'benefits': '5 kg free food grains (rice/wheat/coarse grains) per '
                    'person per month for Priority Households (PHH), and 35 kg '
                    'per family per month for Antyodaya Anna Yojana (AAY) '
                    'families.',
        'benefits_ta': 'முன்னுரிமை குடும்ப அட்டைதாரர்களுக்கு நபர் ஒருவருக்கு '
                       'மாதம் 5 கிலோ இலவச அரிசி/கோதுமை; அந்தியோதயா '
                       'குடும்பங்களுக்கு மாதம் 35 கிலோ இலவச தானியங்கள்.',
        'benefits_hi': 'प्राथमिकता वाले परिवारों को प्रति व्यक्ति 5 किलोग्राम '
                       'तथा अंत्योदय परिवारों को प्रति परिवार 35 किलोग्राम '
                       'मुफ्त खाद्यान्न हर महीने।',
        'official_url': 'https://dfpd.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'ration_card': 'Valid PHH (Priority '
                                                'Household) or AAY (Antyodaya '
                                                'Anna Yojana) Ration Card '
                                                'holder under NFSA',
                                 'biometric': 'Aadhaar e-KYC biometric '
                                              'authenticated at Fair Price '
                                              'Shop (FPS)'},
        'required_documents': [   'Ration Card / Smart Card',
                                  'Aadhaar Card linked to Ration Card members',
                                  'Biometric fingerprint / iris / OTP '
                                  'authentication at Fair Price Shop'],
        'application_mode': 'Automatic entitlement at any Fair Price Shop '
                            'across India via e-PoS device'},
    {   'id': 'ind-food-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'One Nation One Ration Card (ONORC)',
        'name_ta': 'ஒரே நாடு ஒரே குடும்ப அட்டை திட்டம் (ONORC)',
        'name_hi': 'एक राष्ट्र एक राशन कार्ड योजना (ओएनओआरसी)',
        'category': 'family_welfare',
        'department': 'Department of Food & Public Distribution, Government of '
                      'India',
        'description': 'Nationwide ration portability scheme enabling migrant '
                       'workers and beneficiaries to access their subsidized '
                       'or free food grains from any Fair Price Shop in India '
                       'using biometric e-PoS.',
        'description_ta': 'புலம்பெயர்ந்த தொழிலாளர்கள் மற்றும் குடிமக்கள் '
                          'இந்தியாவிலுள்ள எந்தவொரு ரேஷன் கடையிலும் தங்களது '
                          'ரேஷன் பொருட்களை பயோமெட்ரிக் மூலம் பெற்றுக்கொள்ளும் '
                          'போர்ட்டபிலிட்டி திட்டம்.',
        'description_hi': 'प्रवासी श्रमिकों एवं नागरिकों को देश के किसी भी '
                          'राज्य/जिले की उचित मूल्य दुकान (FPS) से बायोमेट्रिक '
                          'प्रमाणीकरण द्वारा अपना राशन प्राप्त करने की '
                          'अंतर-राज्यीय सुविधा।',
        'benefits': 'Complete inter-state and intra-state portability of food '
                    'grains entitlement across all 36 States and Union '
                    'Territories without changing the existing ration card.',
        'benefits_ta': 'குடும்ப அட்டை மாற்றாமலேயே இந்தியாவின் 36 மாநிலங்கள் '
                       'மற்றும் யூனியன் பிரதேசங்களில் உள்ள எந்த நியாயவிலைக் '
                       'கடையிலும் பொருட்கள் பெறலாம்.',
        'benefits_hi': 'राशन कार्ड बदले बिना पूरे देश में कहीं भी राशन प्राप्त '
                       'करने की पूर्ण सुविधा।',
        'official_url': 'https://nfsa.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'beneficiary': 'Any NFSA Ration Card holder '
                                                'with Aadhaar seeded family '
                                                'members'},
        'required_documents': [   'National NFSA Ration Card number / Smart '
                                  'Card',
                                  'Aadhaar Card of the family member '
                                  'collecting grains'],
        'application_mode': 'Walk into any Fair Price Shop equipped with e-PoS '
                            'in any State and authenticate via '
                            'fingerprint/iris'},
    {   'id': 'ind-food-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Antyodaya Anna Yojana (AAY)',
        'name_ta': 'அந்தியோதயா அன்ன யோஜனா திட்டம் (AAY)',
        'name_hi': 'अंत्योदय अन्न योजना (एएवाई)',
        'category': 'family_welfare',
        'department': 'Department of Food & Public Distribution, Ministry of '
                      'Consumer Affairs, Government of India',
        'description': 'Targeted welfare scheme catering to the poorest of the '
                       'poor households, ensuring 35 kg of food grains per '
                       'month per family completely free under the expanded '
                       'PMGKAY mandate.',
        'description_ta': 'மிகவும் பின்தங்கிய ஏழைக் குடும்பங்களுக்கு மாதம் 35 '
                          'கிலோ உணவு தானியங்களை இலவசமாக வழங்கும் திட்டம்.',
        'description_hi': 'अति निर्धन परिवारों को अत्यधिक रियायती/मुफ्त दरों '
                          'पर प्रति माह प्रति परिवार 35 किलोग्राम खाद्यान्न '
                          'उपलब्ध कराने वाली योजना।',
        'benefits': 'Guaranteed 35 kg of food grains per family per month free '
                    'of cost.',
        'benefits_ta': 'குடும்பத்திற்கு மாதம் 35 கிலோ உணவு தானியங்கள் இலவசமாக '
                       'விநியோகம்.',
        'benefits_hi': 'प्रति परिवार प्रति माह 35 किलो खाद्यान्न पूर्णतः '
                       'निःशुल्क।',
        'official_url': 'https://dfpd.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'income': 'Poorest families identified by '
                                           'State Rural/Urban Civil Supplies '
                                           'Department',
                                 'priority': 'Landless agricultural laborers, '
                                             'marginal farmers, rural '
                                             'artisans, widows, terminally ill '
                                             'persons, destitute elders'},
        'required_documents': [   'AAY Ration Card (Yellow/Special Card)',
                                  'Aadhaar Card of all family members',
                                  'Income certificate / BPL certificate from '
                                  'competent revenue authority'],
        'application_mode': 'Offline application through Taluk Civil Supplies '
                            'Office / Gram Panchayat Village Administration'},
    {   'id': 'ind-emp-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Mahatma Gandhi National Rural Employment Guarantee Act '
                '(MGNREGA)',
        'name_ta': 'மகாத்மா காந்தி தேசிய ஊரக வேலை உறுதித் திட்டம் (MGNREGA - '
                   '100 நாள் வேலை)',
        'name_hi': 'महात्मा गांधी राष्ट्रीय ग्रामीण रोजगार गारंटी अधिनियम '
                   '(मनरेगा)',
        'category': 'business',
        'department': 'Ministry of Rural Development, Government of India',
        'description': 'Legal guarantee providing at least 100 days of '
                       'unskilled manual wage employment in every financial '
                       'year to every rural household whose adult members '
                       'volunteer to do unskilled manual work.',
        'description_ta': 'கிராமப்புற குடும்பங்களில் வயது வந்த நபர்களுக்கு '
                          'நிதியாண்டில் குறைந்தபட்சம் 100 நாட்கள் ஊதியத்துடன் '
                          'கூடிய உடலுழைப்பு வேலை வாய்ப்பை உத்தரவாதம் செய்யும் '
                          'சட்டம்.',
        'description_hi': 'ग्रामीण परिवारों के वयस्क सदस्यों को प्रत्येक '
                          'वित्तीय वर्ष में कम से कम 100 दिनों के अकुशल श्रम '
                          'कार्य और प्रत्यक्ष बैंक खाते में न्यूनतम दैनिक '
                          'मजदूरी की कानूनी गारंटी।',
        'benefits': 'Statutory guaranteed employment within 15 days of demand; '
                    'statutory daily wage credited directly to bank account '
                    'via DBT; unemployment allowance if work is not provided '
                    'within 15 days.',
        'benefits_ta': '15 நாட்களுக்குள் வேலை வாய்ப்பு, வங்கிக் கணக்கில் நேரடி '
                       'தினசரி கூலி மற்றும் வேலை வழங்காவிட்டால் வேலையின்மை '
                       'உதவித்தொகை.',
        'benefits_hi': 'मांग करने के 15 दिनों के भीतर काम की गारंटी, डीबीटी से '
                       'दैनिक मजदूरी और काम न मिलने पर बेरोजगारी भत्ता।',
        'official_url': 'https://nrega.nic.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'residence': 'Rural area resident',
                                 'age': '18 years and above',
                                 'willingness': 'Willing to do unskilled '
                                                'manual labour'},
        'required_documents': [   'Aadhaar Card',
                                  'Passport photograph of adult members',
                                  'Bank / Post Office account passbook seeded '
                                  'with Aadhaar',
                                  'Proof of residence in Gram Panchayat'],
        'application_mode': 'Apply for Job Card at local Gram Panchayat Office '
                            'or Common Service Centre (CSC)'},
    {   'id': 'ind-emp-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Deendayal Antyodaya Yojana - National Rural Livelihoods '
                'Mission (DAY-NRLM)',
        'name_ta': 'தீன்தயாள் அந்தியோதயா யோஜனா - தேசிய ஊரக வாழ்வாதார இயக்கம் '
                   '(NRLM - மகளிர் சுயஉதவிக்குழுக்கள்)',
        'name_hi': 'दीनदयाल अंत्योदय योजना - राष्ट्रीय ग्रामीण आजीविका मिशन '
                   '(डीएवाई-एनआरएलएम)',
        'category': 'business',
        'department': 'Ministry of Rural Development, Government of India',
        'description': 'Poverty alleviation initiative mobilizing rural women '
                       'into Self Help Groups (SHGs) and federations, '
                       'providing revolving funds, community investment '
                       'support, and collateral-free bank credit up to ₹20 '
                       'Lakh.',
        'description_ta': 'கிராமப்புற பெண்களை சுயஉதவிக் குழுக்களாக '
                          'ஒருங்கிணைத்து, சுழல் நிதி, சமூக முதலீட்டு நிதி '
                          'மற்றும் ₹20 லட்சம் வரை பிணையில்லா குறைந்த வட்டி '
                          'கடன் வழங்கும் வாழ்வாதார இயக்கம்.',
        'description_hi': 'ग्रामीण निर्धन महिलाओं को स्वयं सहायता समूहों (SHG) '
                          'में संगठित कर आजीविका संवर्धन, रिवाल्विंग फंड और '
                          '₹20 लाख तक संपार्श्विक-मुक्त (बिना गारंटी) ऋण '
                          'सहायता।',
        'benefits': 'Revolving Fund of ₹15,000, Community Investment Fund '
                    '(CIF), interest subvention on bank loans up to ₹3 Lakh at '
                    '7% p.a., and collateral-free bank loans up to ₹20 Lakh '
                    'for SHGs.',
        'benefits_ta': 'சுயஉதவி குழுக்களுக்கு ₹15,000 சுழல் நிதி, 7% வட்டி '
                       'மானியம், மற்றும் ₹20 லட்சம் வரை பிணையற்ற வங்கி '
                       'கடனுதவி.',
        'benefits_hi': 'एसएचजी के लिए ₹15,000 रिवाल्विंग फंड, ₹3 लाख तक के ऋण '
                       'पर ब्याज अनुदान (7% दर) और ₹20 लाख तक '
                       'संपार्श्विक-मुक्त ऋण।',
        'official_url': 'https://aajeevika.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'membership': 'Member of a registered Women '
                                               'Self Help Group (SHG) in rural '
                                               'village',
                                 'panchasutra': 'SHG practicing Panchasutra '
                                                '(Regular meetings, savings, '
                                                'inter-loaning, timely '
                                                'repayment, record keeping)'},
        'required_documents': [   'Aadhaar Card of members',
                                  'SHG Resolution Book / Minutes',
                                  'SHG Bank Account Passbook',
                                  'Grading Certificate from Village Poverty '
                                  'Reduction Committee (VPRC) / Block Mission '
                                  'Management Unit'],
        'application_mode': 'Through local Gram Panchayat, Panchayat Level '
                            'Federation (PLF), or Block Development Office '
                            '(BDO)'},
    {   'id': 'ind-emp-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Kaushal Vikas Yojana (PMKVY 4.0)',
        'name_ta': 'பிரதம மந்திரி கௌஷல் விகாஸ் திட்டம் (PMKVY 4.0 - திறன் '
                   'மேம்பாட்டு பயிற்சி)',
        'name_hi': 'प्रधानमंत्री कौशल विकास योजना (पीएमकेवीवाई 4.0)',
        'category': 'business',
        'department': 'Ministry of Skill Development and Entrepreneurship '
                      '(MSDE), Government of India',
        'description': 'Flagship skill certification scheme offering free '
                       'industry-aligned technical skill training, assessment, '
                       'National Skill Qualification Framework (NSQF) '
                       'certification, and placement assistance for Indian '
                       'youth.',
        'description_ta': 'இளைஞர்களுக்கு இலவச நவீன தொழில்நுட்ப திறன் பயிற்சி, '
                          'அரசு சான்றிதழ் மற்றும் வேலைவாய்ப்பு வழிகாட்டுதல் '
                          'வழங்கும் திட்டம்.',
        'description_hi': 'भारतीय युवाओं को उद्योग-उन्मुख कौशल प्रशिक्षण, '
                          'निःशुल्क एनएसक्यूएफ प्रमाणन, मौद्रिक प्रोत्साहन और '
                          'रोजगार के अवसर उपलब्ध कराने वाला कौशल मिशन।',
        'benefits': '100% free training courses across 40+ sectors, government '
                    'recognized NSQF skill certificate, placement support, and '
                    'monetary reward up to ₹8,000 upon successful completion.',
        'benefits_ta': 'முழுமையான இலவச திறன் பயிற்சி, மத்திய அரசு சான்றிதழ், '
                       'உதவித்தொகை மற்றும் வேலைவாய்ப்பு ஏற்பாடுகள்.',
        'benefits_hi': 'निःशुल्क तकनीकी प्रशिक्षण, राष्ट्रीय प्रमाण पत्र, '
                       'यात्रा व भोजन भत्ता और रोजगार प्लेसमेंट सहायता।',
        'official_url': 'https://www.pmkvyofficial.org/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '15 to 45 years',
                                 'education': 'School/College dropouts, '
                                              'unemployed youth, or '
                                              'individuals seeking '
                                              'upskilling/reskilling'},
        'required_documents': [   'Aadhaar Card',
                                  'Educational qualification certificates',
                                  'Bank account passbook seeded with Aadhaar',
                                  'Passport photograph'],
        'application_mode': 'Online enrolment at Skill India Digital Hub '
                            '(skillindiadigital.gov.in) or nearest Pradhan '
                            'Mantri Kaushal Kendra (PMKK)'},
    {   'id': 'ind-emp-004',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'National Apprenticeship Promotion Scheme (NAPS)',
        'name_ta': 'தேசிய தொழிற்பழகுநர் ஊக்குவிப்புத் திட்டம் (NAPS - பயிற்சி '
                   'மற்றும் உதவித்தொகை)',
        'name_hi': 'राष्ट्रीय शिक्षुता संवर्धन योजना (एनएपीएस)',
        'category': 'business',
        'department': 'Ministry of Skill Development & Entrepreneurship, '
                      'Government of India',
        'description': 'Promotes apprenticeship training in industries by '
                       'directly reimbursing 25% of prescribed stipend up to '
                       '₹1,500 per month per apprentice directly into the '
                       "candidate's bank account via DBT.",
        'description_ta': 'தொழிற்சாலைகளில் நேரடி தொழிற்பயிற்சி பெற்று மாதம் '
                          '₹1,500 வரை அரசு உதவித்தொகை மற்றும் நிறுவன சம்பளம் '
                          'பெறும் திட்டம்.',
        'description_hi': 'उद्योगों में युवाओं को अप्रेंटिसशिप प्रशिक्षण तथा '
                          'केंद्र सरकार द्वारा निर्धारित वजीफे का 25% (अधिकतम '
                          '₹1,500 प्रति माह) सीधे बैंक खाते में प्रदान करने की '
                          'योजना।',
        'benefits': 'Monthly stipend during apprenticeship, industry '
                    'on-the-job training, and National Apprenticeship '
                    'Certificate (NAC).',
        'benefits_ta': 'மாதாந்திர உதவித்தொகை, நேரடி தொழிற்சாலை பயிற்சி மற்றும் '
                       'மத்திய அரசு தொழிற்பழகுநர் சான்றிதழ்.',
        'benefits_hi': 'मासिक वजीफा (स्टाइपेंड), ऑन-द-जॉब ट्रेनिंग और नेशनल '
                       'अप्रेंटिसशिप सर्टिफिकेट।',
        'official_url': 'https://www.apprenticeshipindia.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': 'Minimum 14 years (18 years for '
                                        'hazardous industries)',
                                 'education': 'Passed 5th, 8th, 10th, 12th, '
                                              'ITI, Diploma, or Graduate '
                                              'depending on trade'},
        'required_documents': [   'Aadhaar Card',
                                  'Educational marksheet / ITI Certificate',
                                  'Bank passbook copy with IFSC',
                                  'Passport photo'],
        'application_mode': 'Online registration at '
                            'apprenticeshipindia.gov.in'},
    {   'id': 'ind-energy-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Ujjwala Yojana (PMUY - Ujjwala 2.0)',
        'name_ta': 'பிரதம மந்திரி உஜ்வாலா திட்டம் 2.0 (இலவச எல்பிஜி கேஸ் '
                   'இணைப்பு)',
        'name_hi': 'प्रधानमंत्री उज्ज्वला योजना 2.0 (पीएमयूवाई)',
        'category': 'housing',
        'department': 'Ministry of Petroleum and Natural Gas, Government of '
                      'India',
        'description': 'Provides deposit-free LPG gas connections to adult '
                       'women from poor and underprivileged households, along '
                       'with a free first cylinder, free hotplate stove, and '
                       'targeted subsidy of ₹300 per refill.',
        'description_ta': 'ஏழை குடும்பங்களைச் சேர்ந்த பெண்களுக்கு '
                          'வைப்புத்தொகையற்ற இலவச சமையல் எரிவாயு (LPG) இணைப்பு, '
                          'இலவச முதல் சிலிண்டர் மற்றும் அடுப்பு வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'निर्धन परिवारों की वयस्क महिलाओं को बिना किसी '
                          'अग्रिम सुरक्षा राशि के मुफ्त एलपीजी गैस कनेक्शन, '
                          'पहला भरा हुआ गैस सिलेंडर, चूल्हा और ₹300 प्रति '
                          'सिलेंडर सब्सिडी।',
        'benefits': 'Free LPG connection with ₹1,600 financial support, free '
                    'first refill cylinder, free gas stove, and ongoing direct '
                    'targeted subsidy of ₹300 per 14.2 kg domestic refill.',
        'benefits_ta': 'முற்றிலும் இலவச எல்பிஜி இணைப்பு, முதல் சிலிண்டர் '
                       'மற்றும் அடுப்பு இலவசம், சிலிண்டர் ரீஃபில்லுக்கு ₹300 '
                       'நேரடி வங்கி மானியம்.',
        'benefits_hi': 'निःशुल्क गैस कनेक्शन, पहला सिलेंडर व चूल्हा मुफ्त, तथा '
                       'प्रत्येक रिफिल पर ₹300 की लक्षित सब्सिडी।',
        'official_url': 'https://www.pmuy.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'applicant': 'Adult woman (aged 18+) from BPL '
                                              '/ SC / ST / PMAY / AAY / Most '
                                              'Backward / Forest dweller / '
                                              'Island household',
                                 'existing_connection': 'No existing LPG '
                                                        'connection in the '
                                                        'same household'},
        'required_documents': [   'Aadhaar Card of the adult woman applicant',
                                  'Ration Card / proof of family composition',
                                  'Aadhaar of all adult family members '
                                  'residing together',
                                  'Bank Account Passbook (Aadhaar linked)',
                                  'Self-declaration / proof of address'],
        'application_mode': 'Online application at pmuy.gov.in or submission '
                            'at nearest Indane / Bharatgas / HP Gas '
                            'distributor'},
    {   'id': 'ind-infra-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Jal Jeevan Mission (Har Ghar Jal)',
        'name_ta': 'ஜல் ஜீவன் இயக்கம் (ஹர் கர் ஜல் - வீட்டு குடிநீர் குழாய் '
                   'இணைப்பு)',
        'name_hi': 'जल जीवन मिशन (हर घर जल)',
        'category': 'housing',
        'department': 'Department of Drinking Water and Sanitation, Ministry '
                      'of Jal Shakti, Government of India',
        'description': 'National flagship program dedicated to providing every '
                       'rural household in India with a Functional Household '
                       'Tap Connection (FHTC) delivering 55 litres of potable '
                       'drinking water per capita per day.',
        'description_ta': 'இந்தியாவின் அனைத்து ஊரக வீடுகளுக்கும் நாள் '
                          'ஒன்றுக்கு நபர் ஒருவருக்கு 55 லிட்டர் பாதுகாப்பான '
                          'குடிநீரை வழங்கும் குழாய் இணைப்பு திட்டம்.',
        'description_hi': 'देश के प्रत्येक ग्रामीण परिवार को नल से शुद्ध पेयजल '
                          'की आपूर्ति (55 लीटर प्रति व्यक्ति प्रतिदिन) '
                          'सुनिश्चित करने वाला राष्ट्रीय मिशन।',
        'benefits': 'Free household tap water connection delivering treated, '
                    'clean potable water on a regular basis directly at home.',
        'benefits_ta': 'வீட்டிற்கே பாதுகாக்கப்பட்ட குடிநீர் வழங்கும் இலவச '
                       'குடிநீர் குழாய் இணைப்பு.',
        'benefits_hi': 'प्रत्येक ग्रामीण घर में नियमित शुद्ध पेयजल हेतु '
                       'क्रियाशील नल कनेक्शन।',
        'official_url': 'https://jaljeevanmission.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'residence': 'Any rural household lacking a '
                                              'functional tap water '
                                              'connection'},
        'required_documents': [   'Aadhaar Card',
                                  'Proof of residence / Village House Tax '
                                  'receipt',
                                  'Gram Panchayat verification'],
        'application_mode': 'Implemented village-wide by Gram Panchayat / '
                            'Village Water & Sanitation Committee (VWSC)'},
    {   'id': 'ind-infra-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Swachh Bharat Mission - Gramin (SBM-G Phase II)',
        'name_ta': 'தூய்மை இந்தியா இயக்கம் - ஊரகம் (தனிநபர் கழிப்பறை மானியத் '
                   'திட்டம்)',
        'name_hi': 'स्वच्छ भारत मिशन - ग्रामीण (एसबीएम-जी)',
        'category': 'housing',
        'department': 'Ministry of Jal Shakti, Government of India',
        'description': 'Provides financial incentive of ₹12,000 for the '
                       'construction of Individual Household Latrines (IHHL) '
                       'for eligible rural households to sustain Open '
                       'Defecation Free (ODF Plus) status.',
        'description_ta': 'கிராமப்புற வீடுகளில் தனிநபர் கழிப்பறை கட்டுவதற்கு '
                          '₹12,000 நேரடி அரசு மானியம் வழங்கும் திட்டம்.',
        'description_hi': 'खुले में शौच से मुक्ति (ओडीएफ प्लस) बनाए रखने हेतु '
                          'पात्र ग्रामीण परिवारों को व्यक्तिगत घरेलू शौचालय '
                          '(IHHL) निर्माण के लिए ₹12,000 की वित्तीय सहायता।',
        'benefits': '₹12,000 direct cash incentive paid via DBT in '
                    'installments upon photographic geotagged verification of '
                    'latrine construction.',
        'benefits_ta': 'கழிப்பறை கட்டுவதற்கு ₹12,000 நேரடி வங்கி மானிய உதவி.',
        'benefits_hi': 'व्यक्तिगत शौचालय निर्माण के लिए ₹12,000 की प्रोत्साहन '
                       'राशि डीबीटी द्वारा।',
        'official_url': 'https://sbm.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'residence': 'Rural households without an '
                                              'existing toilet facility',
                                 'category': 'BPL, SC, ST, Small & Marginal '
                                             'farmers, Landless laborers, '
                                             'Women-headed households'},
        'required_documents': [   'Aadhaar Card',
                                  'Bank Passbook copy with clear IFSC',
                                  'Ration Card',
                                  'Photograph of the applicant in front of the '
                                  'constructed toilet with geotag'],
        'application_mode': 'Online self-registration at sbm.gov.in or '
                            'application via Village Panchayat Secretary / '
                            'BDO'},
    {   'id': 'ind-health-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Matru Vandana Yojana (PMMVY 2.0)',
        'name_ta': 'பிரதம மந்திரி மாத்ரு வந்தனா திட்டம் (PMMVY - கர்ப்பிணி '
                   'பெண்கள் நிதியுதவி)',
        'name_hi': 'प्रधानमंत्री मातृ वंदना योजना (पीएमएमवीवाई 2.0)',
        'category': 'healthcare',
        'department': 'Ministry of Women and Child Development, Government of '
                      'India',
        'description': 'Direct maternity cash benefit scheme providing ₹5,000 '
                       'for the first child and ₹6,000 for the second child '
                       '(if girl child) to pregnant women and lactating '
                       'mothers for health and nutrition.',
        'description_ta': 'கர்ப்பிணிப் பெண்களுக்கு ஊட்டச்சத்து மற்றும் சுகாதார '
                          'மேம்பாட்டிற்காக ₹5,000 (மற்றும் பெண் குழந்தையாக '
                          'இருந்தால் ₹6,000) நேரடி வங்கி மானியம் வழங்கும் '
                          'தாய்மை நலத்திட்டம்.',
        'description_hi': 'गर्भवती महिलाओं और स्तनपान कराने वाली माताओं को '
                          'बेहतर पोषण एवं स्वास्थ्य जांच हेतु पहले बच्चे पर '
                          '₹5,000 और दूसरी कन्या संतान पर ₹6,000 की नकद '
                          'वित्तीय सहायता।',
        'benefits': '₹5,000 in two installments for the first live birth, and '
                    '₹6,000 in a single installment for the second live birth '
                    'if the newborn is a girl child.',
        'benefits_ta': 'முதல் பிரசவத்திற்கு ₹5,000 மற்றும் இரண்டாவது குழந்தை '
                       'பெண் குழந்தையாகப் பிறந்தால் ₹6,000 நேரடி வங்கிப் '
                       'பரிமாற்றம்.',
        'benefits_hi': 'प्रथम जीवित शिशु पर ₹5,000 (दो किस्तों में) तथा दूसरी '
                       'संतान बालिका होने पर ₹6,000 की एकमुश्त सहायता।',
        'official_url': 'https://pmmvy.wcd.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'applicant': 'Pregnant Women and Lactating '
                                              'Mothers (PW&LM) aged 19 years '
                                              'and above',
                                 'exclusions': 'Women in regular employment '
                                               'with Central/State Govt or '
                                               'PSUs receiving similar paid '
                                               'benefits'},
        'required_documents': [   'Mother-Child Protection (MCP / RCH) Card '
                                  'with ANC registration details',
                                  'Aadhaar Card of the pregnant woman and '
                                  'husband',
                                  'Aadhaar-seeded bank account passbook',
                                  'Child Birth Certificate (for 2nd '
                                  'installment and 2nd girl child)'],
        'application_mode': 'Online at pmmvy.wcd.gov.in or through local '
                            'Anganwadi Centre (AWC) / Primary Health Centre '
                            '(PHC)'},
    {   'id': 'ind-health-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Janani Suraksha Yojana (JSY)',
        'name_ta': 'ஜனனி சுரக்ஷா திட்டம் (JSY - அரசு மருத்துவமனை பிரசவ '
                   'நிதியுதவி)',
        'name_hi': 'जननी सुरक्षा योजना (जेएसवाई)',
        'category': 'healthcare',
        'department': 'Ministry of Health and Family Welfare, Government of '
                      'India',
        'description': 'Safe motherhood intervention under National Health '
                       'Mission promoting institutional delivery among poor '
                       'pregnant women with cash assistance up to ₹1,400 in '
                       'rural areas and ₹1,000 in urban areas.',
        'description_ta': 'தாய்-சேய் மரண விகிதத்தைக் குறைக்க அரசு '
                          'மருத்துவமனைகளில் பிரசவம் பார்க்கும் பெண்களுக்கு '
                          'ஊக்கத்தொகை வழங்கும் திட்டம்.',
        'description_hi': 'संस्थागत प्रसव को बढ़ावा देकर मातृ एवं शिशु मृत्यु '
                          'दर को कम करने हेतु ग्रामीण क्षेत्रों में ₹1,400 और '
                          'शहरी क्षेत्रों में ₹1,000 की नकद सहायता।',
        'benefits': 'Cash incentive of ₹1,400 (Rural) / ₹1,000 (Urban) given '
                    'directly to the mother, along with free transport via '
                    '102/108 ambulance.',
        'benefits_ta': 'கிராமப்புற பெண்களுக்கு ₹1,400, நகர்ப்புற பெண்களுக்கு '
                       '₹1,000 நேரடி உதவித்தொகை மற்றும் இலவச ஆம்புலன்ஸ் '
                       'போக்குவரத்து.',
        'benefits_hi': 'ग्रामीण प्रसूताओं को ₹1,400 व शहरी प्रसूताओं को ₹1,000 '
                       'की आर्थिक मदद तथा निःशुल्क एम्बुलेंस सेवा।',
        'official_url': 'https://nhm.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'delivery': 'Institutional delivery in '
                                             'Government Hospital, PHC, CHC, '
                                             'or accredited private hospital',
                                 'target': 'All pregnant women in Low '
                                           'Performing States (LPS); BPL/SC/ST '
                                           'pregnant women in High Performing '
                                           'States'},
        'required_documents': [   'Maternal and Child Protection (MCP) card',
                                  'Aadhaar Card',
                                  'BPL Card / Ration Card',
                                  'Bank passbook details',
                                  'Discharge slip / Institutional delivery '
                                  'certificate'],
        'application_mode': 'Facilitated by ASHA / ANM at the public '
                            'healthcare facility at the time of delivery'},
    {   'id': 'ind-health-004',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP)',
        'name_ta': 'பிரதம மந்திரி பாரதிய மக்கள் மருந்தகம் (ஜன ஔஷதி - 50% முதல் '
                   '90% மலிவு விலை மருந்துகள்)',
        'name_hi': 'प्रधानमंत्री भारतीय जनऔषधि परियोजना (पीएमबीजेपी)',
        'category': 'healthcare',
        'department': 'Pharmaceuticals & Medical Devices Bureau of India '
                      '(PMBI), Ministry of Chemicals and Fertilizers',
        'description': 'Provides high-quality generic medicines, surgical '
                       'items, and sanitary pads at 50% to 90% lower prices '
                       'than branded medicines through dedicated Jan Aushadhi '
                       'Kendras across India.',
        'description_ta': 'உயர்தர ஜெனரிக் மருந்துகள், மருத்துவ உபகரணங்கள் '
                          'மற்றும் சானிட்டரி நாப்கின்களை 50% முதல் 90% வரை '
                          'மிகக் குறைந்த விலையில் வழங்கும் மக்கள் மருந்தக '
                          'திட்டம்.',
        'description_hi': 'ब्रांडेड दवाओं की तुलना में 50% से 90% तक कम कीमत '
                          'पर उच्च गुणवत्ता वाली जेनेरिक दवाएं और ₹1 में '
                          'सैनिटरी पैड उपलब्ध कराने वाले जन औषधि केंद्र।',
        'benefits': 'Access to 2,000+ quality generic medicines and 300+ '
                    'surgical items at 50% to 90% discount, Suvidha '
                    'biodegradable sanitary napkins at ₹1 per pad.',
        'benefits_ta': '2,000-க்கும் மேற்பட்ட தரமான மருந்துகள் 50-90% தள்ளுபடி '
                       'விலையில்; ₹1-க்கு தரமான சானிடரி நாப்கின்கள்.',
        'benefits_hi': '2,000+ आवश्यक दवाइयां 50% से 90% तक सस्ती तथा मात्र ₹1 '
                       'में सुविधा सैनिटरी नैपकिन।',
        'official_url': 'https://janaushadhi.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'access': 'Open to all Indian citizens with a '
                                           "valid doctor's prescription"},
        'required_documents': [   "Valid Doctor's Prescription (Rx)",
                                  'No special document required for '
                                  'over-the-counter wellness products'],
        'application_mode': 'Walk into any of the 10,000+ Jan Aushadhi Kendras '
                            'across India or search medicines via Jan Aushadhi '
                            'Sugam App'},
    {   'id': 'ind-health-005',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Ni-kshay Poshan Yojana (PM TB Mukt Bharat Abhiyaan)',
        'name_ta': 'நி-க்ஷய் போஷன் திட்டம் (காசநோய் ஊட்டச்சத்து நிதியுதவி)',
        'name_hi': 'निक्षय पोषण योजना (टीबी मुक्त भारत अभियान)',
        'category': 'healthcare',
        'department': 'Central TB Division, Ministry of Health and Family '
                      'Welfare, Government of India',
        'description': 'Direct Benefit Transfer (DBT) scheme providing ₹500 to '
                       '₹1,000 per month financial nutritional support to all '
                       'notified Tuberculosis (TB) patients for the entire '
                       'duration of treatment.',
        'description_ta': 'காசநோயால் பாதிக்கப்பட்ட நபர்களுக்கு சிகிச்சை காலம் '
                          'முழுவதும் ஊட்டச்சத்து உணவுக்காக மாதம் ₹500 முதல் '
                          '₹1,000 வரை நேரடி வங்கி உதவி வழங்கும் திட்டம்.',
        'description_hi': 'सभी अधिसूचित टीबी रोगियों को उपचार की पूरी अवधि के '
                          'दौरान पौष्टिक आहार हेतु प्रति माह ₹500 से ₹1,000 की '
                          'प्रत्यक्ष वित्तीय सहायता (डीबीटी द्वारा)।',
        'benefits': 'Monthly nutritional cash allowance credited directly to '
                    "patient's bank account till completion of treatment, "
                    'along with free anti-TB medicines and diagnostic tests.',
        'benefits_ta': 'சிகிச்சை முடியும் வரை மாதம் ₹500 - ₹1,000 ஊட்டச்சத்து '
                       'நிதியுதவி மற்றும் இலவச பரிசோதனைகள், மாத்திரைகள்.',
        'benefits_hi': 'उपचार पूर्ण होने तक मासिक पोषण भत्ता और संपूर्ण '
                       'निःशुल्क दवाएं व जांच।',
        'official_url': 'https://www.nikshay.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'patient': 'All Tuberculosis (TB) patients '
                                            'registered and notified on the '
                                            'official Ni-kshay portal'},
        'required_documents': [   'Aadhaar Card',
                                  'Bank passbook details seeded with Aadhaar',
                                  'Ni-kshay ID generated by treating doctor / '
                                  'government health centre'],
        'application_mode': 'Automatic enrolment upon diagnosis at any '
                            'Government/Private Hospital through Ni-kshay '
                            'portal'},
    {   'id': 'ind-health-007',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Ayushman Bharat Digital Mission (ABHA - Ayushman Bharat '
                'Health Account)',
        'name_ta': 'ஆயுஷ்மான் பாரத் டிஜிட்டல் மிஷன் (ABHA - டிஜிட்டல் மருத்துவ '
                   'அடையாள அட்டை)',
        'name_hi': 'आयुष्मान भारत डिजिटल मिशन (आभा - स्वास्थ्य खाता)',
        'category': 'healthcare',
        'department': 'National Health Authority (NHA), Ministry of Health and '
                      'Family Welfare, Government of India',
        'description': 'Provides every Indian citizen with a unique 14-digit '
                       'ABHA Health ID to store, access, and share electronic '
                       'health records, prescriptions, and lab reports '
                       'seamlessly with hospitals and doctors across India.',
        'description_ta': 'அனைத்து இந்திய குடிமக்களுக்கும் 14-இலக்க டிஜிட்டல் '
                          'ஹெல்த் ஐடி கார்டு (ABHA) வழங்கி, மருத்துவ ஆவணங்களை '
                          'பாதுகாப்பாக ஆன்லைனில் நிர்வகிக்கும் திட்டம்.',
        'description_hi': 'प्रत्येक नागरिक के लिए 14-अंकीय विशिष्ट स्वास्थ्य '
                          'पहचान संख्या (आभा कार्ड) जिसके माध्यम से सभी मेडिकल '
                          'रिकॉर्ड, टेस्ट रिपोर्ट और नुस्खे डिजिटल रूप से '
                          'सुरक्षित रखे जा सकते हैं।',
        'benefits': 'Paperless medical history, instant OPD registration via '
                    'scan-and-share at hospitals, seamless access to '
                    'diagnostic records across healthcare providers in India.',
        'benefits_ta': 'மருத்துவமனைகளில் வரிசையில் நிற்காமல் உடனடி ஓபிடி '
                       'பதிவு, முழுமையான காகிதமற்ற டிஜிட்டல் மருத்துவ வரலாறு.',
        'benefits_hi': 'अस्पतालों में त्वरित क्यूआर पंजीकरण, पेपरलेस मेडिकल '
                       'हिस्ट्री और सभी रिपोर्ट ऑनलाइन एक्सेस।',
        'official_url': 'https://abha.abdm.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'citizenship': 'All Indian Citizens of all '
                                                'age groups'},
        'required_documents': [   'Aadhaar Card (with OTP linked mobile '
                                  'number) or Driving License'],
        'application_mode': 'Instant 1-minute digital self-generation at '
                            'abha.abdm.gov.in or ABHA mobile app'},
    {   'id': 'ind-sec-005',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Indira Gandhi National Old Age Pension Scheme (IGNOAPS)',
        'name_ta': 'இந்திரா காந்தி தேசிய முதியோர் ஓய்வூதியத் திட்டம் (IGNOAPS '
                   '- மூத்த குடிமக்கள் ஓய்வூதியம்)',
        'name_hi': 'इंदिरा गांधी राष्ट्रीय वृद्धावस्था पेंशन योजना '
                   '(आईजीएनओएपीएस)',
        'category': 'family_welfare',
        'department': 'National Social Assistance Programme (NSAP), Ministry '
                      'of Rural Development, Government of India',
        'description': 'Non-contributory pension scheme under NSAP providing '
                       'monthly financial pension support to elderly citizens '
                       'living Below Poverty Line (BPL).',
        'description_ta': 'வறுமைக் கோட்டிற்கு கீழ் வாழும் 60 வயதுக்கு மேற்பட்ட '
                          'முதியவர்களுக்கு மாதாந்திர உதவித்தொகை வழங்கும் தேசிய '
                          'சமூகப் பாதுகாப்பு திட்டம்.',
        'description_hi': 'बीपीएल श्रेणी के 60 वर्ष या उससे अधिक आयु के वरिष्ठ '
                          'नागरिकों को सम्मानजनक जीवन यापन हेतु नियमित मासिक '
                          'पेंशन प्रदान करने वाली राष्ट्रीय योजना।',
        'benefits': 'Monthly pension (augmented with State Government '
                    'contribution, e.g. ₹1,000 to ₹1,500/month in most states) '
                    'credited directly to bank account via DBT.',
        'benefits_ta': 'ஒவ்வொரு மாதமும் வங்கிக் கணக்கில் நேரடியாக வரவு '
                       'வைக்கப்படும் முதியோர் மாதாந்திர ஓய்வூதியம்.',
        'benefits_hi': 'वरिष्ठ नागरिकों को जीवन भर प्रत्येक माह सीधे बैंक खाते '
                       'में मासिक पेंशन राशि।',
        'official_url': 'https://nsap.nic.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '60 years and above',
                                 'income': 'Belonging to a household living '
                                           'Below Poverty Line (BPL)'},
        'required_documents': [   'Aadhaar Card / Voter ID as Age proof',
                                  'BPL Ration Card / Income Certificate from '
                                  'Revenue Tahsildar',
                                  'Bank / Post office passbook copy seeded '
                                  'with Aadhaar',
                                  'Passport photo'],
        'application_mode': 'Online at nsap.nic.in or offline at Block '
                            'Development Office (BDO) / Taluk Revenue Office'},
    {   'id': 'ind-sec-006',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Indira Gandhi National Widow Pension Scheme (IGNWPS)',
        'name_ta': 'இந்திரா காந்தி தேசிய விதவை ஓய்வூதியத் திட்டம் (IGNWPS)',
        'name_hi': 'इंदिरा गांधी राष्ट्रीय विधवा पेंशन योजना '
                   '(आईजीएनडब्ल्यूपीएस)',
        'category': 'family_welfare',
        'department': 'National Social Assistance Programme (NSAP), Ministry '
                      'of Rural Development, Government of India',
        'description': 'Social security pension scheme providing monthly '
                       'financial sustenance to destitute widows living Below '
                       'Poverty Line (BPL) aged 40 years and above.',
        'description_ta': 'வறுமைக் கோட்டிற்கு கீழ் வாழும் 40 வயதுக்கு மேற்பட்ட '
                          'விதவைப் பெண்களுக்கு மாதாந்திர ஓய்வூதியம் வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'बीपीएल श्रेणी की 40 वर्ष या उससे अधिक आयु की '
                          'निराश्रित विधवा महिलाओं को आर्थिक सुरक्षा प्रदान '
                          'करने वाली मासिक पेंशन योजना।',
        'benefits': 'Monthly pension credited directly via DBT to support '
                    'livelihood and dignified survival.',
        'benefits_ta': 'மாதாந்திர விதவை ஓய்வூதியம் வங்கி மூலம் நேரடியாக '
                       'வழங்கப்படுகிறது.',
        'benefits_hi': 'प्रति माह निश्चित पेंशन राशि सीधे लाभार्थी के बैंक '
                       'खाते में।',
        'official_url': 'https://nsap.nic.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '40 years and above',
                                 'status': 'Widow living Below Poverty Line '
                                           '(BPL)'},
        'required_documents': [   'Death Certificate of husband',
                                  'Aadhaar Card of the applicant',
                                  'BPL Card / Income Certificate',
                                  'Bank passbook details'],
        'application_mode': 'Through Taluk Office / Social Welfare Department '
                            '/ e-Sevai / CSC'},
    {   'id': 'ind-sec-007',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Indira Gandhi National Disability Pension Scheme (IGNDPS)',
        'name_ta': 'இந்திரா காந்தி தேசிய மாற்றுத்திறனாளிகள் ஓய்வூதியத் திட்டம் '
                   '(IGNDPS)',
        'name_hi': 'इंदिरा गांधी राष्ट्रीय दिव्यांगता पेंशन योजना '
                   '(आईजीएनडीपीएस)',
        'category': 'family_welfare',
        'department': 'Ministry of Rural Development, Government of India',
        'description': 'Provides monthly pension support to persons with '
                       'severe or multiple disabilities (80% and above '
                       'disability or dwarfism) living Below Poverty Line '
                       '(BPL).',
        'description_ta': '80% மற்றும் அதற்கு மேற்பட்ட கடுமையான மாற்றுத்திறன் '
                          'கொண்ட ஏழை நபர்களுக்கு மாதாந்திர உதவித்தொகை வழங்கும் '
                          'திட்டம்.',
        'description_hi': '80% या उससे अधिक गंभीर दिव्यांगता अथवा '
                          'बहु-दिव्यांगता वाले बीपीएल परिवारों के व्यक्तियों '
                          'को मासिक पेंशन सहायता।',
        'benefits': 'Monthly pension credited to bank account, augmented by '
                    'State Government maintenance allowances.',
        'benefits_ta': 'கடுமையான மாற்றுத்திறனாளிகளுக்கு வாழ்நாள் முழுவதும் '
                       'மாதாந்திர பராமரிப்பு ஓய்வூதியம்.',
        'benefits_hi': 'गंभीर दिव्यांगजनों को नियमित मासिक पेंशन और सामाजिक '
                       'सुरक्षा।',
        'official_url': 'https://nsap.nic.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '18 years and above',
                                 'disability': 'Severe disability (80% and '
                                               'above) certified by Medical '
                                               'Board',
                                 'income': 'Below Poverty Line (BPL) '
                                           'household'},
        'required_documents': [   'Unique Disability ID (UDID) Card / Medical '
                                  'Board Disability Certificate',
                                  'Aadhaar Card',
                                  'BPL Card / Income Certificate',
                                  'Bank Account Passbook'],
        'application_mode': 'District Social Welfare Office / District '
                            'Differently Abled Welfare Office (DDAWO) or '
                            'nsap.nic.in'},
    {   'id': 'ind-sec-009',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Rashtriya Vayoshri Yojana (RVY)',
        'name_ta': 'ராஷ்ட்ரிய வயோஸ்ரீ யோஜனா (முதியோருக்கான இலவச உதவிக் '
                   'கருவிகள் திட்டம்)',
        'name_hi': 'राष्ट्रीय वयोश्री योजना (आरवीवाई)',
        'category': 'family_welfare',
        'department': 'Department of Social Justice and Empowerment, '
                      'Government of India',
        'description': 'Provides free physical aids and assisted-living '
                       'devices (hearing aids, wheelchairs, walkers, '
                       'spectacles, dentures) to Senior Citizens belonging to '
                       'BPL category suffering from age-related disabilities.',
        'description_ta': 'வயது முதிர்வினால் குறைபாடுகள் உள்ள ஏழை '
                          'முதியவர்களுக்கு இலவச சக்கர நாற்காலி, செவிப்புலன் '
                          'கருவிகள், கண் கண்ணாடிகள் மற்றும் ஊன்றுகோல் வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'बीपीएल श्रेणी के वरिष्ठ नागरिकों को उम्र संबंधी '
                          'शारीरिक दुर्बलताओं के समाधान हेतु मुफ्त श्रवण '
                          'यंत्र, व्हीलचेयर, वॉकर, चश्मा और कृत्रिम दांत '
                          'प्रदान करने वाली योजना।',
        'benefits': '100% free distribution of customized assistive living '
                    'devices manufactured by ALIMCO.',
        'benefits_ta': 'சக்கர நாற்காலி, காது கேட்கும் கருவி, நடை வண்டி, பற்கள் '
                       'மற்றும் கண்ணாடிகள் முற்றிலும் இலவசமாக '
                       'வழங்கப்படுகின்றன.',
        'benefits_hi': 'उच्च गुणवत्ता वाले आधुनिक सहायक उपकरण निःशुल्क प्रदान '
                       'किए जाते हैं।',
        'official_url': 'https://socialjustice.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '60 years and above',
                                 'income': 'Below Poverty Line (BPL) or '
                                           'monthly income under ₹15,000',
                                 'condition': 'Suffering from any age-related '
                                              'physical impairment'},
        'required_documents': [   'Aadhaar Card as Age proof',
                                  'BPL Card / Income Certificate / Old Age '
                                  'Pension Book',
                                  'Medical assessment certificate from Doctor'],
        'application_mode': 'Through District Assessment Camps conducted by '
                            'ALIMCO / District Social Welfare Officer'},
    {   'id': 'ind-edu-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'PM POSHAN (Pradhan Mantri Poshan Shakti Nirman - Mid-Day '
                'Meal)',
        'name_ta': 'பிரதம மந்திரி போஷன் திட்டம் (மதிய உணவுத் திட்டம்)',
        'name_hi': 'पीएम पोषण योजना (मध्याह्न भोजन योजना)',
        'category': 'education',
        'department': 'Department of School Education and Literacy, Ministry '
                      'of Education, Government of India',
        'description': 'Provides one hot cooked nutritious meal every school '
                       'day to all children studying in Classes 1 to 8 in '
                       'Government, Local Body, and Government-Aided schools '
                       'across India.',
        'description_ta': 'அரசு மற்றும் அரசு உதவிபெறும் பள்ளிகளில் 1 முதல் '
                          '8-ஆம் வகுப்பு வரை பயிலும் அனைத்து குழந்தைகளுக்கும் '
                          'இலவச சத்தான மதிய உணவு வழங்கும் திட்டம்.',
        'description_hi': 'कक्षा 1 से 8 तक के सभी स्कूली बच्चों को प्रतिदिन '
                          'पौष्टिक गर्म पका हुआ मध्याह्न भोजन उपलब्ध कराने '
                          'वाली राष्ट्रीय योजना।',
        'benefits': 'Free daily hot cooked meal providing at least 450 '
                    'calories & 12g protein (Primary) and 700 calories & 20g '
                    'protein (Upper Primary).',
        'benefits_ta': 'தினசரி இலவச சத்துணவு மற்றும் ஊட்டச்சத்து பரிசோதனைகள்.',
        'benefits_hi': 'नियमित निःशुल्क संतुलित भोजन और बच्चों के पोषण स्तर '
                       'में सुधार।',
        'official_url': 'https://pmposhan.education.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'student': 'Enrolled in Class 1 to 8 in '
                                            'Government or Government-Aided '
                                            'Schools'},
        'required_documents': [   'School admission record / Student ID (APAAR '
                                  'ID)'],
        'application_mode': 'Automatic entitlement upon admission in any '
                            'Government / Aided school'},
    {   'id': 'ind-edu-004',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Samagra Shiksha Abhiyan',
        'name_ta': 'சமக்ர சிக்ஷா அபியான் (அனைவருக்கும் சமமான ஒருங்கிணைந்த '
                   'பள்ளி கல்வி)',
        'name_hi': 'समग्र शिक्षा अभियान',
        'category': 'education',
        'department': 'Ministry of Education, Government of India',
        'description': 'Overarching programme for school education from '
                       'pre-school to class 12, ensuring inclusive and '
                       'equitable quality education with free textbooks, '
                       'uniforms, and smart classrooms.',
        'description_ta': 'பள்ளிக் குழந்தைகளுக்கான இலவச பாடப்புத்தகங்கள், '
                          'சீருடைகள் மற்றும் கல்வி வசதிகளை உத்தரவாதம் செய்யும் '
                          'ஒருங்கிணைந்த திட்டம்.',
        'description_hi': 'प्री-स्कूल से कक्षा 12वीं तक सभी बच्चों के लिए '
                          'समावेशी और गुणवत्तापूर्ण स्कूली शिक्षा, मुफ्त '
                          'पाठ्यपुस्तकें और वर्दी उपलब्ध कराने वाला अभियान।',
        'benefits': 'Free textbooks, two sets of free uniforms up to class 8, '
                    'special transport facility, and Kasturba Gandhi Balika '
                    'Vidyalaya (KGBV) residential schooling.',
        'benefits_ta': 'இலவச பாடநூல்கள், சீருடைகள், விடுதி வசதிகள் மற்றும் '
                       'ஸ்மார்ட் வகுப்பறைகள்.',
        'benefits_hi': 'निःशुल्क पाठ्यपुस्तकें, यूनिफॉर्म, बालिका छात्रावास और '
                       'डिजिटल क्लासरूम सुविधा।',
        'official_url': 'https://samagra.education.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'beneficiary': 'Children aged 4 to 18 years '
                                                'studying in government and '
                                                'aided schools'},
        'required_documents': ['Student enrollment record / Aadhaar Card'],
        'application_mode': 'Provided automatically across all Government '
                            'Schools in India'},
    {   'id': 'ind-edu-005',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Post-Matric Scholarship for SC & ST Students',
        'name_ta': 'பட்டியலின (SC/ST) மாணவர்களுக்கான மெட்ரிக்குலேஷனுக்கு '
                   'பிந்தைய கல்வி உதவித்தொகை',
        'name_hi': 'अनुसूचित जाति एवं जनजाति पोस्ट-मैट्रिक छात्रवृत्ति योजना',
        'category': 'education',
        'department': 'Ministry of Social Justice and Empowerment / Ministry '
                      'of Tribal Affairs, Government of India',
        'description': 'Provides full non-refundable compulsory course fee '
                       'reimbursement and monthly maintenance allowance to '
                       'SC/ST students pursuing post-matriculation or higher '
                       'education.',
        'description_ta': 'பத்தாம் வகுப்பு முடித்து கல்லூரி, பாலிடெக்னிக், '
                          'மருத்துவம், பொறியியல் பயிலும் SC/ST மாணவர்களுக்கு '
                          'முழுக் கல்விக் கட்டணம் மற்றும் பராமரிப்புத் தொகை '
                          'வழங்கும் திட்டம்.',
        'description_hi': '10वीं के बाद उच्च शिक्षा (डिप्लोमा, स्नातक, '
                          'स्नातकोत्तर, इंजीनियरिंग, मेडिकल) में अध्ययनरत '
                          'एससी/एसटी छात्रों को पूरी शिक्षण फीस और मासिक '
                          'रखरखाव भत्ता।',
        'benefits': '100% academic fees reimbursed directly to '
                    'institution/student, plus annual maintenance allowance up '
                    'to ₹13,500 credited via DBT.',
        'benefits_ta': '100% கல்விக் கட்டண தள்ளுபடி மற்றும் மாதாந்திர '
                       'பராமரிப்பு உதவித்தொகை.',
        'benefits_hi': 'पूरी कॉलेज फीस प्रतिपूर्ति और ₹13,500 तक वार्षिक भत्ता '
                       'सीधे बैंक खाते में।',
        'official_url': 'https://scholarships.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'category': 'Scheduled Caste (SC) or '
                                             'Scheduled Tribe (ST)',
                                 'income': 'Annual family income not exceeding '
                                           '₹2,50,000 per annum',
                                 'education': 'Post-Matric (Class 11 onwards, '
                                              'ITI, Diploma, Degree, PG, '
                                              'Professional Courses)'},
        'required_documents': [   'Aadhaar Card',
                                  'Community / Caste Certificate',
                                  'Income Certificate issued by Revenue '
                                  'Authority',
                                  'Previous Class Marksheet',
                                  'Current Year College Fee Receipt & Bonafide '
                                  'Certificate',
                                  'Aadhaar seeded bank account passbook'],
        'application_mode': 'Online application on National Scholarship Portal '
                            '(scholarships.gov.in) or State Scholarship '
                            'Portal'},
    {   'id': 'ind-edu-006',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Post-Matric Scholarship for OBC / EBC / DNT Students',
        'name_ta': 'இதர பிற்படுத்தப்பட்ட (OBC/EBC) மாணவர்களுக்கான '
                   'போஸ்ட்-மெட்ரிக் கல்வி உதவித்தொகை',
        'name_hi': 'ओबीसी/ईबीसी/डीएनटी पोस्ट-मैट्रिक छात्रवृत्ति योजना '
                   '(पीएम-यशस्वी)',
        'category': 'education',
        'department': 'Ministry of Social Justice and Empowerment, Government '
                      'of India',
        'description': 'Financial assistance scheme under PM-YASASVI covering '
                       'academic fees and maintenance allowance for OBC, '
                       'Economically Backward Class (EBC), and DNT students '
                       'pursuing higher studies.',
        'description_ta': 'கல்லூரி மற்றும் உயர்கல்வி பயிலும் இதர '
                          'பிற்படுத்தப்பட்ட (OBC/EBC) மாணவர்களுக்கான கல்வி '
                          'கட்டண மானியம்.',
        'description_hi': 'उच्च शिक्षा प्राप्त कर रहे अन्य पिछड़ा वर्ग (ओबीसी) '
                          'एवं आर्थिक रूप से पिछड़े छात्रों हेतु शिक्षण शुल्क '
                          'और मासिक वजीफा।',
        'benefits': 'Annual maintenance allowance and full tuition fee support '
                    'paid directly via DBT.',
        'benefits_ta': 'கல்வி கட்டண ஆதரவு மற்றும் வருடாந்திர கல்வி உதவித்தொகை.',
        'benefits_hi': 'वार्षिक शिक्षण भत्ता और फीस सहायता।',
        'official_url': 'https://scholarships.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'category': 'OBC / EBC / DNT',
                                 'income': 'Annual family income not exceeding '
                                           '₹2,50,000 per annum'},
        'required_documents': [   'Aadhaar Card',
                                  'OBC / Caste Certificate',
                                  'Income Certificate',
                                  'College Bonafide & Fee Structure',
                                  'Bank Passbook'],
        'application_mode': 'Online submission on the National Scholarship '
                            'Portal (NSP)'},
    {   'id': 'ind-agri-004',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Kisan Credit Card (KCC) Scheme',
        'name_ta': 'கிசான் கிரெடிட் கார்டு திட்டம் (KCC - விவசாயிகளுக்கான '
                   'குறைந்த வட்டி கடன் அட்டை)',
        'name_hi': 'किसान क्रेडिट कार्ड योजना (केसीसी)',
        'category': 'agriculture',
        'department': 'Department of Agriculture & Farmers Welfare / RBI / '
                      'NABARD',
        'description': 'Provides farmers, dairy farmers, and fishermen with '
                       'timely, adequate credit for agricultural inputs '
                       '(seeds, fertilizers, pesticides), cultivation '
                       'expenses, and post-harvest needs at an effective '
                       'subsidized interest rate of just 4% per annum.',
        'description_ta': 'விவசாயிகள் மற்றும் கால்நடை வளர்ப்போருக்கு ஆண்டுக்கு '
                          'வெறும் 4% குறைந்த வட்டியில் உரிய நேரத்தில் கடன் '
                          'வழங்கும் அட்டை திட்டம்.',
        'description_hi': 'किसानों, पशुपालकों एवं मत्स्य पालकों को फसल बुवाई, '
                          'खाद, बीज व कृषि उपकरणों हेतु मात्र 4% की प्रभावी '
                          'ब्याज दर पर रियायती संस्थागत ऋण।',
        'benefits': 'Short-term crop loans up to ₹3,00,000 at 7% p.a., reduced '
                    'to effective 4% p.a. with prompt repayment incentive (3% '
                    'subvention); collateral-free limit up to ₹1,60,000.',
        'benefits_ta': '₹3 லட்சம் வரை பயிர்க் கடனுக்கு வெறும் 4% வட்டி; ₹1.60 '
                       'லட்சம் வரை எவ்வித பிணையமும் தேவையில்லை.',
        'benefits_hi': 'समय पर भुगतान करने पर मात्र 4% वार्षिक ब्याज पर ₹3 लाख '
                       'तक का कृषि ऋण; ₹1.60 लाख तक बिना गारंटी ऋण।',
        'official_url': 'https://agricoop.nic.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'occupation': [   'Farmer',
                                                   'Owner Cultivator',
                                                   'Tenant Farmer',
                                                   'Sharecropper',
                                                   'Dairy Farmer',
                                                   'Fisherman'],
                                 'age': '18 to 75 years'},
        'required_documents': [   'Aadhaar Card / Voter ID',
                                  'Land ownership record / Patta / Chitta / '
                                  'Land Revenue record',
                                  'Crop cultivation certificate / cropping '
                                  'pattern details',
                                  'Bank passbook copy'],
        'application_mode': 'Online at PM-KISAN portal, any Commercial Bank, '
                            'Cooperative Bank, or CSC'},
    {   'id': 'ind-agri-005',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Soil Health Card Scheme',
        'name_ta': 'மண் வள அட்டை திட்டம் (Soil Health Card)',
        'name_hi': 'मृदा स्वास्थ्य कार्ड योजना (सॉइल हेल्थ कार्ड)',
        'category': 'agriculture',
        'department': 'Ministry of Agriculture and Farmers Welfare, Government '
                      'of India',
        'description': 'Issues customized Soil Health Cards to all farmers '
                       'across India every 3 years containing nutrient status '
                       'of their soil (12 parameters) and customized dosage '
                       'recommendations for fertilizers to reduce cost and '
                       'increase yield.',
        'description_ta': 'விவசாயிகளின் விளைநில மண் பரிசோதனை செய்யப்பட்டு, உர '
                          'பயன்பாட்டை சீரமைத்து மகசூலை அதிகரிக்க உதவும் மண் வள '
                          'அட்டை திட்டம்.',
        'description_hi': 'किसानों की भूमि की मिट्टी के 12 मुख्य पोषक तत्वों '
                          'की जांच कर उपयुक्त खाद व उर्वरकों के संतुलित उपयोग '
                          'की वैज्ञानिक सलाह देने वाला कार्ड।',
        'benefits': 'Free soil testing and scientific report recommending '
                    'exact fertilizer doses, saving up to 25% on fertilizer '
                    'expenses and boosting crop yield by 10-15%.',
        'benefits_ta': 'இலவச மண் பரிசோதனை அறிக்கை மற்றும் உரச் செலவை 25% வரை '
                       'குறைக்கும் வழிகாட்டுதல்.',
        'benefits_hi': 'निःशुल्क मिट्टी परीक्षण और उर्वरक लागत में 25% तक की '
                       'बचत।',
        'official_url': 'https://soilhealth.dac.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'land': 'All farmers holding cultivable '
                                         'agricultural land in India'},
        'required_documents': [   'Aadhaar Card',
                                  'Patta / Land Survey Number details',
                                  'Mobile number'],
        'application_mode': 'Through local Assistant Director of Agriculture '
                            '(ADA) / Soil Testing Laboratories / Village '
                            'Agricultural Officer'},
    {   'id': 'ind-agri-006',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Pradhan Mantri Krishi Sinchayee Yojana (PMKSY - Per Drop More '
                'Crop)',
        'name_ta': 'பிரதம மந்திரி கிருஷி சிஞ்சாயீ திட்டம் (PMKSY - சொட்டு நீர் '
                   'பாசன மானியத் திட்டம்)',
        'name_hi': 'प्रधानमंत्री कृषि सिंचाई योजना (पीएमकेएसवाई - प्रति बूंद '
                   'अधिक फसल)',
        'category': 'agriculture',
        'department': 'Department of Agriculture and Farmers Welfare, '
                      'Government of India',
        'description': 'Promotes micro-irrigation technologies (drip and '
                       'sprinkler irrigation) to enhance water use efficiency '
                       'in agriculture, providing up to 55% to 100% subsidy '
                       'for small, marginal, and other farmers.',
        'description_ta': 'நீர் பற்றாக்குறையை சமாளிக்க சொட்டு நீர் மற்றும் '
                          'தெளிப்பு நீர் பாசன கருவிகளுக்கு 55% முதல் 100% வரை '
                          'அரசு மானியம் வழங்கும் திட்டம்.',
        'description_hi': 'खेतों में सूक्ष्म सिंचाई (ड्रिप एवं स्प्रिंकलर '
                          'सिस्टम) लगाने हेतु छोटे व सीमांत किसानों को 55% तक '
                          'तथा राज्य सरकारों द्वारा अतिरिक्त सब्सिडी।',
        'benefits': 'Up to 55% Central subsidy (increased up to 100% in states '
                    'like Tamil Nadu for small & marginal farmers) for '
                    'installing drip & sprinkler irrigation systems.',
        'benefits_ta': 'சிறு, குறு விவசாயிகளுக்கு 100% வரை முழு மானியத்தில் '
                       'சொட்டு நீர் பாசனக் கருவிகள் நிறுவுதல்.',
        'benefits_hi': 'ड्रिप और स्प्रिंकलर लगाने पर 55% से 100% तक सरकारी '
                       'अनुदान।',
        'official_url': 'https://pmksy.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'landholding': 'Cultivable land with an '
                                                'assured water source (well, '
                                                'borewell, or canal)',
                                 'priority': 'Small & marginal farmers, women '
                                             'farmers, SC/ST farmers'},
        'required_documents': [   'Aadhaar Card',
                                  'Patta / Chitta / Land ownership records',
                                  'Field map / FMB sketch',
                                  'Bank passbook details',
                                  'Water and power availability certificate'],
        'application_mode': 'Online at State Horticulture / Agriculture Portal '
                            'or nearest Block Horticulture Office'},
    {   'id': 'ind-agri-007',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'PM Kisan Maandhan Yojana (PM-KMY)',
        'name_ta': 'பிரதம மந்திரி கிசான் மாந்தன் திட்டம் (விவசாயிகளுக்கான '
                   'ஓய்வூதியம்)',
        'name_hi': 'प्रधानमंत्री किसान मानधन योजना (पीएम-केएमवाई)',
        'category': 'agriculture',
        'department': 'Ministry of Agriculture & Farmers Welfare, in '
                      'partnership with LIC of India',
        'description': 'Voluntary contributory pension scheme ensuring old-age '
                       'social security of ₹3,000 guaranteed monthly pension '
                       'to small and marginal farmers upon attaining the age '
                       'of 60 years.',
        'description_ta': 'சிறு மற்றும் குறு விவசாயிகளுக்கு 60 வயது '
                          'பூர்த்தியடைந்தவுடன் மாதம் ₹3,000 உத்தரவாத '
                          'ஓய்வூதியம் வழங்கும் திட்டம்.',
        'description_hi': 'छोटे एवं सीमांत किसानों को 60 वर्ष की आयु के बाद '
                          '₹3,000 की मासिक निश्चित पेंशन प्रदान करने वाली '
                          'स्वैच्छिक अंशदायी पेंशन योजना।',
        'benefits': 'Guaranteed minimum monthly pension of ₹3,000 for life; '
                    "50% family pension for spouse upon pensioner's demise; "
                    'equal 50:50 matching contribution by Central Government.',
        'benefits_ta': 'வாழ்நாள் முழுவதும் மாதம் ₹3,000 உத்தரவாத ஓய்வூதியம், '
                       'மத்திய அரசின் சமபங்கு பங்களிப்பு.',
        'benefits_hi': 'जीवन भर ₹3,000 प्रति माह सुनिश्चित पेंशन तथा सरकार '
                       'द्वारा 50% बराबर अंशदान।',
        'official_url': 'https://maandhan.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'age': '18 to 40 years',
                                 'land': 'Small and marginal farmers owning '
                                         'cultivable land up to 2 hectares (5 '
                                         'acres)'},
        'required_documents': [   'Aadhaar Card',
                                  'Savings Bank Account Passbook',
                                  'Land Patta / Land ownership documents'],
        'application_mode': 'Self-enrollment at maandhan.in or through any '
                            'Common Service Centre (CSC) Village Level '
                            'Entrepreneur'},
    {   'id': 'ind-agri-008',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'National Agriculture Market (e-NAM)',
        'name_ta': 'தேசிய வேளாண் சந்தை (e-NAM - மின்னணு சந்தை தளம்)',
        'name_hi': 'राष्ट्रीय कृषि बाजार (ई-नाम)',
        'category': 'agriculture',
        'department': 'Small Farmers Agribusiness Consortium (SFAC), Ministry '
                      'of Agriculture, Government of India',
        'description': 'Pan-India electronic trading portal networking '
                       'physical APMC mandis to create a unified national '
                       'market for agricultural commodities, ensuring '
                       'competitive prices and direct online payment to '
                       'farmers.',
        'description_ta': 'விவசாயிகள் தங்களது விளைபொருட்களை இடைத்தரகர்களின்றி '
                          'நாடு முழுவதும் உள்ள வர்த்தகர்களுக்கு அதிக விலைக்கு '
                          'விற்க உதவும் இணையதள சந்தை.',
        'description_hi': 'देश भर की कृषि उपज मंडियों को एकीकृत कर किसानों को '
                          'अपनी उपज का ऑनलाइन पारदर्शी व्यापार व सर्वोत्तम '
                          'मूल्य दिलाने वाला राष्ट्रीय पोर्टल।',
        'benefits': "Direct electronic payment into farmer's bank account, "
                    'transparent online bidding, accurate digital '
                    'assaying/quality testing, access to buyers nationwide.',
        'benefits_ta': 'நேரடி இணையதள ஏலம், தர பரிசோதனை மற்றும் வங்கிக் '
                       'கணக்கில் இடைத்தரகர்களின்றி உடனடி பணப் பரிமாற்றம்.',
        'benefits_hi': 'पारदर्शी ई-नीलामी और सीधे बैंक खाते में ऑनलाइन भुगतान।',
        'official_url': 'https://enam.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'applicant': 'Any farmer, Farmer Producer '
                                              'Organization (FPO), or '
                                              'agricultural trader in India'},
        'required_documents': [   'Aadhaar Card',
                                  'Bank passbook with IFSC code',
                                  'Land ownership record / Certificate from '
                                  'Village Officer',
                                  'Mobile number'],
        'application_mode': 'Online registration at enam.gov.in or '
                            'registration at nearest e-NAM regulated APMC '
                            'mandi'},
    {   'id': 'ind-tribal-001',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'PM-JANMAN (Pradhan Mantri Janjati Adivasi Nyaya Maha Abhiyan)',
        'name_ta': 'பிரதம மந்திரி ஜன்மன் திட்டம் (PM-JANMAN - பழங்குடியினர் '
                   'விரிவான மேம்பாட்டு திட்டம்)',
        'name_hi': 'पीएम-जनमन (प्रधानमंत्री जनजाति आदिवासी न्याय महाअभियान)',
        'category': 'housing',
        'department': 'Ministry of Tribal Affairs, Government of India',
        'description': 'Comprehensive ₹24,000 Crore mission dedicated to the '
                       'socio-economic transformation of Particularly '
                       'Vulnerable Tribal Groups (PVTGs) providing pucca '
                       'housing, tap water, roads, solar electricity, and '
                       'mobile medical clinics.',
        'description_ta': 'மிகவும் பின்தங்கிய பழங்குடியின மக்களுக்கு '
                          'கான்கிரீட் வீடுகள், சாலை வசதி, குடிநீர் மற்றும் '
                          'சோலார் மின்சாரம் வழங்கும் ₹24,000 கோடி பிரம்மாண்ட '
                          'திட்டம்.',
        'description_hi': 'विशेष रूप से कमजोर जनजातीय समूहों (PVTG) के समग्र '
                          'विकास हेतु ₹24,000 करोड़ का महाअभियान, जिसमें पक्के '
                          'आवास, स्वच्छ जल, बिजली और स्वास्थ्य सुविधाएं शामिल '
                          'हैं।',
        'benefits': 'Free permanent pucca house under PMAY, electricity '
                    'connection, all-weather road connectivity, community '
                    'water systems, and mobile health units.',
        'benefits_ta': 'இலவச கான்கிரீட் வீடு, குடிநீர் இணைப்பு, சோலார் '
                       'மின்சாரம் மற்றும் மருத்துவ வசதிகள்.',
        'benefits_hi': 'निःशुल्क पक्का मकान, नल से जल, पक्की सड़क और स्वास्थ्य '
                       'व शिक्षा केंद्र।',
        'official_url': 'https://tribal.nic.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'category': 'Identified Particularly '
                                             'Vulnerable Tribal Group (PVTG) '
                                             'community member'},
        'required_documents': [   'Aadhaar Card',
                                  'ST / PVTG Community Certificate',
                                  'Voter ID / Ration Card'],
        'application_mode': 'Facilitated through Special District Tribal '
                            'Welfare Camps and Village Gram Sabhas'},
    {   'id': 'ind-tribal-002',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Van Dhan Vikas Yojana (VDVY - Tribal Livelihoods)',
        'name_ta': 'வன் தன் விகாஸ் திட்டம் (பழங்குடியினர் வன உற்பத்தி '
                   'மேம்பாட்டு திட்டம்)',
        'name_hi': 'वन धन विकास योजना (वीडीवीवाई)',
        'category': 'business',
        'department': 'TRIFED, Ministry of Tribal Affairs, Government of India',
        'description': 'Livelihood initiative for tribal gatherers and '
                       'artisans to harness the wealth of forests, forming Van '
                       'Dhan SHGs to add value to Minor Forest Produce (MFP) '
                       'and sell directly at fair prices.',
        'description_ta': 'பழங்குடியினர் சேகரிக்கும் வனப் பொருட்களுக்கு '
                          'மதிப்புக் கூட்டி நல்ல விலைக்கு விற்பனை செய்ய உதவும் '
                          'திட்டம்.',
        'description_hi': 'जनजातीय वन उपज संग्राहकों को संगठित कर वन धन विकास '
                          'केंद्रों के माध्यम से वन उत्पादों के मूल्य संवर्धन '
                          'और आजीविका वृद्धि की योजना।',
        'benefits': '₹15 Lakh grant per Van Dhan Vikas Kendra for processing '
                    'infrastructure, tools, training, and direct market '
                    'linkage via TRIFED.',
        'benefits_ta': 'பழங்குடி குழுக்களுக்கு ₹15 லட்சம் வரை செயலாக்க '
                       'உள்கட்டமைப்பு மானியம் மற்றும் நேரடி விற்பனை வாய்ப்பு.',
        'benefits_hi': 'प्रोसेसिंग उपकरण, कौशल प्रशिक्षण और उचित मूल्य पर '
                       'बिक्री की सुविधा।',
        'official_url': 'https://trifed.tribal.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'community': 'Tribal gatherers, forest '
                                              'produce collectors, and '
                                              'traditional artisans'},
        'required_documents': [   'Aadhaar Card',
                                  'ST Community Certificate',
                                  'Van Dhan SHG membership details',
                                  'Bank passbook'],
        'application_mode': 'Through District Collector / District Forest '
                            'Officer (DFO) and TRIFED Regional Office'},
    {   'id': 'ind-tribal-003',
        'jurisdiction': 'Central',
        'state': 'All India',
        'name': 'Eklavya Model Residential Schools (EMRS)',
        'name_ta': 'ஏகலைவா மாதிரி உண்டு உறைவிடப் பள்ளிகள் (EMRS)',
        'name_hi': 'एकलव्य मॉडल आवासीय विद्यालय (ईएमआरएस)',
        'category': 'education',
        'department': 'National Education Society for Tribal Students (NESTS), '
                      'Ministry of Tribal Affairs',
        'description': 'Fully funded residential schools providing '
                       'high-quality free education from Class 6 to 12 along '
                       'with boarding, lodging, uniforms, books, and sports '
                       'training to talented Scheduled Tribe (ST) students in '
                       'remote areas.',
        'description_ta': 'பழங்குடியின மாணவர்களுக்கு 6 முதல் 12-ஆம் வகுப்பு '
                          'வரை முற்றிலும் இலவச தங்கும் விடுதி, உணவு, சீருடை '
                          'மற்றும் சிபிஎஸ்இ கல்வி வழங்கும் மாதிரி பள்ளிகள்.',
        'description_hi': 'दूरदराज के क्षेत्रों के प्रतिभाशाली अनुसूचित जनजाति '
                          '(एसटी) छात्रों को कक्षा 6 से 12 तक निःशुल्क आवासीय '
                          'सीबीएसई शिक्षा, भोजन व खेल सुविधाएं प्रदान करने '
                          'वाले स्कूल।',
        'benefits': '100% free CBSE education, accommodation, nutritious food, '
                    'school uniforms, medical care, and specialized coaching '
                    'for competitive exams (JEE, NEET).',
        'benefits_ta': '100% இலவச உண்டு உறைவிட கல்வி, உணவு, சீருடைகள் மற்றும் '
                       'நீட்/ஜேஇஇ நுழைவுத் தேர்வு பயிற்சிகள்.',
        'benefits_hi': 'पूर्णतः निःशुल्क आवासीय शिक्षा, भोजन, किताबें, कपड़े '
                       'और जेईई/नीट कोचिंग।',
        'official_url': 'https://emrs.tribal.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'category': 'Scheduled Tribe (ST) students',
                                 'entry': 'Admission in Class 6 via National '
                                          'Eklavya Selection Entrance Test'},
        'required_documents': [   'Aadhaar Card of student',
                                  'ST Community Certificate',
                                  'Class 5 passed marksheet',
                                  'Passport size photos'],
        'application_mode': 'Online application at emrs.tribal.gov.in before '
                            'entrance exam dates'},
    {   'id': 'tn-trans-001',
        'jurisdiction': 'State',
        'state': 'Tamil Nadu',
        'name': 'Vidiyal Payanam - Free Bus Travel Scheme for Women',
        'name_ta': 'விடியல் பயணம் - மகளிர் இலவச பேருந்துப் பயணத் திட்டம்',
        'name_hi': 'विदियाल पयनम - महिलाओं के लिए निःशुल्क बस यात्रा योजना '
                   '(तमिलनाडु)',
        'category': 'family_welfare',
        'department': 'Transport Department, Government of Tamil Nadu',
        'description': 'Revolutionary welfare initiative granting zero-fare '
                       'free bus travel to all women, trans persons, and '
                       'persons with disabilities across all State Transport '
                       'Corporation ordinary town/city buses in Tamil Nadu.',
        'description_ta': 'தமிழ்நாட்டில் உள்ள அனைத்து அரசு சாதாரண கட்டண நகரப் '
                          'பேருந்துகளில் பெண்கள், திருநங்கையர் மற்றும் '
                          'மாற்றுத்திறனாளிகள் முற்றிலும் கட்டணமின்றி இலவசமாக '
                          'பயணிக்கும் திட்டம்.',
        'description_hi': 'तमिलनाडु राज्य के सभी साधारण नगर बसों में महिलाओं, '
                          'ट्रांसजेंडर और दिव्यांगजनों को असीमित निःशुल्क बस '
                          'यात्रा की ऐतिहासिक योजना।',
        'benefits': '100% free travel across all government ordinary town '
                    'buses in Tamil Nadu, saving an average of ₹800 to ₹1,200 '
                    'per month for every working woman.',
        'benefits_ta': 'அனைத்து அரசு சாதாரண நகரப் பேருந்துகளிலும் 100% இலவசப் '
                       'பயணம்; மாதம் ₹1,000 வரை பணச் சேமிப்பு.',
        'benefits_hi': 'साधारण सरकारी बसों में असीमित मुफ्त सफर, जिससे हर '
                       'कामकाजी महिला को ₹1,000 तक की मासिक बचत।',
        'official_url': 'https://www.tn.gov.in/department/30',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'gender': 'All Women, Transgender persons, '
                                           'and Persons with Disabilities '
                                           '(with one accompanying escort for '
                                           'severe disability)',
                                 'geography': 'Within Tamil Nadu State '
                                              'Transport ordinary town service '
                                              'routes'},
        'required_documents': [   'No prior pass required for women; valid ID '
                                  'for transgender or differently-abled '
                                  'certificate'],
        'application_mode': 'Direct boarding in ordinary fare town buses '
                            "(marked with pink front board / 'Vidiyal Payanam' "
                            'board)'},
    {   'id': 'ka-fam-001',
        'jurisdiction': 'State',
        'state': 'Karnataka',
        'name': 'Gruha Lakshmi Scheme (Karnataka)',
        'name_ta': 'கிரஹ லக்ஷ்மி திட்டம் (கர்நாடகா - குடும்பத் தலைவிகளுக்கு '
                   'மாதம் ₹2,000)',
        'name_hi': 'गृह लक्ष्मी योजना (कर्नाटक - महिला मुखिया को ₹2,000 प्रति '
                   'माह)',
        'category': 'family_welfare',
        'department': 'Department of Women & Child Development, Government of '
                      'Karnataka',
        'description': 'Flagship guarantee scheme providing ₹2,000 monthly '
                       'financial assistance directly into the bank accounts '
                       'of woman heads of household holding Antyodaya, BPL, or '
                       'APL ration cards in Karnataka.',
        'description_ta': 'கர்நாடகாவில் உள்ள குடும்பத் தலைவி பெண்களுக்கு மாதம் '
                          '₹2,000 நேரடி வங்கி நிதி உதவி வழங்கும் திட்டம்.',
        'description_hi': 'कर्नाटक सरकार द्वारा बीपीएल/अंत्योदय/एपीएल राशन '
                          'कार्ड धारक परिवारों की महिला मुखिया को प्रति माह '
                          '₹2,000 की वित्तीय सहायता।',
        'benefits': "₹2,000 per month credited directly to the woman head's "
                    'Aadhaar-seeded bank account.',
        'benefits_ta': 'மாதந்தோறும் ₹2,000 வங்கி கணக்கில் நேரடி வரவு.',
        'benefits_hi': 'प्रत्येक माह ₹2,000 सीधे बैंक खाते में हस्तांतरित।',
        'official_url': 'https://sevasindhu.karnataka.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'state_resident': 'Karnataka',
                                 'role': 'Identified woman head of the family '
                                         'in the ration card',
                                 'exclusion': 'Applicant or husband must not '
                                              'be an income tax or GST payer'},
        'required_documents': [   'Aadhaar Card of the woman head and husband',
                                  'Ration Card (APL/BPL/AAY)',
                                  'Aadhaar-linked bank account details',
                                  'Mobile number linked to Aadhaar'],
        'application_mode': 'Online at Seva Sindhu portal or offline at Grama '
                            'One, Karnataka One, or Bangalore One centres'},
    {   'id': 'mh-fam-001',
        'jurisdiction': 'State',
        'state': 'Maharashtra',
        'name': 'Mukhyamantri Majhi Ladki Bahin Yojana (Maharashtra)',
        'name_ta': 'முதலமைச்சர் माझी லட்கி பஹின் திட்டம் (மகாராஷ்டிரா - '
                   'பெண்களுக்கு மாதம் ₹1,500)',
        'name_hi': 'मुख्यमंत्री माझी लाडकी बहिन योजना (महाराष्ट्र)',
        'category': 'family_welfare',
        'department': 'Women and Child Development Department, Government of '
                      'Maharashtra',
        'description': 'Direct financial assistance scheme providing ₹1,500 '
                       'per month to eligible women aged 21 to 65 years in '
                       'Maharashtra to foster independence and health.',
        'description_ta': 'மகாராஷ்டிராவில் உள்ள 21 முதல் 65 வயது வரையிலான '
                          'பெண்களுக்கு மாதம் ₹1,500 நிதியுதவி வழங்கும் '
                          'திட்டம்.',
        'description_hi': 'महाराष्ट्र में 21 से 65 वर्ष आयु वर्ग की पात्र '
                          'महिलाओं के आर्थिक स्वावलंबन हेतु ₹1,500 प्रति माह '
                          'सीधे बैंक खाते में देने वाली योजना।',
        'benefits': '₹1,500 per month credited via DBT directly to eligible '
                    'women.',
        'benefits_ta': 'மாதந்தோறும் ₹1,500 வங்கிக் கணக்கில் நேரடி வரவு.',
        'benefits_hi': 'प्रति माह ₹1,500 की नकद वित्तीय सहायता।',
        'official_url': 'https://ladkibahin.maharashtra.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'state_resident': 'Maharashtra',
                                 'age': '21 to 65 years',
                                 'income': 'Annual family income not exceeding '
                                           '₹2,50,000'},
        'required_documents': [   'Aadhaar Card',
                                  'Domicile / Birth Certificate of Maharashtra',
                                  'Ration Card',
                                  'Income Certificate (under ₹2.5 Lakh)',
                                  'Aadhaar seeded bank account passbook'],
        'application_mode': 'Online via Nari Shakti Doot App / portal or '
                            'offline at Anganwadi / Setu Kendra'},
    {   'id': 'ap-agri-001',
        'jurisdiction': 'State',
        'state': 'Andhra Pradesh',
        'name': 'Annadata Sukhibhava / YSR Rythu Bharosa (Andhra Pradesh)',
        'name_ta': 'அன்னதாதா சுகீபவ / ரைத்து பரோசா திட்டம் (ஆந்திரப் பிரதேசம் '
                   '- விவசாயிகளுக்கு ஆண்டுக்கு ₹20,000)',
        'name_hi': 'अन्नदाता सुखीभव / वाईएसआर रायथु भरोसा (आंध्र प्रदेश)',
        'category': 'agriculture',
        'department': 'Agriculture & Cooperation Department, Government of '
                      'Andhra Pradesh',
        'description': 'Income support initiative for farmer families in '
                       'Andhra Pradesh, providing comprehensive financial '
                       'assistance of up to ₹20,000 per year per farmer '
                       'family.',
        'description_ta': 'ஆந்திர மாநிலத்தில் விவசாய குடும்பங்களுக்கு '
                          'ஆண்டுதோறும் ₹20,000 வரை நிதி உதவி வழங்கும் விவசாய '
                          'நலத்திட்டம்.',
        'description_hi': 'आंध्र प्रदेश के किसान परिवारों को कृषि लागत हेतु '
                          'प्रति वर्ष ₹20,000 तक की वित्तीय सहायता प्रदान करने '
                          'वाली योजना।',
        'benefits': 'Direct income support paid in seasonal installments for '
                    'seed, fertilizer, and crop cultivation expenses.',
        'benefits_ta': 'பயிர் சாகுபடிக்காக ஆண்டுதோறும் ₹20,000 வரை நேரடி வங்கி '
                       'உதவி.',
        'benefits_hi': 'प्रत्यक्ष बैंक अंतरण के माध्यम से ₹20,000 तक का '
                       'वार्षिक कृषि अनुदान।',
        'official_url': 'https://ysrrythubharosa.ap.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'state_resident': 'Andhra Pradesh',
                                 'occupation': [   'Farmer',
                                                   'Landowner',
                                                   'Tenant Farmer',
                                                   'ROFR Cultivator']},
        'required_documents': [   'Aadhaar Card',
                                  'Pattadar Passbook / 1-B Record',
                                  'Crop Cultivator Rights Card (CCRC) for '
                                  'tenant farmers',
                                  'Bank passbook details'],
        'application_mode': 'Through local Rythu Bharosa Kendras (RBKs) / '
                            'Village Secretariats'},
    {   'id': 'up-fam-001',
        'jurisdiction': 'State',
        'state': 'Uttar Pradesh',
        'name': 'Mukhyamantri Kanya Sumangala Yojana (Uttar Pradesh)',
        'name_ta': 'முதலமைச்சர் கன்யா சுமங்கலா திட்டம் (உத்தரப் பிரதேசம் - '
                   'பெண் குழந்தைகளுக்கு ₹25,000)',
        'name_hi': 'मुख्यमंत्री कन्या सुमंगला योजना (उत्तर प्रदेश)',
        'category': 'family_welfare',
        'department': 'Women and Child Development Department, Government of '
                      'Uttar Pradesh',
        'description': 'Conditional cash transfer scheme in Uttar Pradesh '
                       'providing up to ₹25,000 in six milestones from birth '
                       'to higher education graduation for the girl child.',
        'description_ta': 'பெண் குழந்தைகளின் பிறப்பு முதல் கல்லூரி படிப்பு வரை '
                          'ஆறு கட்டங்களாக ₹25,000 வரை வழங்கும் திட்டம்.',
        'description_hi': 'उत्तर प्रदेश में बालिकाओं को जन्म से लेकर स्नातक तक '
                          'की शिक्षा हेतु 6 चरणों में कुल ₹25,000 की वित्तीय '
                          'सहायता।',
        'benefits': 'Total ₹25,000 financial assistance delivered in 6 stages '
                    '(Birth, Vaccination, Class 1, Class 6, Class 9, and '
                    'Degree admission).',
        'benefits_ta': 'பெண் குழந்தையின் படிப்பு மற்றும் பாதுகாப்பிற்கு '
                       '₹25,000 நேரடி உதவித்தொகை.',
        'benefits_hi': 'बालिका के जन्म से लेकर स्नातक तक ₹25,000 की चरणबद्ध '
                       'वित्तीय मदद।',
        'official_url': 'https://mksy.up.gov.in/',
        'last_verified': '2026-03-01',
        'eligibility_rules': {   'state_resident': 'Uttar Pradesh resident for '
                                                   'at least 5 years',
                                 'income': 'Annual family income not exceeding '
                                           '₹3,00,000',
                                 'limit': 'Maximum two girl children per '
                                          'family'},
        'required_documents': [   'Aadhaar Card of girl child and parents',
                                  'Birth Certificate of girl child',
                                  'Income certificate and Domicile Certificate',
                                  'School / College admission certificate',
                                  'Bank account passbook'],
        'application_mode': 'Online submission on mksy.up.gov.in or Block '
                            'Development Office'}]
