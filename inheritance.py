'''class parent():
    def output(self):
        print('i am the parent')
class child(parent):
    def outputc(self):
        print('i am the child')
c=child()
c.output()
c.outputc()                '''

'''class gparent():
    def outputg(self):
        print('i am the grandparent')
class parent(gparent):
    def output(self):
        print('i am the parent')
class child(parent):
    def outputc(self):
        print('i am the child')
c=child()
c.outputg()
c.output()
c.outputc()              '''


class parent():
    def output(self):
        print('i am the parent')
class child1(parent):
    def outputc1(self):
        print('i am the first child')
class child2(parent):
    def outputc2(self):    
        print('i am the second child')   
c1=child1()
c2=child2()
c1.output()   
c1.outputc1() 
c2.output()
c2.outputc2()