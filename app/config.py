"""
Configuration settings for Academic Content Analyzer
"""

import json
import os
from pathlib import Path
from typing import Dict, Any

# Application settings
APP_TITLE = "Academic Content Analyzer"
APP_DESCRIPTION = "Analyze academic documents to generate course and program suggestions"
APP_VERSION = "1.0.0"

# Server settings
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 8000))

# Directory settings
BASE_DIR = Path(__file__).parent.parent
SETTINGS_FILE = BASE_DIR / "settings.json"

def load_settings() -> Dict[str, Any]:
    """Load settings from JSON file"""
    if SETTINGS_FILE.exists():
        try:
            with open(SETTINGS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load settings.json: {e}")
            return get_default_settings()
    else:
        print("Warning: settings.json not found, using defaults")
        return get_default_settings()

def get_default_settings() -> Dict[str, Any]:
    """Get default settings"""
    return {
        "lm_studio": {
            "url": "http://localhost:1234/v1/chat/completions",
            "model": "google/gemma-3-1b",
            "timeout": 60,
            "temperature": 0.7,
            "max_tokens": 2000,
            "context_length": 4096,
            "threads": 8
        },
        "system": {
            "max_file_size": 52428800,
            "allowed_extensions": [".pdf"],
            "max_content_length": 4000,
            "upload_dir": "uploads",
            "results_dir": "results"
        },
        "analysis": {
            "default_document_type": "article",
            "enable_fallback_responses": True,
            "log_analysis": True
        }
    }

# Load settings
SETTINGS = load_settings()

# LLM Provider settings - check environment variables first
LLM_PROVIDER = os.environ.get("LLM_PROVIDER", SETTINGS.get("llm_provider", "lm_studio"))

# LM Studio settings - environment variables take precedence
LM_STUDIO_CONFIG = SETTINGS.get("lm_studio", {})
LM_STUDIO_URL = os.environ.get("LM_STUDIO_URL", LM_STUDIO_CONFIG.get("url", "http://localhost:1234/v1/chat/completions"))
LM_STUDIO_MODEL = os.environ.get("LM_STUDIO_MODEL", LM_STUDIO_CONFIG.get("model", "google/gemma-3-1b"))
LM_STUDIO_TIMEOUT = int(os.environ.get("LM_STUDIO_TIMEOUT", LM_STUDIO_CONFIG.get("timeout", 60)))
LM_STUDIO_TEMPERATURE = float(os.environ.get("LM_STUDIO_TEMPERATURE", LM_STUDIO_CONFIG.get("temperature", 0.7)))
LM_STUDIO_MAX_TOKENS = int(os.environ.get("LM_STUDIO_MAX_TOKENS", LM_STUDIO_CONFIG.get("max_tokens", 2000)))

# Gemini settings - environment variables take precedence
GEMINI_CONFIG = SETTINGS.get("gemini", {})
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", GEMINI_CONFIG.get("api_key", ""))
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", GEMINI_CONFIG.get("model", "gemini-1.5-flash"))
GEMINI_TIMEOUT = int(os.environ.get("GEMINI_TIMEOUT", GEMINI_CONFIG.get("timeout", 60)))
GEMINI_TEMPERATURE = float(os.environ.get("GEMINI_TEMPERATURE", GEMINI_CONFIG.get("temperature", 0.7)))
GEMINI_MAX_TOKENS = int(os.environ.get("GEMINI_MAX_TOKENS", GEMINI_CONFIG.get("max_tokens", 2000)))

# System settings - environment variables take precedence
SYSTEM_CONFIG = SETTINGS.get("system", {})
MAX_FILE_SIZE = int(os.environ.get("MAX_FILE_SIZE", SYSTEM_CONFIG.get("max_file_size", 50 * 1024 * 1024)))
ALLOWED_EXTENSIONS = set(os.environ.get("ALLOWED_EXTENSIONS", ",".join(SYSTEM_CONFIG.get("allowed_extensions", [".pdf", ".docx"]))).split(","))
MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_LENGTH", SYSTEM_CONFIG.get("max_content_length", 4000)))

# Directory settings
UPLOAD_DIR_NAME = os.environ.get("UPLOAD_DIR", SYSTEM_CONFIG.get("upload_dir", "uploads"))
RESULTS_DIR_NAME = os.environ.get("RESULTS_DIR", SYSTEM_CONFIG.get("results_dir", "results"))

UPLOAD_DIR = BASE_DIR / UPLOAD_DIR_NAME
RESULTS_DIR = BASE_DIR / RESULTS_DIR_NAME
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"

# Create directories if they don't exist
UPLOAD_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

# Analysis settings
ANALYSIS_CONFIG = SETTINGS.get("analysis", {})
DEFAULT_DOCUMENT_TYPE = os.environ.get("DEFAULT_DOCUMENT_TYPE", ANALYSIS_CONFIG.get("default_document_type", "article"))
ENABLE_FALLBACK_RESPONSES = os.environ.get("ENABLE_FALLBACK_RESPONSES", str(ANALYSIS_CONFIG.get("enable_fallback_responses", True))).lower() == "true"
LOG_ANALYSIS = os.environ.get("LOG_ANALYSIS", str(ANALYSIS_CONFIG.get("log_analysis", True))).lower() == "true"

# Export settings
EXCEL_SHEET_NAMES = {
    'courses': 'Suggested Courses',
    'programs': 'Program Suggestions',
    'insights': 'Additional Insights'
}

def save_settings(settings: Dict[str, Any]) -> bool:
    """Save settings to JSON file"""
    try:
        with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Error saving settings: {e}")
        return False

def update_model_settings(model_name: str, **kwargs) -> bool:
    """Update LM Studio model settings"""
    global SETTINGS
    if "lm_studio" not in SETTINGS:
        SETTINGS["lm_studio"] = {}

    SETTINGS["lm_studio"]["model"] = model_name

    # Update other settings if provided
    for key, value in kwargs.items():
        SETTINGS["lm_studio"][key] = value

    return save_settings(SETTINGS)