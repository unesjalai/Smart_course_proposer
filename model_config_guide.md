# راهنمای تنظیم مدل در سیستم تحلیل محتوای آکادمیک

## 📋 تنظیمات مدل در فایل settings.json

فایل `settings.json` در ریشه پروژه قرار دارد و تنظیمات مدل را کنترل می‌کند.

### ساختار فایل تنظیمات

```json
{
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
    "enable_fallback_responses": true,
    "log_analysis": true
  }
}
```

## 🔧 تغییر مدل

### روش ۱: ویرایش مستقیم فایل settings.json

1. فایل `settings.json` را باز کنید
2. قسمت `"model"` را تغییر دهید:
```json
"model": "نام-مدل-جدید"
```

### روش ۲: استفاده از اسکریپت پایتون

```python
from app.config import update_model_settings

# تغییر مدل به مدل جدید
update_model_settings("microsoft/wizardlm-2-8x22b")
```

## 📊 مدل‌های پیشنهادی برای LM Studio

### مدل‌های سبک (برای سیستم‌های ضعیف)
- `google/gemma-3-1b` ⭐ (انتخاب فعلی شما)
- `microsoft/phi-2`
- `mistral/mistral-7b-instruct-v0.1`

### مدل‌های متوسط
- `meta/llama-2-13b-chat`
- `microsoft/wizardlm-2-8x22b`
- `xwin-lm/xwin-lm-13b-v0.1`

### مدل‌های سنگین (نیاز به GPU قدرتمند)
- `meta/llama-2-70b-chat`
- `microsoft/wizardlm-2-70b`

## ⚙️ تنظیمات پیشرفته

### پارامترهای مهم

- **temperature**: میزان خلاقیت پاسخ‌ها (0.1-1.0)
  - پایین: پاسخ‌های دقیق‌تر و قابل پیش‌بینی
  - بالا: پاسخ‌های خلاقانه‌تر

- **max_tokens**: حداکثر طول پاسخ (1000-4000)

- **timeout**: زمان انتظار برای پاسخ (30-120 ثانیه)

- **threads**: تعداد هسته‌های CPU برای پردازش

### تنظیمات بهینه برای مدل شما

```json
{
  "lm_studio": {
    "model": "google/gemma-3-1b",
    "temperature": 0.7,
    "max_tokens": 1500,
    "timeout": 45,
    "threads": 4
  }
}
```

## 🚀 راه‌اندازی مدل جدید

### مرحله ۱: دانلود مدل در LM Studio
1. LM Studio را اجرا کنید
2. تب "My Models" را انتخاب کنید
3. نام مدل را جستجو کنید
4. دانلود کنید

### مرحله ۲: تنظیمات فایل settings.json
```json
{
  "lm_studio": {
    "model": "نام-مدل-جدید"
  }
}
```

### مرحله ۳: راه‌اندازی سرور
1. مدل را در LM Studio بارگذاری کنید
2. سرور را شروع کنید
3. برنامه را تست کنید

## 🔍 تست تنظیمات

### اجرای تست اتصال
```bash
cd academic_analyzer
python -c "from app.config import LM_STUDIO_MODEL; print(f'Current model: {LM_STUDIO_MODEL}')"
```

### بررسی تنظیمات کامل
```python
from app.config import SETTINGS
import json
print(json.dumps(SETTINGS, indent=2, ensure_ascii=False))
```

## 📝 نکات مهم

- همیشه پس از تغییر مدل، سرور LM Studio را دوباره راه‌اندازی کنید
- مدل‌های بزرگ‌تر دقت بالاتری دارند اما کندتر هستند
- برای متون فارسی از مدل‌های چندزبانه استفاده کنید
- تنظیمات را backup بگیرید قبل از تغییرات

## 🆘 عیب‌یابی

### مشکل: مدل بارگذاری نمی‌شود
```
علت: فضای دیسک کافی نیست یا مدل خراب است
راه‌حل: فضای دیسک را چک کنید و مدل را دوباره دانلود کنید
```

### مشکل: پاسخ‌های کند
```
علت: مدل سنگین یا تنظیمات threads کم
راه‌حل: مدل سبک‌تر انتخاب کنید یا threads را افزایش دهید
```

### مشکل: خطای اتصال
```
علت: سرور LM Studio اجرا نیست
راه‌حل: سرور را راه‌اندازی کنید و پورت ۱۲۳۴ را چک کنید
```

## 🎯 مدل‌های مخصوص تحلیل آکادمیک

### برای تحلیل متون علمی
- `microsoft/wizardlm-2-8x22b` - عالی برای تحلیل علمی
- `xwin-lm/xwin-lm-13b-v0.1` - مناسب برای پژوهش‌های آکادمیک
- `meta/llama-2-13b-chat` - متعادل و خوب

### برای متون فارسی
- مدل‌های مبتنی بر Llama 2 یا Mistral
- مدل‌های چندزبانه مانند XWin-LM
- مدل‌های Google مانند Gemma

حالا می‌توانید مدل `google/gemma-3-1b` را تست کنید!