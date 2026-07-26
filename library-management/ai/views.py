from pyexpat.errors import messages


from library.models import (Book,StudentExtra)

from .services.recommendation_service import get_recommendations

from .services.chatbot_service import get_chatbot_response
from .services.search_service import search_books

from .services.summary_service import generate_summary
from library.models import Book, Review,IssuedBook, StudentExtra


from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .services.sentiment_service import analyze_sentiment
from .services.semantic_search import semantic_search
from django.contrib import messages
from django.db.models import Count,Avg


@login_required
def recommend_books(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    # --------------------------
    # Student Review Submit
    # --------------------------

    if request.method == "POST":

        # Only Student can review
        if not request.user.groups.filter(name="STUDENT").exists():

            messages.error(
                request,
                "Only students can submit reviews."
            )

            return redirect("recommend_books", book_id=book.id)

        student = StudentExtra.objects.get(user=request.user)

        review = request.POST.get("review")
        rating = int(request.POST.get("rating"))

        Review.objects.create(

            student=student,
            book=book,
            review=review,
            rating=rating,
            sentiment=analyze_sentiment(review)

        )

        messages.success(request, "Review submitted successfully.")

        return redirect("recommend_books", book_id=book.id)

    # --------------------------
    # Recommendation
    # --------------------------

    recommendations = get_recommendations(book)

    reviews = Review.objects.filter(book=book).order_by("-created_at")

    avg_rating = reviews.aggregate(
        Avg("rating")
    )["rating__avg"]

    return render(

        request,

        "ai/recommendation.html",

        {

            "book": book,

            "recommendations": recommendations,

            "reviews": reviews,

            "avg_rating": round(avg_rating, 1) if avg_rating else 0,

        }

    )

def book_summary(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    summary = generate_summary(book)

    return render(
        request,
        "ai/summary.html",
        {
            "book": book,
            "summary": summary
        }
    )


def chatbot(request):

    question = ""
    response = None

    if request.method == "POST":

        question = request.POST.get("question", "")

        response = get_chatbot_response(question)

    return render(
        request,
        "ai/chatbot.html",
        {
            "question": question,
            "response": response,
        },
    )

def ai_search(request):

    query = ""

    books = []

    if request.method == "GET":

        query = request.GET.get("query", "").strip()

        if query:

            books = search_books(query)

    return render(

        request,

        "ai/search.html",

        {

            "query": query,

            "books": books,

        }

    )

@login_required(login_url="studentlogin")
def personalized_recommendation(request):

    student = StudentExtra.objects.get(
        user=request.user
    )

    recommendations = get_recommendations(
        student=student
    )

    return render(
        request,
        "ai/personalized.html",
        {
            "recommendations": recommendations
        }
    )

def analytics(request):

    popular_books = (
        IssuedBook.objects
        .values("book__name")
        .annotate(total=Count("book"))
        .order_by("-total")[:10]
    )

    category_stats = (
        Book.objects
        .values("category")
        .annotate(total=Count("id"))
    )

    rating_stats = (
        Review.objects
        .values("book__name")
        .annotate(avg=Avg("rating"))
        .order_by("-avg")[:10]
    )

    sentiment_stats = (
        Review.objects
        .values("sentiment")
        .annotate(total=Count("id"))
    )

    return render(
        request,
        "ai/analytics.html",
        {
            "popular_books": popular_books,
            "category_stats": category_stats,
            "rating_stats": rating_stats,
            "sentiment_stats": sentiment_stats,
        },
    )

def semantic_search_view(request):

    books = []
    query = request.GET.get("q", "").strip()

    if query:
        books = semantic_search(query)

    return render(
        request,
        "ai/semantic_search.html",
        {
            "books": books,
            "query": query,
        }
    )