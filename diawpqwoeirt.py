class A ():
    def __init__ (self, a):
        self.a = a
    def another (self, other):
        if self.a < other.a:
            return "less"
        else: 
            return "more"
    def __eq__ (self, other):
        if self.a == other.a:
            return "equal"
        else:
            return "not equal"
ob1 = A(2)
ob2 = A(3)
print ("passed values:", ob1.a, ob2.a)
print ("ob1 is", ob1.another(ob2))
print ("ob1 is", ob1 == ob2)
print ("ob2 is", ob2.another(ob1))
print ("ob2 is", ob2 == ob1)
