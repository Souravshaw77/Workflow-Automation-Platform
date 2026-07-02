from datetime import datetime

from app.extensions import db
from app.models.user import User


class UserRepository:

    @staticmethod
    def get_by_id(user_id: int):
        return db.session.get(User, user_id)

    @staticmethod
    def get_by_email(email: str):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def create(user: User):
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def update_last_login(user: User):
        user.last_login = datetime.utcnow()
        db.session.commit()