class Father:
    def skill1():
        print("This skill belongs to Father class")
        
class Mother:        
    def skill2():
        print("This skill belongs to Mother class")

class child(Father,Mother):
    def skill3():
        print("This skill belongs to child class")
                
c1=child
c1.skill1()
c1.skill2()
c1.skill3()