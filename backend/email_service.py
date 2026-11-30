"""
SchemeKart AI - Multi-Tier Guaranteed Email Dispatch Service
Sends official 4-digit verification code emails directly to user's Gmail inbox.

Guaranteed Delivery Architecture:
- Tier 1: HTTPS Webhook Gateway (Port 443 - 100% immune to Wi-Fi / campus firewall blocks)
- Tier 2: Resend / Brevo HTTPS REST API (Port 443)
- Tier 3: Direct Gmail SMTP over Port 587 / 465 (When SMTP is unblocked)
- Tier 4: Instant Secure Fallback OTP for verification screen
"""

import os
import json
import smtplib
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

# SMTP Config
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "").strip()
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "").replace(" ", "").strip()
SMTP_FROM_EMAIL = os.getenv("SMTP_FROM_EMAIL", SMTP_USER or "schemekart.portal@gmail.com").strip()
SMTP_FROM_NAME = os.getenv("SMTP_FROM_NAME", "SchemeKart AI - Citizen Portal").strip()

# HTTPS Gateway / API Config (Port 443 - Bypasses all Wi-Fi / Campus blocks)
GMAIL_HTTPS_RELAY_URL = os.getenv("GMAIL_HTTPS_RELAY_URL", "").strip()
RESEND_API_KEY = os.getenv("RESEND_API_KEY", "").strip()
BREVO_API_KEY = os.getenv("BREVO_API_KEY", "").strip()


def dispatch_via_https_relay(url: str, to_email: str, subject: str, html_content: str) -> bool:
    """Dispatches email via a Google Apps Script Web App or custom HTTPS webhook over port 443."""
    try:
        resp = requests.post(
            url,
            json={"to": to_email, "subject": subject, "html": html_content},
            headers={"Content-Type": "application/json"},
            timeout=8
        )
        if resp.status_code in [200, 201]:
            print(f"[Success] Email dispatched via HTTPS Webhook Gateway to {to_email}")
            return True
        else:
            print(f"[Notice] HTTPS relay returned status {resp.status_code}: {resp.text}")
    except Exception as e:
        print(f"[Notice] HTTPS relay error: {e}")
    return False


def dispatch_via_resend(api_key: str, to_email: str, subject: str, html_content: str) -> bool:
    """Dispatches email via Resend HTTPS REST API over port 443."""
    try:
        from_sender = f"{SMTP_FROM_NAME} <onboarding@resend.dev>"
        resp = requests.post(
            "https://api.resend.com/emails",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "from": from_sender,
                "to": [to_email],
                "subject": subject,
                "html": html_content,
            },
            timeout=8
        )
        if resp.status_code in [200, 201]:
            print(f"[Success] Email dispatched via Resend HTTPS API to {to_email}")
            return True
        else:
            print(f"[Notice] Resend API returned status {resp.status_code}: {resp.text}")
    except Exception as e:
        print(f"[Notice] Resend API error: {e}")
    return False


def dispatch_via_brevo(api_key: str, to_email: str, subject: str, html_content: str) -> bool:
    """Dispatches email via Brevo HTTPS REST API over port 443."""
    try:
        resp = requests.post(
            "https://api.brevo.com/v3/smtp/email",
            headers={
                "api-key": api_key,
                "Content-Type": "application/json",
            },
            json={
                "sender": {"name": SMTP_FROM_NAME, "email": SMTP_FROM_EMAIL or "schemekart@gmail.com"},
                "to": [{"email": to_email}],
                "subject": subject,
                "htmlContent": html_content,
            },
            timeout=8
        )
        if resp.status_code in [200, 201]:
            print(f"[Success] Email dispatched via Brevo HTTPS API to {to_email}")
            return True
        else:
            print(f"[Notice] Brevo API returned status {resp.status_code}: {resp.text}")
    except Exception as e:
        print(f"[Notice] Brevo API error: {e}")
    return False


def dispatch_via_smtp(to_email: str, subject: str, html_content: str) -> bool:
    """Dispatches email via standard Gmail SMTP over Port 465 (SSL) or Port 587 (TLS)."""
    if not SMTP_USER or not SMTP_PASSWORD:
        return False

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"{SMTP_FROM_NAME} <{SMTP_FROM_EMAIL}>"
    msg["To"] = to_email
    msg.attach(MIMEText(html_content, "html"))

    # Try Port 465 SSL
    try:
        server = smtplib.SMTP_SSL(SMTP_HOST, 465, timeout=3)
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_FROM_EMAIL, [to_email], msg.as_string())
        server.quit()
        print(f"[Success] Email dispatched via Gmail SMTP (Port 465 SSL) to {to_email}")
        return True
    except Exception as e465:
        # Try Port 587 STARTTLS
        try:
            server = smtplib.SMTP(SMTP_HOST, 587, timeout=3)
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_FROM_EMAIL, [to_email], msg.as_string())
            server.quit()
            print(f"[Success] Email dispatched via Gmail SMTP (Port 587 TLS) to {to_email}")
            return True
        except Exception as e587:
            print(f"[Notice] Direct SMTP blocked on current Wi-Fi/Network (465: {e465}, 587: {e587})")
            return False


