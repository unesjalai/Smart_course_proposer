import requests
import json
from typing import Dict, List, Any
from .file_processor import get_document_type
from ..config import (
    LM_STUDIO_URL, LM_STUDIO_MODEL, LM_STUDIO_TIMEOUT,
    LM_STUDIO_TEMPERATURE, LM_STUDIO_MAX_TOKENS, MAX_CONTENT_LENGTH
)

HEADERS = {
    "Content-Type": "application/json"
}

def analyze_content_with_llm(content: str, filename: str, analysis_type: str = "courses") -> Dict[str, Any]:
    """
    Analyze academic content using LM Studio and generate suggestions.

    Args:
        content: Extracted text from the document
        filename: Original filename for context

    Returns:
        Dictionary containing analysis results with course and program suggestions
    """
    document_type = get_document_type(filename, content)

    # Create appropriate prompt based on analysis type and document type
    if analysis_type == "teaching":
        prompt = create_teaching_analysis_prompt(content, document_type)
    else:  # courses
        if document_type == 'proposal':
            prompt = create_proposal_analysis_prompt(content)
        else:
            prompt = create_thesis_article_analysis_prompt(content, document_type)

    # Prepare the request payload for LM Studio
    payload = {
        "messages": [
            {
                "role": "system",
                "content": "You are an expert academic advisor specializing in curriculum development and course design. Provide detailed, actionable suggestions based on the content provided."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "model": LM_STUDIO_MODEL,
        "temperature": LM_STUDIO_TEMPERATURE,
        "max_tokens": LM_STUDIO_MAX_TOKENS,
        "stream": False
    }

    try:
        response = requests.post(LM_STUDIO_URL, headers=HEADERS, json=payload, timeout=LM_STUDIO_TIMEOUT)
        response.raise_for_status()

        result = response.json()
        llm_response = result['choices'][0]['message']['content']

        # Parse and structure the LLM response
        return parse_llm_response(llm_response, document_type)

    except requests.exceptions.RequestException as e:
        # Provide helpful error message for LM Studio connection issues
        error_msg = f"اتصال به LM Studio برقرار نیست: {str(e)}\n\n"
        error_msg += "راه حل:\n"
        error_msg += "1. مطمئن شوید LM Studio اجرا شده است\n"
        error_msg += "2. مدل را بارگذاری کنید\n"
        error_msg += "3. سرور را روی پورت ۱۲۳۴ راه‌اندازی کنید\n"
        error_msg += "4. فایل lm_studio_setup.md را مطالعه کنید"
        raise Exception(error_msg)
    except KeyError as e:
        raise Exception(f"پاسخ غیرمنتظره از LM Studio: {str(e)}")

def create_proposal_analysis_prompt(content: str) -> str:
    """Create a prompt for analyzing research proposals to find courses that help complete the document."""
    return f"""
    تحلیل این پروپوزال پژوهشی و پیشنهاد دوره‌هایی که به تکمیل و بهبود این پروپوزال کمک می‌کنند:

    محتوای پروپوزال:
    {content[:MAX_CONTENT_LENGTH]}

    لطفاً موارد زیر را ارائه دهید:
    1. فهرستی از ۵-۸ دوره خاص که دانشجو باید بگذراند تا پروپوزال خود را تکمیل و بهبود بخشد
    2. برای هر دوره موارد زیر را شامل شود:
       - عنوان دوره
       - توضیح مختصر (۲-۳ جمله)
       - چرا این دوره برای تکمیل پروپوزال مفید است
       - سطح ترم پیشنهادی (کارشناسی/کارشناسی ارشد)
    3. هر برنامه یا گواهی‌نامه اضافی که پیشنهاد می‌شود
    4. دوره‌های روش‌شناسی پژوهش که برای تکمیل پروپوزال ضروری هستند

    پاسخ خود را به صورت یک شیء JSON ساختار یافته با کلیدهای زیر ارائه دهید:
    - courses: آرایه‌ای از اشیاء دوره با کلیدهای: title, description, relevance, level
    - programs: آرایه‌ای از پیشنهادات برنامه
    - methodology_focus: زمینه‌های روش‌شناسی خاص برای توسعه پروپوزال
    """

def create_thesis_article_analysis_prompt(content: str, doc_type: str) -> str:
    """Create a prompt for analyzing theses and articles."""
    document_label = "thesis" if doc_type == "thesis" else "article"

    return f"""
    Analyze this academic {document_label} and suggest courses and programs that could be developed based on its content:

    {document_label.upper()} CONTENT:
    {content[:MAX_CONTENT_LENGTH]}  # Limit content length

    Please provide:
    1. A list of 5-8 course titles that could be developed based on the research topics
    2. For each course, include:
       - Course title
       - Learning objectives (3-4 bullet points)
       - Target audience (undergraduate/graduate/PhD)
       - Key topics to be covered
    3. Program development suggestions (certificates, minors, majors)
    4. Interdisciplinary connections and cross-listed course possibilities

    Format your response as a structured JSON object with the following keys:
    - courses: array of course objects with keys: title, objectives, audience, topics
    - programs: array of program development suggestions
    - interdisciplinary_opportunities: potential cross-disciplinary connections
    """

def create_teaching_analysis_prompt(content: str, doc_type: str) -> str:
    """Create a prompt for analyzing documents to determine what courses the user can teach."""
    document_label = "پایان‌نامه" if doc_type == "thesis" else "مقاله" if doc_type == "article" else "پروپوزال"

    return f"""
    تحلیل این {document_label} آکادمیک و تعیین دوره‌هایی که نویسنده/دانشجو می‌تواند بر اساس محتوای این سند تدریس کند:

    محتوای {document_label.upper()}:
    {content[:MAX_CONTENT_LENGTH]}

    لطفاً موارد زیر را ارائه دهید:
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

    پاسخ خود را به صورت یک شیء JSON ساختار یافته با کلیدهای زیر ارائه دهید:
    - courses: آرایه‌ای از اشیاء دوره با کلیدهای: title, objectives, audience, topics, teaching_methods
    - programs: آرایه‌ای از پیشنهادات توسعه برنامه
    - interdisciplinary_opportunities: ارتباطات میان‌رشته‌ای بالقوه برای تدریس
    - assessment_methods: روش‌های پیشنهادی برای ارزیابی یادگیری دانشجویان
    """

def parse_llm_response(response: str, doc_type: str) -> Dict[str, Any]:
    """
    Parse the LLM response and structure it into a consistent format.

    Args:
        response: Raw LLM response
        doc_type: Type of document analyzed

    Returns:
        Structured analysis results
    """
    try:
        # Try to parse as JSON first
        parsed = json.loads(response)
        return parsed
    except json.JSONDecodeError:
        # If JSON parsing fails, create a structured response from text
        return create_structured_response_from_text(response, doc_type)

def create_structured_response_from_text(response: str, doc_type: str) -> Dict[str, Any]:
    """
    Create a structured response when LLM doesn't return valid JSON.

    Args:
        response: Raw text response from LLM
        doc_type: Type of document analyzed

    Returns:
        Structured analysis results
    """
    # Basic structure for fallback
    if doc_type == 'proposal':
        return {
            "courses": [
                {
                    "title": "Research Methodology",
                    "description": "Foundational course in research methods and design",
                    "relevance": "Essential for conducting the proposed research",
                    "level": "Graduate"
                }
            ],
            "programs": ["Advanced Research Certificate"],
            "methodology_focus": ["Qualitative Methods", "Data Analysis"]
        }
    else:
        return {
            "courses": [
                {
                    "title": "Advanced Topics in " + ("Thesis" if doc_type == "thesis" else "Article") + " Research",
                    "objectives": ["Understand key research findings", "Apply methodologies", "Develop critical analysis skills"],
                    "audience": "Graduate",
                    "topics": ["Research methods", "Data analysis", "Critical evaluation"]
                }
            ],
            "programs": ["Specialized Graduate Program"],
            "interdisciplinary_opportunities": ["Cross-disciplinary research collaborations"]
        }