class Book:

    def __init__(self, title, price, availability):

        self.title = title
        self.price = price
        self.availability = availability


    def display_book(self):

        print(f"Title: {self.title}")
        print(f"Price: GBP {self.price:.2f}")
        print(f"Availability: {self.availability}")


    



class Inventory:

    def __init__(self):

        self.books = []


    # inventory = Inventory()

    # book1 = Book("Python Basics", 25.50, "In Stock")

    # inventory.add_book(book1)


    def add_book(self, book):
    
            self.books.append(book)
    
            print("Book added successfully!")


    def view_books(self):

        if len(self.books) == 0:

            print("No books available.")

        else:

            for index, book in  enumerate (self.books,start=1):

                print(f"Book Number: {index}")
                book.display_book()
                print("------------------")


    def search_book(self, keyword):

        found = False

        for book in self.books:

            if keyword.lower() in book.title.lower():

                book.display_book()
                found = True

        if found == False:

            print("Book not found.")


    def update_book(self, book_number,title, price, availability):

     index = book_number - 1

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