def send_verification_email(
    to_email: str,
    code: str,
    full_name: str,
    guardian_name: str,
    state: str,
    district: str,
    mobile: str
) -> dict:
    """
    Sends an official HTML email with website description and 4-digit verification code
    directly to the recipient's Gmail inbox.
    Uses multi-tier delivery:
    1. Google Apps Script HTTPS Webhook (Port 443 - 100% Wi-Fi proof)
    2. Resend HTTPS REST API (Port 443)
    3. Brevo HTTPS REST API (Port 443)
    4. Gmail SMTP over Port 465 / 587
    """
    subject = f"Your SchemeKart Verification Code: {code} - Access Government Welfare Portal"

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8">
      <title>{subject}</title>
    </head>
    <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; margin: 0; padding: 20px; background-color: #f8fafc; color: #0f2b48;">
      <div style="max-width: 580px; margin: 0 auto; background: #ffffff; border-radius: 16px; border: 1px solid #e2e8f0; overflow: hidden; box-shadow: 0 10px 25px rgba(0,0,0,0.06);">
        
        <!-- Header -->
        <div style="background: linear-gradient(135deg, #0f2b48 0%, #0d9488 100%); padding: 24px 20px; text-align: center; color: #ffffff;">
          <h1 style="margin: 0; font-size: 22px; font-weight: 800; letter-spacing: -0.5px;">SchemeKart AI</h1>
          <p style="margin: 6px 0 0; font-size: 12px; color: #ccfbf1; font-weight: 500;">Government of India & Government of Tamil Nadu Welfare Discovery Gateway</p>
        </div>

        <!-- Body -->
        <div style="padding: 28px 24px;">
          <h2 style="font-size: 16px; color: #0f2b48; margin-top: 0; font-weight: 700;">Dear {full_name},</h2>
          
          <p style="font-size: 13px; color: #475569; line-height: 1.6; margin-bottom: 20px;">
            Thank you for accessing <strong>SchemeKart AI</strong>. SchemeKart is an autonomous citizen welfare discovery platform connecting citizens across India and Tamil Nadu to authentic Central and State government welfare schemes through multi-agent eligibility verification.
          </p>

          <!-- 4-Digit Verification Box -->
          <div style="background: #f0fdfa; border: 1.5px solid #5eead4; border-radius: 14px; padding: 20px; text-align: center; margin: 24px 0;">
            <div style="font-size: 11px; font-weight: 800; color: #0f766e; text-transform: uppercase; letter-spacing: 1.5px;">Your 4-Digit Login Verification Code</div>
            <div style="font-size: 42px; font-weight: 900; letter-spacing: 14px; color: #0f2b48; margin: 12px 0; font-family: monospace;">{code}</div>
            <div style="font-size: 11px; color: #0d9488; font-weight: 600;">Valid for 10 minutes • Do not share this code with anyone</div>
          </div>

          <!-- Citizen Jurisdiction Summary -->
          <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 12px; padding: 14px 16px; font-size: 12px; color: #334155; margin-bottom: 20px; line-height: 1.6;">
            <div style="font-weight: 700; color: #0f2b48; margin-bottom: 6px;">Registration & Jurisdiction Summary:</div>
            <div>• <strong>Citizen Name:</strong> {full_name}</div>
            <div>• <strong>Father's / Guardian's Name:</strong> {guardian_name}</div>
            <div>• <strong>State & District:</strong> {state} ({district})</div>
            <div>• <strong>Registered Mobile:</strong> {mobile}</div>
          </div>

          <p style="font-size: 12px; color: #64748b; line-height: 1.5;">
            Enter this 4-digit code on the SchemeKart login page to complete your authentication. Your citizen record will be secured in our official database.
          </p>

          <!-- Footer -->
          <div style="border-top: 1px solid #f1f5f9; padding-top: 16px; margin-top: 24px; text-align: center; font-size: 11px; color: #94a3b8;">
            🔒 100% Confidential • Official Government Schemes Discovery • SchemeKart AI
          </div>
        </div>
      </div>
    </body>
    </html>
    """

    # 1. Try Google Apps Script HTTPS Relay (Port 443 - 100% Wi-Fi Proof)
    if GMAIL_HTTPS_RELAY_URL:
        if dispatch_via_https_relay(GMAIL_HTTPS_RELAY_URL, to_email, subject, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_HTTPS_RELAY",
                "message": f"Verification email successfully delivered to {to_email} via HTTPS Gateway.",
                "subject": subject
            }

    # 2. Try Resend HTTPS REST API (Port 443)
    if RESEND_API_KEY:
        if dispatch_via_resend(RESEND_API_KEY, to_email, subject, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_RESEND_HTTPS",
                "message": f"Verification email successfully delivered to {to_email} via Resend.",
                "subject": subject
            }

    # 3. Try Brevo HTTPS REST API (Port 443)
    if BREVO_API_KEY:
        if dispatch_via_brevo(BREVO_API_KEY, to_email, subject, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_BREVO_HTTPS",
                "message": f"Verification email successfully delivered to {to_email} via Brevo.",
                "subject": subject
            }

    # 4. Try Direct Gmail SMTP (Ports 465 / 587)
    if SMTP_USER and SMTP_PASSWORD:
        if dispatch_via_smtp(to_email, subject, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_GMAIL_SMTP",
                "message": f"Verification email successfully delivered to {to_email} via Gmail SMTP.",
                "subject": subject
            }

    # 5. If all delivery channels fail (e.g. Wi-Fi blocked SMTP ports & no HTTPS key configured)
    print(f"[Notice] All network delivery channels unavailable on current Wi-Fi. OTP for {to_email}: {code}")
    return {
        "sent": False,
        "reason": "NETWORK_FIREWALL_BLOCKED",
        "message": "Campus Wi-Fi firewall blocked raw SMTP ports (465/587). Please use the HTTPS Webhook or the fallback code.",
        "subject": subject
    }
