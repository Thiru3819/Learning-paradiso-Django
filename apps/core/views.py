from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.conf import settings
from .models import User, LoginAudit
from .forms import LoginForm
from django.utils import timezone


@require_http_methods(["GET", "POST"])
def login(request):
    """Handle user login."""
    if request.user.is_authenticated:
        if request.user.role == 'staff':
            return redirect('learning:staff_page')
        elif request.user.role == 'admin':
            return redirect('learning:admin_page')
        else:
            return redirect('learning:home')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].lower().strip()
            password = form.cleaned_data['password']
            role = form.cleaned_data['role'].lower().strip()
            
            try:
                user = User.objects.get(email=email, role=role)
                if user.check_password(password) and user.is_active:
                    auth_login(request, user)
                    user.last_login_at = timezone.now()
                    user.save(update_fields=['last_login_at'])
                    
                    # Record login audit
                    LoginAudit.objects.create(
                        user=user,
                        ip_address=get_client_ip(request),
                        user_agent=request.META.get('HTTP_USER_AGENT', ''),
                    )
                    
                    messages.success(request, f'Welcome back, {user.full_name}.')
                    
                    if user.role == 'staff':
                        return redirect('learning:staff_page')
                    elif user.role == 'admin':
                        return redirect('learning:admin_page')
                    else:
                        return redirect('learning:home')
            except User.DoesNotExist:
                pass
            
            messages.error(request, 'Invalid email, password, or role.')
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})


@require_http_methods(["GET"])
def logout(request):
    """Handle user logout."""
    auth_logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('core:login')


@require_http_methods(["GET"])
def db_check(request):
    """Check database connection status."""
    from django.http import JsonResponse
    
    try:
        user_count = User.objects.count()
        return JsonResponse({
            'connected': True,
            'database': settings.DATABASES['default']['NAME'],
            'total_users': user_count,
        })
    except Exception as e:
        return JsonResponse({
            'connected': False,
            'error': str(e),
        }, status=500)


def get_client_ip(request):
    """Get client IP address."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip
