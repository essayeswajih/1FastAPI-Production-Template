from app.repositories.user_repo import UserRepository
from app.models.user import User
from app.core.security import hash_password, verify_password

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register_user(self, email: str, password: str, role: str = "user"):
        hashed = hash_password(password)
        user = User(email=email, hashed_password=hashed, role=role)
        return await self.repo.create(user)

    async def authenticate_user(self, email: str, password: str):
        user = await self.repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user
