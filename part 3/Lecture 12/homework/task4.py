class Array:
    def __init__(self,s1,s2,s3,s4):
        self.list=[s1,s2,s3,s4]
        self.k=[]
    def diaply(self):
        for a in range(len(self.list)):
            print(f"{a+1}. {self.list[a]}")
    def found(self,songs):
        for song in self.list:
            if song==songs:
                self.k.append(song)
            else:
                None
        if len(self.k)==0:
            print(f"Not found")
        else:
            print(f"Found")
s1=input()
s2=input()
s3=input()
s4=input()
songs=input()
playlist=Array(s1,s2,s3,s4)
playlist.diaply()
playlist.found(songs)                                               