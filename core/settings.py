import os
from pathlib import Path

# Build paths inside the project
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-_)szvl%ucmb9dm*i!+#t&wqu6ejv@@o$t(ts(64rwycw^+23uf'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []



# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Internal Apps [cite: 1549, 1550, 1551, 1552, 1553, 1554]
    'accounts',
    'student',
    'recruiter',
    'adminpanel',
    'pages',
]

# Custom User Model for Role-Based Access [cite: 1306, 1315]
AUTH_USER_MODEL = 'accounts.User'

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'], # [cite: 1209, 1210, 1211]
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Custom Processor for real-time alerts [cite: 1346, 1389]
                'student.context_processors.notification_count', 
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'

# Database Configuration [cite: 256, 305, 332]
# Note: PostgreSQL is recommended for handling interview state logic and reports.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata' 
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images) [cite: 1268, 1297]
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files (Resumes, Profile Pictures) 
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# SMTP Configuration for Email Verification [cite: 1067, 1308, 1409]
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'bhavyasriyemineni.ai@gmail.com'
EMAIL_HOST_PASSWORD = 'swyfkcmtoblnwkkd'
DEFAULT_FROM_EMAIL = f"Internship Portal <{EMAIL_HOST_USER}>"

# Redirect URLs after Login/Logout [cite: 1315]
LOGIN_REDIRECT_URL = 'dashboard_redirect' # Logic to redirect based on role
LOGOUT_REDIRECT_URL = 'login'
LOGIN_URL = 'login'
GEMINI_API_KEY = "AIzaSyCkfr11XQ1hh3Z6mLphwNkF7P67Fa65z5c"
