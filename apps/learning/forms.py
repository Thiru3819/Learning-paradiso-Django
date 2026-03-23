from django import forms
from .models import TextContent, MCQQuestion, StudentNote, Bookmark


class TextContentForm(forms.ModelForm):
    """Form for creating/updating text content."""
    
    class Meta:
        model = TextContent
        fields = ['explanation', 'example', 'analogy', 'extra_fields', 'related_urls', 'images']
        widgets = {
            'explanation': forms.Textarea(attrs={'class': 'form-control', 'rows': 8}),
            'example': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'analogy': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'extra_fields': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'related_urls': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'images': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class MCQQuestionForm(forms.ModelForm):
    """Form for creating/updating MCQ questions."""
    
    class Meta:
        model = MCQQuestion
        fields = ['question_text', 'option_a', 'option_b', 'option_c', 'option_d', 'correct_option', 'explanation', 'order']
        widgets = {
            'question_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'option_a': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Option A'}),
            'option_b': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Option B'}),
            'option_c': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Option C'}),
            'option_d': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Option D'}),
            'correct_option': forms.Select(attrs={'class': 'form-control'}),
            'explanation': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class StudentNoteForm(forms.ModelForm):
    """Form for student notes."""
    
    class Meta:
        model = StudentNote
        fields = ['note_text']
        widgets = {
            'note_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Write your notes here...'}),
        }
