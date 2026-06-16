from typing import Optional

from fastapi import Request
from fastapi_users import BaseUserManager, IntegerIDMixin
from fastapi_users.exceptions import InvalidPasswordException

from app.models.user import User
from app.core.config import settings


class UserManager(IntegerIDMixin, BaseUserManager[User, int]):
    reset_password_token_secret = settings.secret
    verification_token_secret = settings.secret

    async def validate_password(self, password: str, user: User) -> None:
        """Валидация пароля"""
        if len(password) < 3:
            raise InvalidPasswordException("Пароль слишком короткий")
        return await super().validate_password(password, user)

    async def on_after_register(self, user: User,
                                request: Optional[Request] = None):
        print(f"User {user.id} has registered.")

    async def on_after_forgot_password(self, user: User,
                                       token: str,
                                       request: Optional[Request] = None):
        print(f"User {user.id} has forgot their password Reset token: {token}")

    async def on_after_request_verify(self,
                                      user: User,
                                      token: str,
                                      request: Optional[Request] = None):
        print(f"Verification requested for user {user.id}. Token: {token}")