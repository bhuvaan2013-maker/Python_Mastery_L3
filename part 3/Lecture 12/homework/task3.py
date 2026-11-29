class Array:
    def __init__(self):
        self.list=[0,0,0,0,0,0]
    def overs(self,o1,o2,o3,o4,o5,o6):
        self.list[0]=o1
        self.list[1]=o2
        self.list[2]=o3
        self.list[3]=o4
        self.list[4]=o5
        self.list[5]=o6
        self.sum=sum(self.list)
        self.high=max(self.list)
        self.low=min(self.list)
o1=int(input())
o2=int(input())
o3=int(input())
o4=int(input())
o5=int(input())
o6=int(input())
innings=Array()
innings.overs(o1,o2,o3,o4,o5,o6)
print(f"Highest over: {innings.high}")
print(f"Lowest over: {innings.low}")
print(f"Total runs: {innings.sum}")