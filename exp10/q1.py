class parent:
    def display_parent():
        print("It belongs to parent class")

class child(parent):
    def display_child():
        print("It belongs to child class")
        
c1=child
c1.display_child()
c1.display_parent()