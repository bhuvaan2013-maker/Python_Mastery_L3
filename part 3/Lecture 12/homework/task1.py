class Array:
    def __init__(self,*persons):
        self.list=list(persons)
    def seat_number(self,num):
        print(f"Seat number {num} belongs to {self.list[int(num)]}")
        print(f"Seats in the row: {len(self.list)}")
p1=input()
p2=input()
p3=input()
p4=input()
seat_num=int(input())
cinema=Array(p1,p2,p3,p4)
cinema.seat_number(seat_num)