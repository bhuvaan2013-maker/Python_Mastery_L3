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
register = Map(str,str)
register["Ria"]="P"
register["Sam"]="A"
register["Tara"]="P"
register["Uma"]="A"
register["Vik"]="A"
name=input()
if name in register:
    print(f"{name} is in the register")
else:
    print(f"{name} is not in the register")
absent = 0
for student in register:
    if register[student]=="A":
        absent+=1
print(f"Absent: {absent} of {len(register)}")
