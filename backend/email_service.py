"""
SchemeKart AI - Multi-Tier Guaranteed Email Dispatch Service
Sends clean transactional 4-digit verification code emails directly to user's inbox.

Deliverability & Anti-Spam Design:
- Sends both plain-text (text) and lightweight transactional HTML (multipart/alternative)
- Clean transactional subject & copy (avoids promotional/spam-trigger keywords & emojis)
- Strict JSON body verification (`{"sent": true}`) on HTTPS relay responses
- Tier 1: Google Apps Script HTTPS Gateway (Port 443 - GmailApp SPF/DKIM aligned)
- Tier 2: Resend / Brevo HTTPS REST API (Port 443)
- Tier 3: Direct Gmail SMTP over Port 465 / 587
"""

import os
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
SMTP_FROM_NAME = os.getenv("SMTP_FROM_NAME", "SchemeKart AI").strip()

# HTTPS Gateway / API Config (Port 443 - Bypasses all Wi-Fi / Campus / Cloud SMTP blocks)
GMAIL_HTTPS_RELAY_URL = os.getenv("GMAIL_HTTPS_RELAY_URL", "").strip()
RESEND_API_KEY = os.getenv("RESEND_API_KEY", "").strip()
BREVO_API_KEY = os.getenv("BREVO_API_KEY", "").strip()


