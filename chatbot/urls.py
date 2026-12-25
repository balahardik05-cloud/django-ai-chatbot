from django.urls import path
from . import views
urlpatterns = [
    path('', views.chat_page, name='chat'),
    path('api/chat/', views.chat_api, name='chat_api'),
    path('api/clear/', views.clear_history, name='clear_history'),
]
