class ItemNotFound(Exception):
    pass
class Item:
    id=1
    def __init__(self,name,weight,quantity):
        self.name=name
        self.id=Item.id
        Item.id+=1
        self.weight=weight
        self.quantity=quantity
        self.total_weight=weight*quantity
class Backpack:
    id=1
    def __init__(self,item):
        self.items=item.copy()
        self.id=Backpack.id
        Backpack.id+=1
        self.newbag=[]
    def add_item(self,item):
        self.items.append(item)
    def __add__(self,other):
        return Backpack(self.items + other.items)
    def __sub__(self,other):
        flag=False
        for a in self.items:
            if a.id==other:
                self.items.remove(a)
                flag=True
        if flag==False:
            raise ItemNotFound(f"Item with id {other} not found")
    def __len__(self):
        return len(self.items)
    def __gt__(self,other):
        return self.total_weight>other.total_weight
    def __str__(self):
        result=f"Backpack {self.id}\n"
        for a in range(len(self.items)):
            p=f"{a+1}. {self.items[a].name} - {self.items[a].weight}kg x {self.items[a].quantity}\n"
            result+=p
        tuff=f"Total Weight: {self.total_weight}kg"
        result+=tuff
        return result
    @property
    def total_weight(self):
        return sum(item.total_weight for item in self.items)
bag1 = Backpack([Item("Tent", 4, 1), Item("Water", 1, 3)])
bag2 = Backpack([Item("Rope", 2, 2)])
both = bag1 + bag2
both - 2
print(len(both))
print(both.total_weight)
print(bag1 > bag2)
print(both)
try:
    both - 9
except ItemNotFound as error:
    print(error)