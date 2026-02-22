from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repo import UserRepository
from app.services.user_service import UserService
from app.db.session import get_db
from app.schemas.user import UserCreate
from app.core.security import create_access_token, create_refresh_token
from app.core.config import ALGORITHM, SECRET_KEY
from app.core.security import create_access_token
from fastapi import Body
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.repositories.user_repo import UserRepository
from jose import jwt
router = APIRouter()

@router.post("/login")
async def login(data: UserCreate, db: AsyncSession = Depends(get_db)):
    repo = UserRepository(db)
    service = UserService(repo)
    user = await service.authenticate_user(data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token({"sub": user.email, "role": user.role})
    refresh_token = create_refresh_token({"sub": user.email})  # refresh token usually just needs identity

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@router.post("/register")
async def register(data: UserCreate, db: AsyncSession = Depends(get_db)):
    repo = UserRepository(db)
    service = UserService(repo)

    # Check if user already exists
    existing_user = await repo.get_by_email(data.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    # Register user with role "user"
    user = await service.register_user(data.email, data.password, role="user")

    # Create tokens
    access_token = create_access_token({"sub": user.email, "role": user.role})
    refresh_token = create_refresh_token({"sub": user.email})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "message": "User registered successfully"
    }


@router.post("/refresh")
async def refresh_token(
    refresh_token: str = Body(...),
    db: AsyncSession = Depends(get_db)
):
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        if not email:
            raise HTTPException(status_code=401, detail="Invalid refresh token")

        # Fetch user from DB to get role
        repo = UserRepository(db)
        user = await repo.get_by_email(email)
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        access_token = create_access_token({"sub": user.email, "role": user.role})
        return {"access_token": access_token, "token_type": "bearer"}

    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Refresh token expired")
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid refresh token")