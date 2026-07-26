from django.db.models import Count
from library.models import (
    Book,
    IssuedBook,
    StudentExtra,
)


def get_recommendations(book=None, student=None):

    # ---------------------------------
    # Personalized Recommendation
    # ---------------------------------

    if student:

        issued = IssuedBook.objects.filter(
            student=student
        ).select_related("book")

        if issued.exists():

            favourite = (
                issued.values("book__category")
                .annotate(total=Count("book__category"))
                .order_by("-total")
                .first()
            )

            category = favourite["book__category"]

            issued_ids = issued.values_list(
                "book_id",
                flat=True
            )

            return Book.objects.filter(
                category=category
            ).exclude(
                id__in=issued_ids
            )[:8]

    # ---------------------------------
    # Normal Recommendation
    # ---------------------------------

    if book:

        return Book.objects.filter(
            category=book.category
        ).exclude(
            id=book.id
        )[:6]

    return Book.objects.none()