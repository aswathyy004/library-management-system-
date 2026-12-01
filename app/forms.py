
from django import forms
from .models import Book
import datetime


class BookForm(forms.ModelForm):

    class Meta:
        model = Book
        fields = [
            'title', 'author', 'isbn', 'genre',
            'published_year', 'copies', 'availability',
            'description'
        ]

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn']

        if not isbn.isdigit() or len(isbn) not in [10, 13]:
            raise forms.ValidationError("ISBN must contain 10 or 13 digits.")

        return isbn

    def clean_published_year(self):
        year = self.cleaned_data['published_year']

        if year < 1000 or year > datetime.date.today().year:
            raise forms.ValidationError("Enter a valid publication year.")

        return year
