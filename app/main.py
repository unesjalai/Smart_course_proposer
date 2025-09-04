from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
import uuid
from pathlib import Path
import shutil
from typing import Dict, Any
from .config import (
    APP_TITLE, APP_DESCRIPTION, APP_VERSION,
    UPLOAD_DIR, RESULTS_DIR, STATIC_DIR, TEMPLATES_DIR,
    MAX_FILE_SIZE, ALLOWED_EXTENSIONS, ENABLE_FALLBACK_RESPONSES
)
from .utils.file_processor import extract_text_from_file
from .config import LLM_PROVIDER
from .utils.llm_client import analyze_content_with_llm
from .utils.gemini_client import analyze_content_with_gemini
from .utils.export_utils import generate_excel, generate_csv

app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION
)

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Templates
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

# Ensure directories exist
UPLOAD_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload")
async def upload_file(file: UploadFile = File(...), analysis_type: str = "courses"):
    # Validate file type
    if not file.filename:
        raise HTTPException(status_code=400, detail="نام فایل مشخص نشده است")

    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="فقط فایل‌های PDF و Word (.docx) پشتیبانی می‌شوند")

    # Validate file size
    file_content = await file.read()
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail=f"حجم فایل نمی‌تواند بیشتر از {MAX_FILE_SIZE // (1024*1024)} مگابایت باشد")

    # Generate unique ID for this analysis
    analysis_id = str(uuid.uuid4())

    try:
        # Save uploaded file with original extension
        file_path = UPLOAD_DIR / f"{analysis_id}{file_ext}"
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)

        # Extract text from file (PDF or Word)
        text_content = extract_text_from_file(file_path)

        if not text_content.strip():
            file_type = "Word" if file_ext == '.docx' else "PDF"
            raise HTTPException(status_code=400, detail=f"فایل {file_type} خالی است یا قابل خواندن نیست")

        # Analyze content with LLM (with fallback)
        try:
            if LLM_PROVIDER == "gemini":
                analysis_result = analyze_content_with_gemini(text_content, file.filename, analysis_type)
            else:  # Default to LM Studio
                analysis_result = analyze_content_with_llm(text_content, file.filename, analysis_type)
        except Exception as llm_error:
            # If LLM fails, provide fallback analysis
            if ENABLE_FALLBACK_RESPONSES:
                analysis_result = create_fallback_analysis(text_content, file.filename, analysis_type)
            else:
                raise HTTPException(status_code=500, detail=f"خطا در تحلیل محتوا: {str(llm_error)}")

        # Generate Excel and CSV files
        excel_path = RESULTS_DIR / f"{analysis_id}.xlsx"
        csv_path = RESULTS_DIR / f"{analysis_id}.csv"

        generate_excel(analysis_result, excel_path)
        generate_csv(analysis_result, csv_path)

        return {
            "analysis_id": analysis_id,
            "filename": file.filename,
            "results": analysis_result,
            "excel_url": f"/download/{analysis_id}/excel",
            "csv_url": f"/download/{analysis_id}/csv"
        }

    except HTTPException:
        raise
    except Exception as e:
        # Clean up uploaded file if analysis failed
        uploaded_file = UPLOAD_DIR / f"{analysis_id}{file_ext}"
        if uploaded_file.exists():
            uploaded_file.unlink()
        raise HTTPException(status_code=500, detail=f"خطا در پردازش فایل: {str(e)}")

@app.get("/download/{analysis_id}/{format}")
async def download_file(analysis_id: str, format: str):
    # Validate format
    if format not in ["excel", "csv"]:
        raise HTTPException(status_code=400, detail="فرمت نامعتبر. از 'excel' یا 'csv' استفاده کنید")

    # Validate analysis_id format (should be UUID)
    try:
        uuid.UUID(analysis_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="شناسه تحلیل نامعتبر است")

    file_extension = "xlsx" if format == "excel" else "csv"
    file_path = RESULTS_DIR / f"{analysis_id}.{file_extension}"

    if not file_path.exists():
        raise HTTPException(status_code=404, detail="فایل نتیجه تحلیل یافت نشد")

    # Check if file is readable
    try:
        file_path.stat()
    except OSError:
        raise HTTPException(status_code=500, detail="خطا در دسترسی به فایل")

    media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" if format == "excel" else "text/csv"

    return FileResponse(
        path=file_path,
        filename=f"analysis_result_{analysis_id}.{file_extension}",
        media_type=media_type
    )

