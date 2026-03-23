from django.contrib import admin
from .models import (
    Unit, Topic, TextContent, MCQQuestion, MCQAttempt,
    StudentNote, Bookmark, Department, Subject, NotesImage
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'created_at')
    search_fields = ('name', 'code')
    ordering = ['name']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'department', 'created_at')
    list_filter = ('department',)
    search_fields = ('name', 'code')
    ordering = ['department', 'code']


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    ordering = ['order', 'name']


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('name', 'unit', 'slug', 'order', 'created_at')
    list_filter = ('unit',)
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    ordering = ['unit', 'order', 'name']


@admin.register(TextContent)
class TextContentAdmin(admin.ModelAdmin):
    list_display = ('topic', 'created_by', 'created_at')
    list_filter = ('created_at', 'created_by')
    search_fields = ('topic__name',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(NotesImage)
class NotesImageAdmin(admin.ModelAdmin):
    list_display = ('topic', 'caption', 'order', 'created_at')
    list_filter = ('topic',)
    ordering = ['topic', 'order']


@admin.register(MCQQuestion)
class MCQQuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text_short', 'topic', 'created_by', 'created_at')
    list_filter = ('topic', 'created_at')
    search_fields = ('question_text', 'topic__name')
    ordering = ['topic', 'order']
    fieldsets = (
        ('Question', {'fields': ('topic', 'question_text', 'order')}),
        ('Options', {'fields': ('option_a', 'option_b', 'option_c', 'option_d', 'correct_option')}),
        ('Meta', {'fields': ('explanation', 'created_by')}),
    )
    
    def question_text_short(self, obj):
        return obj.question_text[:50] + '...' if len(obj.question_text) > 50 else obj.question_text
    question_text_short.short_description = 'Question'


@admin.register(MCQAttempt)
class MCQAttemptAdmin(admin.ModelAdmin):
    list_display = ('student', 'topic', 'score', 'percentage', 'passed', 'attempted_at')
    list_filter = ('passed', 'attempted_at', 'topic')
    search_fields = ('student__email', 'student__full_name')
    readonly_fields = ('attempted_at',)
    date_hierarchy = 'attempted_at'


@admin.register(StudentNote)
class StudentNoteAdmin(admin.ModelAdmin):
    list_display = ('student', 'topic', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('student__email', 'topic__name')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ('student', 'topic', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('student__email', 'topic__name')
    readonly_fields = ('created_at',)
