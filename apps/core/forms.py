from django import forms
from django.contrib.auth import authenticate
from .models import User


class LoginForm(forms.Form):
    """Form for user login."""
    
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('staff', 'Staff'),
        ('admin', 'Admin'),
    ]
    
    email = forms.EmailField(
        max_length=160,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email',
            'autocomplete': 'email',
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password',
            'autocomplete': 'current-password',
        })
    )
    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control',
        })
    )
    
    def clean(self):
        """Validate login credentials."""
        cleaned_data = super().clean()
        email = cleaned_data.get('email', '').lower().strip()
        password = cleaned_data.get('password', '')
        role = cleaned_data.get('role', '').lower().strip()
        
        if email and password and role:
            try:
                user = User.objects.get(email=email, role=role)
                if not user.check_password(password):
                    raise forms.ValidationError(
                        "Invalid email, password, or role.",
                        code='invalid_login',
                    )
                if not user.is_active:
                    raise forms.ValidationError(
                        "This account is inactive.",
                        code='inactive_account',
                    )
            except User.DoesNotExist:
                raise forms.ValidationError(
                    "Invalid email, password, or role.",
                    code='invalid_login',
                )
        
        return cleaned_data
