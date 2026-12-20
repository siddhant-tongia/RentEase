import asyncio
import os
from dotenv import load_dotenv
from pwdlib import PasswordHash
from database.connection import database

load_dotenv()

password_hash = PasswordHash.recommended()
users_collection = database["users"]

async def seed_admin():
    admin_email = os.getenv("ADMIN_EMAIL")
    admin_password = os.getenv("ADMIN_PASSWORD")

    if not admin_password or not admin_email:
        raise ValueError("Missing admin password or admin email")

    admin_email = admin_email.lower().strip()

    hashed_password = password_hash.hash(admin_password)

    existing = await users_collection.find_one({"email": admin_email})
    if existing:
        await users_collection.update_one(
            {"email": admin_email},
            {"$set": {
                "password_hash": hashed_password,
                "role": "admin",
                "status": "approved"
            }}
        )
        print("Admin updated successfully")
        return

    await users_collection.insert_one({
        "name": "Admin",
        "email": admin_email,
        "password_hash": hashed_password,
        "role": "admin",
        "status": "approved"
    })

    print("Admin created successfully")

asyncio.run(seed_admin())
