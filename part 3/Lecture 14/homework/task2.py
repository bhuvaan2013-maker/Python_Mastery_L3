class Book:
    def __init__(self,title,pages):
        self.title=title
        self.pages=pages
class Shelf:
    def __init__(self,books):
        self.shelf=books.copy()
        self.newshelf=[]
    def __add__(self, other):
        if isinstance(other,Shelf) and isinstance(self,Shelf):
            for book in self.shelf:
                self.newshelf.append(book)
            for book in other.shelf:
                self.newshelf.append(book)
            self.newwshelf=Shelf(self.newshelf)
            return self.newwshelf
        else:
            raise ValueError("Can only add a Shelf to a Shelf")
    @property
    def total_pages(self):
        return sum(book.pages for book in self.shelf)
    def __len__(self):
        return len(self.shelf)
fiction = Shelf([Book("Dune", 600), Book("Emma", 400)])
science = Shelf([Book("Cosmos", 350)])
merged = fiction + science
print(len(fiction), len(science), len(merged))
print(fiction.total_pages, science.total_pages, merged.total_pages)
try:
    fiction + "Cosmos"
except ValueError as error:
    print(error)