def dispatch_via_https_relay(
    url: str, to_email: str, subject: str, text_content: str, html_content: str
) -> bool:
    """Dispatches email via Google Apps Script Web App over port 443 and checks JSON `sent` flag."""
    try:
        resp = requests.post(
            url,
            json={
                "to": to_email,
                "subject": subject,
                "text": text_content,
                "html": html_content,
            },
            headers={"Content-Type": "application/json"},
            timeout=15,
        )
        if resp.status_code in [200, 201]:
            try:
                data = resp.json()
                if data.get("sent") is True:
                    print(f"[Success] Email dispatched via HTTPS Webhook Gateway to {to_email}")
                    return True
                print(f"[Notice] HTTPS relay rejected delivery: {data}")
                return False
            except ValueError:
                print(f"[Notice] HTTPS relay returned non-JSON 200 response: {resp.text[:200]}")
                return False
        else:
            print(f"[Notice] HTTPS relay returned status {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        print(f"[Notice] HTTPS relay error: {e}")
    return False


def dispatch_via_resend(
    api_key: str, to_email: str, subject: str, text_content: str, html_content: str
) -> bool:
    """Dispatches email via Resend HTTPS REST API over port 443 (requires verified custom domain for external recipients)."""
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
                "text": text_content,
                "html": html_content,
            },
            timeout=12,
        )
        if resp.status_code in [200, 201]:
            print(f"[Success] Email dispatched via Resend HTTPS API to {to_email}")
            return True
        else:
            print(f"[Notice] Resend API returned status {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        print(f"[Notice] Resend API error: {e}")
    return False


def dispatch_via_brevo(
    api_key: str, to_email: str, subject: str, text_content: str, html_content: str
) -> bool:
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
                "textContent": text_content,
                "htmlContent": html_content,
            },
            timeout=12,
        )
        if resp.status_code in [200, 201]:
            print(f"[Success] Email dispatched via Brevo HTTPS API to {to_email}")
            return True
        else:
            print(f"[Notice] Brevo API returned status {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        print(f"[Notice] Brevo API error: {e}")
    return False


def dispatch_via_smtp(
    to_email: str, subject: str, text_content: str, html_content: str
) -> bool:
    """Dispatches multipart email via standard Gmail SMTP over Port 465 (SSL) or Port 587 (TLS)."""
    if not SMTP_USER or not SMTP_PASSWORD:
        return False

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"{SMTP_FROM_NAME} <{SMTP_FROM_EMAIL}>"
    msg["To"] = to_email
    msg.attach(MIMEText(text_content, "plain", "utf-8"))
    msg.attach(MIMEText(html_content, "html", "utf-8"))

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
            print(f"[Notice] Direct SMTP blocked on current network (465: {e465}, 587: {e587})")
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
    Sends a clean transactional verification email (plain-text + minimal HTML)
    with 4-digit OTP code directly to the recipient's inbox.
    """
    subject = f"{code} is your SchemeKart verification code"

    text_content = (
        f"Hello {full_name},\n\n"
        f"Your SchemeKart verification code is: {code}\n\n"
        f"Enter this 4-digit code on the login page to complete your sign-in. "
        f"The code expires in 10 minutes.\n\n"
        f"Account Details:\n"
        f"- Name: {full_name}\n"
        f"- Guardian: {guardian_name}\n"
        f"- Location: {district}, {state}\n"
        f"- Mobile: {mobile}\n\n"
        f"If you did not request this code, you can safely ignore this email.\n\n"
        f"- SchemeKart Team"
    )

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{subject}</title>
</head>
<body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif; margin: 0; padding: 24px; background-color: #f8fafc; color: #1e293b;">
  <div style="max-width: 520px; margin: 0 auto; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 28px;">
    <p style="margin: 0 0 12px; font-size: 16px; font-weight: 700; color: #0f2b48;">SchemeKart AI</p>
    <p style="margin: 0 0 16px; font-size: 14px; line-height: 1.6; color: #334155;">
      Hello {full_name},
    </p>
    <p style="margin: 0 0 16px; font-size: 14px; line-height: 1.6; color: #334155;">
      Use the 4-digit verification code below to finish signing in to your SchemeKart citizen account:
    </p>
    <div style="background-color: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center; margin: 20px 0;">
      <span style="font-size: 32px; font-weight: 700; letter-spacing: 8px; color: #0f2b48; font-family: monospace;">{code}</span>
    </div>
    <p style="margin: 0 0 18px; font-size: 13px; color: #475569;">
      This code is valid for 10 minutes. Do not share it with anyone.
    </p>
    <div style="border-top: 1px solid #e2e8f0; padding-top: 14px; font-size: 12px; color: #64748b; line-height: 1.6;">
      <div><strong>Name:</strong> {full_name}</div>
      <div><strong>Guardian:</strong> {guardian_name}</div>
      <div><strong>Location:</strong> {district}, {state}</div>
      <div><strong>Mobile:</strong> {mobile}</div>
    </div>
    <p style="margin: 18px 0 0; font-size: 12px; color: #94a3b8;">
      If you did not request this verification code, please ignore this email.
    </p>
  </div>
</body>
</html>"""

    # 1. Try Google Apps Script HTTPS Relay (Port 443)
    if GMAIL_HTTPS_RELAY_URL:
        if dispatch_via_https_relay(GMAIL_HTTPS_RELAY_URL, to_email, subject, text_content, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_HTTPS_RELAY",
                "message": f"Verification email delivered to {to_email} via HTTPS Gateway.",
                "subject": subject,
            }

    # 2. Try Resend HTTPS REST API (Port 443)
    if RESEND_API_KEY:
        if dispatch_via_resend(RESEND_API_KEY, to_email, subject, text_content, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_RESEND_HTTPS",
                "message": f"Verification email delivered to {to_email} via Resend.",
                "subject": subject,
            }

    # 3. Try Brevo HTTPS REST API (Port 443)
    if BREVO_API_KEY:
        if dispatch_via_brevo(BREVO_API_KEY, to_email, subject, text_content, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_BREVO_HTTPS",
                "message": f"Verification email delivered to {to_email} via Brevo.",
                "subject": subject,
            }

    # 4. Try Direct Gmail SMTP (Ports 465 / 587)
    if SMTP_USER and SMTP_PASSWORD:
        if dispatch_via_smtp(to_email, subject, text_content, html_content):
            return {
                "sent": True,
                "reason": "SENT_VIA_GMAIL_SMTP",
                "message": f"Verification email delivered to {to_email} via Gmail SMTP.",
                "subject": subject,
            }

    # 5. Fallback notice when outbound mail channels are unavailable
    print(f"[Notice] All network delivery channels unavailable. OTP for {to_email}: {code}")
    return {
        "sent": False,
        "reason": "NETWORK_FIREWALL_BLOCKED",
        "message": "Outbound mail channels are unavailable or blocked on this network. Use the fallback code.",
        "subject": subject,
    }
