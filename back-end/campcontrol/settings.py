import os
from pathlib import Path
from datetime import timedelta
from dotenv import load_dotenv

# Cargar variables desde .env
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# ------------------------------
# CONFIGURACIÓN GENERAL
# ------------------------------
SECRET_KEY = os.getenv('SECRET_KEY', 'clave_insegura_temporal')
DEBUG = os.getenv('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = ['*']  # En producción, cámbialo por tu dominio o IP de AWS

# ------------------------------
# APLICACIONES INSTALADAS
# ------------------------------
INSTALLED_APPS = [
    # Django core
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Frameworks externos
    'rest_framework',
    'rest_framework.authtoken',
    'corsheaders',
    'storages',

    # Tus apps
    'core',
]

# ------------------------------
# MIDDLEWARE
# ------------------------------
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # debe ir arriba
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # sirve archivos estáticos
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'campcontrol.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'campcontrol.wsgi.application'

# ------------------------------
# BASE DE DATOS (MySQL en AWS RDS o local)
# ------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',  # Cambia a 'django.db.backends.postgresql' si usas PostgreSQL
        'NAME': os.getenv('DATABASE_NAME', 'campcontrol'),
        'USER': os.getenv('DATABASE_USER', 'encargado'),
        'PASSWORD': os.getenv('DATABASE_PASSWORD', 'Codbo2002-.'),
        'HOST': os.getenv('DATABASE_HOST', 'campcontrol.clee6quwwl1o.us-east-2.rds.amazonaws.com'),
        'PORT': os.getenv('DATABASE_PORT', '3306'),
        'OPTIONS': {'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"},
    }
}

# ------------------------------
# ARCHIVOS ESTÁTICOS Y MEDIA
# ------------------------------
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ------------------------------
# AWS S3 (Archivos y Reportes)
# ------------------------------
if not DEBUG:
    AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY')
    AWS_STORAGE_BUCKET_NAME = os.getenv('AWS_STORAGE_BUCKET_NAME')
    AWS_S3_REGION_NAME = os.getenv('AWS_REGION', 'us-east-1')
    AWS_S3_SIGNATURE_VERSION = 's3v4'
    AWS_S3_FILE_OVERWRITE = False
    AWS_DEFAULT_ACL = None
    DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'

# ------------------------------
# AUTH USER MODEL
# ------------------------------
AUTH_USER_MODEL = 'core.Usuario'

# ------------------------------
# REST FRAMEWORK / JWT
# ------------------------------
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=8),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# ------------------------------
# CORS (para conectar Dashboard y App Móvil)
# ------------------------------
CORS_ALLOW_ALL_ORIGINS = True  # En producción puedes restringirlo

# ------------------------------
# IDIOMA Y ZONA HORARIA
# ------------------------------
LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True

# ------------------------------
# LOGGING (útil en AWS CloudWatch)
# ------------------------------
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {'class': 'logging.StreamHandler'},
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


if DEBUG:
    print("🔗 Conectando a base de datos:")
    print("HOST:", os.getenv('DATABASE_HOST'))
    print("USER:", os.getenv('DATABASE_USER'))
