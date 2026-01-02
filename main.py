class circle:
    def __init__(self,area,peri):
         self.area=area
         self.peri=peri
    def dis(self):
         print(self.area,self.peri)
r=int(input("Enter radius of circle: "))
ar=3.14*(r**2)
pe=2*3.14*r
crc=circle(ar,pe)
crc.dis()