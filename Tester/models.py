import base64
from cryptography.fernet import Fernet
from django.db import models
from django.conf import settings

class EncryptedCharField(models.TextField):
    def __init__(self, *args, **kwargs):
        # Генерируем ключ на основе SECRET_KEY (или задайте отдельный)
        # Важно: SECRET_KEY должен быть длиной 32 байта (base64)
        key = base64.urlsafe_b64encode(settings.SECRET_KEY.encode().ljust(32)[:32])
        self._fernet = Fernet(key)
        super().__init__(*args, **kwargs)

    def get_prep_value(self, value):
        if value is None:
            return None
        # Шифруем и возвращаем строку (base64)
        encrypted = self._fernet.encrypt(value.encode())
        return encrypted.decode()  # сохраняем как текст

    def from_db_value(self, value, expression, connection):
        if value is None:
            return None
        # value приходит как строка из БД
        decrypted = self._fernet.decrypt(value.encode())
        return decrypted.decode()

    def to_python(self, value):
        if value is None:
            return None
        if isinstance(value, str):
            # Если это уже строка, пытаемся расшифровать
            try:
                decrypted = self._fernet.decrypt(value.encode())
                return decrypted.decode()
            except Exception:
                return value
        return value


class TestResult(models.Model):
    id = models.AutoField(primary_key=True)
    UserID = models.IntegerField()
    Date = models.DateTimeField(auto_now_add=True)
    ListOfAnswer = EncryptedCharField()
