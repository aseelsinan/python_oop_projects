

class BooksError(Exception):
   '''Base Exception for Library Management System'''



class DuplicateBookError(BooksError):
  'raised when you try to add existing book '

class BookNotFoundError(BooksError):
  'raised when an book id doesn\'t exist'


class BookAlreadyIssueError(BooksError):
  'raised when you try to issue isuued book'


class BookAlreadyExistError(BooksError):
  'raised when you try to return an avilable book book'

