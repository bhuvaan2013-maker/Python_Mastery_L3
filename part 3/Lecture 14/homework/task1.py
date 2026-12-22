class Song:
    def __init__(self,title,length):
        self.title=title
        self.length=length
class Playlist:
    def __init__(self,name):
        self.name=name
        self.playlist=[]
        self.total=0
    def __len__(self):
        return len(self.playlist)
    def add_song(self,song):
        if isinstance(song,Song):
            self.playlist.append(song)
            self.total+=song.length
    def __str__(self):
        result = f"Playlist: {self.name}\n"
        for i,a in enumerate(self.playlist):
            result += f"{i+1}. {a.title} - {a.length} min\n"
        result += f"Total time: {self.total} min"
        return result
trip = Playlist("Road Trip")
trip.add_song(Song("Sunrise", 4))
trip.add_song(Song("Highway", 3))
print(len(trip))
print(trip)