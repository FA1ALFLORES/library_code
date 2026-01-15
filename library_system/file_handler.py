"""Работа с JSON файлами"""
import json
import os

def save_to_file(library, filename="library.json"):
    """Сохранение библиотеки в JSON файл"""
    try:
        # Конвертируем все книги в словари через метод to_dict()
        books_data = [book.to_dict() for book in library.books]

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(books_data, file, ensure_ascii=False, indent=4)
         
        print(f"Успешно сохранили файл {filename}")
        return True
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")
        return False
            
            
def load_from_file(filename="library.json"):
    """Загрузить библиотеку из JSON файла"""
    try:
        # Проверяем существование файла
        if not os.path.exists(filename):
            print(f"Файл {filename} не существует. Создана новая библиотека.")
            from library import Library
            return Library()
        
        # Проверяем расширение файла
        if not filename.endswith(".json"):
            print(f"Ошибка: {filename} не является JSON файлом")
            from library import Library
            return Library()
        
        # Читаем файл
        with open(filename, "r", encoding="utf-8") as file: 
            books_data = json.load(file)
        
        # Проверяем структуру данных    
        if not isinstance(books_data, list):
            print(f"Ошибка: {filename} не является корректным JSON файлом")
            from library import Library
            return Library()
        
        print(f"Загружено {len(books_data)} записей из {filename}")
        
        # Создаем объект библиотеки
        from library import Library
        
        from book import Book
        
        library = Library()
        
        # Восстанавливаем книги из словарей 
        loaded_count = 0
        for book_dict in books_data:
            try:
                # Проверяем наличие обязательных полей
                required_fields = ['title', 'author', 'year', 'genre', 'isbn']
                if not all(field in book_dict for field in required_fields):
                    print(f"Пропущена книга с неполными данными: {book_dict.get('title', 'Без названия')}")
                    continue
                    
                book = Book.from_dict(book_dict)
                # Добавляем книгу напрямую в список, минуя проверку ISBN
                library.books.append(book)
                loaded_count += 1
            except Exception as e:    
                print(f"Ошибка при загрузке книги '{book_dict.get('title', 'Без названия')}': {e}")
                continue
            
        print(f"Итог: {loaded_count} книг загружено в библиотеку")
        return library
        
    except json.JSONDecodeError:
        print(f"Ошибка: {filename} не является корректным JSON файлом")
        from library import Library
        return Library()
    except FileNotFoundError:
        print(f"Ошибка: {filename} не существует")
        from library import Library
        return Library()
    except Exception as e:
        print(f"Ошибка при загрузке файла: {e}")
        from library import Library
        return Library()