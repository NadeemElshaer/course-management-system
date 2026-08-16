# نظام إدارة الكورسات (Course Management System)

مشروع Django كامل: Models, Relations, Views, URLs, Templates, Forms, Authentication.

## خطوات التشغيل

```bash
# 1. اعمل virtual environment (اختياري بس مستحسن)
python -m venv venv
source venv/bin/activate    # على ويندوز: venv\Scripts\activate

# 2. ثبّت المكتبات
pip install -r requirements.txt

# 3. اعمل الـ migrations
python manage.py makemigrations
python manage.py migrate

# 4. اعمل superuser عشان تدخل الـ admin وتضيف Instructors/Categories
python manage.py createsuperuser

# 5. شغل السيرفر
python manage.py runserver
```

بعد كده افتح:
- الموقع: http://127.0.0.1:8000/
- الأدمن: http://127.0.0.1:8000/admin/

## هيكل المشروع (Apps)

- **courses**: فيها `Instructor` (بيانات وصفية فقط، بتتضاف من الأدمن)، `Category` (bonus)، و`Course` (مرتبط بـ Instructor عن طريق ForeignKey — one-to-many).
- **accounts**: فيها `Student` (OneToOneField مع User)، والـ register/login/logout/profile.
- **enrollments**: فيها `Enrollment` (ForeignKey لـ Student و Course معاً = many-to-many من خلال جدول وسيط)، مع `unique_together` عشان الطالب ميتسجلش مرتين في نفس الكورس (bonus).

## إزاي تجرب المشروع

1. ادخل `/admin/` وضيف Instructor واحد أو أكتر، وCategory لو حابب.
2. ضيف Course وربطه بالـ Instructor.
3. من الموقع العادي، اعمل حساب جديد (`/accounts/register/`) — هيتعمل تلقائي Student مرتبط بالحساب.
4. من صفحة الكورس، اضغط "سجّل في الكورس".
5. من "ملفي الشخصي" هتلاقي الكورسات اللي مسجل فيها، وتقدر تعدل أو تلغي التسجيل.

## ملاحظة أمان

الملف `settings.py` فيه `SECRET_KEY` مؤقت و`DEBUG = True` — غيّرهم لو هترفع المشروع production.
