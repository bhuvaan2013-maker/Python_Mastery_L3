class Innings:
    def __init__(self,title,scores):
        self.title=title
        self.scores=scores
    @property
    def total(self):
        return sum(self.scores)
    def __eq__(self,other):
        return self.total==other.total
    def __gt__(self,other):
        return self.total>other.total
tigers = Innings("Tigers", [45, 30, 12, 8])
lions = Innings("Lions", [50, 25, 20])
eagles = Innings("Eagles", [60, 10])
print(tigers.total, lions.total, eagles.total)
print(tigers == lions)
print(tigers > lions)
print(tigers > eagles)
print(eagles > tigers)
print(eagles < tigers)