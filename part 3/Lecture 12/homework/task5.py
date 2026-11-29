class SlotError(Exception):
    pass
class Shelf:
    def __init__(self,capacity):
        self.list=[None for a in range(capacity)]
    def __setitem__(self,slot,title):
        if slot<0 or slot>=len(self.list):
            raise SlotError("No such slot")
        elif not(isinstance(title,str)):
            raise ValueError("Title must be text")
        else:
            self.list[slot]=title
    def __getitem__(self,slot):
        if slot<0 or slot>=len(self.list):
            raise SlotError("No such slot")
        else:
            print(self.list[slot])
    def __len__(self):
        return len(self.list)
    def __str__(self):
        return f"Shelf({self.list})"
capacity = int(input())
shelf = Shelf(capacity)
shelf[0] = input()
shelf[1] = input()
try:
    shelf[capacity] = "Hamlet"
except SlotError as e:
    print(e)
print(shelf)
print(len(shelf))