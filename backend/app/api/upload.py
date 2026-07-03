from fastapi import APIRouter, UploadFile, File
from backend.app.services.upload_service import UploadService

router = APIRouter()


@router.post("/upload-pdf")
def upload_pdf(file: UploadFile = File(...)):
    result = UploadService.save_pdf(file)
    return result