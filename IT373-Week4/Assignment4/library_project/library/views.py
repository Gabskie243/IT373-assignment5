from django.shortcuts import render
from .models import Book, Category

def book_list(request):
    books = Book.objects.all().select_related('author').prefetch_related('categories')
    categories = Category.objects.all()
    
    context = {
        'books': books,
        'categories': categories,
    }
    return render(request, 'library/book_list.html', context)