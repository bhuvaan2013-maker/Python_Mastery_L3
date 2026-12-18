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
        self.data[key] = value
inventory = Map(str, int)
inventory["potions"]=3
inventory["arrows"]=20
item=input()
extra=int(input())
inventory[item]=inventory[item]+extra
print(f"{item}: {inventory[item]}")

