import pickle
import os

class Person:
    def __init__(self, name):
        self.name = name
    
    def get_name(self):
        return self.name

class Librarian(Person):
    def add_book(self, lib, title, author):
        lib.books.append(Book(title, author))
        return "Книга добавлена"
    
    def remove_book(self, lib, book_id):
        for b in lib.books:
            if b.id == book_id:
                lib.books.remove(b)
                return "Книга удалена"
        return "Книга не найдена"
    
    def register_user(self, lib, name):
        lib.users.append(User(name))
        return "Пользователь зарегистрирован"
    
    def view_users(self, lib):
        if not lib.users:
            return "Нет пользователей"
        return "\n".join([f"{i+1}. {u.name}" for i, u in enumerate(lib.users)])
    
    def view_books(self, lib):
        if not lib.books:
            return "Нет книг"
        return "\n".join([f"{i+1}. {b}" for i, b in enumerate(lib.books)])

class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self.my_books = []
    
    def available_books(self, lib):
        avail = [b for b in lib.books if b.available]
        if not avail:
            return "Нет доступных книг"
        return "\n".join([f"{i+1}. {b}" for i, b in enumerate(avail)])
    
    def borrow_book(self, lib, book_id):
        for b in lib.books:
            if b.id == book_id and b.available:
                b.available = False
                self.my_books.append(b)
                return f"Вы взяли '{b.title}'"
        return "Книга недоступна"
    
    def return_book(self, lib, book_id):
        for b in self.my_books:
            if b.id == book_id:
                b.available = True
                self.my_books.remove(b)
                return f"Вы вернули '{b.title}'"
        return "У вас нет такой книги"
    
    def my_books_list(self):
        if not self.my_books:
            return "У вас нет книг"
        return "\n".join([f"{i+1}. {b}" for i, b in enumerate(self.my_books)])

class Book:
    counter = 1
    def __init__(self, title, author):
        self.id = Book.counter
        Book.counter += 1
        self.title = title
        self.author = author
        self.available = True
    
    def __str__(self):
        status = "✓" if self.available else "✗"
        return f"[{self.id}] {self.title} - {self.author} ({status})"

class Library:
    def __init__(self):
        self.books = []
        self.users = []
        self.librarian = Librarian("Библиотекарь")
    
    def find_user(self, name):
        for u in self.users:
            if u.name == name:
                return u
        return None
    
    def find_book(self, book_id):
        for b in self.books:
            if b.id == book_id:
                return b
        return None

def save_data(lib):
    with open("library.txt", "wb") as f:
        pickle.dump(lib, f)

def load_data():
    if os.path.exists("library.txt"):
        with open("library.txt", "rb") as f:
            return pickle.load(f)
    return Library()

def main():
    lib = load_data()
    
    while True:
        print("\n=== БИБЛИОТЕКА ===")
        print("1. Библиотекарь")
        print("2. Пользователь")
        print("3. Выход")
        
        cmd = input("Выберите: ")
        
        if cmd == "1":
            lib_menu(lib)
        elif cmd == "2":
            name = input("Ваше имя: ")
            user = lib.find_user(name)
            if user:
                user_menu(lib, user)
            else:
                print("Пользователь не найден")
        elif cmd == "3":
            save_data(lib)
            print("До свидания!")
            break

def lib_menu(lib):
    lib_obj = lib.librarian
    while True:
        print(f"\n=== {lib_obj.get_name()} ===")
        print("1. Добавить книгу")
        print("2. Удалить книгу")
        print("3. Добавить пользователя")
        print("4. Список пользователей")
        print("5. Список книг")
        print("6. Назад")
        
        cmd = input("Выберите: ")
        
        if cmd == "1":
            title = input("Название: ")
            author = input("Автор: ")
            print(lib_obj.add_book(lib, title, author))
            save_data(lib)
        
        elif cmd == "2":
            print(lib_obj.view_books(lib))
            try:
                bid = int(input("ID книги: "))
                print(lib_obj.remove_book(lib, bid))
                save_data(lib)
            except:
                print("Ошибка")
        
        elif cmd == "3":
            name = input("Имя: ")
            print(lib_obj.register_user(lib, name))
            save_data(lib)
        
        elif cmd == "4":
            print(lib_obj.view_users(lib))
        
        elif cmd == "5":
            print(lib_obj.view_books(lib))
        
        elif cmd == "6":
            break

def user_menu(lib, user):
    while True:
        print(f"\n=== {user.name} ===")
        print("1. Доступные книги")
        print("2. Взять книгу")
        print("3. Вернуть книгу")
        print("4. Мои книги")
        print("5. Назад")
        
        cmd = input("Выберите: ")
        
        if cmd == "1":
            print(user.available_books(lib))
        
        elif cmd == "2":
            print(user.available_books(lib))
            try:
                bid = int(input("ID книги: "))
                print(user.borrow_book(lib, bid))
                save_data(lib)
            except:
                print("Ошибка")
        
        elif cmd == "3":
            print(user.my_books_list())
            try:
                bid = int(input("ID книги: "))
                print(user.return_book(lib, bid))
                save_data(lib)
            except:
                print("Ошибка")
        
        elif cmd == "4":
            print(user.my_books_list())
        
        elif cmd == "5":
            break

if __name__ == "__main__":
    main()