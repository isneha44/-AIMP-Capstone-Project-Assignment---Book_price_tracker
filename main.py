#Book Price Tracker

from models import Book, Inventory


inventory = Inventory()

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
       

    elif choice == "2":
        print("Scraping books...")

        

    elif choice == "3":

        keyword = input("Enter book title to search: ")

        inventory.search_book(keyword)


    elif choice == "4":

        print("\n========== ADD NEW BOOK ==========")

        title = input("Enter book title: ")

        price = float(input("Enter book price in GBP: "))

        availability = input("Enter availability: ")

        book = Book(title, price, availability)

        inventory.add_book(book)


    elif choice == "5":

        print("Updating book...")


    elif choice == "6":

        print("Deleting book...")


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
