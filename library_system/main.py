"""Главное взаимодействие с пользователем"""
"""Главное взаимодействие с пользователем"""

def main():
    """Основная функция"""
    # Загружаем данные из файла
    from file_handler import load_from_file
    library = load_from_file()
    
    print("=" * 50)
    print("Добро пожаловать в систему управления библиотекой!")
    print("=" * 50)
    
    while True:
        # Отображаем меню
        print("\n" + "=" * 50)
        print("ГЛАВНОЕ МЕНЮ")
        print("=" * 50)
        print("1. Показать все книги")
        print("2. Поиск книги")
        print("3. Добавить новую книгу")
        print("4. Выдать книгу читателю")
        print("5. Вернуть книгу")
        print("6. Показать статистику")
        print("7. Сохранить библиотеку")
        print("8. Удалить книгу")
        print("0. Выход")
        print("=" * 50)
        
        try:
            # Получаем выбор пользователя
            choice = input("\nВыберите действие (0-8): ").strip()
            
            # Обработка выбора
            if choice == "0":
                # Выход из программы
                save_changes = input("Сохранить изменения перед выходом? (да/нет): ").lower()
                if save_changes in ('да', 'д', 'yes', 'y'):
                    from file_handler import save_to_file
                    save_to_file(library)
                print("Спасибо за использование системы. До свидания!")
                break
                
            elif choice == "1":
                # Показать все книги
                library.display_all_books()
                
            elif choice == "2":
                # Поиск книги
                print("\nПоиск книги:")
                print("1. По ISBN")
                print("2. По названию")
                print("3. По автору")
                print("4. По жанру")
                
                search_choice = input("Выберите тип поиска (1-4): ").strip()
                
                if search_choice == "1":
                    isbn = input("Введите ISBN: ").strip()
                    book = library.find_book(isbn)
                    if book:
                        from utils import display_book
                        print(display_book(book))
                    else:
                        print(f"Книга с ISBN {isbn} не найдена.")
                        
                elif search_choice == "2":
                    title = input("Введите название или часть названия: ").strip()
                    results = library.find_books_by(title=title)
                    from utils import format_book_list
                    print(format_book_list(results))
                    
                elif search_choice == "3":
                    author = input("Введите автора: ").strip()
                    results = library.get_books_by_author(author)
                    from utils import format_book_list
                    print(format_book_list(results))
                    
                elif search_choice == "4":
                    genre = input("Введите жанр: ").strip()
                    results = library.get_books_by_genre(genre)
                    from utils import format_book_list
                    print(format_book_list(results))
                else:
                    print("Некорректный выбор.")
                    
            elif choice == "3":
                # Добавить новую книгу
                print("\nДобавление новой книги:")
                try:
                    title = input("Название: ").strip()
                    author = input("Автор: ").strip()
                    
                    # Ввод ISBN с валидацией
                    from utils import validate_isbn
                    while True:
                        isbn = input("ISBN: ").strip()
                        if validate_isbn(isbn):
                            break
                        print("Некорректный ISBN. Попробуйте снова.")
                    
                    genre = input("Жанр: ").strip()
                    
                    # Ввод года с проверкой
                    while True:
                        year = input("Год издания: ").strip()
                        if year.isdigit() and 1000 <= int(year) <= 2025:
                            year = int(year)
                            break
                        print("Некорректный год. Введите число от 1000 до 2025.")
                    
                    # Создаем и добавляем книгу
                    from book import Book
                    new_book = Book(author, year, title, genre, isbn)
                    library.add_book(new_book)
                    print(f"Книга '{title}' успешно добавлена!")
                    
                except ValueError as e:
                    print(f"Ошибка: {e}")
                except Exception as e:
                    print(f"Произошла ошибка: {e}")
                    
            elif choice == "4":
                # Выдать книгу
                print("\nВыдача книги:")
                isbn = input("Введите ISBN книги для выдачи: ").strip()
                reader = input("Введите имя читателя: ").strip()
                
                try:
                    if library.issue_book(isbn, reader):
                        print(f"Книга успешно выдана читателю {reader}!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
                    
            elif choice == "5":
                # Вернуть книгу
                print("\nВозврат книги:")
                isbn = input("Введите ISBN книги для возврата: ").strip()
                
                try:
                    if library.return_book(isbn):
                        print("Книга успешно возвращена!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
                    
            elif choice == "6":
                # Показать статистику
                stats = library.get_statistics()
                from utils import format_statistics
                print(format_statistics(stats))
                
            elif choice == "7":
                # Сохранить библиотеку
                from file_handler import save_to_file
                if save_to_file(library):
                    print("Библиотека успешно сохранена!")
                    
            elif choice == "8":
                # Удалить книгу
                print("\nУдаление книги:")
                isbn = input("Введите ISBN книги для удаления: ").strip()
                
                try:
                    if library.remove_book(isbn):
                        print("Книга успешно удалена!")
                except ValueError as e:
                    print(f"Ошибка: {e}")
                    
            else:
                print("Некорректный выбор. Попробуйте снова.")
                
        except KeyboardInterrupt:
            # Обработка Ctrl+C
            print("\n\nПрограмма прервана пользователем.")
            save = input("Сохранить изменения перед выходом? (да/нет): ").lower()
            if save in ('да', 'д', 'yes', 'y'):
                from file_handler import save_to_file
                save_to_file(library)
            break
            
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")
            continue

# Добавляем точку входа
if __name__ == "__main__":
    main()