# -*- coding: utf-8 -*-
"""
Merges existing and expanded Central & State schemes,
updates backend/schemes_db.py, frontend/src/data/schemes.ts,
and syncs into the SQLite database schemekart.db.
"""

import json
import pprint
from pathlib import Path
import schemes_db
import expand_schemes
from database import SessionLocal, engine, Base
from models import SchemeModel

# 1. Merge & Deduplicate
combined_schemes = []
seen_ids = set()

for s in schemes_db.VERIFIED_SCHEMES:
    if s["id"] not in seen_ids:
        seen_ids.add(s["id"])
        combined_schemes.append(s)

for s in expand_schemes.NEW_ALL_INDIA_SCHEMES:
    if s["id"] not in seen_ids:
        seen_ids.add(s["id"])
        combined_schemes.append(s)

print(f"Total Combined Verified Schemes across India: {len(combined_schemes)}")

# 2. Update SQLite Database
Base.metadata.create_all(bind=engine)
db = SessionLocal()

try:
    for s in combined_schemes:
        existing = db.query(SchemeModel).filter(SchemeModel.id == s["id"]).first()
        if existing:
            existing.jurisdiction = s.get("jurisdiction", "Central")
            existing.state = s.get("state", "All India")
            existing.name = s.get("name", "")
            existing.name_ta = s.get("name_ta", "")
            existing.name_hi = s.get("name_hi", "")
            existing.category = s.get("category", "")
            existing.department = s.get("department", "")
            existing.description = s.get("description", "")
            existing.description_ta = s.get("description_ta", "")
            existing.description_hi = s.get("description_hi", "")
            existing.benefits = s.get("benefits", "")
            existing.benefits_ta = s.get("benefits_ta", "")
            existing.benefits_hi = s.get("benefits_hi", "")
            existing.official_url = s.get("official_url", "")
            existing.last_verified = s.get("last_verified", "2026-03-01")
            existing.application_mode = s.get("application_mode", "Online")
            existing.required_documents_json = json.dumps(s.get("required_documents", []))
        else:
            new_model = SchemeModel(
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
                last_verified=s.get("last_verified", "2026-03-01"),
                application_mode=s.get("application_mode", "Online"),
                required_documents_json=json.dumps(s.get("required_documents", []))
            )
            db.add(new_model)
    db.commit()
    total_in_db = db.query(SchemeModel).count()
    print(f"Successfully synced {total_in_db} schemes into schemekart.db SQLite database!")
except Exception as e:
    db.rollback()
    print("Error syncing DB:", e)
finally:
    db.close()

# 3. Write Updated backend/schemes_db.py
schemes_db_content = '''"""
Verified Government Schemes Database:
Contains verified Central (Government of India / All India) and State (Tamil Nadu, Karnataka, Maharashtra, AP, UP) schemes.
Supports English, Tamil (தமிழ்), and Hindi (हिन्दी).
Adheres strictly to official department sources, verified dates, and authentic criteria.
"""

from typing import List, Dict, Any

VERIFIED_SCHEMES: List[Dict[str, Any]] = ''' + pprint.pformat(combined_schemes, indent=4, sort_dicts=False) + "\n"

Path("schemes_db.py").write_text(schemes_db_content, encoding="utf-8")
print("Updated backend/schemes_db.py successfully.")

# 4. Write Updated frontend/src/data/schemes.ts
frontend_schemes = []
for s in combined_schemes:
    frontend_schemes.append({
        "id": s["id"],
        "jurisdiction": s["jurisdiction"],
        "state": s["state"],
        "name": s["name"],
        "name_ta": s.get("name_ta", ""),
        "name_hi": s.get("name_hi", ""),
        "category": s.get("category", "all"),
        "department": s.get("department", ""),
        "description": s.get("description", ""),
        "description_ta": s.get("description_ta", ""),
        "description_hi": s.get("description_hi", ""),
        "benefits": s.get("benefits", ""),
        "benefits_ta": s.get("benefits_ta", ""),
        "benefits_hi": s.get("benefits_hi", ""),
        "official_url": s.get("official_url", ""),
        "last_verified": s.get("last_verified", "2026-03-01"),
        "required_documents": s.get("required_documents", []),
        "application_mode": s.get("application_mode", "Online"),
    })

ts_header = """export interface Scheme {
  id: string;
  jurisdiction: "Central" | "State";
  state: string;
  name: string;
  name_ta: string;
  name_hi: string;
  category: string;
  department: string;
  description: string;
  description_ta?: string;
  description_hi?: string;
  benefits: string;
  benefits_ta?: string;
  benefits_hi?: string;
  official_url: string;
  last_verified: string;
  required_documents: string[];
  required_documents_ta?: string[];
  required_documents_hi?: string[];
  application_mode: string;
  application_mode_ta?: string;
  application_mode_hi?: string;
}

export function getSchemeName(scheme: Scheme, lang: "en" | "ta" | "hi"): string {
  if (lang === "hi" && scheme.name_hi) return scheme.name_hi;
  if (lang === "ta" && scheme.name_ta) return scheme.name_ta;
  return scheme.name;
}

export function getSchemeDescription(scheme: Scheme, lang: "en" | "ta" | "hi"): string {
  if (lang === "hi" && scheme.description_hi) return scheme.description_hi;
  if (lang === "ta" && scheme.description_ta) return scheme.description_ta;
  return scheme.description;
}

export function getSchemeBenefits(scheme: Scheme, lang: "en" | "ta" | "hi"): string {
  if (lang === "hi" && scheme.benefits_hi) return scheme.benefits_hi;
  if (lang === "ta" && scheme.benefits_ta) return scheme.benefits_ta;
  return scheme.benefits;
}

export const VERIFIED_SCHEMES_FALLBACK: Scheme[] = """

ts_file_path = Path("../frontend/src/data/schemes.ts")
ts_file_path.write_text(ts_header + json.dumps(frontend_schemes, indent=2, ensure_ascii=False) + ";\n", encoding="utf-8")
print("Updated frontend/src/data/schemes.ts successfully.")
