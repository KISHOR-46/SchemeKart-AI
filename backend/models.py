"""
SQLAlchemy Models and database seeder for SchemeKart AI.
"""

from datetime import datetime
import json
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer
from sqlalchemy.orm import relationship
from database import Base, engine, SessionLocal
from schemes_db import VERIFIED_SCHEMES

class SchemeModel(Base):
    __tablename__ = "schemes"

    id = Column(String(64), primary_key=True, index=True)
    jurisdiction = Column(String(32), index=True)
    state = Column(String(64), index=True)
    name = Column(String(255), nullable=False)
    name_ta = Column(String(255), nullable=True)
    name_hi = Column(String(255), nullable=True)
    category = Column(String(64), index=True)
    department = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    description_ta = Column(Text, nullable=True)
    description_hi = Column(Text, nullable=True)
    benefits = Column(Text, nullable=True)
    benefits_ta = Column(Text, nullable=True)
    benefits_hi = Column(Text, nullable=True)
    official_url = Column(String(512), nullable=False)
    last_verified = Column(String(32), nullable=True)
    application_mode = Column(String(64), nullable=True)
    required_documents_json = Column(Text, nullable=True)

    def to_dict(self):
        docs = []
        if self.required_documents_json:
            try:
                docs = json.loads(self.required_documents_json)
            except Exception:
                docs = []
        return {
            "id": self.id,
            "jurisdiction": self.jurisdiction,
            "state": self.state,
            "name": self.name,
            "name_ta": self.name_ta or self.name,
            "name_hi": self.name_hi or self.name,
            "category": self.category,
            "department": self.department,
            "description": self.description,
            "description_ta": self.description_ta,
            "description_hi": self.description_hi,
            "benefits": self.benefits,
            "benefits_ta": self.benefits_ta,
            "benefits_hi": self.benefits_hi,
            "official_url": self.official_url,
            "last_verified": self.last_verified,
            "application_mode": self.application_mode,
            "required_documents": docs,
        }

class CitizenProfileModel(Base):
    __tablename__ = "citizen_profiles"

    citizen_id = Column(String(64), primary_key=True, index=True)
    full_name = Column(String(128), nullable=False, default="")
    guardian_name = Column(String(128), nullable=True, default="")
    mobile = Column(String(32), nullable=True, default="")
    email = Column(String(128), nullable=True, default="")
    gender = Column(String(32), nullable=True, default="")
    age = Column(String(16), nullable=True, default="")
    state = Column(String(64), nullable=True, default="Tamil Nadu")
    district = Column(String(64), nullable=True, default="Thanjavur")
    address = Column(Text, nullable=True, default="")
    pincode = Column(String(16), nullable=True, default="")
    residence = Column(String(32), nullable=True, default="Rural")
    category = Column(String(32), nullable=True, default="MBC")
    occupation = Column(String(64), nullable=True, default="Farmer")
    annual_income = Column(String(64), nullable=True, default="< 1 Lakh")
    ration_card_number = Column(String(64), nullable=True, default="")
    ration_card_type = Column(String(64), nullable=True, default="PHH (Priority Household)")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    proofs = relationship("UploadedProofModel", back_populates="profile", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "citizenId": self.citizen_id,
            "fullName": self.full_name,
            "guardianName": self.guardian_name,
            "mobile": self.mobile,
            "email": self.email,
            "gender": self.gender,
            "age": self.age,
            "state": self.state,
            "district": self.district,
            "address": self.address,
            "pincode": self.pincode,
            "residence": self.residence,
            "category": self.category,
            "occupation": self.occupation,
            "annualIncome": self.annual_income,
            "rationCardNumber": self.ration_card_number,
            "rationCardType": self.ration_card_type,
            "updatedAt": self.updated_at.isoformat() if self.updated_at else None,
        }

