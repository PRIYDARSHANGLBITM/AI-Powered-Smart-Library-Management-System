from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from library.models import Book


def semantic_search(query):

    query = (query or "").strip()

    if not query:
        return []

    books = list(Book.objects.all())

    if not books:
        return []

    documents = []

    for book in books:

        documents.append(
            " ".join([
                str(book.name or ""),
                str(book.description or ""),
                str(book.keywords or ""),
                str(book.author or ""),
                str(book.category or ""),
                str(book.language or ""),
                str(book.publisher or ""),
                str(book.difficulty or "")
            ])
        )

    # User Query
    documents.append(query)

    try:

        vectorizer = TfidfVectorizer(
            stop_words="english",
            lowercase=True
        )

        matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            matrix[-1],
            matrix[:-1]
        )[0]

        ranked = sorted(
            zip(similarity, books),
            key=lambda x: x[0],
            reverse=True
        )

        # Top 10 Results
        return [
            book
            for score, book in ranked
            if score > 0
        ][:10]

    except Exception as e:

        print("Semantic Search Error:", e)

        return []