"""
Django Settings — AI Service Marketplace
==========================================
Database  : SQLite (file: db.sqlite3 in project root)
Auth      : Django's built-in auth (django.contrib.auth.models.User)
Templates : Global /templates/ folder at project root
Apps      : accounts, services, bookings, complaints, analytics
"""

from pathlib import Path

# ── Base directory (folder that contains manage.py) ──────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent

# ── Security ─────────────────────────────────────────────────────────────────
SECRET_KEY = 'django-insecure-ai-service-marketplace-dev-key-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['*']   # allow all hosts in development

# ── Installed Apps ────────────────────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Project apps
    'accounts',
    'services',
    'bookings',
    'complaints',
    'analytics',
]

# ── Middleware ────────────────────────────────────────────────────────────────
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'smart_service_marketplace.urls'

# ── Templates ─────────────────────────────────────────────────────────────────
# DIRS points to the global /templates/ folder at the project root.
# All HTML files live there, e.g. templates/accounts/login.html
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],   # <-- global templates folder
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',       # needed for {{ user }}
                'django.contrib.messages.context_processors.messages',  # needed for messages
            ],
        },
    },
]

WSGI_APPLICATION = 'smart_service_marketplace.wsgi.application'

# ── Database — SQLite (no setup needed, file auto-created on migrate) ─────────
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'service_db',
        'USER': 'root',
        'PASSWORD': 'sanjay@524',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

# ── Auth redirects ────────────────────────────────────────────────────────────
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/services/'
LOGOUT_REDIRECT_URL = '/accounts/login/'

# ── Static files ──────────────────────────────────────────────────────────────
STATIC_URL = '/static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
