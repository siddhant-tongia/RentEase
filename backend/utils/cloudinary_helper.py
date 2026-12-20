import os
import cloudinary
import cloudinary.uploader
from dotenv import load_dotenv
import asyncio
import re

load_dotenv()

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET")
)

async def upload_file(file, folder="rentease"):
    result =  await asyncio.to_thread(
        cloudinary.uploader.upload,
        file.file,
        folder=folder,
        resource_type="auto"
    )
    return result["secure_url"]

async def delete_file(url : str):
    if not url or "/upload/" not in url:
        return

    after_upload = url.split("/upload/")[1]                
    without_version = re.sub(r"^v\d+/", "", after_upload)
    public_id = without_version.rsplit(".", 1)[0]
    await asyncio.to_thread(
        cloudinary.uploader.destroy,
        public_id,
    )

