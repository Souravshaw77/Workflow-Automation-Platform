from app.extensions import bcrypt
from app.models.user import User
from app.repositories.user_repository import UserRepository


class AuthService:

    @staticmethod
    def register(data):

        existing_user = UserRepository.get_by_email(
            data["email"]
        )

        if existing_user:
            return None, "Email already exists"

        hashed_password = bcrypt.generate_password_hash(
            data["password"]
        ).decode("utf-8")

        user = User(
            name=data["name"],
            email=data["email"],
            password_hash=hashed_password,
        )

        user = UserRepository.create(user)

        return user, None