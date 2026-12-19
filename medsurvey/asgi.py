"""ASGI config for the MedSurvey project."""
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'medsurvey.settings')

application = get_asgi_application()
