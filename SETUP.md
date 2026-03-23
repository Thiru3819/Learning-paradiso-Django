# SATGE-1 Django Setup Guide

## Quick Start (5 minutes)

### 1. Install Python & Dependencies
```bash
# Verify Python 3.9+
python --version

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install packages
pip install -r requirements.txt
```

### 2. Configure Database
Create `.env` from `.env.example` and update:
```env
DATABASE_PASSWORD=your_mysql_password
DJANGO_SECRET_KEY=generate-a-random-secret-key
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Demo Content
```bash
python manage.py init_lms --demo
```

### 5. Start Server
```bash
python manage.py runserver
```

Open: http://localhost:8000

---

## Default Demo Credentials

**Staff/Teacher**
- Email: teacher@lms.com
- Password: password123
- Role: Staff

**Student**
- Email: student@lms.com
- Password: password123
- Role: Student

---

## Directory Structure

```
SATGE-1-Django/
├── config/              # Django configuration
├── apps/
│   ├── core/           # Users & auth
│   ├── learning/       # Topics & content
│   └── messaging/      # Direct messages
├── templates/          # HTML templates
├── static/             # CSS, JS, uploads
├── manage.py           # Django CLI
└── requirements.txt    # Dependencies
```

---

## Common Commands

```bash
# Create superuser for admin panel
python manage.py createsuperuser

# Apply migrations
python manage.py migrate

# Create migrations from model changes
python manage.py makemigrations

# Run development server
python manage.py runserver

# Open Django shell
python manage.py shell

# Create demo data
python manage.py init_lms --demo

# Collect static files (production)
python manage.py collectstatic --noinput
```

---

## Admin Panel

Access at: http://localhost:8000/admin

From shell, create superuser:
```bash
python manage.py createsuperuser
```

Then:
- Manage Users (create staff, students)
- Create Curriculum (departments, units, topics)
- Add MCQ Questions
- View Login Audit Trail

---

## Key Differences from Flask Version

| Aspect | Flask | Django |
|--------|-------|--------|
| **ORM** | Raw SQL/pymysql | Django ORM |
| **Forms** | Manual validation | Django Forms |
| **Admin** | Manual pages | Django admin included |
| **Migrations** | Manual schema | Django migrations |
| **Sessions** | Flask-session | Django sessions |
| **Templates** | Jinja2 | Django templating |

---

## Customization Tips

### Add a New Feature

1. **Create App** (if needed):
   ```bash
   python manage.py startapp app_name
   ```

2. **Define Models** in `models.py`

3. **Register in Admin** in `admin.py`:
   ```python
   @admin.register(MyModel)
   class MyModelAdmin(admin.ModelAdmin):
       list_display = ('field1', 'field2')
   ```

4. **Create Views** in `views.py`

5. **Add URLs** in `urls.py`

6. **Make Templates** in `templates/`

### Database Queries

```python
# Create
User.objects.create(email='new@example.com', full_name='John')

# Read
user = User.objects.get(email='test@example.com')
users = User.objects.filter(role='student')

# Update
user.full_name = 'New Name'
user.save()

# Delete
user.delete()
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'django'"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "MySQL connection refused"
```bash
# Check MySQL is running
mysql -u root -p

# Or use SQLite for development
# Update DATABASE in settings.py:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### "No such table" error
```bash
python manage.py migrate
```

### Static files not loading
```bash
python manage.py collectstatic
```

---

## Production Checklist

- [ ] Set `DEBUG = False` in settings.py
- [ ] Generate secure `DJANGO_SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Enable `SECURE_SSL_REDIRECT = True`
- [ ] Enable `SESSION_COOKIE_SECURE = True`
- [ ] Run `python manage.py collectstatic`
- [ ] Use Gunicorn or similar WSGI server
- [ ] Set up Nginx as reverse proxy
- [ ] Configure SSL certificate
- [ ] Set up database backups

---

## Next Steps

1. ✅ Set up development environment
2. ✅ Create admin account
3. ✅ Create demo data
4. 📋 Customize branding/styling
5. 📋 Add more curriculum content
6. 📋 Deploy to production

---

For detailed documentation, see README.md
