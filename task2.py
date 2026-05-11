from typing import List
from abc import abstractmethod, ABC
import logging

logging.basicConfig(format="%(asctime)s %(message)s", level=logging.INFO)


class Book:
    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year


class LibraryInterface(ABC):
    def __init__(self) -> None:
        self.books: List[Book] = []

    @abstractmethod
    def add_book(self, book: Book) -> None:
        pass

    @abstractmethod
    def remove_book(self, title: str) -> None:
        pass

    @abstractmethod
    def show_books(self) -> None:
        pass


class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self.library = library

    def add_book(self, title: str, author: str, year: int) -> None:
        book = Book(title, author, year)
        self.library.add_book(book)

    def remove_book(self, title: str) -> None:
        self.library.remove_book(title)

    def show_books(self) -> None:
        self.library.show_books()


class Library(LibraryInterface):
    def add_book(self, book: Book) -> None:
        self.books.append(book)
        logging.info(f'Book "{book.title}" added to library')

    def remove_book(self, title: str) -> None:
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                logging.info(f'Book "{book.title}" removed from library')
                break

    def show_books(self) -> None:
        for book in self.books:
            logging.info(
                f"Title: {book.title}, Author: {book.author}, Year: {book.year}"
            )


def main() -> None:
    library: LibraryInterface = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        if command == "add":
            title = input("Enter book title: ").strip()
            author = input("Enter book author: ").strip()
            year = input("Enter book year: ").strip()

            if not year.isdigit():
                logging.info("Year must be an integer")
                continue

            manager.add_book(title, author, int(year))

        elif command == "remove":
            title = input("Enter book title to remove: ").strip()
            manager.remove_book(title)
        elif command == "show":
            manager.show_books()
        elif command == "exit":
            logging.info("You are logged out.")
            break
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
