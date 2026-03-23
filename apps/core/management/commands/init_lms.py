"""
Commands to easily manage the SATGE-1 Django LMS.
Run with: python manage.py <command>
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from apps.core.models import User
from apps.learning.models import Department, Subject, Unit, Topic, MCQQuestion
import os


class Command(BaseCommand):
    help = 'Initialize SATGE-1 with demo data'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--demo',
            action='store_true',
            help='Create demo users and content',
        )
    
    def handle(self, *args, **options):
        if options['demo']:
            self.create_demo_data()
        else:
            self.create_admin_user()
    
    def create_admin_user(self):
        """Create initial admin user."""
        if User.objects.filter(role='admin').exists():
            self.stdout.write(self.style.WARNING('Admin user already exists'))
            return
        
        email = input('Enter admin email: ')
        full_name = input('Enter full name: ')
        password = input('Enter password: ')
        
        User.objects.create(
            email=email,
            full_name=full_name,
            password=make_password(password),
            role='admin',
            is_staff=True,
            is_superuser=True,
        )
        
        self.stdout.write(self.style.SUCCESS('Admin user created successfully'))
    
    def create_demo_data(self):
        """Create demo users and content."""
        # Create users
        staff_user, _ = User.objects.get_or_create(
            email='teacher@lms.com',
            defaults={
                'full_name': 'Dr. OS Teacher',
                'password': make_password('password123'),
                'role': 'staff',
            }
        )
        
        student_user, _ = User.objects.get_or_create(
            email='student@lms.com',
            defaults={
                'full_name': 'John Student',
                'password': make_password('password123'),
                'role': 'student',
            }
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Demo users created'))
        
        # Create department
        dept, _ = Department.objects.get_or_create(
            code='IT',
            defaults={'name': 'Information Technology'}
        )
        
        # Create subject
        subject, _ = Subject.objects.get_or_create(
            code='CS2254',
            defaults={
                'department': dept,
                'name': 'Operating Systems'
            }
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Department and Subject created'))
        
        # Create units
        units = [
            ('Introduction to OS', 'introduction-to-os'),
            ('Process Management', 'process-management'),
            ('Memory Management', 'memory-management'),
            ('File Management', 'file-management'),
        ]
        
        for name, slug in units:
            unit, _ = Unit.objects.get_or_create(
                slug=slug,
                defaults={
                    'name': name,
                    'order': units.index((name, slug)) + 1
                }
            )
            
            # Create topic
            topic_name = f'Introduction to {name}'
            topic, _ = Topic.objects.get_or_create(
                slug=f'{slug}-overview',
                defaults={
                    'unit': unit,
                    'name': topic_name,
                    'order': 1,
                }
            )
            
            # Create MCQ questions
            for i in range(3):
                MCQQuestion.objects.get_or_create(
                    topic=topic,
                    question_text=f'Sample MCQ Question {i+1} for {topic.name}',
                    defaults={
                        'option_a': 'Option A',
                        'option_b': 'Option B',
                        'option_c': 'Option C',
                        'option_d': 'Option D',
                        'correct_option': 'a',
                        'explanation': 'This is the correct answer because...',
                        'order': i + 1,
                        'created_by': staff_user,
                    }
                )
        
        self.stdout.write(self.style.SUCCESS('✓ Units, Topics, and MCQ Questions created'))
        
        self.stdout.write(self.style.SUCCESS(
            '\n' + '='*50 + '\n' +
            'Demo data created successfully!\n' +
            'Login with:\n' +
            '  Email: teacher@lms.com (Staff)\n' +
            '  Email: student@lms.com (Student)\n' +
            '  Password: password123\n' +
            '='*50
        ))
