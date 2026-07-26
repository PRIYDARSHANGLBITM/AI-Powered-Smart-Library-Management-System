import re
from django.db.models import Q
from library.models import Book


def search_books(query):

    query = query.lower().strip()

    books = Book.objects.all()

    # -------------------------
    # Category Search
    # -------------------------

    categories = [
        "education",
        "history",
        "novel",
        "fantasy",
        "romance",
        "thriller",
        "comics",
        "biography",
        "entertainment",
        "scifi"
    ]

    for category in categories:
        if category in query:
            books = books.filter(category=category)

    # -------------------------
    # Difficulty
    # -------------------------

    if "beginner" in query:
        books = books.filter(difficulty="Beginner")

    elif "intermediate" in query:
        books = books.filter(difficulty="Intermediate")

    elif "advanced" in query:
        books = books.filter(difficulty="Advanced")

    # -------------------------
    # Language / Technology
    # -------------------------

    languages = [
        "english",
        "hindi",
        "java",
        "python"
    ]

    for language in languages:
        if language in query:
            books = books.filter(
                Q(language__icontains=language) |
                Q(name__icontains=language) |
                Q(description__icontains=language) |
                Q(keywords__icontains=language)
            )

    # -------------------------
    # Author Search
    # -------------------------

    match = re.search(r"by (.+)", query)

    if match:
        author = match.group(1).strip()
        books = books.filter(author__icontains=author)

    # -------------------------
    # Pages Search
    # -------------------------

    under = re.search(r"under (\d+)", query)

    if under:
        pages = int(under.group(1))
        books = books.filter(pages__lte=pages)

    # -------------------------
    # Generic Keyword Search
    # -------------------------

    ignore_words = {
        "book",
        "books",
        "show",
        "give",
        "me",
        "find",
        "about",
        "under",
        "by",
        "all",
        "the"
    }

    words = [
        w for w in query.split()
        if w not in ignore_words
    ]

    for word in words:
        books = books.filter(
            Q(name__icontains=word) |
            Q(author__icontains=word) |
            Q(description__icontains=word) |
            Q(keywords__icontains=word) |
            Q(publisher__icontains=word) |
            Q(language__icontains=word) |
            Q(category__icontains=word)
        )

    return books.distinct()