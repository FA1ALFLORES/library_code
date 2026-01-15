"""Отсюдв получают книги в библеотеку"""
class Book:
    def __init__(self, author, year, title, genre, isbn, status = 'available',reader=None):
        self.author = author # Автор
        self.year = year # Год издания
        self.title = title # Название книги
        self.genre = genre # Жанр
        self.isbn = isbn # ISBN (валидация)
        self.status = status # Статус
        self.reader = None # Читатель кто взял книгу
        
    def issue_book(self, reader_name):
        """Выдать книгу читателю"""
        if self.status != 'available':
           raise ValueError(f"Книга '{self.title}' недоступна. Текущий статус: {self.status}")
        
        if not reader_name or not reader_name.strip():
            raise ValueError("Имя читателя не может быть пустым")
        
        self.status = 'issued'
        self.reader = reader_name.strip()
        return True
    
    def return_book(self):
        """Вернуть книгу в библиотеку"""
        if self.status != 'issued':
            raise ValueError(f"Книга '{self.title}' не была выдана. Текущий статус: {self.status}")
        
        self.status = 'available'
        self.reader = None
        return True
        
    def __str__(self):
        """Представление книги в читаемом виде"""
        reader_info = f", читатель: {self.reader}" if self.reader else ""
        return f'"{self.title}" - {self.author} ({self.year}), статус: {self.status}{reader_info}'
    
    def to_dict(self):
        """Преобразование книги в словарь"""
        return {
            'author': self.author,
            'year': self.year,
            'title': self.title,
            'genre': self.genre,
            'isbn': self.isbn,
            'status': self.status,
            'reader': self.reader
        }
        
    @classmethod
    def from_dict(cls, data):
        """Создание книги из словаря"""
        return cls(
            author=data['author'],
            year=data['year'],
            title=data['title'],
            genre=data['genre'],
            isbn=data['isbn'],
            status=data.get('status', 'available'),
            reader=data.get('reader', None)
        )
        