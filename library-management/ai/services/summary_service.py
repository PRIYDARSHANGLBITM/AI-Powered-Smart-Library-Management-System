from library.models import Book


def generate_summary(book):

    text = f"""
    {book.name} is written by {book.author}.

    This book belongs to {book.category} category.

    ISBN Number is {book.isbn}.

    This book is available in our Smart Library.

    It is recommended for students interested in
    {book.category}.
    """

    return text