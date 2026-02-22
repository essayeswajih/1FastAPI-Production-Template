import asyncio
from app.db.session import AsyncSessionLocal
from app.repositories.user_repo import UserRepository
from app.services.user_service import UserService

async def main():
    async with AsyncSessionLocal() as db:
        repo = UserRepository(db)
        service = UserService(repo)
        await service.register_user("admin@example.com", "admin123", role="admin")
        print("Admin user created!")

asyncio.run(main())
