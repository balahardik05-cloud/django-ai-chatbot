import json
from django.test import TestCase
from django.urls import reverse
from .brain import detect_intent
from .models import ChatMessage


class IntentTests(TestCase):
    def test_greeting(self):
        intent, reply = detect_intent('Hello there')
        self.assertEqual(intent, 'greeting')
        self.assertIn('assistant', reply)

    def test_skills(self):
        intent, reply = detect_intent('What are his skills?')
        self.assertEqual(intent, 'skills')
        self.assertIn('Django', reply)

    def test_projects(self):
        intent, reply = detect_intent('Show me his projects')
        self.assertEqual(intent, 'projects')
        self.assertIn('Student Management', reply)

    def test_contact(self):
        intent, reply = detect_intent('How can I contact him by email?')
        self.assertEqual(intent, 'contact')
        self.assertIn('balahardik05@gmail.com', reply)

    def test_fallback(self):
        intent, reply = detect_intent('xyzzy plover')
        self.assertEqual(intent, 'fallback')

    def test_bye(self):
        intent, _ = detect_intent('Bye!')
        self.assertEqual(intent, 'bye')


class ChatViewTests(TestCase):
    def test_chat_page_loads(self):
        res = self.client.get(reverse('chat'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Balasubramani's Assistant")

    def test_chat_api_reply_and_history_saved(self):
        res = self.client.post(reverse('chat_api'),
            data=json.dumps({'message': 'What are his skills?'}),
            content_type='application/json')
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data['intent'], 'skills')
        self.assertEqual(ChatMessage.objects.count(), 1)

    def test_chat_api_empty_message(self):
        res = self.client.post(reverse('chat_api'),
            data=json.dumps({'message': '  '}),
            content_type='application/json')
        self.assertEqual(res.status_code, 400)
