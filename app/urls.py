from django.urls import path
from . import views

urlpatterns = [
    path('', views.books, name='home'),
    path('about/', views.about, name='about'),
    path('books/', views.books, name='view_books'),
    path('book/<int:id>/', views.get_book, name='get_book'),
    path('add_book/', views.add_book, name='add_book'),
    path('edit_book/<int:id>/', views.edit_book, name='edit_book'),
    path('delete_book/<int:id>/', views.delete_book, name='delete_book'),
]