"""
SchemeKart AI - Gmail SMTP Email Dispatch Service
Sends official 4-digit verification code emails directly to user's Gmail inbox.
"""

import os
import smtplib
from pathlib import Path
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "").replace(" ", "")
SMTP_FROM_EMAIL = os.getenv("SMTP_FROM_EMAIL", SMTP_USER or "schemekart.portal@gmail.com")
SMTP_FROM_NAME = os.getenv("SMTP_FROM_NAME", "SchemeKart AI - Citizen Portal")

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

    # Check if SMTP credentials are provided
    if not SMTP_USER or not SMTP_PASSWORD:
        print(f"[Notice] SMTP credentials missing in .env. Generated OTP for {to_email}: {code}")
        return {
            "sent": False,
            "reason": "SMTP_NOT_CONFIGURED",
            "message": "SMTP credentials not configured in backend/.env.",
            "subject": subject
        }

    # Attempt sending via TLS (587) or SSL (465) with 4-second timeout to avoid UI freezes
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = f"{SMTP_FROM_NAME} <{SMTP_FROM_EMAIL}>"
        msg["To"] = to_email

        html_part = MIMEText(html_content, "html")
        msg.attach(html_part)

        try:
            # First try Port 465 SSL
            server = smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=2.5)
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_FROM_EMAIL, [to_email], msg.as_string())
            server.quit()
        except Exception:
            # Fallback to Port 587 STARTTLS
            server = smtplib.SMTP("smtp.gmail.com", 587, timeout=2.5)
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.sendmail(SMTP_FROM_EMAIL, [to_email], msg.as_string())
            server.quit()

        print(f"[Success] Real email with 4-digit OTP dispatched to Gmail inbox: {to_email}")
        return {
            "sent": True,
            "reason": "SENT_VIA_GMAIL_SMTP",
            "message": f"Verification email successfully delivered to {to_email}",
            "subject": subject
        }
    except Exception as e:
        print(f"[Notice] Network/Firewall blocked SMTP: {e}. OTP for {to_email}: {code}")
        return {
            "sent": False,
            "reason": "NETWORK_FIREWALL_BLOCKED",
            "message": "Campus Wi-Fi firewall blocked outbound SMTP ports. Use mobile hotspot or the fallback code.",
            "subject": subject
        }
