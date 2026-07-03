import os
import shutil
from fastapi import UploadFile


class UploadService:

    UPLOAD_DIR = "uploads"

    @staticmethod
    def save_pdf(file: UploadFile):

        # Create uploads folder if it doesn't exist
        os.makedirs(UploadService.UPLOAD_DIR, exist_ok=True)

        # File path
        file_path = os.path.join(UploadService.UPLOAD_DIR, file.filename)

        # Save file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return {
            "filename": file.filename,
            "filepath": file_path,
            "message": "PDF uploaded successfully"
        }