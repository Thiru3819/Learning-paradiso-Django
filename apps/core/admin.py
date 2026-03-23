from django.contrib import admin
from django.utils.html import format_html
from .models import User, LoginAudit


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'full_name', 'role', 'is_active', 'created_at', 'last_login_at')
    list_filter = ('role', 'is_active', 'created_at')
    search_fields = ('email', 'full_name')
    fieldsets = (
        (None, {'fields': ('email', 'full_name', 'password')}),
        ('Permissions', {'fields': ('is_active', 'is_superuser', 'is_staff')}),
        ('Role', {'fields': ('role',)}),
        ('Audit', {'fields': ('created_at', 'last_login_at'), 'classes': ('collapse',)}),
    )
    readonly_fields = ('created_at', 'last_login_at')
    ordering = ['-created_at']


@admin.register(LoginAudit)
class LoginAuditAdmin(admin.ModelAdmin):
    list_display = ('user', 'login_at', 'ip_address', 'user_agent_short')
    list_filter = ('login_at', 'user')
    search_fields = ('user__email', 'ip_address')
    readonly_fields = ('login_at',)
    date_hierarchy = 'login_at'
    
    def user_agent_short(self, obj):
        return obj.user_agent[:50] + '...' if obj.user_agent and len(obj.user_agent) > 50 else obj.user_agent
    user_agent_short.short_description = 'User Agent'
