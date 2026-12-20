"""
Django settings for hospital_api project.
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-E8teckM5(vyA0MV49mnvL2=0^WamjvFgWU4cdrpMCwe=^tgj@m'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# Section (Deployment): add your PythonAnywhere domain here
# e.g. 'yourusername.pythonanywhere.com'
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '.pythonanywhere.com']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'hospital',                   # our app (Section 2: python manage.py startapp hospital)
    'rest_framework',             # Section 5: Django REST Framework
    'rest_framework.authtoken',   # Section 7: Token authentication
    'drf_spectacular',            # API documentation (Swagger UI at /api/docs/)
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'hospital_api.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'hospital_api.wsgi.application'


# Database
# Section 2: Django uses sqlite3 as the default database
# (SQLite works directly on PythonAnywhere)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Section 2: Connect Django to SQL Server (local machine)
# 1- pip install mssql-django
# 2- replace the DATABASES above with this one:
# DATABASES = {
#     'default': {
#         'ENGINE': 'mssql',
#         'NAME': 'HospitalDB',
#         'HOST': 'localhost',
#         'PORT': '1433',
#         'OPTIONS': {
#             'driver': 'ODBC Driver 17 for SQL Server',
#             'trusted_connection': 'yes',   # Windows Auth
#         },
#     }
# }


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Cairo'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'
# Deployment: python manage.py collectstatic copies the admin / rest framework files here
STATIC_ROOT = BASE_DIR / 'static'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Section 7: Authentication and Authorization (Global-Level Configuration)
# These settings apply by default to all REST framework views.
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',   # Token in the header (Postman)
        'rest_framework.authentication.BasicAuthentication',   # username and password (browser)
    ],

    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],

    # API documentation
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# AllowAny - IsAuthenticated - IsAdminUser - IsAuthenticatedOrReadOnly


# BONUS (Signals): the emails sent by the signals are printed in the terminal
# (the runserver window) instead of being sent through a real mail server.
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = 'hospital@hospital-api.com'


# API documentation settings (shown at the top of /api/docs/)
SPECTACULAR_SETTINGS = {
    'TITLE': 'Hospital API',
    'DESCRIPTION': 'API Documentation for Hospital Project',
    'VERSION': '1.0.0',
    # hide the /api/schema/ endpoint itself from the Swagger list
    'SERVE_INCLUDE_SCHEMA': False,
}
