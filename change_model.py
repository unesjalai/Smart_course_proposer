#!/usr/bin/env python3
"""
Script to easily change LM Studio model settings
"""

import json
import sys
from pathlib import Path

def load_settings():
    """Load current settings"""
    settings_file = Path("settings.json")
    if settings_file.exists():
        with open(settings_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_settings(settings):
    """Save settings to file"""
    with open("settings.json", 'w', encoding='utf-8') as f:
        json.dump(settings, f, indent=2, ensure_ascii=False)

def change_model():
    """Interactive model change"""
    print("=== تغییر مدل LM Studio ===")
    print()

    # Load current settings
    settings = load_settings()

    if not settings:
        print("فایل settings.json یافت نشد!")
        return

    current_model = settings.get("lm_studio", {}).get("model", "نامشخص")
    print(f"مدل فعلی: {current_model}")
    print()

    # Show available models
    print("مدل‌های پیشنهادی:")
    print("1. google/gemma-3-1b (سبک - انتخاب فعلی)")
    print("2. microsoft/phi-2 (سبک)")
    print("3. mistral/mistral-7b-instruct-v0.1 (متوسط)")
    print("4. meta/llama-2-13b-chat (متوسط)")
    print("5. microsoft/wizardlm-2-8x22b (تحلیل علمی)")
    print("6. مدل سفارشی")
    print()

    choice = input("انتخاب شما (1-6): ").strip()

    model_map = {
        "1": "google/gemma-3-1b",
        "2": "microsoft/phi-2",
        "3": "mistral/mistral-7b-instruct-v0.1",
        "4": "meta/llama-2-13b-chat",
        "5": "microsoft/wizardlm-2-8x22b"
    }

    if choice in model_map:
        new_model = model_map[choice]
    elif choice == "6":
        new_model = input("نام مدل جدید را وارد کنید: ").strip()
    else:
        print("انتخاب نامعتبر!")
        return

    # Update settings
    if "lm_studio" not in settings:
        settings["lm_studio"] = {}

    settings["lm_studio"]["model"] = new_model

    # Ask for additional settings
    print()
    print("تنظیمات پیشرفته (Enter برای حفظ مقدار فعلی):")

    current_temp = settings["lm_studio"].get("temperature", 0.7)
    temp = input(f"دما (temperature) [{current_temp}]: ").strip()
    if temp:
        try:
            settings["lm_studio"]["temperature"] = float(temp)
        except ValueError:
            print("مقدار نامعتبر، مقدار فعلی حفظ شد")

    current_tokens = settings["lm_studio"].get("max_tokens", 2000)
    tokens = input(f"حداکثر توکن (max_tokens) [{current_tokens}]: ").strip()
    if tokens:
        try:
            settings["lm_studio"]["max_tokens"] = int(tokens)
        except ValueError:
            print("مقدار نامعتبر، مقدار فعلی حفظ شد")

    # Save settings
    save_settings(settings)

    print()
    print("✅ تنظیمات با موفقیت ذخیره شد!")
    print(f"مدل جدید: {new_model}")
    print()
    print("نکات مهم:")
    print("1. LM Studio را دوباره راه‌اندازی کنید")
    print("2. مدل جدید را دانلود و بارگذاری کنید")
    print("3. سرور را شروع کنید")
    print("4. برنامه را تست کنید")

def show_current_settings():
    """Show current settings"""
    print("=== تنظیمات فعلی ===")

    settings = load_settings()
    if not settings:
        print("فایل settings.json یافت نشد!")
        return

    lm_studio = settings.get("lm_studio", {})
    print(f"مدل: {lm_studio.get('model', 'نامشخص')}")
    print(f"URL: {lm_studio.get('url', 'نامشخص')}")
    print(f"دما: {lm_studio.get('temperature', 'نامشخص')}")
    print(f"حداکثر توکن: {lm_studio.get('max_tokens', 'نامشخص')}")
    print(f"Timeout: {lm_studio.get('timeout', 'نامشخص')}")

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "show":
            show_current_settings()
        elif sys.argv[1] == "change":
            change_model()
        else:
            print("Usage: python change_model.py [show|change]")
    else:
        print("=== مدیریت مدل LM Studio ===")
        print("1. نمایش تنظیمات فعلی")
        print("2. تغییر مدل")
        print()

        choice = input("انتخاب شما (1-2): ").strip()

        if choice == "1":
            show_current_settings()
        elif choice == "2":
            change_model()
        else:
            print("انتخاب نامعتبر!")

if __name__ == "__main__":
    main()