class UploadedProofModel(Base):
    __tablename__ = "uploaded_proofs"

    id = Column(String(64), primary_key=True, index=True)
    citizen_id = Column(String(64), ForeignKey("citizen_profiles.citizen_id"), index=True)
    doc_type = Column(String(128), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_size = Column(String(64), nullable=False)
    uploaded_at = Column(String(64), nullable=False)
    file_data = Column(Text, nullable=True) # Data URL or base64 preview

    profile = relationship("CitizenProfileModel", back_populates="proofs")

    def to_dict(self):
        return {
            "id": self.id,
            "citizenId": self.citizen_id,
            "docType": self.doc_type,
            "fileName": self.file_name,
            "fileSize": self.file_size,
            "uploadedAt": self.uploaded_at,
            "fileData": self.file_data,
        }

class VerificationCodeModel(Base):
    __tablename__ = "verification_codes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(128), index=True, nullable=False)
    code = Column(String(8), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=False)
    is_used = Column(Integer, default=0)

    def to_dict(self):
        return {
            "id": self.id,
            "email": self.email,
            "code": self.code,
            "createdAt": self.created_at.isoformat(),
            "expiresAt": self.expires_at.isoformat(),
            "isUsed": bool(self.is_used)
        }

def init_db():
    """Create all tables and seed 32 verified schemes and default citizen profile if needed."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Seed schemes if empty
        scheme_count = db.query(SchemeModel).count()
        if scheme_count == 0:
            print(f"Seeding {len(VERIFIED_SCHEMES)} verified schemes into database...")
            for s in VERIFIED_SCHEMES:
                model = SchemeModel(
                    id=s["id"],
                    jurisdiction=s.get("jurisdiction", "Central"),
                    state=s.get("state", "All India"),
                    name=s.get("name", ""),
                    name_ta=s.get("name_ta", ""),
                    name_hi=s.get("name_hi", ""),
                    category=s.get("category", ""),
                    department=s.get("department", ""),
                    description=s.get("description", ""),
                    description_ta=s.get("description_ta", ""),
                    description_hi=s.get("description_hi", ""),
                    benefits=s.get("benefits", ""),
                    benefits_ta=s.get("benefits_ta", ""),
                    benefits_hi=s.get("benefits_hi", ""),
                    official_url=s.get("official_url", ""),
                    last_verified=s.get("last_verified", "October 2026"),
                    application_mode=s.get("application_mode", "Online"),
                    required_documents_json=json.dumps(s.get("required_documents", []))
                )
                db.add(model)
            db.commit()
            print("Schemes database seeded successfully.")

        # Seed initial default profile if none exists
        default_profile = db.query(CitizenProfileModel).filter(CitizenProfileModel.citizen_id == "SK-TN-84920").first()
        if not default_profile:
            profile = CitizenProfileModel(
                citizen_id="SK-TN-84920",
                full_name="Ramasamy M",
                guardian_name="Muthusamy K",
                mobile="9876543210",
                email="ramasamy.farmer@gmail.com",
                gender="Male",
                age="46",
                state="Tamil Nadu",
                district="Thanjavur",
                address="14/2, Melavalavu Street, Kumbakonam Road",
                pincode="613001",
                residence="Rural",
                category="MBC",
                occupation="Farmer",
                annual_income="< 1 Lakh",
                ration_card_number="330198274615",
                ration_card_type="PHH (Priority Household)"
            )
            db.add(profile)
            
            # Seed sample verified proofs
            proofs_sample = [
                UploadedProofModel(
                    id="proof-1",
                    citizen_id="SK-TN-84920",
                    doc_type="Aadhaar Card",
                    file_name="aadhaar_card_ramasamy.pdf",
                    file_size="1.2 MB",
                    uploaded_at="15 Oct 2026"
                ),
                UploadedProofModel(
                    id="proof-2",
                    citizen_id="SK-TN-84920",
                    doc_type="Income Certificate",
                    file_name="revenue_income_cert_2026.pdf",
                    file_size="840 KB",
                    uploaded_at="22 Oct 2026"
                ),
                UploadedProofModel(
                    id="proof-3",
                    citizen_id="SK-TN-84920",
                    doc_type="Ration / Smart Card",
                    file_name="smart_ration_card.jpg",
                    file_size="620 KB",
                    uploaded_at="24 Oct 2026"
                ),
                UploadedProofModel(
                    id="proof-4",
                    citizen_id="SK-TN-84920",
                    doc_type="Land Patta / Chitta",
                    file_name="patta_chitta_survey_412.pdf",
                    file_size="2.1 MB",
                    uploaded_at="02 Nov 2026"
                ),
            ]
            for p in proofs_sample:
                db.add(p)
            db.commit()
            print("Default citizen profile and proofs seeded successfully.")
    except Exception as e:
        db.rollback()
        print("Database initialization error:", e)
    finally:
        db.close()
