# Learning Paradiso - Django Version

A Django-based Learning Management System (LMS) for department-level learning management with role-based access (Student, Staff, Admin).

## Features

✨ **Student Features**
- Browse organized units and topics
- Access unlocked topics (based on MCQ performance)
- Take MCQ assessments with instant scoring
- Save personal notes for each topic
- Bookmark important topics
- Direct messaging with staff

✨ **Staff Features**
- Create and manage curriculum (units, topics, content)
- Upload educational content (text, PDFs, images)
- Create and manage MCQ questions
- View student performance analytics
- Communicate with students via direct messaging

✨ **Admin Features**
- Manage user accounts (students, staff, admins)
- Manage curriculum and departments
- View system-wide analytics and reports
- Manage user roles and permissions
- Access Django admin for detailed management

## Project Structure

```
SATGE-1-Django/
├── config/              # Django project settings
│   ├── settings.py      # Project settings
│   ├── urls.py          # URL routing
│   ├── wsgi.py          # WSGI application
│   └── context_processors.py
├── apps/
│   ├── core/            # User authentication & models
│   │   ├── models.py    # User, LoginAudit
│   │   ├── views.py     # Login, logout
│   │   └── urls.py
│   ├── learning/        # Topics, content, assessments
│   │   ├── models.py    # Topic, Unit, MCQQuestion, etc.
│   │   ├── views.py     # Learning pages & APIs
│   │   └── forms.py
│   └── messaging/       # Direct messaging
│       ├── models.py    # DirectMessage, MessageThread
│       └── views.py
├── templates/           # HTML templates
├── static/              # CSS, JS, images
└── manage.py            # Django management tool
```

## Installation & Setup

### Prerequisites
- Python 3.9+
- MySQL 8.0+
- pip

### Step 1: Create Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables
```bash
# Copy the example file
copy .env.example .env

# Edit .env with your database credentials
DJANGO_SECRET_KEY=your-secret-key-here
DATABASE_PASSWORD=your_mysql_password
```

### Step 4: Create MySQL Database
```sql
CREATE DATABASE ai_lms;
CREATE USER 'lms_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON ai_lms.* TO 'lms_user'@'localhost';
FLUSH PRIVILEGES;
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### Step 7: Create Initial Data
```bash
python manage.py shell
```

Then in the shell:
```python
from apps.core.models import User
from apps.learning.models import Department, Subject, Unit, Topic
from django.contrib.auth.hashers import make_password

# Create staff user
User.objects.create(
    email='teacher@lms.com',
    full_name='OS Teacher',
    password=make_password('password123'),
    role='staff',
)

# Create student user
User.objects.create(
    email='student@lms.com',
    full_name='OS Student',
    password=make_password('password123'),
    role='student',
)

# Create department
dept = Department.objects.create(
    name='Information Technology',
    code='IT'
)

# Create subject
Subject.objects.create(
    department=dept,
    name='Operating Systems',
    code='CS2254'
)

# Create unit
unit = Unit.objects.create(
    name='Introduction',
    slug='introduction',
    order=1
)

# Create topic
Topic.objects.create(
    unit=unit,
    name='What is an OS?',
    slug='what-is-os',
    order=1
)
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

Visit: `http://localhost:8000`

## Admin Interface

Access the admin panel at: `http://localhost:8000/admin`

Use your superuser credentials to:
- Create and manage users
- Manage curriculum (departments, subjects, units, topics)
- Create MCQ questions
- View audit logs and analytics

## API Endpoints

### Authentication
- `POST /login/` - User login
- `GET /logout/` - User logout
- `GET /db-check/` - Check database connection

### Learning
- `GET /` - Home (all topics)
- `GET /topic/<slug>/` - View topic with content and MCQ
- `POST /api/mcq-attempt/` - Submit MCQ answers (JSON)
- `GET /staff/` - Staff dashboard
- `GET /admin/` - Admin dashboard

### Messaging
- `GET /messages/` - View message threads
- `GET /messages/thread/<user_id>/` - View conversation
- `POST /messages/send/` - Send message (JSON)

## Database Schema

### Users Table
```sql
- id (PK)
- email (UNIQUE)
- full_name
- password_hash
- role (student/staff/admin)
- is_active
- created_at
- last_login_at
```

### Topics & Content
- Unit (chapters)
- Topic (with video URLs)
- TextContent (explanation, examples, analogy)
- NotesImage (associated images)
- Bookmark (user bookmarks)

### Assessments
- MCQQuestion (questions per topic)
- MCQAttempt (student responses & scores)

### Communication
- DirectMessage (messages between users)
- MessageThread (conversation threads)
- LoginAudit (access tracking)

## Key Features

### Topic Access Control
Students unlock topics by scoring 80% or higher on the previous topic's MCQ assessment. The first topic is always accessible.

### Role-Based Views
- **Student**: View topics, take assessments, save notes
- **Staff**: Create content, manage MCQs, view analytics
- **Admin**: Manage all users, curriculum, system settings

### Security
- CSRF protection
- Session-based authentication
- Secure password hashing with Django's built-in system
- XFrame and Content Security Policy headers
- SQL injection prevention via ORM

## Production Deployment

### Using Gunicorn & Nginx

1. **Collect static files:**
   ```bash
   python manage.py collectstatic --noinput
   ```

2. **Run with Gunicorn:**
   ```bash
   gunicorn config.wsgi --workers 4 --bind 0.0.0.0:8000
   ```

3. **Update settings for production:**
   ```python
   DEBUG = False
   SECURE_SSL_REDIRECT = True
   SESSION_COOKIE_SECURE = True
   CSRF_COOKIE_SECURE = True
   ALLOWED_HOSTS = ['yourdomain.com']
   ```

## Troubleshooting

### Database Connection Error
- Check MySQL is running
- Verify credentials in `.env`
- Run `python manage.py migrate`

### Static Files Not Loading
- Run `python manage.py collectstatic`
- Check `STATIC_ROOT` and `STATIC_URL` in settings

### Login Issues
- Ensure users exist with correct role in database
- Verify password was hashed correctly
- Check `AUTH_USER_MODEL` setting

## Converting from Flask

This Django version maintains feature parity with the original Flask LMS:

| Feature | Flask | Django |
|---------|-------|--------|
| Authentication | Flask-login | Django auth |
| Database ORM | Direct SQL | Django ORM |
| Templates | Jinja2 | Django templates |
| Forms | Manual | Django Forms |
| Admin Panel | Manual | Django admin |
| Routing | Flask routes | Django URLs |

## Contributing

To extend the project:

1. Create a new app: `python manage.py startapp app_name`
2. Define models in `models.py`
3. Register in Django admin
4. Create views and URL patterns
5. Add templates to `templates/`

## Support

For issues or questions:
- Check Django documentation: https://docs.djangoproject.com/
- Review settings.py for configuration
- Check app-specific README files

## License

This project is part of the SATGE-1 LMS initiative.

---

**Built with Django and ❤️**
