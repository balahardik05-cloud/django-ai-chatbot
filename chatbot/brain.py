"""Rule-based intent matching for the portfolio chatbot.

How it works:
1. The user message is lower-cased and stripped of punctuation.
2. Each intent has a list of keywords. We count how many keywords of
   every intent appear in the message (word-boundary match).
3. The intent with the highest score wins. Ties go to the intent
   defined first (more specific intents are listed first).
4. If no keyword matches, the fallback reply suggests topics.
"""
import re

INTENTS = [
    ('contact', ['contact', 'email', 'mail', 'phone', 'number', 'reach', 'linkedin', 'github'],
     "You can reach Balasubramani at balahardik05@gmail.com. "
     "LinkedIn: linkedin.com/in/balasubramani-d-fullstack | "
     "GitHub: github.com/balahardik05-cloud | "
     "Portfolio: myportfolio-eight-henna-71.vercel.app"),
    ('skills', ['skill', 'skills', 'technology', 'technologies', 'tech', 'stack', 'know', 'languages'],
     "Balasubramani's skills: Python, Django, React.js, JavaScript, HTML, CSS, "
     "MySQL, and Git/GitHub. He builds full stack web applications."),
    ('projects', ['project', 'projects', 'built', 'work', 'portfolio', 'apps'],
     "His projects include a Student Management System (Django + MySQL CRUD with "
     "login and dashboard), an E-Commerce Website, a Personal Portfolio Website, "
     "and this AI Chatbot. See them at github.com/balahardik05-cloud"),
    ('education', ['college', 'education', 'study', 'studied', 'degree', 'bsc', 'mca', 'university', 'qualification'],
     "He completed B.Sc. Artificial Intelligence (2023-2026) at ES Arts and Science "
     "College, Villupuram (Annamalai University), and is pursuing MCA through "
     "Bharathidasan University distance education (2026-2028)."),
    ('training', ['training', 'course', 'internship', 'intern', 'experience', 'academy'],
     "He did Full Stack Development training at Coderz Academy, Panruti, a Web "
     "Development internship at Pondy IT Solutions, and an Advanced Python "
     "internship at VEI Technologies, Chennai."),
    ('job', ['job', 'hire', 'hiring', 'role', 'position', 'open to work', 'relocate', 'location', 'chennai', 'bengaluru', 'join'],
     "Yes! Balasubramani is a Full Stack Developer fresher open to work in Chennai "
     "and Bengaluru (relocation OK, can join immediately). He is looking for "
     "Full Stack / Python / Software Developer roles."),
    ('name', ['your name', 'who are you', 'who is', 'about', 'introduce', 'himself'],
     "I am the portfolio assistant of Balasubramani D, a Full Stack Developer "
     "fresher from Villupuram, Tamil Nadu, skilled in Python, Django and React.js."),
    ('greeting', ['hi', 'hello', 'hey', 'vanakkam', 'good morning', 'good evening'],
     "Hello! I am Balasubramani's portfolio assistant. Ask me about his skills, "
     "projects, education, or how to contact him."),
    ('thanks', ['thank', 'thanks', 'great', 'nice', 'super'],
     "You're welcome! Anything else you want to know about Balasubramani?"),
    ('bye', ['bye', 'goodbye', 'see you'],
     "Goodbye! Thanks for visiting. You can reach Balasubramani at balahardik05@gmail.com."),
]

FALLBACK = ("Sorry, I didn't understand that. Try asking about Balasubramani's "
            "skills, projects, education, training, job availability, or contact details.")


def detect_intent(message):
    """Return (intent_name, reply) for a user message."""
    text = re.sub(r'[^a-z0-9 ]', ' ', message.lower())
    words = text.split()
    best_intent, best_reply, best_score = 'fallback', FALLBACK, 0
    for name, keywords, reply in INTENTS:
        score = 0
        for kw in keywords:
            if ' ' in kw:
                if kw in text:
                    score += 2  # phrases are stronger signals
            elif kw in words:
                score += 1
        if score > best_score:
            best_intent, best_reply, best_score = name, reply, score
    return best_intent, best_reply
