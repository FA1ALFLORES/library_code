"""Вспомагательные функции валидации"""

"""Вспомогательные функции валидации и форматирования"""

def validator_json(isbn):
    """Проверка ISBN"""
    # Преобразуем в строку и удаляем все разделители
    clean_isbn = str(isbn).replace("-", "").replace(" ", "")
    
    if not clean_isbn[:-1].isdigit():   # Проверяем, что строка состоит только из цифр
        return False
    
    if len(clean_isbn) not in (10, 13):  # Исправлено: is not → not in
        return False
    
    return True

# Создаем алиас для совместимости с main.py
validate_isbn = validator_json

def format_statistics(stats):
    """Форматирование статистики"""
    if not stats:
        return "Статистика не доступна"
    
    output = ["=" * 50]
    output.append("СТАТИСТИКА БИБЛИОТЕКИ")
    output.append("=" * 50)
    output.append(f"Всего книг: {stats['total_books']}")
    output.append(f"Доступно: {stats['available_books']}")
    output.append(f"Выдано: {stats['issued_books']}")
    
    output.append("\nРаспределение по жанрам:")
    for genre, count in stats['genres'].items():
        output.append(f"  {genre}: {count}")
    
    output.append("\nРаспределение по годам:")
    for year, count in stats['years'].items():
        output.append(f"  {year}: {count}")
    
    output.append("=" * 50)
    return "\n".join(output)

def format_book_list(books):
    """Форматирование списка книг"""
    if not books:
        return "Книги не найдены."
    
    output = [f"Найдено книг: {len(books)}"]
    output.append("=" * 60)
    for i, book in enumerate(books, 1):
        output.append(f"{i}. {book}")
    output.append("=" * 60)
    return "\n".join(output)

def display_book(book):
    """Вывод подробной информации о книге"""
    if not book:
        return "Книга не найдена"
    
    output = ["=" * 50]
    output.append("ИНФОРМАЦИЯ О КНИГЕ")
    output.append("=" * 50)
    output.append(f"Название: {book.title}")
    output.append(f"Автор: {book.author}")
    output.append(f"Год издания: {book.year}")
    output.append(f"Жанр: {book.genre}")
    output.append(f"ISBN: {book.isbn}")
    output.append(f"Статус: {book.status}")
    if book.reader:
        output.append(f"Читатель: {book.reader}")
    output.append("=" * 50)
    return "\n".join(output)