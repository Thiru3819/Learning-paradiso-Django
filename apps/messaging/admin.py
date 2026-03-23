from django.contrib import admin
from .models import DirectMessage, MessageThread


@admin.register(DirectMessage)
class DirectMessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'recipient', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('sender__email', 'recipient__email', 'subject', 'content')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'


@admin.register(MessageThread)
class MessageThreadAdmin(admin.ModelAdmin):
    list_display = ('user1', 'user2', 'last_message_at')
    list_filter = ('last_message_at',)
    search_fields = ('user1__email', 'user2__email')
    readonly_fields = ('last_message_at',)
