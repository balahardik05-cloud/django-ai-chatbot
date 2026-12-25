from django.db import models

class ChatMessage(models.Model):
    """One user message and the bot reply, grouped by browser session."""
    session_key = models.CharField(max_length=64, db_index=True)
    user_message = models.TextField()
    bot_reply = models.TextField()
    intent = models.CharField(max_length=50, default='fallback')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'{self.intent}: {self.user_message[:40]}'
