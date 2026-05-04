from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def add_book(request):
    return render(request, 'addbook.html')

def book_list(request):
    return render(request, 'booklist.html')