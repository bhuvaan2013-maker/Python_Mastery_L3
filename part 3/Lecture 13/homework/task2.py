class Map: 
    def __init__(self,key_dtype,value_dtype): 
        self.key_dtype = key_dtype
        self.value_dtype = value_dtype
        self.map = {}
    def __getitem__(self,key): 
        if isinstance(key,self.key_dtype): 
            return self.map[key]
        else: 
            print(f"Invalid key type")
    def __setitem__(self,key,value): 
        self.map[key]=value
    def read(self,key):
        flag=True
        for letter in key:
            if letter!=int:
                flag=False
            else:
                pass
        if flag==True:
            num=raw.isdigit(key)
            for keys in range(self.map):
                if self.map[keys]==num:
                    self.map[keys].remove()
                else:
                    print(f"Book {key} not found")
        else:
            for keys in range(self.map):
                if self.map[keys]==key:
                    self.map[keys].remove()
                else:
                    print(f"Book {key} not found")
    def __str__(self):
        return str(self.map)
shelf = Map(int, str)
shelf[101] = "Matilda"
shelf[102] = "Dune"
shelf[103] = "Hobbit"
key=input()
shelf.read(key)
print(shelf.map)