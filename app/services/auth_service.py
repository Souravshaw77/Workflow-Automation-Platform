from app.extensions import bcrypt
from app.models.user import User
from app.repositories.user_repository import UserRepository

from app.core.exceptions import (
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    UserNotFoundException,
)

from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
)


class AuthService:

    @staticmethod
    def build_jwt_claims(user):
        """
        Build additional JWT claims.
        """
        return {
            "email": user.email,
            "name": user.name,
        }

    @staticmethod
    def register(data):
        """
        Register a new user.
        """

        existing_user = UserRepository.get_by_email(data["email"])

        if existing_user:
            raise EmailAlreadyExistsException()

        hashed_password = bcrypt.generate_password_hash(
            data["password"]
        ).decode("utf-8")

        user = User(
            name=data["name"],
            email=data["email"],
            password_hash=hashed_password,
        )

        return UserRepository.create(user)

    @staticmethod
    def login(data):
        """
        Authenticate user and generate JWT tokens.
        """

        user = UserRepository.get_by_email(data["email"])

        if not user:
            raise InvalidCredentialsException()

        if not bcrypt.check_password_hash(
            user.password_hash,
            data["password"],
        ):
            raise InvalidCredentialsException()

        claims = AuthService.build_jwt_claims(user)

        access_token = create_access_token(
            identity=str(user.id),
            additional_claims=claims,
        )

        refresh_token = create_refresh_token(
            identity=str(user.id),
        )

        # Update last login only after successful token generation
        UserRepository.update_last_login(user)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
            },
        }

    @staticmethod
    def refresh(user_id):
        """
        Generate a new access token using a refresh token.
        """

        user = UserRepository.get_by_id(int(user_id))

        if not user:
            raise UserNotFoundException()

        claims = AuthService.build_jwt_claims(user)

        access_token = create_access_token(
            identity=str(user.id),
            additional_claims=claims,
        )

        return {
            "access_token": access_token,
        }

    @staticmethod
    def get_current_user(user_id):
        """
        Return details of the currently authenticated user.
        """

        user = UserRepository.get_by_id(int(user_id))

        if not user:
            raise UserNotFoundException()

        return {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "is_active": user.is_active,
            "is_verified": user.is_verified,
            "last_login": user.last_login,
        }
    @staticmethod
    def logout():
        """
        Logout the current user.

        For now, logout is handled on the client by deleting
        the stored JWTs.

        In a later phase we'll implement token revocation
        using Redis.
        """

        return {
            "message": "Logout successful"
        }