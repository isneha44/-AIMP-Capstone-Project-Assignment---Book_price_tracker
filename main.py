#Book Price Tracker

from models import Book, Inventory,InvalidPriceError


inventory = Inventory() # To same inventory and its books remain available when the menu repeats.


def show_menu():
 print("\n=============Book Price Tracker==================")
 print("1. View all books")
 print("2. Scrape books from website")
 print("3. Search a book")
 print("4. Add a book")
 print("5. Update a book")
 print("6. Delete a book")
 print("7. Convert book prices to LKR")
 print("8. Export summary report")
 print("9. Save data")
 print("0. Exit")


while True:

    show_menu()

    choice = input("Enter your choice: ")


    if choice == "1":

       print("\n========== ALL BOOKS ==========")
       
       inventory.view_books()
       print(f"Total books in inventory: {len(inventory)}") # total Book Count via __len__
       

    elif choice == "2":
        print("Scraping books...")

        

    elif choice == "3":

        keyword = input("Enter book title to search: ")

        inventory.search_book(keyword)


    elif choice == "4":

        print("\n========== ADD NEW BOOK ==========")

        try:

         title = input("Enter book title: ").strip() # .strip() =>	Removes spaces at the beginning and end.
 
         if not title or not any(char.isalpha() for char in title):  # char.isalpha() => Checks whether a character is a letter.

           raise ValueError("Book title must contain letters.")

         
         price = float(input("Enter book price in GBP: "))

         
         availability = input("Enter availability: ").strip()
         if not availability or not any(char.isalpha() for char in availability):
            raise ValueError("Availability must contain text.")


         book = Book(title, price, availability)

         inventory.add_book(book)
    
        except InvalidPriceError as e:

         print("Invalid Price:", e)

        except ValueError as e:
         print("Invalid Input:", e)



    elif choice == "5":

        print("\n========== UPDATE BOOK ==========")

        try:

         inventory.view_books()

         book_number = int(input("Enter book number to update: "))

         title = input("Enter new book title: ").strip()

         if not title or not any(char.isalpha() for char in title):
                raise ValueError("Book title must contain letters.")


         price = float(input("Enter new price in GBP: "))

         availability = input("Enter new availability: ").strip()

         if not availability or not any(char.isalpha() for char in availability):
               raise ValueError("Availability must contain text.")


         inventory.update_book(book_number, title, price, availability)

        except InvalidPriceError as e:
            print("Invalid Price:", e)

        except ValueError as e:
            print("Invalid Input:", e)

     
     
    elif choice == "6":

     inventory.view_books()

     book_number = int(input("Enter book number to delete: "))

     inventory.delete_book(book_number)



    elif choice == "7":

        print("Converting currency...")


    elif choice == "8":

        print("Exporting report...")


    elif choice == "9":

        print("Saving data...")


    elif choice == "0":

        print("Thank you for using Book Price Tracker!")

        break


    else:

        print("Invalid choice. Please try again.")
