from fastapi import APIRouter, Depends, HTTPException
from services.authservice import AuthService, get_auth_service
from services.exceptions import UserAlreadyExistsError
from views.user import UserCreate, UserRead


router = APIRouter()


@router.post("/register", response_model=UserRead)
def register(
    user_in: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    try:
        return auth_service.register_user(user_in)
    except UserAlreadyExistsError:
        raise HTTPException(status_code=400, detail="Email already exists")