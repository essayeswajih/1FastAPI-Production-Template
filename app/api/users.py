from fastapi import APIRouter, Depends, HTTPException
from jose import jwt
from app.api.deps import get_current_user, admin_required

router = APIRouter()

@router.get("/profile")
async def profile(user: dict = Depends(get_current_user)):
    return {"email": user["email"], "role": user["role"]}

@router.get("/admin-only")
async def admin_only(user: dict = Depends(admin_required)):
    return {"message": f"Welcome Admin {user['email']}"}



