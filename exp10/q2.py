class grandparent:
    def display_gparent():
        print("It belongs to grandparent class")
        
class parent(grandparent):        
    def display_parent():
        print("It belongs to parent class")

class child(parent):
    def display_child():
        print("It belongs to child class")
        
c1=child
c1.display_child()
c1.display_parent()
c1.display_gparent()