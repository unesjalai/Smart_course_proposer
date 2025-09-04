#!/usr/bin/env python3
"""
Test script for Gemini API integration
"""

import sys
import os
from pathlib import Path

# Add the app directory to Python path
sys.path.insert(0, str(Path(__file__).parent / "app"))

def test_gemini_integration():
    """Test Gemini API integration"""

    print("Testing Gemini API Integration")
    print("=" * 50)

    try:
        # Test configuration loading
        from app.config import GEMINI_API_KEY, GEMINI_MODEL, LLM_PROVIDER
        print(f"[OK] Provider: {LLM_PROVIDER}")
        print(f"[OK] Model: {GEMINI_MODEL}")
        print(f"[OK] API Key configured: {'Yes' if GEMINI_API_KEY != 'YOUR_GEMINI_API_KEY_HERE' else 'No'}")

        # Test Gemini client import
        from app.utils.gemini_client import analyze_content_with_gemini
        print("[OK] Gemini client imported successfully")

        # Test with sample content
        sample_content = """
        This is a research proposal about machine learning applications in healthcare.
        The study aims to develop predictive models for patient outcomes using deep learning techniques.
        """

        print("\nTesting Gemini API call...")
        try:
            result = analyze_content_with_gemini(sample_content, "test_proposal.pdf")
            print("[OK] Gemini API call successful!")
            print(f"Result keys: {list(result.keys()) if isinstance(result, dict) else 'Not a dict'}")

            if 'courses' in result:
                print(f"[OK] Found {len(result['courses'])} course suggestions")
            if 'programs' in result:
                print(f"[OK] Found {len(result['programs'])} program suggestions")

        except Exception as e:
            print(f"[ERROR] Gemini API call failed: {str(e)}")
            return False

        print("\nGemini integration test completed successfully!")
        print("\nConfiguration Summary:")
        print(f"- Provider: {LLM_PROVIDER}")
        print(f"- Model: {GEMINI_MODEL}")
        print("- API Key: Configured")
        print("- Client: Working")
        print("- API Call: Successful")

        return True

    except ImportError as e:
        print(f"[ERROR] Import error: {e}")
        print("Make sure google-generativeai is installed: pip install google-generativeai")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = test_gemini_integration()

    if success:
        print("\n" + "="*50)
        print("Gemini API is ready to use!")
        print("You can now upload files and get AI-powered analysis")
        print("="*50)
    else:
        print("\n" + "="*50)
        print("Gemini integration test failed")
        print("Check your configuration and try again")
        print("="*50)

    sys.exit(0 if success else 1)