@app.get("/results/{analysis_id}", response_class=HTMLResponse)
async def view_results(request: Request, analysis_id: str):
    # This would load and display results from a database or cache
    # For now, return a simple message
    return templates.TemplateResponse("results.html", {
        "request": request,
        "analysis_id": analysis_id
    })

def create_fallback_analysis(content: str, filename: str, analysis_type: str = "courses") -> Dict[str, Any]:
    """
    Create fallback analysis when LM Studio is not available.

    Args:
        content: Extracted text content
        filename: Original filename

    Returns:
        Fallback analysis results
    """
    from .utils.file_processor import get_document_type

    document_type = get_document_type(filename, content)

    if analysis_type == "teaching":
        return create_teaching_fallback_analysis(content, filename, document_type)
    elif document_type == 'proposal':
        return {
            "courses": [
                {
                    "title": "روش‌های پژوهش پیشرفته",
                    "description": "دوره‌ای برای یادگیری تکنیک‌های پیشرفته پژوهش علمی",
                    "relevance": "تقویت بنیه روش‌شناختی پروپوزال",
                    "level": "کارشناسی ارشد"
                },
                {
                    "title": "آمار و احتمال",
                    "description": "آموزش مفاهیم آماری پایه و پیشرفته",
                    "relevance": "ابزارهای ضروری برای تحلیل داده‌ها",
                    "level": "کارشناسی ارشد"
                },
                {
                    "title": "نظریه پژوهش",
                    "description": "مبانی نظری و فلسفی پژوهش علمی",
                    "relevance": "توسعه چارچوب نظری پژوهش",
                    "level": "دکتری"
                }
            ],
            "programs": [
                "برنامه تخصصی پژوهش‌های کمی",
                "گواهی‌نامه تحلیل داده‌های پیشرفته"
            ],
            "methodology_focus": [
                "روش‌های کمی",
                "آمار استنباطی",
                "مدل‌سازی"
            ]
        }

def create_teaching_fallback_analysis(content: str, filename: str, document_type: str) -> Dict[str, Any]:
    """
    Create fallback analysis for teaching suggestions when LLM is not available.

    Args:
        content: Extracted text content
        filename: Original filename
        document_type: Type of document

    Returns:
        Fallback analysis results for teaching
    """
    return {
        "courses": [
            {
                "title": "آموزش پیشرفته موضوعات پژوهشی",
                "description": "دوره‌ای برای آموزش موضوعات پیشرفته بر اساس پژوهش‌های اخیر",
                "objectives": [
                    "درک مفاهیم پیشرفته در موضوع پژوهش",
                    "توسعه مهارت‌های کاربردی",
                    "آموزش روش‌های نوین"
                ],
                "audience": "کارشناسی ارشد و دکتری",
                "topics": [
                    "مفاهیم پایه و پیشرفته",
                    "روش‌های کاربردی",
                    "مطالعات موردی"
                ],
                "teaching_methods": [
                    "کلاس‌های تئوری",
                    "کارهای عملی",
                    "مطالعات موردی"
                ]
            },
            {
                "title": "کارگاه کاربردی پژوهش",
                "description": "کارگاه عملی برای یادگیری مهارت‌های پژوهشی",
                "objectives": [
                    "یادگیری مهارت‌های عملی پژوهش",
                    "کاربرد مفاهیم نظری",
                    "توسعه پروژه‌های عملی"
                ],
                "audience": "دانشجویان کارشناسی ارشد",
                "topics": [
                    "طراحی پژوهش",
                    "روش‌های جمع‌آوری داده",
                    "تحلیل داده‌ها"
                ],
                "teaching_methods": [
                    "کارگاه‌های عملی",
                    "پروژه‌های گروهی",
                    "ارائه نتایج"
                ]
            }
        ],
        "programs": [
            "برنامه گواهی‌نامه تخصصی پژوهش",
            "دوره‌های کارآموزی پیشرفته",
            "برنامه توسعه مهارت‌های پژوهشی"
        ],
        "interdisciplinary_opportunities": [
            "همکاری با رشته‌های مرتبط",
            "پروژه‌های میان‌رشته‌ای",
            "دوره‌های مشترک"
        ],
        "assessment_methods": [
            "ارزیابی پروژه‌ها",
            "امتحان‌های عملی",
            "ارائه‌های شفاهی",
            "گزارش‌های پژوهشی"
        ]
    }

if __name__ == "__main__":
    import uvicorn
    from .config import HOST, PORT
    uvicorn.run(app, host=HOST, port=PORT)