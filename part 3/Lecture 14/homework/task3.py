class MovieNotFound(Exception):
    pass
class Movie:
    id=1
    def __init__(self,title):
       self.title=title
       self.id=Movie.id
       Movie.id+=1
class Watchlist:
    def __init__(self,movies):
        self.movies=movies
    def __len__(self):
        return len(self.movies)
    def __sub__(self, other):
        flag=False
        for id in self.movies:
            if id.id==other:
                self.movies.remove(id)
                flag=True
        if flag==False:
            raise MovieNotFound(f"Movie with id {other} not found")
m1 = Movie("Inception")
m2 = Movie("Coco")
m3 = Movie("Up")
watchlist = Watchlist([m1, m2, m3])
watchlist - 2
print(len(watchlist))
for movie in watchlist.movies:
    print(movie.id, movie.title)
try:
    watchlist - 7
except MovieNotFound as error:
    print(error)