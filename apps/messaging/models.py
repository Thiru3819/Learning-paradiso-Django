from django.db import models
from apps.core.models import User


class DirectMessage(models.Model):
    """Direct messages between users."""
    
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    subject = models.CharField(max_length=200, blank=True)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'direct_messages'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['sender', 'recipient']),
            models.Index(fields=['recipient', 'is_read']),
        ]
    
    def __str__(self):
        return f"{self.sender.full_name} to {self.recipient.full_name}: {self.subject}"


class MessageThread(models.Model):
    """Conversation thread between two users."""
    
    user1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='threads_as_user1')
    user2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='threads_as_user2')
    last_message_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'message_threads'
        unique_together = [('user1', 'user2')]
        ordering = ['-last_message_at']
    
    def __str__(self):
        return f"Thread: {self.user1.full_name} <-> {self.user2.full_name}"
    
    def get_messages(self):
        """Get all messages in this thread."""
        return DirectMessage.objects.filter(
            models.Q(sender=self.user1, recipient=self.user2) |
            models.Q(sender=self.user2, recipient=self.user1)
        ).order_by('created_at')
