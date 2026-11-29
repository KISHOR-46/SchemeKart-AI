# -*- coding: utf-8 -*-
"""
Comprehensive End-to-End Test Suite for SchemeKart AI Platform.
Tests all endpoints, authentication, database persistence, proof persistence,
schemes directory, and AI agent evaluations.
"""

import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def log_test(name, passed, details=""):
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {name}")
    if details:
        print(f"       {details}")
    if not passed:
        sys.exit(1)

def test_platform():
    print("=== SCHEMEKART AI END-TO-END VERIFICATION SUITE ===\n")

    # 1. Health Check
    try:
        r = requests.get(f"{BASE_URL}/api/health", timeout=5)
        log_test("Backend Health Check", r.status_code == 200, f"Status: {r.json()}")
    except Exception as e:
        log_test("Backend Health Check", False, str(e))

    # 2. Scheme Directory Endpoint
    try:
        r = requests.get(f"{BASE_URL}/api/schemes", timeout=5)
        data = r.json()
        count = data.get("count", 0)
        log_test("Schemes Directory (70+ All-India)", r.status_code == 200 and count >= 70, f"Total schemes returned: {count}")
    except Exception as e:
        log_test("Schemes Directory", False, str(e))

    # 3. Schemes Filtering & Search
    try:
        r_central = requests.get(f"{BASE_URL}/api/schemes?jurisdiction=Central", timeout=5).json()
        r_state = requests.get(f"{BASE_URL}/api/schemes?jurisdiction=State", timeout=5).json()
        r_search = requests.get(f"{BASE_URL}/api/schemes?search=PM-KISAN", timeout=5).json()
        passed = (
            r_central.get("count", 0) > 40 and 
            r_state.get("count", 0) > 15 and 
            r_search.get("count", 0) >= 1
        )
        log_test("Schemes Search & Jurisdiction Filters", passed, 
                 f"Central: {r_central.get('count')}, State: {r_state.get('count')}, Search 'PM-KISAN': {r_search.get('count')}")
    except Exception as e:
        log_test("Schemes Search & Jurisdiction Filters", False, str(e))

    # 4. Authentication Flow: Step 1 (Send OTP)
    test_email = "test.citizen.verification@gmail.com"
    test_mobile = "9876543210"
    fallback_code = None
    try:
        otp_payload = {
            "fullName": "Kishor S",
            "guardianName": "Subramanian",
            "state": "Tamil Nadu",
            "district": "Chennai",
            "email": test_email,
            "mobile": test_mobile
        }
        r = requests.post(f"{BASE_URL}/api/auth/send-otp", json=otp_payload, timeout=15)
        data = r.json()
        fallback_code = data.get("fallback_code")
        log_test("Auth Flow: Send OTP (Step 1)", r.status_code == 200, f"Response: {data.get('message')}")
    except Exception as e:
        log_test("Auth Flow: Send OTP (Step 1)", False, str(e))

    # If email was blocked by campus network, retrieve valid code directly from DB for verification
    if not fallback_code:
        import sqlite3
        conn = sqlite3.connect("schemekart.db")
        cursor = conn.cursor()
        cursor.execute("SELECT code FROM verification_codes WHERE email=? AND is_used=0 ORDER BY id DESC LIMIT 1", (test_email,))
        row = cursor.fetchone()
        if row:
            fallback_code = row[0]
        conn.close()

    # 5. Authentication Flow: Step 2 (Verify OTP & Login)
    citizen_id = None
    auth_token = None
    try:
        verify_payload = {
            "email": test_email,
            "code": fallback_code,
            "fullName": "Kishor S",
            "guardianName": "Subramanian",
            "state": "Tamil Nadu",
            "district": "Chennai",
            "mobile": test_mobile
        }
        r = requests.post(f"{BASE_URL}/api/auth/verify-otp", json=verify_payload, timeout=5)
        data = r.json()
        citizen_id = data.get("citizen", {}).get("citizenId")
        auth_token = data.get("token")
        log_test("Auth Flow: Verify OTP & Profile Creation (Step 2)", 
                 r.status_code == 200 and citizen_id is not None, 
                 f"Generated Citizen ID: {citizen_id}, Token: {auth_token[:15]}...")
    except Exception as e:
        log_test("Auth Flow: Verify OTP", False, str(e))

    # 6. Profile Retrieval & Update
    try:
        r_get = requests.get(f"{BASE_URL}/api/profile/{citizen_id}", timeout=5)
        profile_data = r_get.json()
        
        # Update annual income & occupation
        profile_data["annualIncome"] = "< 1.5 Lakh"
        profile_data["occupation"] = "Student"
        r_update = requests.post(f"{BASE_URL}/api/profile", json=profile_data, timeout=5)
        log_test("Profile Retrieval & SQL Update", 
                 r_get.status_code == 200 and r_update.status_code == 200, 
                 f"Citizen: {profile_data.get('fullName')}, State: {profile_data.get('state')}")
    except Exception as e:
        log_test("Profile Retrieval & SQL Update", False, str(e))

    # 7. Document / Proof Upload and Database Persistence
    try:
        proof_payload = {
            "citizenId": citizen_id,
            "docType": "Aadhaar Card",
            "fileName": "aadhaar_kishor_verified.pdf",
            "fileSize": "1.4 MB",
            "uploadedAt": "29 Nov 2026",
            "fileData": "data:application/pdf;base64,JVBERi0xLjQK..."
        }
        r_upload = requests.post(f"{BASE_URL}/api/proofs", json=proof_payload, timeout=5)
        
        # Upload a second document
        proof_payload_2 = {
            "citizenId": citizen_id,
            "docType": "Income Certificate",
            "fileName": "income_cert_2026.pdf",
            "fileSize": "850 KB",
            "uploadedAt": "29 Nov 2026",
            "fileData": "data:application/pdf;base64,JVBERi0xLjQK..."
        }
        r_upload_2 = requests.post(f"{BASE_URL}/api/proofs", json=proof_payload_2, timeout=5)
        
        # Retrieve all proofs for this citizen
        r_fetch = requests.get(f"{BASE_URL}/api/proofs/{citizen_id}", timeout=5)
        proofs_data = r_fetch.json()
        proof_count = proofs_data.get("count", 0)
        
        log_test("Document Upload & SQLite Persistence", 
                 proof_count >= 2, 
                 f"Retrieved {proof_count} uploaded proofs for citizen {citizen_id}")
    except Exception as e:
        log_test("Document Upload & SQLite Persistence", False, str(e))

    # 8. AI Agent Requirement Intake & Evaluation Flow
    try:
        eval_payload = {
            "query": "I am a small farmer with 2 acres in Thanjavur needing crop insurance and fertilizer assistance",
            "context": {
                "occupation": "Farmer",
                "state": "Tamil Nadu",
                "district": "Thanjavur",
                "landholding": "2 acres",
                "annualIncome": "< 1 Lakh"
            },
            "language": "en"
        }
        r_eval = requests.post(f"{BASE_URL}/api/requirements/analyze", json=eval_payload, timeout=8)
        eval_data = r_eval.json()
        recommendations = eval_data.get("discovered_schemes", [])
        log_test("5-Agent AI Scheme Evaluation Engine", 
                 r_eval.status_code == 200 and len(recommendations) > 0, 
                 f"Matched Schemes ({len(recommendations)}): {[m.get('scheme_id') for m in recommendations[:3]]}")
    except Exception as e:
        log_test("5-Agent AI Scheme Evaluation Engine", False, str(e))

    # 9. Dedicated Scheme Application Assistant Chatbot
    try:
        scheme_chat_payload = {
            "scheme_id": "ind-agri-001",
            "message": "What documents are required to apply for PM-KISAN?",
            "chat_history": [],
            "language": "en"
        }
        r_chat = requests.post(f"{BASE_URL}/api/schemes/chat", json=scheme_chat_payload, timeout=8)
        chat_data = r_chat.json()
        reply = chat_data.get("reply", "")
        log_test("Dedicated Scheme Chatbot Assistant", 
                 r_chat.status_code == 200 and len(reply) > 20, 
                 f"Chatbot Reply snippet: {reply[:80]}...")
    except Exception as e:
        log_test("Dedicated Scheme Chatbot Assistant", False, str(e))

    print("\n=== ALL PLATFORM FEATURES VERIFIED: 100% OPERATIONAL ===")

if __name__ == "__main__":
    test_platform()
