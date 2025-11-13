'''
class Dog:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f'{self.name} is {self.age} years old and says Woof!')

    def birthday(self):
        self.age += 1
        print(f'Happy birthday {self.name}, you got {self.age} years old!')

my_dog = Dog('Dobby', 7)
my_dog.birthday()
my_dog.birthday()
'''
'''
class Students:

    def __init__(self, grades):
        self.__grades = grades

    def averige_grade(self):
        sum = 0
        for i in self.__grades:
            sum += i
        averige = sum / len(self.__grades)
        return averige
    
Tom = Students((3,5,2,2))
print(Tom.averige_grade())
'''
'''
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks!")

class Cat(Animal):
    def speak(self):
        print(f'{self.name} Meaus.')

class Bird(Animal):
    def speak(self):
        print(f'{self.name} pip pip.')

animals = [Dog('Dobby'), Cat('Hugo'), Bird('Any'), Animal('Rino'), Cat('Emil')]
for animal in animals:
    animal.speak()
'''
'''
class BankAccount:
    
    def __init__(self, name, age, balance):

        self.MOD_NAME_STR = 'OOP_training.'
        self.FUNC_NAME = 'Bank'
        self.ERR_STATEMENT = 'Error: '+ self.MOD_NAME_STR + self.FUNC_NAME

        self.__balance = balance
        self.__name = name
        self.__age = age 
        self.defined = True
        
        

    def deposit(self, ammount):
        self.__balance += ammount

    def withdraw(self, ammount):

        self.FUNC_NAME = 'withdraw()'
        self.ERR_STATEMENT = 'Error: ' + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            
            if self.__balance >= ammount:
                self.__balance -= ammount
            else: 
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n withdraw not possible\n balance to low'
                raise Exception
        
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)

    def transfer(self, owner, ammount):
        
        self.FUNC_NAME = 'transfer()'
        self.ERR_STATEMENT = 'Error: ' + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = owner.defined
            c2 = True if self.__balance >= ammount else False
            c10 = c1 and c2

            if c10:
                self.withdraw(ammount)
                owner.deposit(ammount)
            else: 
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n owner not defined'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n transfer not possible\n balance to low'
                raise Exception
        
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)
    
    def get_balance(self):
        return self.__balance
    
Jerry = BankAccount('Jerry Watson', 56, 200)
Maggy = BankAccount("Maggy O'Connor", 45, 50)
Anna = 5
print(Jerry.get_balance())
print(Maggy.get_balance())
Maggy.deposit(30)
print(Maggy.get_balance())
Jerry.withdraw(60)
print(Jerry.get_balance())
Jerry.transfer(Maggy, 40)
print(Jerry.get_balance())
print(Maggy.get_balance())
Jerry.transfer(Anna, 30)
'''

class Library:
        
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
    
    def add_member(self, member):
        self.members.append(member)

    def available_books(self):
        available = []
        for book in self.books:
            if isinstance(book, Book):
                if book.available():
                    available.append(book.title)
        print('Books available: ', available if available else 'None')

class Book:

    def __init__(self, title, copy_id = 1):
        self.holder = None
        self.title = title 
        self.copy_id = copy_id

    def available(self):
        return self.holder is None

    def find(self):
        if self.available():
            print(f'{self.title} is not borrowed')
        else:
            print(f'{self.holder} has borrowed the book {self.title}')


class Member:

    def __init__(self, name): 
        self.borrowed = []
        self.name = name 

    def give_back(self, book):
        if isinstance(book, Book):
            if book in self.borrowed:
                self.borrowed.remove(book)
                book.holder = None
                print(f'{self.name} gave back {book.title}')
            else: 
                print(f'{book.title} is not borrowed by {self.name}') 
        else:
            print('book has to be a "Book"')

    def borrow(self, book):
        if isinstance(book, Book):
            if book.available():
                self.borrowed.append(book)
                book.holder = self.name
                print(f'{self.name} borrowed {book.title}')
            else: 
                print(f'{book.title} is not available')
        else:
            print('book has to be a "Book"')

    def give_all_back(self):
        for book in self.borrowed[:]:
            self.give_back(book)

    def have(self):
        books = []
        for book in self.borrowed:
            books.append(book.title)
        print(f'{self.name} has borrowed {books}')

library = Library()

HR1 = Book('Harry Potter I')
HR2 = Book('Harry Potter II')
HR3 = Book('Harry Potter III')
HR4 = Book('Harry Potter IV')
HR5 = Book('Harry Potter V')
HR6 = Book('Harry Potter VI')
HR7 = Book('Harry Potter VII 1')
HR8 = Book('Harry Potter VII 2')
books = [HR1, HR2, HR3, HR4, HR5, HR6, HR7, HR8]

for book in books:
    library.add_book(book)

Tom = Member('Tom Cruse')
Jerry = Member('Jerry Watson')
Maggy = Member("Maggy O'Connor")

library.add_member(Tom)
library.add_member(Jerry)
library.add_member(Maggy)

# Borrowing
Tom.borrow(HR1)  # Tom borrows HP1
Jerry.borrow(HR1)  # HP1 already borrowed
Jerry.borrow(HR2)  # Jerry borrows HP2

# Checking
library.available_books()
Tom.have()
Jerry.have()

# Returning
Tom.give_back(HR1)
library.available_books()
