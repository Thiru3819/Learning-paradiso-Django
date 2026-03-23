# SATGE-1 Django - Quick Reference Guide

## 🚀 Installation (Copy-Paste)

### Windows
```batch
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py init_lms --demo
python manage.py runserver
```

### Linux/Mac
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py init_lms --demo
python manage.py runserver
```

Then open: **http://localhost:8000**

---

## 📝 Demo Credentials

| Role | Email | Password |
|------|-------|----------|
| Staff | teacher@lms.com | password123 |
| Student | student@lms.com | password123 |
| Admin | (create via `createsuperuser`) | (your choice) |

---

## 🔗 Key URLs

| URL | Purpose |
|-----|---------|
| `/` | Home (topics list) |
| `/login/` | Login page |
| `/logout/` | Logout |
| `/topic/<slug>/` | View topic |
| `/staff/` | Staff dashboard |
| `/admin/` | Admin dashboard |
| `/messages/` | Messages list |
| `/messages/thread/<user-id>/` | View conversation |
| `/admin/` | Django admin panel |

---

## 💾 Database Models

### User (in `core.models`)
```python
class User:
    email              # unique
    full_name
    password_hash
    role              # student, staff, admin
    is_active
    last_login_at
```

### Topic (in `learning.models`)
```python
class Unit:
    name
    slug              # unique
    order

class Topic:
    unit -FK-> Unit
    name
    slug              # unique
    order
    video_url

class MCQQuestion:
    topic -FK-> Topic
    question_text
    option_a, b, c, d
    correct_option    # a, b, c, or d
    order

class MCQAttempt:
    student -FK-> User
    topic -FK-> Topic
    responses         # JSON: {question_id: option}
    score
    percentage
    passed            # 80%+
```

### Messaging (in `messaging.models`)
```python
class DirectMessage:
    sender -FK-> User
    recipient -FK-> User
    subject
    content
    is_read

class MessageThread:
    user1 -FK-> User
    user2 -FK-> User
    last_message_at
```

---

## 📝 Common Django Commands

```bash
# Create superuser for admin
python manage.py createsuperuser

# Make migrations from model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Interactive Python shell with Django context
python manage.py shell

# Collect static files (production)
python manage.py collectstatic --noinput

# Run local dev server
python manage.py runserver

# Run tests
python manage.py test

# Initialize demo data
python manage.py init_lms --demo
```

---

## 🔍 Shell Cheatsheet

In `python manage.py shell`:

```python
from apps.core.models import User
from apps.learning.models import Topic, Unit, MCQQuestion, MCQAttempt

# Create user
user = User.objects.create(
    email='new@example.com',
    full_name='John Doe',
    role='student'
)
user.set_password('password123')
user.save()

# Query users
students = User.objects.filter(role='student')
user = User.objects.get(email='teacher@lms.com')

# Create topic
unit = Unit.objects.create(
    name='My Unit',
    slug='my-unit',
    order=1
)

topic = Topic.objects.create(
    unit=unit,
    name='My Topic',
    slug='my-topic',
    order=1
)

# Create MCQ
question = MCQQuestion.objects.create(
    topic=topic,
    question_text='What is 2+2?',
    option_a='3',
    option_b='4',
    option_c='5',
    option_d='6',
    correct_option='b'
)

# Get topic attempts
attempts = MCQAttempt.objects.filter(topic=topic)
latest = attempts.latest('attempted_at')
print(f"Last score: {latest.percentage}%")
```

---

## 🛠️ Custom Setup

### Create New User in Admin

1. Go to `http://localhost:8000/admin`
2. Click "Users" → "Add User"
3. Fill in email, full name, password, role

### Create New Topic in Admin

1. Go to `/admin/learning/unit/` → Create Unit
2. Go to `/admin/learning/topic/` → Create Topic (assign to unit)
3. Go to `/admin/learning/textcontent/` → Add content
4. Go to `/admin/learning/mcqquestion/` → Add questions

### Enable SSL (Production)

```python
# In config/settings.py
DEBUG = False
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: django` | Run `pip install -r requirements.txt` |
| `No such table` | Run `python manage.py migrate` |
| Database connection error | Check MySQL is running, verify `.env` |
| Static files missing | Run `python manage.py collectstatic` |
| Port 8000 in use | Try `python manage.py runserver 8001` |
| Permission denied on scripts | Run `chmod +x setup.sh` on Linux/Mac |

---

## 📦 Project Size

| Component | Lines of Code |
|-----------|---------------|
| Config | ~250 |
| Core app | ~200 |
| Learning app | ~300 |
| Messaging app | ~150 |
| Templates | ~800 |
| Documentation | ~500 |
| **Total** | **~2,200** |

**Less boilerplate than Flask version + includes admin!**

---

## 🔐 Security Checklist

- ✓ CSRF protection (auto Django)
- ✓ SQL injection prevention (ORM)
- ✓ Secure password hashing
- ✓ Session security
- ✓ XFrame protection
- ✓ Content Security Policy
- ✓ Clickjacking protection

To enable SSL in production:
```bash
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
```

---

## 🚢 Production Deployment

```bash
# 1. Install Gunicorn
pip install gunicorn

# 2. Collect static files
python manage.py collectstatic --noinput

# 3. Run with Gunicorn
gunicorn config.wsgi --workers 4 --bind 0.0.0.0:8000

# 4. Use Nginx as reverse proxy
# (See README.md for Nginx config)
```

---

## 📚 File Organization Guide

```
To add a new feature:

1. Create app (if needed):
   python manage.py startapp feature_name

2. Define models in apps/feature_name/models.py

3. Register in apps/feature_name/admin.py:
   @admin.register(MyModel)
   class MyModelAdmin(admin.ModelAdmin):
       pass

4. Create views in apps/feature_name/views.py

5. Add URLs in apps/feature_name/urls.py

6. Include in config/urls.py:
   path('feature/', include('apps.feature_name.urls'))

7. Create templates in templates/feature_name/
```

---

## 🔗 Useful Links

- Django Docs: https://docs.djangoproject.com/
- Django Models: https://docs.djangoproject.com/en/stable/topics/db/models/
- Django ORM: https://docs.djangoproject.com/en/stable/topics/db/queries/
- Bootstrap Docs: https://getbootstrap.com/

---

## 📋 Environment Variables (.env)

```env
# Django
DEBUG=True
DJANGO_SECRET_KEY=your-random-secret-key

# Database
DATABASE_ENGINE=django.db.backends.mysql
DATABASE_NAME=ai_lms
DATABASE_USER=root
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=3306

# Security
SECURE_SSL_REDIRECT=False
SESSION_COOKIE_SECURE=False
```

---

## 💡 Tips & Tricks

1. **Auto-reload on changes**:
   ```bash
   python manage.py runserver --reload
   ```

2. **See SQL queries** (dev only):
   ```python
   from django.db import connection
   print(connection.queries)
   ```

3. **Create fake data** for testing:
   ```python
   from apps.learning.models import Topic
   topic = Topic.objects.create(...)
   ```

4. **Use Django debug toolbar** (dev):
   ```bash
   pip install django-debug-toolbar
   ```

5. **Check all model fields**:
   ```python
   User._meta.fields
   ```

---

## 🎯 Next Steps

1. ✅ Install and run
2. ✅ Create admin account
3. ✅ Create demo content
4. 📝 Customize branding (edit `base.html`)
5. 📝 Add more topics via admin
6. 📝 Deploy to production

**Happy Learning! 🎓**
