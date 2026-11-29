from django.urls import path
from .views import ping, chat_ai, analyze_image, classify_image


urlpatterns = [
    path('ping/', ping, name='ai_ping'),
    path('chat/', chat_ai, name='chat_ai'),
    path('analyze-image/', analyze_image, name='analyze_image'),
    path('classify/', classify_image, name='classify_image'),
]