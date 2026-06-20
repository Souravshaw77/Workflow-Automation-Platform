from app.extensions import db
from app.models.user import User


class UserRepository:

    @staticmethod
    def get_by_email(email: str):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def create(user: User):
        db.session.add(user)
        db.session.commit()
        db.session.refresh(user)
        return user