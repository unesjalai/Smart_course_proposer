import google.generativeai as genai
import json
from typing import Dict, List, Any
from .file_processor import get_document_type
from ..config import (
    GEMINI_API_KEY, GEMINI_MODEL, GEMINI_TIMEOUT,
    GEMINI_TEMPERATURE, GEMINI_MAX_TOKENS, MAX_CONTENT_LENGTH
)

def analyze_content_with_gemini(content: str, filename: str, analysis_type: str = "courses") -> Dict[str, Any]:
    """
    Analyze academic content using Google Gemini API.

    Args:
        content: Extracted text from the document
        filename: Original filename for context

    Returns:
        Dictionary containing analysis results with course and program suggestions
    """
    if not GEMINI_API_KEY or GEMINI_API_KEY == "YOUR_GEMINI_API_KEY_HERE" or GEMINI_API_KEY == "":
        raise Exception("Gemini API key not configured. Please set GEMINI_API_KEY environment variable")

    try:
        # Configure Gemini API
        genai.configure(api_key=GEMINI_API_KEY)

        # Create model instance with system instruction for Persian responses
        model = genai.GenerativeModel(
            GEMINI_MODEL,
            system_instruction="شما یک متخصص تحلیل محتوای آکادمیک هستید. تمام پاسخ‌های خود را به زبان فارسی ارائه دهید. تحلیل‌های دقیق و حرفه‌ای انجام دهید و پیشنهادات عملی ارائه دهید."
        )

        # Get document type
        document_type = get_document_type(filename, content)

        # Create appropriate prompt
        if analysis_type == "teaching":
            prompt = create_teaching_analysis_prompt_gemini(content, document_type)
        else:  # courses
            if document_type == 'proposal':
                prompt = create_proposal_analysis_prompt_gemini(content)
            else:
                prompt = create_thesis_article_analysis_prompt_gemini(content, document_type)

        # Configure generation parameters
        generation_config = genai.types.GenerationConfig(
            temperature=GEMINI_TEMPERATURE,
            max_output_tokens=GEMINI_MAX_TOKENS,
        )

        # Generate response
        response = model.generate_content(
            prompt,
            generation_config=generation_config
        )

        # Parse and structure the response
        return parse_gemini_response(response.text, document_type)

    except Exception as e:
        error_msg = f"خطا در اتصال به Gemini API: {str(e)}"
        if "API_KEY" in str(e):
            error_msg += "\n\nراه حل: متغیر محیطی GEMINI_API_KEY را تنظیم کنید"
        raise Exception(error_msg)

def create_proposal_analysis_prompt_gemini(content: str) -> str:
    """Create a prompt for analyzing research proposals to find courses that help complete the document."""
    return f"""
    تحلیل این پروپوزال پژوهشی و پیشنهاد دوره‌هایی که به تکمیل و بهبود این پروپوزال کمک می‌کنند:

    محتوای پروپوزال:
    {content[:MAX_CONTENT_LENGTH]}

    لطفاً موارد زیر را ارائه بده:
    1. فهرستی از ۵-۸ دوره خاص که دانشجو باید بگذراند تا پروپوزال خود را تکمیل و بهبود بخشد
    2. برای هر دوره موارد زیر را شامل شود:
       - عنوان دوره
       - توضیح مختصر (۲-۳ جمله)
       - چرا این دوره برای تکمیل پروپوزال مفید است
       - سطح ترم پیشنهادی (کارشناسی/کارشناسی ارشد)
    3. هر برنامه یا گواهی‌نامه اضافی که پیشنهاد می‌شود
    4. دوره‌های روش‌شناسی پژوهش که برای تکمیل پروپوزال ضروری هستند

    پاسخ خود را به صورت یک شیء JSON ساختار یافته با کلیدهای زیر ارائه بده:
    - courses: آرایه‌ای از اشیاء دوره با کلیدهای: title, description, relevance, level
    - programs: آرایه‌ای از پیشنهادات برنامه
    - methodology_focus: زمینه‌های روش‌شناسی خاص برای توسعه پروپوزال

    مهمت: فقط با JSON معتبر پاسخ بده. هیچ متن یا توضیح اضافی اضافه نکن.
    """

def create_thesis_article_analysis_prompt_gemini(content: str, doc_type: str) -> str:
    """Create a prompt for analyzing theses and articles using Gemini."""
    document_label = "پایان‌نامه" if doc_type == "thesis" else "مقاله"

    return f"""
    این {document_label} آکادمیک را تحلیل کن و دوره‌ها و برنامه‌هایی که می‌توان بر اساس محتوای آن توسعه داد پیشنهاد بده:

    محتوای {document_label.upper()}:
    {content[:MAX_CONTENT_LENGTH]}

    لطفاً موارد زیر را ارائه بده:
    1. فهرستی از ۵-۸ عنوان دوره که می‌توان بر اساس موضوعات پژوهشی توسعه داد
    2. برای هر دوره موارد زیر را شامل شود:
       - عنوان دوره
       - اهداف یادگیری (۳-۴ نکته کلیدی)
       - مخاطب هدف (کارشناسی/کارشناسی ارشد/دکتری)
       - موضوعات کلیدی که پوشش داده می‌شود
    3. پیشنهادات توسعه برنامه (گواهی‌نامه‌ها، رشته‌های فرعی، رشته‌های اصلی)
    4. ارتباطات میان‌رشته‌ای و امکان برگزاری دوره‌های مشترک

    پاسخ خود را به صورت یک شیء JSON ساختار یافته با کلیدهای زیر ارائه بده:
    - courses: آرایه‌ای از اشیاء دوره با کلیدهای: title, objectives, audience, topics
    - programs: آرایه‌ای از پیشنهادات توسعه برنامه
    - interdisciplinary_opportunities: ارتباطات میان‌رشته‌ای بالقوه

    مهمت: فقط با JSON معتبر پاسخ بده. هیچ متن یا توضیح اضافی اضافه نکن.
    """

