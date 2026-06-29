import json
import os

class Books:
    def __init__(self):
        self.books = []
        if os.path.exists("library.jsonL"):
            
            with open("library.jsonL","r") as file:
                for line in file:
                    self.books.append(json.loads(line))

    def addBooks(self):

        bookname:str = input("Enter the name of the Book: ")
        bookAuthor:str = input("Enter the Author of the Book: ")
        publishDate:str = input("Enter the date of Publishing: ")
        authorDOB:str = input("Enter the date of birth of the author: ")
        Location:str = input("Enter the Location: ")
        
        book = {"NAME OF THE BOOK " : bookname,
                "NAME OF THE AUTHOR ": bookAuthor,
                "PUBLISH DATE " : publishDate,
                "AUTHOR DOB ": authorDOB,
                "LOCATION " :Location}
        
        self.books.append(book)
            
        with open("library.jsonL","a") as file:
            file.write(json.dumps(book) +"\n")

    def viewBooks(self): 
        if not self.books:
            print("There is no book ")
        try:
          with open("library.jsonL","r")  as file:
           for line in file:
               print(json.loads(line))

        except FileNotFoundError:
            print("Book not available.")

    def searchbook(self):
        
        searchBook:str = input("Enter the name of the book :  ")
        found = False
        for book in self.books:
         
         if book["NAME OF THE BOOK "] == searchBook:
             
             print(book)
             found = True
             break
         
        if not found:
         print("Book not found")

    def update_book_information(self):
        if not self.books:
            print("There is no book ")

        searchBook:str = input("Enter the name of the book :  ")

        for book in self.books:

            if book["NAME OF THE BOOK "] == searchBook:
                book["NAME OF THE AUTHOR"] = input("Enter the name : ")
                book["AUTHOR DOB"] = input("Enter Author DOB : ")

                with open("library.jsonL","w") as file:

                    for book in self.books:
                        file.write(json.dumps(book) +"\n")

    def delete_book(self):  

            searchBook:str = input("Enter the name of the book :  ")

            for index , book in enumerate(self.books):
                if book["NAME OF THE BOOK "] == searchBook:

                 del self.books[index]

            with open("library.jsonL","w") as file:

                    for book in self.books:
                        file.write(json.dumps(book) +"\n")

                        print("The book is been deleted")
                 
def main():

    b:Books = Books()

    while True:
        print("1. Add Books ")
        print("2. View Details ")
        print("3. Search Book ")
        print("4. Upadate Book ")
        print("5. Delete Book ")
        print("6. Exit ")
        
        choice:int = int(input("Enter your choice: "))

        match(choice):
            case 1:
                b.addBooks()

            case 2:
                b.viewBooks()

            case 3:
                b.searchbook()

            case 4:
                b.update_book_information()

            case 5:
                b.delete_book()

            case 6:
                print("Existing...")
                break
                
if __name__ =="__main__":  
    main()
