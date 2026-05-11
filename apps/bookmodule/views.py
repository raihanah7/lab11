from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.db.models import Q, Count, Sum, Avg, Max, Min
from .models import Book, Address, Student, Publisher, Author, Address2, Student2, Course
from .forms import BookForm, StudentForm, Student2Form, CourseForm


def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }
    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }
    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }
    return [book1, book2, book3]


def search_books(request):
    if request.method == "POST":
        string = request.POST.get('keyword', '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')


def index(request):
    return render(request, "bookmodule/index.html")


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def view_one_book(request, bookId):
    return render(request, 'bookmodule/one_book.html')


def list_books(request):
    return render(request, 'bookmodule/list_books.html')


def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')


def html5_links(request):
    return render(request, 'bookmodule/html5/links.html')


def text_formatting(request):
    return render(request, 'bookmodule/html5/text_formatting.html')


def html5_listing(request):
    return render(request, 'bookmodule/html5/listing.html')


def html5_tables(request):
    return render(request, 'bookmodule/html5/tables.html')


# Lab 7 Simple Query
def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


# Lab 7 Complex Query
def complex_query(request):
    mybooks = Book.objects.filter(
        title__icontains='and'
    )

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')


# Lab 8 Task 1
def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/task1.html', {'books': books})


# Lab 8 Task 2
def lab8_task2(request):
    books = Book.objects.filter(
        Q(title__icontains='qu')
    )
    return render(request, 'bookmodule/task2.html', {'books': books})


# Lab 8 Task 3
def lab8_task3(request):
    books = Book.objects.exclude(
        Q(title__icontains='qu')
    )
    return render(request, 'bookmodule/task3.html', {'books': books})


# Lab 8 Task 4
def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/task4.html', {'books': books})


# Lab 8 Task 5
def lab8_task5(request):
    stats = Book.objects.aggregate(
        count_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/task5.html', {'stats': stats})


# Lab 8 Task 7
def lab8_task7(request):
    cities = Address.objects.annotate(student_count=Count('students'))
    return render(request, 'bookmodule/task7.html', {'cities': cities})


# Lab 9 Task 1
def lab9_task1(request):
    books = Book.objects.all()
    total_quantity = Book.objects.aggregate(total=Sum('quantity'))['total'] or 0

    for book in books:
        if total_quantity > 0:
            book.percentage_availability = round((book.quantity / total_quantity) * 100, 2)
        else:
            book.percentage_availability = 0

    return render(request, 'bookmodule/lab9_task1.html', {'books': books})


# Lab 9 Task 2
def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_book_stock=Sum('book__quantity')
    )
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


# Lab 9 Task 3
def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book_date=Min('book__pubdate')
    )
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})


# Lab 9 Task 4
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


# Lab 9 Task 5
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_books_count=Count('book', filter=Q(book__rating__gte=4))
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})


# Lab 9 Task 6
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book',
            filter=Q(book__price__gt=50, book__quantity__lt=5, book__quantity__gte=1)
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})

from .forms import BookForm



# Lab 10 - Part 1
# without Django Forms


def listbooks_part1(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part1/listbooks.html', {'books': books})


def addbook_part1(request):
    publishers = Publisher.objects.all()
    authors = Author.objects.all()

    if request.method == 'POST':
        publisher_id = request.POST.get('publisher')
        author_ids = request.POST.getlist('authors')

        publisher = None
        if publisher_id:
            publisher = Publisher.objects.filter(id=publisher_id).first()

        book = Book.objects.create(
            title=request.POST.get('title'),
            price=request.POST.get('price') or 0,
            quantity=request.POST.get('quantity') or 1,
            rating=request.POST.get('rating') or 1,
            publisher=publisher
        )

        book.authors.set(author_ids)

        return redirect('books:listbooks_part1')

    return render(request, 'bookmodule/lab9_part1/addbook.html', {
        'publishers': publishers,
        'authors': authors
    })


def editbook_part1(request, id):
    book = get_object_or_404(Book, id=id)
    publishers = Publisher.objects.all()
    authors = Author.objects.all()
    selected_authors = book.authors.all()

    if request.method == 'POST':
        publisher_id = request.POST.get('publisher')
        author_ids = request.POST.getlist('authors')

        publisher = None
        if publisher_id:
            publisher = Publisher.objects.filter(id=publisher_id).first()

        book.title = request.POST.get('title')
        book.price = request.POST.get('price') or 0
        book.quantity = request.POST.get('quantity') or 1
        book.rating = request.POST.get('rating') or 1
        book.publisher = publisher
        book.save()

        book.authors.set(author_ids)

        return redirect('books:listbooks_part1')

    return render(request, 'bookmodule/lab9_part1/editbook.html', {
        'book': book,
        'publishers': publishers,
        'authors': authors,
        'selected_authors': selected_authors
    })


def deletebook_part1(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books:listbooks_part1')



# Lab 10 - Part 2


def listbooks_part2(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part2/listbooks.html', {'books': books})


def addbook_part2(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('books:listbooks_part2')
    else:
        form = BookForm()

    return render(request, 'bookmodule/lab9_part2/addbook.html', {'form': form})


def editbook_part2(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('books:listbooks_part2')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab9_part2/editbook.html', {'form': form})


def deletebook_part2(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('books:listbooks_part2')



# =========================
# Lab 11 - Task 1
# Student CRUD with one address
# =========================

def student_list(request):
    students = Student.objects.all()
    return render(request, 'bookmodule/lab11/student_list.html', {'students': students})


def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books:student_list')
    else:
        form = StudentForm()

    return render(request, 'bookmodule/lab11/student_form.html', {'form': form})


def student_edit(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books:student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'bookmodule/lab11/student_form.html', {'form': form})


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('books:student_list')

    return render(request, 'bookmodule/lab11/student_delete.html', {'student': student})


# =========================
# Lab 11 - Task 2
# Student CRUD with many-to-many addresses
# =========================

def student2_list(request):
    students = Student2.objects.all()
    return render(request, 'bookmodule/lab11/student2_list.html', {'students': students})


def student2_add(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books:student2_list')
    else:
        form = Student2Form()

    return render(request, 'bookmodule/lab11/student2_form.html', {'form': form})


def student2_edit(request, id):
    student = get_object_or_404(Student2, id=id)

    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books:student2_list')
    else:
        form = Student2Form(instance=student)

    return render(request, 'bookmodule/lab11/student2_form.html', {'form': form})


def student2_delete(request, id):
    student = get_object_or_404(Student2, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('books:student2_list')

    return render(request, 'bookmodule/lab11/student2_delete.html', {'student': student})


# =========================
# Lab 11 - Task 3
# Course with image upload
# =========================

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'bookmodule/lab11/course_list.html', {'courses': courses})


def course_add(request):
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('books:course_list')
    else:
        form = CourseForm()

    return render(request, 'bookmodule/lab11/course_form.html', {'form': form})
