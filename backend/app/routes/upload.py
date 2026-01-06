from fastapi import APIRouter, UploadFile, File
from app.services.data_services import save_uploaded_file

router = APIRouter()

@router.post("/upload-csv")
def upload_csv(file: UploadFile = File(...)):
    path = save_uploaded_file(file)
    return {
        "message": "File uploaded successfully",
        "filename": file.filename
    }
