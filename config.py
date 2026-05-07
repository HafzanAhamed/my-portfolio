import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_SQLITE_PATH = BASE_DIR / 'instance' / 'portfolio.db'


def normalize_database_uri(database_uri):
    if not database_uri:
        return None

    if database_uri.startswith('postgres://'):
        return database_uri.replace('postgres://', 'postgresql+psycopg://', 1)

    if database_uri.startswith('postgresql://'):
        return database_uri.replace('postgresql://', 'postgresql+psycopg://', 1)

    return database_uri


def build_database_uri():
    configured_database_uri = (
        os.getenv('DATABASE_URL')
        or os.getenv('POSTGRES_URL')
        or os.getenv('POSTGRES_PRISMA_URL')
        or os.getenv('POSTGRES_URL_NON_POOLING')
    )
    normalized_database_uri = normalize_database_uri(configured_database_uri)
    if normalized_database_uri:
        return normalized_database_uri

    if os.getenv('VERCEL'):
        return 'sqlite:////tmp/portfolio.db'

    return f'sqlite:///{DEFAULT_SQLITE_PATH}'


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-me')
    SQLALCHEMY_DATABASE_URI = build_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    IS_VERCEL = bool(os.getenv('VERCEL'))
    IS_EPHEMERAL_DATABASE = IS_VERCEL and not any(
        os.getenv(variable_name)
        for variable_name in (
            'DATABASE_URL',
            'POSTGRES_URL',
            'POSTGRES_PRISMA_URL',
            'POSTGRES_URL_NON_POOLING',
        )
    )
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
