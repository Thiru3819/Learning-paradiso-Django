from django import forms
from .models import DirectMessage


class DirectMessageForm(forms.ModelForm):
    """Form for sending direct messages."""
    
    class Meta:
        model = DirectMessage
        fields = ['subject', 'content']
        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject (optional)',
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 8,
                'placeholder': 'Write your message here...',
            }),
        }
