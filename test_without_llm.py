#!/usr/bin/env python3
"""
Test script to run the system without LM Studio for basic functionality testing
"""

import sys
import os
from pathlib import Path

# Add the app directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "app"))

def test_basic_functionality():
    """Test basic system functionality without LLM"""

    print("Testing Basic System Functionality (Without LLM)")
    print("=" * 60)

    try:
        # Test imports
        print("Testing imports...")
        from app.config import APP_TITLE, UPLOAD_DIR, RESULTS_DIR
        print(f"[OK] Configuration loaded: {APP_TITLE}")

        from app.utils.file_processor import extract_text_from_pdf, get_document_type
        print("[OK] File processor imported")

        from app.utils.export_utils import generate_excel, generate_csv
        print("[OK] Export utilities imported")

        # Test directory creation
        print("\nTesting directories...")
        UPLOAD_DIR.mkdir(exist_ok=True)
        RESULTS_DIR.mkdir(exist_ok=True)
        print("[OK] Directories created")

        # Test FastAPI app creation
        print("\nTesting FastAPI app...")
        from fastapi import FastAPI
        from app.main import app
        print("[OK] FastAPI app created successfully")

        print("\nBasic functionality test passed!")
        print("\nSystem Status:")
        print("- [OK] Python environment ready")
        print("- [OK] Dependencies installed")
        print("- [OK] File processing ready")
        print("- [OK] Export functionality ready")
        print("- [WARN] LM Studio integration needs setup")

        print("\nNext Steps:")
        print("1. Setup LM Studio (see lm_studio_setup.md)")
        print("2. Run: python -m app.main")
        print("3. Open http://localhost:8000")
        print("4. Upload a PDF file to test")

        return True

    except ImportError as e:
        print(f"[ERROR] Import error: {e}")
        print("Try: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"[ERROR] Error: {e}")
        return False

def create_sample_response():
    """Create a sample response for testing without LLM"""

    sample_data = {
        "courses": [
            {
                "title": "تحلیل پیشرفته داده‌های پژوهشی",
                "description": "دوره‌ای برای یادگیری تکنیک‌های پیشرفته تحلیل داده‌ها در پژوهش‌های آکادمیک",
                "relevance": "مستقیماً مرتبط با روش‌های پژوهشی ارائه شده در سند",
                "level": "کارشناسی ارشد"
            },
            {
                "title": "روش‌های کمی در پژوهش",
                "description": "آموزش روش‌های آماری و کمی برای پژوهش‌های علمی",
                "relevance": "تقویت بنیه‌های روش‌شناختی پژوهش",
                "level": "کارشناسی ارشد"
            }
        ],
        "programs": [
            "برنامه تخصصی تحلیل داده‌های بزرگ",
            "گواهی‌نامه پژوهش‌های کمی پیشرفته"
        ],
        "methodology_focus": [
            "آمار توصیفی پیشرفته",
            "مدل‌سازی رگرسیون",
            "تجزیه و تحلیل عاملی"
        ]
    }

    return sample_data

if __name__ == "__main__":
    success = test_basic_functionality()

    if success:
        print("\n" + "="*60)
        print("Ready to run the application!")
        print("Note: For full functionality, setup LM Studio first")
        print("="*60)

    sys.exit(0 if success else 1)