import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-me')
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        f"sqlite:///{BASE_DIR / 'instance' / 'portfolio.db'}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    PROJECT_NAME = 'Hafzan Ahamed'
    PROJECT_ROLE = 'Python Backend Developer & Software Engineering Aspirant'
    SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    SMTP_PORT = int(os.getenv('SMTP_PORT', '465'))
    SMTP_USERNAME = os.getenv('SMTP_USERNAME', '')
    SMTP_PASSWORD = os.getenv('SMTP_PASSWORD', '')
    CONTACT_TO_EMAIL = os.getenv('CONTACT_TO_EMAIL', SMTP_USERNAME)
    CONTACT_SENDER_NAME = os.getenv('CONTACT_SENDER_NAME', PROJECT_NAME)
    ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
    ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'change-me-admin')
    CONTACT_RATE_LIMIT_SECONDS = int(os.getenv('CONTACT_RATE_LIMIT_SECONDS', '30'))

    def __init__(self):
        # Debug: Print actual values being read
        print("\n=== SMTP CONFIG DEBUG ===")
        print(f"SMTP_USERNAME: {self.SMTP_USERNAME if self.SMTP_USERNAME else 'EMPTY'}")
        print(f"SMTP_PASSWORD: {'SET' if self.SMTP_PASSWORD else 'EMPTY'}")
        print(f"CONTACT_TO_EMAIL: {self.CONTACT_TO_EMAIL if self.CONTACT_TO_EMAIL else 'EMPTY'}")
        print("========================\n")
