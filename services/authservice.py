from fastapi import Depends
from core.security import hash_password
from repositories.user_repo import UserRepository, get_user_repo
from services.exceptions import UserAlreadyExistsError
from views.user import UserCreate


class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo


    def register_user(self, user_in: "UserCreate"):
        if self.user_repo.get_by_email(user_in.email):
            raise UserAlreadyExistsError()

        password_hash = hash_password(user_in.password)

        user = self.user_repo.create(
            username=user_in.username,
            email=user_in.email,
            password_hash=password_hash
        )
        return user
    

def get_auth_service(user_repo: UserRepository = Depends(get_user_repo)) -> AuthService:
    return AuthService(user_repo)