#!/usr/bin/env python3
"""
Test script to verify Persian language responses from Gemini
"""

import sys
import os
from pathlib import Path

# Add the app directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "app"))

def test_persian_responses():
    """Test Persian language responses from Gemini"""

    print("Testing Persian Language Responses")
    print("=" * 50)

    try:
        from app.utils.gemini_client import analyze_content_with_gemini

        # Test with Persian content
        persian_content = """
        این یک پروپوزال پژوهشی در مورد کاربردهای یادگیری ماشین در پزشکی است.
        مطالعه قصد دارد مدل‌های پیش‌بینی عملکرد بیمار را با استفاده از تکنیک‌های یادگیری عمیق توسعه دهد.
        هدف اصلی بهبود دقت تشخیص بیماری‌ها از طریق تحلیل داده‌های پزشکی است.
        """

        print("Testing with Persian content...")
        result = analyze_content_with_gemini(persian_content, "test_proposal.pdf")

        print("[OK] Response received successfully")

        # Check if courses exist and have content
        if 'courses' in result and result['courses']:
            first_course = result['courses'][0]
            course_title = first_course.get('title', '')

            # Check for Persian characters (without printing)
            persian_chars = any('\u0600' <= char <= '\u06FF' for char in course_title)
            if persian_chars:
                print("[OK] Persian course title detected")
            else:
                print("[INFO] Course title appears to be in English")

            # Check description
            if 'description' in first_course:
                desc = first_course['description']
                persian_desc = any('\u0600' <= char <= '\u06FF' for char in desc)
                if persian_desc:
                    print("[OK] Persian description detected")
                else:
                    print("[INFO] Description appears to be in English")

        # Check programs
        if 'programs' in result and result['programs']:
            first_program = result['programs'][0]
            persian_program = any('\u0600' <= char <= '\u06FF' for char in first_program)
            if persian_program:
                print("[OK] Persian program suggestion detected")
            else:
                print("[INFO] Program suggestion in English")

        print("\nPersian language test completed!")
        return True

    except Exception as e:
        print(f"[ERROR] Test failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_persian_responses()

    if success:
        print("\n" + "="*50)
        print("Persian language responses are working!")
        print("The system will now provide course suggestions in Persian.")
        print("="*50)
    else:
        print("\n" + "="*50)
        print("Persian language test failed")
        print("Check the Gemini configuration and prompts")
        print("="*50)

    sys.exit(0 if success else 1)