import random
import string
from datetime import datetime

from yacut import db


def get_unique_short_id():
    """Генерирует уникальный короткий идентификатор переменной длины
    из латинских букв обоих регистров и цифр."""
    while True:
        short_id = ''.join(
            random.choices(string.ascii_letters + string.digits, k=6)
        )
        if not URLMap.query.filter_by(short=short_id).first():
            return short_id


class URLMap(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(db.String(256), nullable=False)
    short = db.Column(db.String(16), unique=True, nullable=False)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)

    @staticmethod
    def get(short_id):
        return URLMap.query.filter_by(short=short_id).first()

    @staticmethod
    def create(original, short):
        url_map = URLMap(original=original, short=short)
        db.session.add(url_map)
        db.session.commit()
        return url_map
