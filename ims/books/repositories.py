from .models import Book

class BookRepository:
    def get_all(self):
        return Book.objects.select_related('author', 'category').all()

    def get_by_id(self, book_id):
        return Book.objects.select_related('author', 'category').filter(id=book_id).first()

    def create(self, data):
        return Book.objects.create(**data)

    def update(self, book, data):
        for key, value in data.items():
            setattr(book, key, value)
        book.save()
        return book

    def delete(self, book):
        book.delete()

    def decrease_quantity(self, book):
        book.quantity -= 1
        book.save()
        return book

    def increase_quantity(self, book):
        book.quantity += 1
        book.save()
        return book