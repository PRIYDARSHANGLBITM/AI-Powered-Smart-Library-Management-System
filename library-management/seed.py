import os
import random
import django
from faker import Faker

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "librarymanagement.settings")
django.setup()

from django.contrib.auth.models import User, Group
from library.models import StudentExtra, Book, IssuedBook

fake = Faker("en_IN")

# ----------------------------------------
# Delete Old Data
# ----------------------------------------

IssuedBook.objects.all().delete()
StudentExtra.objects.all().delete()
Book.objects.all().delete()

User.objects.exclude(username="admin").delete()

# ----------------------------------------
# Groups
# ----------------------------------------

admin_group, _ = Group.objects.get_or_create(name="ADMIN")
student_group, _ = Group.objects.get_or_create(name="STUDENT")

# ----------------------------------------
# Admin
# ----------------------------------------

admin, created = User.objects.get_or_create(
    username="admin",
    defaults={
        "first_name": "Admin",
        "last_name": "User",
        "email": "admin@gmail.com",
    },
)

admin.set_password("admin123")
admin.save()

admin_group.user_set.add(admin)

print("Admin Ready")

# ----------------------------------------
# Students
# ----------------------------------------

branches = [
    "CSE",
    "IT",
    "ECE",
    "EEE",
    "ME",
    "CE"
]

students = []

for i in range(1, 101):

    first = fake.first_name()
    last = fake.last_name()

    user = User.objects.create_user(
        username=f"student{i}",
        password="student123",
        first_name=first,
        last_name=last,
        email=f"student{i}@gmail.com",
    )

    student_group.user_set.add(user)

    student = StudentExtra.objects.create(
        user=user,
        enrollment=f"2401920109{i:03}",
        branch=random.choice(branches),
    )

    students.append(student)

print("100 Students Created")

# ----------------------------------------
# AI Book Dataset
# ----------------------------------------

topics = [

    {
        "keyword": "Python",
        "category": "education",
        "description": "Learn Python programming from basics to advanced.",
        "publisher": "O'Reilly",
    },

    {
        "keyword": "Java",
        "category": "education",
        "description": "Master Java programming and object oriented concepts.",
        "publisher": "Oracle Press",
    },

    {
        "keyword": "Artificial Intelligence",
        "category": "education",
        "description": "AI concepts including machine learning and deep learning.",
        "publisher": "Packt",
    },

    {
        "keyword": "Machine Learning",
        "category": "education",
        "description": "Machine Learning algorithms and real world projects.",
        "publisher": "Packt",
    },

    {
        "keyword": "Data Science",
        "category": "education",
        "description": "Statistics, visualization and data science techniques.",
        "publisher": "Springer",
    },

    {
        "keyword": "Cyber Security",
        "category": "education",
        "description": "Ethical hacking and cyber security fundamentals.",
        "publisher": "McGraw Hill",
    },

    {
        "keyword": "History",
        "category": "history",
        "description": "World history and historical events.",
        "publisher": "Penguin",
    },

    {
        "keyword": "Fantasy",
        "category": "fantasy",
        "description": "Fantasy adventure stories.",
        "publisher": "Bloomsbury",
    },

    {
        "keyword": "Romance",
        "category": "romance",
        "description": "Romantic novels.",
        "publisher": "Penguin",
    },

    {
        "keyword": "Thriller",
        "category": "thriller",
        "description": "Suspense thriller stories.",
        "publisher": "HarperCollins",
    },

]

authors = [

    "James Clear",
    "Robert Martin",
    "Guido van Rossum",
    "Joshua Bloch",
    "Andrew Ng",
    "Ian Goodfellow",
    "Yuval Noah Harari",
    "Robert Kiyosaki",
    "J.K. Rowling",
    "Dan Brown",

]

books = []

for i in range(1, 101):

    topic = random.choice(topics)

    keyword = topic["keyword"]

    book = Book.objects.create(

        name=f"{keyword} {random.choice(['Guide','Handbook','Essentials','Mastery','Complete Guide','Basics'])}",

        isbn=9781000000000 + i,

        author=random.choice(authors),

        category=topic["category"],

        description=topic["description"],

        publisher=topic["publisher"],

        language=random.choice([
            "English",
            "Hindi",
        ]),

        pages=random.randint(120, 650),

        quantity=random.randint(2, 10),

        available=random.randint(1, 5),

        summary=f"This book explains {keyword} in a simple and practical way.",

        keywords=f"{keyword}, Programming, AI, Computer Science",

        difficulty=random.choice([
            "Beginner",
            "Intermediate",
            "Advanced",
        ])

    )

    books.append(book)

print("100 AI Books Created")

# ----------------------------------------
# Issue Books
# ----------------------------------------

random.shuffle(books)

for student, book in zip(students[:50], books[:50]):

    IssuedBook.objects.create(

        student=student,

        book=book

    )

print("50 Books Issued")
print("Database Ready Successfully")