from dataclasses import dataclass
from exceptions import *
# Errors Classes 


@dataclass
class Book:
  book_id : int
  title : str
  author : str 
  is_assue : bool = False
  def __post_init__(self):
    
    if not isinstance(self.book_id, int):
      raise TypeError("book_id must be an integer")
    if not isinstance(self.title, str):
      raise TypeError("title must be a string")
    if not isinstance(self.author, str):
      raise TypeError("author must be a string")
    if not isinstance(self.is_assue, bool):
      raise TypeError("is_assue must be a boolean")
    self.title = self.title.strip()
    self.author=self.author.strip()

    if self.book_id<=0:
      raise ValueError("book_id must be positive integer")
    if not self.title:
      raise ValueError("title cannot be empty")
    if not self.author:
      raise ValueError("author cannot be empty")
    



class Library:
  def __init__(self)->None:
    self.books:dict[int, Book] = {}

  def get_exisitng_book(self,book_id)->Book:
    book=self.books.get(book_id)
    if not book:
      raise BookNotFoundError(f'Book with ID {book_id} Not found')
    return book
  def get_book(self, book_id: int)->Book|None:
    return self.books.get(book_id)

  def get_all_books(self)->list[Book]:
    return list(self.books.values())

  def add_book(self ,book:Book)->None:
    if book.book_id in self.books:
      raise DuplicateBookError(f'There are book with {book.book_id}')
    self.books[book.book_id]=book

  def update_book(self,book_id:int,title:str,author:str,is_assue:bool)->Book:
    self.get_exisitng_book(book_id)
    updated_book=Book(book_id,title,author,is_assue)
    self.books[book_id]=updated_book
    return updated_book


  def delete_book(self,book_id:int)->Book:
    self.get_exisitng_book(book_id)
    self.books.pop(book_id)


  def issue_book(self,book_id:int)->Book:
    book=self.get_exisitng_book(book_id)
    
    if book.is_assue:
      raise BookAlreadyIssueError(f'Book with id {book_id} is already assue')
    book.is_assue=True
    return book

  def return_book(self,book_id):
    book=self.get_exisitng_book(book_id)
    
    if not book.is_assue:
      raise BookAlreadyExistError('this book is not assue')
    book.is_assue=False

  def search_book(self,query:str)->list[Book]:
      if not isinstance(query,str) or not query.strip():
        return []
      cleaned_query=query.strip().casefold()
      return [
          book
          for book in self.books.values()
            if cleaned_query in book.title.casefold()
            or cleaned_query in book.author.casefold()
        ]




# Helper Method
def parse_pool(value:str)->bool:
  normalized_value=value.strip().casefold()
  if normalized_value in {'1','true','yes','y'}:
    return True
  if normalized_value in {'0','false','no','n'}:
    return False
  raise ValueError('invalid boolean value Enter "yes" or "no"')

def make_table(books:list[Book])->None:
  if not books:
    raise BookNotFoundError('There is no book in system')
  print(f'{'id':<8} {'name':<18} {'author':12} :{'is_assue':<10} ')
  print('#'*50)
  for book in books:
    print(f'{book.book_id:<8} {book.title:<18} {book.author:12} :{book.is_assue:<10} ')
        







def main():
  library=Library()
  while True:
    print('='*10)
    print('1. Add Book ')
    print('2. Display Books ')
    print('3. Issue Book ')
    print('4. Return Book ')
    print('5. Search Book ')
    print('6. Delete Book ')
    print('7. Update Book ')
    print('8. Exit')

    choice=input('Enter your choice 1-8 : ').strip()
    try:
      if choice=='1':
          book_id = int(input('Enter Book ID : '))
          title =input('Enter Book Name : ')
          author = input('Ente Book Author : ')
          book=Book(book_id,title,author)
          library.add_book(book)
          print('Book Added Successfully : ')

      elif choice=='2':
        books= library.get_all_books()
        make_table(books)


      elif choice=='3':
        book_id=int(input('Enter Book ID To Issue : ').strip())
        library.issue_book(book_id)


      elif choice == '4':
        book_id=int(input('Enter Book ID To Return : ').strip())
        library.return_book(book_id)

      elif choice =='5':
        query=input('Enter Book title Or author : ').strip()
        books=library.search_book(query)
        make_table(books)
      elif choice =='6':
        book_id=int(input('Enter Book ID To Delete :  ').strip())
        library.delete_book(book_id)
        

      elif choice =='7':
        book_id = int(input('Enter Book ID : '))
        title =input('Enter Book Name : ')
        author = input('Ente Book Author : ')
        is_assue=parse_pool(input('Enter Book Issue : '))
        library.update_book(book_id,title,author,is_assue)
        print('Book Added Successfully')

      elif choice=='8':
        print("Exiting program.")
        break

      else:
          print("Invalid choice. Please select a number between 1 and 6.")

    except (BooksError,ValueError) as exept:
      print(exept)

    

if __name__=='__main__':
  try:
    main()
  except KeyboardInterrupt:
      print("\nProgram interrupted. Exiting cleanly.")
    
