class parent:
    def __init__(self):
        print("parent constuctor")

class child(parent):
    def __init__(self):
        super().__init__()
        print("child constuctor")
        
c=child()