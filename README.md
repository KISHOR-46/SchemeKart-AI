# SchemeSaathi AI (தமிழ்நாடு அரசுத் திட்டங்கள்)
**Domain:** Multi-Agent Artificial Intelligence | Government Scheme Discovery and Application Assistance  
**Initial Scope:** Tamil Nadu Government Welfare Schemes

---

## 1. Overview
**SchemeSaathi AI** is a citizen-first welfare discovery platform designed to help citizens explore and identify verified government schemes simply by explaining what they need using natural text or speech (English and தமிழ்).

Citizens never need to know the official name or government abbreviation of a scheme. An autonomous multi-agent pipeline extracts requirements, initiates conversational clarification when details are missing, audits criteria against actual verified rules, and delivers step-by-step guidance to official state government portals.

---

## 2. Multi-Agent Architecture

The architecture coordinates 5 specialized agents via `MultiAgentOrchestrator`:

1. **Need Understanding Agent (`NeedUnderstandingAgent`):**
   - Ingests natural-language text or transcribed voice queries.
   - Categorizes user goals (Higher Education, Agriculture, MSME Business, Family Welfare, Healthcare, Housing).
   - Detects missing parameters and issues targeted follow-up questions when requirements are broad.

2. **Scheme Discovery Agent (`SchemeDiscoveryAgent`):**
   - Queries the verified Tamil Nadu scheme database.
   - Computes weighted relevance scores matching citizen requirements and demographic parameters.
   - Strictly references authentic, verified scheme entries.

3. **Eligibility Agent (`EligibilityAgent`):**
   - Deterministically verifies rules (gender, schooling, income ceiling, state residency).
   - Outputs status: `Eligible`, `Potentially Eligible`, `Not Eligible`, or `Insufficient Information`.
   - Explains the specific satisfied and missing conditions.

4. **Scheme Explanation Agent (`SchemeExplanationAgent`):**
   - Summarizes entitlements, financial grant amounts, terms, and deadlines in accessible language.
   - Provides verified department attribution and official source links.

5. **Application Guidance Agent (`ApplicationGuidanceAgent`):**
   - Outlines documentation checklists (Aadhaar, community certificate, bank passbook, bonafide certificates).
   - Details official application channels (e.g., College Nodal Officers, Uzhavan App, DIC portals, E-Seva).
   - Issues security notices cautioning citizens against sharing passwords or OTPs on unverified sites.

---

## 3. Verified Tamil Nadu Scheme Database (Included)

All included schemes have official department sources and verification records:
- **Pudhumai Penn Scheme:** ₹1,000/month higher education grant for female students from TN Govt schools.
- **Tamil Pudhalvan Scheme:** ₹1,000/month higher education grant for male students from TN Govt schools.
- **Kalaignarin All Village Integrated Agriculture Development Programme (KAVIADP):** Subsidized micro-irrigation, seeds, soil testing.
- **Unemployed Youth Employment Generation Programme (UYEGP):** MSME loan with 25% government subsidy.
- **New Entrepreneur-cum-Enterprise Development Scheme (NEEDS):** First-generation entrepreneurs capital subsidy up to ₹75 Lakhs.
- **Kalaignar Magalir Urimai Thittam (KMUT):** ₹1,000/month basic income grant for eligible women heads of households.
- **Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS):** Up to ₹5 Lakhs cashless medical coverage.
- **Kalaignar Kanavu Illam Scheme:** Financial assistance for rural concrete housing.

---

## 4. Technology Stack

- **Frontend:**
  - Next.js (App Router, React 19)
  - TypeScript
  - Tailwind CSS
  - Lucide Icons
  - Web Speech API integration with graceful fallbacks
- **Backend:**
  - Python 3
  - FastAPI
  - Uvicorn
  - Pydantic v2
- **Orchestration:**
  - Modular Multi-Agent Pipeline (`agents.py`)

---

## 5. How to Run the Project

### Prerequisites
- Node.js (v18+ or v20+)
- Python (v3.10+)

### Step 1: Start the Backend Service
Open a terminal in the project root:
```bash
cd backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
The FastAPI backend will run at `http://127.0.0.1:8000`. You can inspect the interactive OpenAPI documentation at `http://127.0.0.1:8000/docs`.

### Step 2: Start the Frontend Application
Open a second terminal in the project root:
```bash
cd frontend
npm run dev
```
The Next.js web application will start at `http://localhost:3000`.

---

## 6. Functional Verification & Scope

### Implemented & Functional:
- [x] Responsive homepage header, navigation, and language toggle (English / தமிழ்).
- [x] Conversational multiline requirement input with clear button and live speech recognition.
- [x] Clickable example prompts in both languages.
- [x] Multi-agent processing indicator showing live agent progression.
- [x] Need understanding & follow-up clarification questions for ambiguous queries.
- [x] Accurate scheme discovery, eligibility assessment, benefit breakdowns, document checklists, and official portal links.
- [x] Clean architecture separating backend agents (`backend/agents.py`) and verified data (`backend/schemes_db.py`).

### Planned Future Extensions:
- Multi-state scheme expansion beyond Tamil Nadu.
- User account authentication & saved application tracking dashboard.
- Direct DigiLocker document pre-verification integration.
