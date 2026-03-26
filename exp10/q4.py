class parent:
    def identity(self):
        print("It is parent class")

class child(parent):
    def identity(self):
        print("It is child class")
        
c1=child()
c1.identity()
parent().identity()