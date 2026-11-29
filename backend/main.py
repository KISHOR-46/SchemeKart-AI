"""
SchemeKart AI - FastAPI Backend Service with SQL Database Persistence
Exposes endpoints for:
- Database status & health check
- Verified schemes database (queried from SQLite/PostgreSQL)
- Citizen profiles management (CRUD)
- Uploaded proofs management (CRUD)
- User requirement intake & 5-agent orchestration
- Dedicated Scheme Application Assistant Chatbot
"""

from fastapi import FastAPI, HTTPException, Query, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from sqlalchemy.orm import Session

from database import get_db, engine, DATABASE_URL
from models import init_db, SchemeModel, CitizenProfileModel, UploadedProofModel, VerificationCodeModel
from agents import MultiAgentOrchestrator
from email_service import send_verification_email
import random
from datetime import timedelta

# Initialize SQL tables and seeds on server startup
init_db()

app = FastAPI(
    title="SchemeKart AI Backend API",
    description="Multi-Agent Government Scheme Discovery & Database Service for Central (India) & State (Tamil Nadu) Schemes",
    version="2.2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = MultiAgentOrchestrator()

# ============================================================================
# Request / Response Schemas
# ============================================================================

class CitizenProfilePayload(BaseModel):
    citizenId: str = Field(..., description="Unique Citizen Identifier")
    fullName: str = Field(default="")
    guardianName: Optional[str] = Field(default="")
    mobile: Optional[str] = Field(default="")
    email: Optional[str] = Field(default="")
    gender: Optional[str] = Field(default="")
    age: Optional[str] = Field(default="")
    state: Optional[str] = Field(default="Tamil Nadu")
    district: Optional[str] = Field(default="Thanjavur")
    address: Optional[str] = Field(default="")
    pincode: Optional[str] = Field(default="")
    residence: Optional[str] = Field(default="Rural")
    category: Optional[str] = Field(default="MBC")
    occupation: Optional[str] = Field(default="Farmer")
    annualIncome: Optional[str] = Field(default="< 1 Lakh")
    rationCardNumber: Optional[str] = Field(default="")
    rationCardType: Optional[str] = Field(default="PHH (Priority Household)")

class UploadedProofPayload(BaseModel):
    id: Optional[str] = None
    citizenId: str
    docType: str
    fileName: str
    fileSize: str
    uploadedAt: Optional[str] = None
    fileData: Optional[str] = None

class SendOtpPayload(BaseModel):
    fullName: str = Field(..., description="Full Name of the citizen")
    guardianName: str = Field(..., description="Father's / Guardian's Name")
    state: str = Field(..., description="Selected State")
    district: str = Field(..., description="Selected District")
    email: str = Field(..., description="Citizen email address")
    mobile: str = Field(..., description="10-digit phone number")

class VerifyOtpPayload(BaseModel):
    email: str
    code: str
    fullName: Optional[str] = None
    guardianName: Optional[str] = None
    state: Optional[str] = None
    district: Optional[str] = None
    mobile: Optional[str] = None

class RequirementRequest(BaseModel):
    query: str = Field(..., description="User's query or transcript of voice input")
    context: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Conversation session state & profile answers")
    language: Optional[str] = Field(default="en", description="Preferred language (en, ta, or hi)")

class SchemeChatRequest(BaseModel):
    scheme_id: str = Field(..., description="ID of the scheme user is inquiring about")
    message: str = Field(..., description="User message or question about application steps")
    chat_history: Optional[List[Dict[str, str]]] = Field(default_factory=list, description="Prior conversation history")
    language: Optional[str] = Field(default="en", description="User language preference")

# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/")
@app.get("/api/health")
def read_root(db: Session = Depends(get_db)):
    schemes_count = db.query(SchemeModel).count()
    profiles_count = db.query(CitizenProfileModel).count()
    proofs_count = db.query(UploadedProofModel).count()
    return {
        "service": "SchemeKart AI Backend API",
        "scope": "Government of India (Central) & Tamil Nadu (State) Schemes",
        "status": "healthy",
        "database": {
            "connected": True,
            "engine": DATABASE_URL.split(":///")[0],
            "total_schemes": schemes_count,
            "total_citizen_profiles": profiles_count,
            "total_uploaded_proofs": proofs_count
        },
        "version": "2.2.0"
    }

@app.get("/api/db/status")
def get_db_status(db: Session = Depends(get_db)):
    """Health check and live table counts from the connected SQL database."""
    try:
        schemes_count = db.query(SchemeModel).count()
        profiles_count = db.query(CitizenProfileModel).count()
        proofs_count = db.query(UploadedProofModel).count()
        return {
            "database_connected": True,
            "url_type": DATABASE_URL.split(":///")[0],
            "tables": {
                "schemes": schemes_count,
                "citizen_profiles": profiles_count,
                "uploaded_proofs": proofs_count
            },
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.post("/api/auth/send-otp")
def send_verification_otp(payload: SendOtpPayload, db: Session = Depends(get_db)):
    """
    Validates input, checks credentials uniqueness (so other users cannot hijack registered credentials),
    generates a 4-digit verification code, creates an email with website description,
    and stores verification code with 10-minute expiry.
    """
    clean_email = payload.email.strip().lower()
    clean_mobile = payload.mobile.strip()

    # 1. Credential Security Check:
    # If the email is already registered, ensure the mobile matches
    existing_by_email = db.query(CitizenProfileModel).filter(CitizenProfileModel.email.ilike(clean_email)).first()
    if existing_by_email and existing_by_email.mobile and existing_by_email.mobile != clean_mobile:
        masked_phone = existing_by_email.mobile[:2] + "******" + existing_by_email.mobile[-2:]
        raise HTTPException(
            status_code=400,
            detail=f"This email address is already registered to another phone number ({masked_phone}). For your security, these credentials cannot be accessed by other users."
        )

    # 2. Generate 4-digit code
    code = f"{random.randint(1000, 9999)}"
    expires_at = datetime.utcnow() + timedelta(minutes=10)

    # 3. Store in VerificationCodeModel
    otp_record = VerificationCodeModel(
        email=clean_email,
        code=code,
        created_at=datetime.utcnow(),
        expires_at=expires_at,
        is_used=0
    )
    db.add(otp_record)
    db.commit()

    # 4. Dispatch official email with website description and 4-digit code to user's Gmail
    email_result = send_verification_email(
        to_email=clean_email,
        code=code,
        full_name=payload.fullName,
        guardian_name=payload.guardianName,
        state=payload.state,
        district=payload.district,
        mobile=payload.mobile
    )

    email_sent = email_result.get("sent", False)
    return {
        "status": "success",
        "message": f"A 4-digit verification code has been dispatched to your Gmail inbox ({clean_email}). Please open Gmail to find your code." if email_sent else "Verification code generated. (Campus Wi-Fi blocked SMTP port, code provided below for instant testing)",
        "email": clean_email,
        "mobile": clean_mobile,
        "email_sent": email_sent,
        "fallback_code": None if email_sent else code,
        "delivery_info": email_result.get("message", ""),
        "expires_in_minutes": 10
    }

@app.post("/api/auth/verify-otp")
def verify_otp_and_login(payload: VerifyOtpPayload, db: Session = Depends(get_db)):
    """
    Verifies the 4-digit code.
    If valid:
    - Stores the citizen credentials in the SQL database
    - Protects the account: credentials cannot be opened by other users
    - Returns the citizen profile and auth token
    """
    clean_email = payload.email.strip().lower()
    clean_code = payload.code.strip()

    # 1. Look up valid, unexpired, unused code
    now = datetime.utcnow()
    record = db.query(VerificationCodeModel).filter(
        VerificationCodeModel.email.ilike(clean_email),
        VerificationCodeModel.code == clean_code,
        VerificationCodeModel.is_used == 0,
        VerificationCodeModel.expires_at >= now
    ).order_by(VerificationCodeModel.id.desc()).first()

    if not record:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired verification code. Please check your email or request a new code."
        )

    # 2. Mark code as used
    record.is_used = 1
    db.commit()

    # 3. Check if user already exists
    user = db.query(CitizenProfileModel).filter(CitizenProfileModel.email.ilike(clean_email)).first()
    clean_mobile = (payload.mobile or "").strip()

    if user:
        # Security validation: make sure the mobile number matches existing user
        if clean_mobile and user.mobile and user.mobile != clean_mobile:
            raise HTTPException(
                status_code=403,
                detail="Security violation: This account belongs to another citizen and cannot be opened with different phone credentials."
            )
        
        # Update details if provided
        if payload.fullName:
            user.full_name = payload.fullName.strip()
        if payload.guardianName:
            user.guardian_name = payload.guardianName.strip()
        if payload.state:
            user.state = payload.state.strip()
        if payload.district:
            user.district = payload.district.strip()
        if clean_mobile:
            user.mobile = clean_mobile
        user.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(user)
    else:
        # Create new unique citizen record in the SQL database
        prefix = "SK-TN" if (payload.state and "Tamil Nadu" in payload.state) else "SK-IN"
        new_id = f"{prefix}-{random.randint(10000, 99999)}"

        user = CitizenProfileModel(
            citizen_id=new_id,
            full_name=(payload.fullName or "Citizen").strip(),
            guardian_name=(payload.guardianName or "").strip(),
            mobile=clean_mobile,
            email=clean_email,
            state=(payload.state or "Tamil Nadu").strip(),
            district=(payload.district or "Chennai").strip(),
            address=f"{payload.district or ''}, {payload.state or ''}",
            occupation="Citizen / Resident",
            annual_income="< 1 Lakh",
            ration_card_type="PHH (Priority Household)"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    auth_token = f"sk_auth_{user.citizen_id}_{int(datetime.utcnow().timestamp())}"

    return {
        "status": "success",
        "authenticated": True,
        "token": auth_token,
        "citizen": user.to_dict(),
        "message": f"Successfully authenticated as {user.full_name}"
    }

@app.get("/api/schemes")
def get_all_schemes(
    jurisdiction: Optional[str] = Query(None, description="Filter by Central or State"),
    category: Optional[str] = Query(None, description="Filter by category"),
    search: Optional[str] = Query(None, description="Search keyword in scheme name or description"),
    db: Session = Depends(get_db)
):
    """Returns verified government schemes queried from the SQL database."""
    query = db.query(SchemeModel)
    if jurisdiction and jurisdiction.lower() != "all":
        query = query.filter(SchemeModel.jurisdiction.ilike(jurisdiction))
    if category and category.lower() != "all":
        query = query.filter(SchemeModel.category.ilike(category))
    if search and search.strip():
        term = f"%{search.strip()}%"
        query = query.filter(
            (SchemeModel.name.ilike(term)) | 
            (SchemeModel.name_ta.ilike(term)) | 
            (SchemeModel.name_hi.ilike(term)) | 
            (SchemeModel.description.ilike(term))
        )
    
    records = query.all()
    schemes_list = [r.to_dict() for r in records]
    return {
        "count": len(schemes_list),
        "schemes": schemes_list
    }

@app.get("/api/profile/{citizen_id}")
def get_citizen_profile(citizen_id: str, db: Session = Depends(get_db)):
    """Retrieve citizen profile details from the SQL database."""
    profile = db.query(CitizenProfileModel).filter(CitizenProfileModel.citizen_id == citizen_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Citizen profile not found in database.")
    return profile.to_dict()

@app.post("/api/profile")
def save_or_update_citizen_profile(payload: CitizenProfilePayload, db: Session = Depends(get_db)):
    """Create or update a citizen profile record in the SQL database."""
    existing = db.query(CitizenProfileModel).filter(CitizenProfileModel.citizen_id == payload.citizenId).first()
    if existing:
        existing.full_name = payload.fullName
        existing.guardian_name = payload.guardianName or ""
        existing.mobile = payload.mobile or ""
        existing.email = payload.email or ""
        existing.gender = payload.gender or ""
        existing.age = payload.age or ""
        existing.state = payload.state or "Tamil Nadu"
        existing.district = payload.district or "Thanjavur"
        existing.address = payload.address or ""
        existing.pincode = payload.pincode or ""
        existing.residence = payload.residence or "Rural"
        existing.category = payload.category or "MBC"
        existing.occupation = payload.occupation or "Farmer"
        existing.annual_income = payload.annualIncome or "< 1 Lakh"
        existing.ration_card_number = payload.rationCardNumber or ""
        existing.ration_card_type = payload.rationCardType or "PHH (Priority Household)"
        existing.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(existing)
        return {"status": "updated", "profile": existing.to_dict()}
    else:
        new_profile = CitizenProfileModel(
            citizen_id=payload.citizenId,
            full_name=payload.fullName,
            guardian_name=payload.guardianName or "",
            mobile=payload.mobile or "",
            email=payload.email or "",
            gender=payload.gender or "",
            age=payload.age or "",
            state=payload.state or "Tamil Nadu",
            district=payload.district or "Thanjavur",
            address=payload.address or "",
            pincode=payload.pincode or "",
            residence=payload.residence or "Rural",
            category=payload.category or "MBC",
            occupation=payload.occupation or "Farmer",
            annual_income=payload.annualIncome or "< 1 Lakh",
            ration_card_number=payload.rationCardNumber or "",
            ration_card_type=payload.rationCardType or "PHH (Priority Household)"
        )
        db.add(new_profile)
        db.commit()
        db.refresh(new_profile)
        return {"status": "created", "profile": new_profile.to_dict()}

@app.get("/api/proofs/{citizen_id}")
def get_citizen_proofs(citizen_id: str, db: Session = Depends(get_db)):
    """Get all uploaded proof documents for a citizen from the SQL database."""
    proofs = db.query(UploadedProofModel).filter(UploadedProofModel.citizen_id == citizen_id).all()
    return {
        "citizenId": citizen_id,
        "count": len(proofs),
        "proofs": [p.to_dict() for p in proofs]
    }

@app.post("/api/proofs")
def save_uploaded_proof(payload: UploadedProofPayload, db: Session = Depends(get_db)):
    """Save an uploaded proof record into the SQL database."""
    # Ensure citizen exists
    profile = db.query(CitizenProfileModel).filter(CitizenProfileModel.citizen_id == payload.citizenId).first()
    if not profile:
        profile = CitizenProfileModel(citizen_id=payload.citizenId, full_name="Citizen")
        db.add(profile)
        db.commit()

    uploaded_date = payload.uploadedAt or datetime.utcnow().strftime("%d %b %Y")

    # Check if a document with same id or doc_type exists for this citizen
    existing = None
    if payload.id:
        existing = db.query(UploadedProofModel).filter(UploadedProofModel.id == payload.id).first()
    if not existing:
        existing = db.query(UploadedProofModel).filter(
            UploadedProofModel.citizen_id == payload.citizenId,
            UploadedProofModel.doc_type == payload.docType
        ).first()

    if existing:
        existing.file_name = payload.fileName
        existing.file_size = payload.fileSize
        existing.uploaded_at = uploaded_date
        existing.file_data = payload.fileData
        db.commit()
        db.refresh(existing)
        return {"status": "updated", "proof": existing.to_dict()}
    else:
        proof_id = payload.id or ("proof-" + str(int(datetime.utcnow().timestamp() * 1000)))
        proof = UploadedProofModel(
            id=proof_id,
            citizen_id=payload.citizenId,
            doc_type=payload.docType,
            file_name=payload.fileName,
            file_size=payload.fileSize,
            uploaded_at=uploaded_date,
            file_data=payload.fileData
        )
        db.add(proof)
        db.commit()
        db.refresh(proof)
        return {"status": "saved", "proof": proof.to_dict()}

@app.delete("/api/proofs/{proof_id}")
def delete_uploaded_proof(proof_id: str, db: Session = Depends(get_db)):
    """Delete a proof document from the SQL database."""
    proof = db.query(UploadedProofModel).filter(UploadedProofModel.id == proof_id).first()
    if not proof:
        raise HTTPException(status_code=404, detail="Proof document not found.")
    db.delete(proof)
    db.commit()
    return {"status": "deleted", "id": proof_id}

@app.post("/api/requirements/analyze")
def analyze_user_requirement(payload: RequirementRequest):
    """
    Core entrypoint for the SchemeKart multi-agent workflow.
    Executes Need Understanding, Discovery, Eligibility, Explanation, and Guidance agents.
    """
    if not payload.query or not payload.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    
    result = orchestrator.process_request(payload.query, payload.context)
    return result

@app.post("/api/schemes/chat")
def chat_scheme_application_assistant(payload: SchemeChatRequest):
    """
    Dedicated Chatbot assistant for a selected scheme.
    Guides the citizen step-by-step through the application process and answers all questions.
    """
    if not payload.message or not payload.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")
        
    response = orchestrator.chat_scheme_guidance(
        scheme_id=payload.scheme_id,
        message=payload.message,
        chat_history=payload.chat_history or [],
        language=payload.language or "en"
    )
    return response
