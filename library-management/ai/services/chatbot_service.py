import re
from django.db.models import Q
from library.models import Book


def get_chatbot_response(question):

    if not question:
        return {
            "type": "message",
            "message": "Please ask something."
        }

    q = question.lower().strip()

    # Greetings
    greetings = [
        "hi",
        "hello",
        "hey",
        "good morning",
        "good evening",
    ]

    if q in greetings:
        return {
            "type": "message",
            "message": "👋 Hello! Ask me about books."
        }

    books = Book.objects.all()

    # Category
    categories = [
        "education",
        "history",
        "novel",
        "fantasy",
        "thriller",
        "romance",
        "biography",
        "comics",
        "scifi",
        "entertainment",
    ]

    for cat in categories:
        if cat in q:
            books = books.filter(category__icontains=cat)
            break

    # Difficulty
    if "beginner" in q:
        books = books.filter(difficulty__iexact="Beginner")

    elif "intermediate" in q:
        books = books.filter(difficulty__iexact="Intermediate")

    elif "advanced" in q:
        books = books.filter(difficulty__iexact="Advanced")

    # Language
    if "english" in q:
        books = books.filter(language__icontains="english")

    elif "hindi" in q:
        books = books.filter(language__icontains="hindi")

    # Author
    match = re.search(r"books by (.+)", q)

    if match:
        author = match.group(1).strip()
        books = books.filter(author__icontains=author)

    # Pages
    match = re.search(r"under (\d+)", q)

    if match:
        books = books.filter(pages__lte=int(match.group(1)))

    # Generic Search
    words = q.split()

    for word in words:

        books = books.filter(

            Q(name__icontains=word) |
            Q(author__icontains=word) |
            Q(category__icontains=word) |
            Q(description__icontains=word) |
            Q(keywords__icontains=word) |
            Q(language__icontains=word)
        )

    books = books.distinct()

    if books.exists():

        return {
            "type": "books",
            "books": books[:10]
        }

    return {
        "type": "message",
        "message": "❌ No matching books found."
    }