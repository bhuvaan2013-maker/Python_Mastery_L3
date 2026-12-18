class Map: 
    def __init__(self,key_dtype,value_dtype): 
        self.key_dtype = key_dtype
        self.value_dtype = value_dtype
        self.map = {}

    def add(self,key,value): 
        if isinstance(key,self.key_dtype) and isinstance(value,self.value_dtype):
            self.map[key] = value 
        else: 
            raise ValueError(f"Key data type should be {self.key_dtype} and Value data type should be {self.value_dtype}") 

    def __str__(self): 
        return f"{self.map}"

    def remove(self,key): 
        if isinstance(key,self.key_dtype): 
            if key in self.map: 
                # delete the key value pair 
                self.map.pop(key)
            else: 
                raise KeyError(f"{key} is not there in map")
        else: 
            raise ValueError(f"Invalid Key type. Key should be {self.key_dtype}")

    def __getitem__(self,key): 
        if isinstance(key,self.key_dtype): 
            return self.map[key]
        else: 
            raise ValueError(f"Invalid Key type. Key should be {self.key_dtype}")

    def __setitem__(self,key,value): 
        self.add(key,value)
    
    def __iter__(self): 
        for key in self.map: 
            yield key 

    def __contains__(self,key): 
        if isinstance(key,self.key_dtype): 
            return key in self.map
        else: 
            raise ValueError(f"Invalid Key type. Key should be {self.key_dtype}")

    def __len__(self): 
        return len(self.map)
    def __add__(self,other):
        self.newlist={}
        for key in range(self.map):
            self.newlist[key]=self.map[key]
        return self.newlist
student = Map(str,str)
student.add("Age","13")
student["Name"] = "Alex"
students=Map(str,str)
students["mellamo"]="okji"
print(student["Age"])
print(student+students)