def create_teaching_analysis_prompt_gemini(content: str, doc_type: str) -> str:
    """Create a prompt for analyzing documents to determine what courses the user can teach."""
    document_label = "پایان‌نامه" if doc_type == "thesis" else "مقاله" if doc_type == "article" else "پروپوزال"

    return f"""
    تحلیل این {document_label} آکادمیک و تعیین دوره‌هایی که نویسنده/دانشجو می‌تواند بر اساس محتوای این سند تدریس کند:

    محتوای {document_label.upper()}:
    {content[:MAX_CONTENT_LENGTH]}

    لطفاً موارد زیر را ارائه بده:
    1. فهرستی از ۵-۸ دوره که نویسنده بر اساس دانش و تجربیات خود در این {document_label} می‌تواند تدریس کند
    2. برای هر دوره موارد زیر را شامل شود:
       - عنوان دوره
       - اهداف یادگیری (۳-۴ نکته کلیدی)
       - مخاطب هدف (کارشناسی/کارشناسی ارشد/دکتری)
       - موضوعات کلیدی که پوشش داده می‌شود
       - روش‌های تدریس که مؤثر خواهد بود
    3. پیشنهادات توسعه برنامه (گواهی‌نامه‌ها، رشته‌های فرعی، رشته‌های اصلی، کارگاه‌ها)
    4. فرصت‌های تدریس میان‌رشته‌ای و امکان برگزاری دوره‌های مشترک
    5. روش‌های ارزیابی برای سنجش یادگیری دانشجویان در این دوره‌ها

    بر اساس محتوای سند، تمرکز روی دوره‌هایی که نویسنده واقعاً می‌تواند تدریس کند و تجربه عملی دارد.

    پاسخ خود را به صورت یک شیء JSON ساختار یافته با کلیدهای زیر ارائه بده:
    - courses: آرایه‌ای از اشیاء دوره با کلیدهای: title, objectives, audience, topics, teaching_methods
    - programs: آرایه‌ای از پیشنهادات توسعه برنامه
    - interdisciplinary_opportunities: ارتباطات میان‌رشته‌ای بالقوه برای تدریس
    - assessment_methods: روش‌های پیشنهادی برای ارزیابی یادگیری دانشجویان

    مهمت: فقط با JSON معتبر پاسخ بده. هیچ متن یا توضیح اضافی اضافه نکن.
    """

def parse_gemini_response(response: str, doc_type: str) -> Dict[str, Any]:
    """
    Parse the Gemini response and structure it into a consistent format.

    Args:
        response: Raw Gemini response
        doc_type: Type of document analyzed

    Returns:
        Structured analysis results
    """
    try:
        # Try to parse as JSON first
        # Clean the response by removing markdown code blocks if present
        cleaned_response = response.strip()
        if cleaned_response.startswith("```json"):
            cleaned_response = cleaned_response[7:]
        if cleaned_response.endswith("```"):
            cleaned_response = cleaned_response[:-3]
        cleaned_response = cleaned_response.strip()

        parsed = json.loads(cleaned_response)
        return parsed
    except json.JSONDecodeError:
        # If JSON parsing fails, create a structured response from text
        return create_structured_response_from_gemini_text(response, doc_type)

def create_structured_response_from_gemini_text(response: str, doc_type: str) -> Dict[str, Any]:
    """
    Create a structured response when Gemini doesn't return valid JSON.

    Args:
        response: Raw text response from Gemini
        doc_type: Type of document analyzed

    Returns:
        Structured analysis results
    """
    # For now, return a basic fallback response
    # In a production system, you might want to use more sophisticated parsing
    if doc_type == 'proposal':
        return {
            "courses": [
                {
                    "title": "Advanced Research Methods",
                    "description": "Comprehensive course on research methodology and design",
                    "relevance": "Essential for conducting high-quality research",
                    "level": "Graduate"
                },
                {
                    "title": "Statistical Analysis",
                    "description": "Advanced statistical methods for research data analysis",
                    "relevance": "Critical for data-driven research projects",
                    "level": "Graduate"
                }
            ],
            "programs": ["Research Excellence Certificate", "Advanced Methodology Program"],
            "methodology_focus": ["Quantitative Methods", "Data Analysis", "Research Design"]
        }
    else:
        return {
            "courses": [
                {
                    "title": "Specialized Research Topics",
                    "objectives": ["Analyze current research trends", "Develop critical thinking skills", "Apply research methodologies"],
                    "audience": "Graduate",
                    "topics": ["Research methodology", "Data analysis", "Critical evaluation"]
                }
            ],
            "programs": ["Advanced Research Program", "Specialized Studies Certificate"],
            "interdisciplinary_opportunities": ["Cross-disciplinary research collaborations", "Interdepartmental projects"]
        }