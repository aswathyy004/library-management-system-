from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Book
import datetime
from .forms import BookForm

# View all books
def books(request):
    search = request.GET.get('search')
    genre = request.GET.get('genre')
    all_books = Book.objects.all()
    if search:
        all_books = all_books.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search) |
            Q(isbn__icontains=search)
        )
    if genre:
        all_books = all_books.filter(genre=genre)
    paginator = Paginator(all_books, 5)
    books = paginator.get_page(request.GET.get('page'))
    return render(request, 'app/books.html', {
        'books': books,
        'genres': Book.GENRE_CHOICES,
        'search': search,
        'selected_genre': genre
    })

# View single book
def get_book(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'app/book.html', {'book': book})

# Add book
def add_book(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Book added successfully!")
        return redirect('view_books')
    return render(request, 'app/add_book.html', {'form': form})

# Edit book
def edit_book(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(request.POST or None, instance=book)

    if form.is_valid():
        form.save()
        messages.success(request, "Book updated successfully!")
        return redirect('view_books')

    return render(request, 'app/edit_book.html', {
        'form': form,
        'book': book
    })

# Delete book

def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        messages.success(request, "Book deleted successfully!")
        return redirect('view_books')

    return render(request, 'app/delete_book.html', {'book': book})

def about(request):
    return render(request, 'app/about.html')