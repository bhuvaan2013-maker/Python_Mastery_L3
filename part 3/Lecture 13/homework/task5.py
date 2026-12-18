class Map:
    def __init__(self,key_type,value_type):
        self.key_type=key_type
        self.value_type=value_type
        self.data={}
    def __getitem__(self,key):
        return self.data[key]
    def __setitem__(self,key,value):
        if not isinstance(key,self.key_type):
            raise TypeError(f"Key must be of type {self.key_type.__name__}")
        if not isinstance(value,self.value_type):
            raise TypeError(f"Value must be of type {self.value_type.__name__}")
        self.data[key]=value
    def __contains__(self,key):
        return key in self.data
    def __iter__(self):
        return iter(self.data)
    def __len__(self):
        return len(self.data)
    def __add__(self,other):
        if not isinstance(other,Map):
            raise TypeError("Can only add another Map")
        if self.key_type!=other.key_type or self.value_type!=other.value_type:
            raise TypeError("Both Maps must have the same key and value types")
        result = Map(self.key_type,self.value_type)
        for key in self:
            result[key]=self[key]
        for key in other:
            result[key]=other[key]
        return result
    def __str__(self):
        return str(self.data)
menu1=Map(str,int)
menu2=Map(str,int)
for _ in range(2):
    name=input()
    price=int(input())
    menu1[name]=price
for _ in range(2):
    name=input()
    price=int(input())
    menu2[name]=price
combined=menu1+menu2
print(combined)
print(menu1)
