import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .brain import detect_intent
from .models import ChatMessage


def _session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def chat_page(request):
    """Render the chat UI with this session's history."""
    key = _session_key(request)
    history = ChatMessage.objects.filter(session_key=key)
    return render(request, 'chatbot/chat.html', {'history': history})


@require_POST
def chat_api(request):
    """AJAX endpoint: receive a message, reply with the matched intent."""
    try:
        data = json.loads(request.body)
        message = str(data.get('message', '')).strip()
    except (ValueError, AttributeError):
        message = request.POST.get('message', '').strip()
    if not message:
        return JsonResponse({'error': 'Message is empty.'}, status=400)
    intent, reply = detect_intent(message)
    ChatMessage.objects.create(
        session_key=_session_key(request),
        user_message=message, bot_reply=reply, intent=intent)
    return JsonResponse({'reply': reply, 'intent': intent})


@require_POST
def clear_history(request):
    ChatMessage.objects.filter(session_key=_session_key(request)).delete()
    return JsonResponse({'cleared': True})
