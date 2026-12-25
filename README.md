# AI Chatbot — Django Portfolio Assistant

A web chatbot built with **Python and Django** that answers questions about
**Balasubramani D** (skills, projects, education, training, job availability,
contact) using rule-based intent matching, with a clean chat UI and AJAX messaging.

## Features

- Chat UI with message bubbles, quick-question buttons and a typing indicator
- AJAX messaging with `fetch()` — no page reload
- Rule-based intent matching: greeting, skills, projects, education, training,
  job availability, contact, thanks, bye, and a helpful fallback
- Chat history saved per browser session in the database (viewable in Django admin)
- Clear-chat button
- SQLite by default; MySQL supported through environment variables

## How intent matching works

1. The user message is lower-cased and punctuation is removed.
2. Every intent in `chatbot/brain.py` has a list of keywords. The bot counts
   how many keywords of each intent appear in the message (phrases score double).
3. The intent with the highest score wins and its reply is returned.
4. If nothing matches, a fallback reply suggests topics to ask about.

Example: *"What are his skills?"* matches the `skills` intent and replies with
Python, Django, React.js, JavaScript, HTML, CSS, MySQL and Git/GitHub.

## Tech Stack

Python, Django, HTML, CSS, JavaScript (fetch/AJAX), SQLite / MySQL

## Setup

```bash
git clone https://github.com/balahardik05-cloud/django-ai-chatbot.git
cd django-ai-chatbot
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ and start chatting.

### Using MySQL (optional)

```sql
CREATE DATABASE ai_chatbot;
```

Then set environment variables (see `.env.example`) and migrate again:

```bash
set DB_ENGINE=mysql
set DB_NAME=ai_chatbot
set DB_USER=root
set DB_PASSWORD=your-password
python manage.py migrate
python manage.py runserver
```

## Run tests

```bash
python manage.py test
```

## Project structure

```
config/            Django project settings and URLs
chatbot/
  brain.py         Intent definitions and matching logic
  models.py        ChatMessage model (session history)
  views.py         Chat page + AJAX API views
  templates/       Chat UI template
  static/          CSS and JavaScript
  tests.py         Intent and view tests
```

## Author

**Balasubramani D** — Full Stack Developer (Python, Django, React.js, MySQL)

- Portfolio: https://myportfolio-eight-henna-71.vercel.app/
- GitHub: https://github.com/balahardik05-cloud
- LinkedIn: https://www.linkedin.com/in/balasubramani-d-fullstack/
- Email: balahardik05@gmail.com
