from django.contrib import admin
from .models import ChatMessage

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'intent', 'user_message')
    list_filter = ('intent',)
    search_fields = ('user_message', 'bot_reply')
