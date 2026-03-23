from django.db import models
from django.contrib.postgres.fields import JSONField
from apps.core.models import User
from django.utils.text import slugify


class Unit(models.Model):
    """Course unit/chapter."""
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'units'
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name


class Topic(models.Model):
    """Topic within a unit."""
    
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name='topics')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    video_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'topics'
        ordering = ['unit', 'order', 'name']
    
    def __str__(self):
        return self.name


class TextContent(models.Model):
    """Text-based educational content for a topic."""
    
    topic = models.OneToOneField(Topic, on_delete=models.CASCADE, related_name='text_content')
    explanation = models.TextField(blank=True)
    example = models.TextField(blank=True)
    analogy = models.TextField(blank=True)
    extra_fields = models.JSONField(default=dict, blank=True)
    related_urls = models.JSONField(default=list, blank=True)
    images = models.JSONField(default=list, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'text_content'
    
    def __str__(self):
        return f"Content for {self.topic.name}"


class NotesImage(models.Model):
    """Images associated with topic notes."""
    
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='notes_images')
    image = models.ImageField(upload_to='notes_images/%Y/%m/%d/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'notes_images'
        ordering = ['topic', 'order']
    
    def __str__(self):
        return f"Image for {self.topic.name}"


class MCQQuestion(models.Model):
    """Multiple choice questions for topics."""
    
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='mcq_questions')
    question_text = models.TextField()
    option_a = models.CharField(max_length=500)
    option_b = models.CharField(max_length=500)
    option_c = models.CharField(max_length=500)
    option_d = models.CharField(max_length=500)
    correct_option = models.CharField(max_length=1, choices=[('a', 'A'), ('b', 'B'), ('c', 'C'), ('d', 'D')])
    explanation = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'mcq_questions'
        ordering = ['topic', 'order']
    
    def __str__(self):
        return self.question_text[:100]


class MCQAttempt(models.Model):
    """Student MCQ attempt records."""
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mcq_attempts')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='mcq_attempts')
    responses = models.JSONField(default=dict)  # {question_id: selected_option}
    score = models.IntegerField(default=0)
    percentage = models.FloatField(default=0.0)
    passed = models.BooleanField(default=False)
    attempted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'mcq_attempts'
        ordering = ['-attempted_at']
    
    def __str__(self):
        return f"{self.student.full_name} - {self.topic.name}"


class StudentNote(models.Model):
    """Personal notes saved by students."""
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='student_notes')
    note_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'student_notes'
        unique_together = ['student', 'topic']
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"Note by {self.student.full_name} for {self.topic.name}"


class Bookmark(models.Model):
    """Bookmarked topics by students."""
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='bookmarked_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'bookmarks'
        unique_together = ['student', 'topic']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.student.full_name} bookmarked {self.topic.name}"


class Department(models.Model):
    """Academic departments."""
    
    name = models.CharField(max_length=200, unique=True)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'departments'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Subject(models.Model):
    """Subject in a department."""
    
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='subjects')
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'subjects'
        unique_together = ['department', 'code']
        ordering = ['department', 'name']
    
    def __str__(self):
        return f"{self.code} - {self.name}"
