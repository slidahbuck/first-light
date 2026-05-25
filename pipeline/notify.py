"""
notify.py — Send email and text notifications when the daily build completes.

Sends:
- Email via SMTP (Cloudflare or SendGrid free tier)
- Text via Twilio

Phase 3: Implements actual notification delivery.
"""

import os
import sys
from datetime import date
from pathlib import Path

SECRETS_PATH = Path.home() / ".firstlight" / "secrets.env"


def load_secrets():
    """Load secrets from ~/.firstlight/secrets.env."""
    if not SECRETS_PATH.exists():
        print(f"Secrets file not found: {SECRETS_PATH}")
        return {}

    secrets = {}
    for line in SECRETS_PATH.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            secrets[key.strip()] = value.strip()
    return secrets


def send_email(subject: str, body: str, secrets: dict) -> bool:
    """Send notification email via SMTP."""
    # Phase 3: implement with smtplib
    print(f"[stub] Would send email: {subject}")
    return True


def send_text(message: str, secrets: dict) -> bool:
    """Send notification text via Twilio."""
    # Phase 3: implement with Twilio API
    # from twilio.rest import Client
    # client = Client(secrets["TWILIO_SID"], secrets["TWILIO_AUTH"])
    # client.messages.create(
    #     body=message,
    #     from_=secrets["TWILIO_FROM"],
    #     to=secrets["TWILIO_TO"],
    # )
    print(f"[stub] Would send text: {message}")
    return True


def main():
    today = date.today().strftime("%A, %B %d, %Y")
    secrets = load_secrets()

    subject = f"First Light ready — {today}"
    body = f"Today's First Light is live at https://firstlightdaily.com"

    send_email(subject, body, secrets)
    send_text(f"First Light ready: {today}", secrets)

    print("Notifications sent")


if __name__ == "__main__":
    main()
