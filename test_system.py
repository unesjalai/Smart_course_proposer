#!/usr/bin/env python3
"""
Test script for Academic Content Analyzer
"""

import requests
import os
import sys
from pathlib import Path

def test_system():
    """Test the academic content analyzer system"""

    print("🧪 Testing Academic Content Analyzer System")
    print("=" * 50)

    # Check if required files exist
    required_files = [
        "app/main.py",
        "app/config.py",
        "app/utils/file_processor.py",
        "app/utils/llm_client.py",
        "app/utils/export_utils.py",
        "templates/index.html",
        "static/css/styles.css",
        "static/js/app.js",
        "requirements.txt"
    ]

    print("📁 Checking file structure...")
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)

    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files present")

    # Check if directories exist
    required_dirs = ["uploads", "results", "static", "templates"]
    print("\n📂 Checking directories...")
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print(f"✅ {dir_path}/ directory exists")
        else:
            print(f"❌ {dir_path}/ directory missing")
            return False

    # Test imports
    print("\n🐍 Testing Python imports...")
    try:
        sys.path.insert(0, str(Path(__file__).parent))

        from app.config import APP_TITLE, UPLOAD_DIR, RESULTS_DIR
        print(f"✅ Configuration loaded: {APP_TITLE}")

        from app.utils.file_processor import extract_text_from_pdf
        print("✅ File processor module imported")

        from app.utils.llm_client import analyze_content_with_llm
        print("✅ LLM client module imported")

        from app.utils.export_utils import generate_excel, generate_csv
        print("✅ Export utilities imported")

    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

    # Test LM Studio connection (optional)
    print("\n🤖 Testing LM Studio connection...")
    try:
        from app.utils.llm_client import LM_STUDIO_URL
        response = requests.get(LM_STUDIO_URL.replace("/v1/chat/completions", "/v1/models"), timeout=5)
        if response.status_code == 200:
            print("✅ LM Studio server is running")
        else:
            print(f"⚠️  LM Studio server responded with status {response.status_code}")
    except requests.exceptions.RequestException:
        print("⚠️  LM Studio server not accessible (this is normal if not running)")

    print("\n🎉 System test completed!")
    print("\n📋 Next steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Start LM Studio and load a model")
    print("3. Run the application: python -m app.main")
    print("4. Open http://localhost:8000 in your browser")

    return True

if __name__ == "__main__":
    success = test_system()
    sys.exit(0 if success else 1)