class InvalidPriceError(Exception):
  pass # so No_One can add invalid prices like ->  ex :- -(negative) AND (InvalidPriceError) > is our own exception class,(Exception) > is Python's built-in base exception class,(pass) > means we don't need to add any extra code inside the class yet.
  
class Book:


    def __init__(self, title, price, availability): # __init__ ( constructor) -> that catch objects values


        self.title = title
        self.price = price
        self.availability = availability


    @property    # @property -> is allows us to access a method like an ordinary attribute while it Encapsulated.
    def price(self):

        return self.__price


    @price.setter
    def price(self, value):

        value = float(value)

        if value < 0:

            raise InvalidPriceError("Price cannot be negative.")

        self.__price = value



    # def display_book(self):

    #     print(f"Title: {self.title}")
    #     print(f"Price: GBP {self.price:.2f}")
    #     print(f"Availability: {self.availability}")

# Used Magic Method Instead Of display_book()
    def __str__(self): #  __str__ -> Using Magic Method  __str__ => to display a book as a readable string.
     return (f"Title: {self.title}\n" f"Price: GBP {self.price:.2f}\n" f"Availability: {self.availability}")



    



class Inventory:

    def __init__(self):

        self.books = [] # books = [] -> To create an empty list that stores Book objects.

    def __len__(self):  # __len__() -> to find the number of books in the inventory.
         return len(self.books)

    # inventory = Inventory()

    # book1 = Book("Python Basics", 25.50, "In Stock")

    # inventory.add_book(book1)


    def add_book(self, book):
    
            self.books.append(book)
    
            print("Book added successfully!")


    

    def view_books(self):

        #if len(self.books) == 0:
        if len(self) == 0:

            print("No books available.")

        else:

            for index, book in  enumerate (self.books,start=1): # enumerate() => (index) > represents the book number,(book)  > represents the actual Book object, (start=1) > tells Python to start numbering from 1.

                print(f"Book Number: {index}")
                #book.display_book()
                print(book) # display the Book List for view
                print("------------------")
   

    def search_book(self, keyword):

        found = False

        for book in self.books:

            if keyword.lower() in book.title.lower(): # .lower() -> To make searching case-insensitive.

                print(book) # Search A Book Results
                found = True

        if found == False:

            print("Book not found.")


    def update_book(self, book_number,title, price, availability):

     index = book_number - 1 # defining to start from book_number 1 -> Because users normally see book numbers starting at 1, but Python lists start at index 0.

     if index >= 0 and index < len(self.books):

        book = self.books[index]

        book.title = title
        book.price = price
        book.availability = availability

        print("Book updated successfully!")

     else:

        print("Invalid book number.")


    def delete_book(self, book_number):

     index = book_number - 1

     if index >= 0 and index < len(self.books):

        deleted_book = self.books.pop(index)

        print(f"{deleted_book.title} deleted successfully!")

     else:

        print("Invalid book number.")


