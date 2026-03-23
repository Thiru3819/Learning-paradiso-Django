from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    """Custom User model with extended fields."""
    
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('staff', 'Staff'),
        ('admin', 'Admin'),
    )
    
    full_name = models.CharField(max_length=120)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    is_active = models.BooleanField(default=True)
    last_login_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.full_name or self.email
    
    @property
    def is_staff_member(self):
        return self.role == 'staff'
    
    @property
    def is_admin_member(self):
        return self.role == 'admin'
    
    @property
    def is_student_member(self):
        return self.role == 'student'


class LoginAudit(models.Model):
    """Login audit trail for tracking user access."""
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='login_audits')
    login_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.CharField(max_length=64, null=True, blank=True)
    user_agent = models.CharField(max_length=255, null=True, blank=True)
    
    class Meta:
        db_table = 'login_audit'
        ordering = ['-login_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.login_at}"
