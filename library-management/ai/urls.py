from django.urls import path
from . import views

urlpatterns = [

    path(
        "recommend/<int:book_id>/",
        views.recommend_books,
        name="recommend_books"
    ),

    path(
        "chatbot/",
        views.chatbot,
        name="chatbot"
        ),


    path(
        "summary/<int:book_id>/",
        views.book_summary,
        name="book_summary"
    ),

    path(
        "search/",
        views.ai_search,
        name="ai_search"
    ),

    path(
        "personalized/",
        views.personalized_recommendation,
        name="personalized",
        ),

    path(
        "analytics/",
        views.analytics,
        name="analytics",
        ),

    path(
        "semantic-search/",
        views.semantic_search_view,
        name="semantic_search",
        ),

]