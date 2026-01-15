"""Управление библиотекой"""
import json
import os

class Library:
    def __init__(self,filename="library.json"):
        self.books = [] # Список книг в библиотеке
        self.filename = filename
        
    def load_from_json(self, filename=None):
        """Загрузить книги из JSON файла"""
        if filename:
            self.filename = filename
            
        if not os.path.exists(self.filename):
            print(f"Файл {self.filename} не существует. Создана новая библиотека.")
            return self
            
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                books_data = json.load(file)
                
            if not isinstance(books_data, list):
                print(f"Ошибка: {self.filename} не является корректным JSON файлом")
                return self
                
            # Очищаем текущие книги
            self.books = []
            
            # Загружаем книги
            for book_data in books_data:
                try:
                    # Импортируем Book здесь, чтобы избежать циклических импортов
                    from book import Book
                    book = Book.from_dict(book_data)
                    self.books.append(book)
                except Exception as e:
                    print(f"Ошибка при загрузке книги: {e}")
                    continue
                    
            print(f"Загружено {len(self.books)} книг из {self.filename}")
            return self
            
        except json.JSONDecodeError:
            print(f"Ошибка: {self.filename} не является корректным JSON файлом")
            return self
        except Exception as e:
            print(f"Ошибка при загрузке файла: {e}")
            return self
    
    def save_to_json(self, filename=None):
        """Сохранить книги в JSON файл"""
        if filename:
            self.filename = filename
            
        try:
            books_data = [book.to_dict() for book in self.books]
            
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(books_data, file, ensure_ascii=False, indent=4)
                
            print(f"Успешно сохранено {len(self.books)} книг в {self.filename}")
            return True
            
        except Exception as e:
            print(f"Ошибка при сохранении файла: {e}")
            return False    
        
    def add_book(self, book):   
        """Добавление книги в библиотеку"""
        if self._is_isbn_unique(book.isbn): # Проверяем уникальность ISBN перед добавлением
            self.books.append(book) # Добавляем книгу в список
            print(f"Книга '{book.title}' добавлена в библиотеку.")
            return True 
        else:
            raise ValueError(f"{book.isbn}Книга уже есть в библиотеке")
        
    def _is_isbn_unique(self, isbn):
        """Проверка уникальности ISBN"""
        return all(book.isbn != isbn for book in self.books) # Проверяем, есть ли книга с таким же ISBN в библиотеке
    
    def remove_book(self, isbn):
        """Удалить книгу по ISBN"""
        book = self.find_book(isbn)  # Находим книгу по ISBN
        if book:
            self.books.remove(book)  # Удаляем книгу из списка
            print(f"Книга '{book.title}' удалена из библиотеки.")
            return True
        else:   
            raise ValueError(f"{isbn} Книги нет в библиотеке")
    
    def find_book(self, isbn):
        """Найти книгу по ISBN"""
        for book in self.books: # Итерация по всем книгам в библиотеке
            if book.isbn == isbn:
                return book
            return None # Возвращаем None если книга не найдена
        
    def find_books_by(self, **criteria):
        """Поиск книг по различным критериям"""
        results = []
       
        for book in self.books: # Проверяем каждый критерий поиска
            match = True
            for key, value in criteria.items():  # Проверяем все переданные критерии (автор, жанр, год и т.д.)
                book_value = getattr(book, key, None) # Получаем атрибут книги (если существует
                if book_value is None or str(book_value).lower() != str(value).lower():
                    match = False
                    break
            # Если книга соответствует всем критериям, добавляем в результаты
            if match:
                results.append(book)
        
        return results    
        
    def get_statistics(self):
        """Статистика библиотеки"""
        #словари для статистики
        genre_stats = {}
        year_stats = {} 
        available_count = 0
        
        #Собираем статистику по всем книгам
        for book in self.books:
            # Статистика по жанрам
            if book.genre in genre_stats:
                genre_stats[book.genre] += 1
            else:
                genre_stats[book.genre] = 1
            
            # Статистика о годам  
            if book.year in year_stats:
                year_stats[book.year] += 1
            else:
                year_stats[book.year] = 1
                
            # Статистика о доступных книгах
            if book.status == "available":
                available_count += 1
            
            # Возвращаем словарь со статистикой
            return {
            "total_books": len(self.books),
            "available_books": available_count,
            "issued_books": len(self.books) - available_count,
            "genres": genre_stats,
            "years": year_stats
        }
        
    
    def get_avaliable_books(self):
        """Список доступных книг"""
        return [book for book in self.books if book.status == "available"]
        
    def get_issued_books(self):   
        """Список выданных книг"""
        return [book for book in self.books if book.status == "issued"]
    
    def display_all_books(self):
        """Показать все книги"""
        if not self.books:
            print("Библиотека пуста.")
            return
            
        print(f"\nВсего книг в библиотеке: {len(self.books)}")
        print("=" * 50)
        for i, book in enumerate(self.books, 1):
            print(f"{i}. {book}")
        print("=" * 50)
    
    def get_books_by_author(self, author):
        """Поиск книг по автору"""
        return self.find_books_by(author=author)
    
    def get_books_by_genre(self, genre):
        """Поиск книг по жанру"""
        return self.find_books_by(genre=genre)
    
    def issue_book(self, isbn, reader_name):
        """Выдать книгу читателю"""
        book = self.find_book(isbn)
        if not book:
            raise ValueError(f"Книга с ISBN {isbn} не найдена")
        return book.issue_book(reader_name)
    
    def return_book(self, isbn):
        """Вернуть книгу в библиотеку"""
        book = self.find_book(isbn)
        if not book:
            raise ValueError(f"Книга с ISBN {isbn} не найдена")
        return book.return_book()