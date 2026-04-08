#reverse a string
# a="hello world!"
# rev=a[::-1]
# print(rev)

#count a string by replace consecutive character with their count
# s = "aaabbbcccc"
# result = ""
# count = 1
# for i in range(len(s)):
#     if i < len(s) - 1 and s[i] == s[i + 1]:
#         count += 1
#     else:
#         result += s[i] + str(count)
#         count = 1
# print(result)



#=========================abstraction============================

# from abc import ABC, abstractmethod
# class Help4code(ABC):
#     @abstractmethod
#     def training(self):
#         pass
#     @abstractmethod
#     def placement(self):
#         pass
# class ashish(Help4code):
#     def training(self):
#         print('c,c++,java')
#     def placement(self):
#         print("java placement")
# class ankush(Help4code):
#     def training(self):
#         print("python | django")
#     def placement(self):
#         print("python placement students")
# class prashant(Help4code):
#     def training(self):
#         print("machine learning")
#     def placement(self):
#         print("data science placement")
# obj1=ashish()
# obj1.training()
# obj1.placement()

# obj2=ankush()
# obj2.training()
# obj2.placement()

# obj3=prashant()
# obj3.training()
# obj3.placement()


# from abc import ABC,abstractmethod
# class Ircts(ABC):
#     @abstractmethod
#     def bookTicket(self):
#         pass
# class MakeMyTrip(Ircts):
#     def bookTicket(self):
#         print("================================================")
#         print("   welcome to makemytrip      ")  
#         source=input("enter a source station name")
#         destination=input("enter destination name")
#         date=input("enter date")
#         print("===============================================")  
# class GoIbibo(Ircts):
#     def bookTicket(self):
#         print("welcome to GOIBIBO")
#         source=input("enter a source station name")
#         destination=input("enter destination name")
#         date=input("enter date")
# class yatra(Ircts):
#     def bookTicket(self):
#         print("welcome to yatra.com")
#         source=input("enter a source station name")
#         destination=input("enter destination name")  
#         date=input("enter date")
# a=MakeMyTrip()
# a.bookTicket()
# g=GoIbibo()
# g.bookTicket()
# y=yatra()
# y.bookTicket()         
            

#============================encapsulation=============================

# class base:
#     def __init__(self):
#         print("parent class constructor called")
#         self.a="amey"
#         self.__c="gauri"
# class derived(base):
#     def __init__(self):
#         base.__init__(self)
#         # print("calling private member of base class")
#         # print(self.a)
#         # print(self.__c)
# obj1=derived()
# print(obj1.a)    
# print(obj1.__c)      
# obj2=base()
# print(obj2.a)#accessible
# print(obj2.__c) #not accessible


# class rbi:
#     #declaring public method
#     def publicpolicy(self):
#         print("check the public policy in rbi")
#     #declaring private method
#     def __privatepolicy(self):
#         print("there is some private policy which is not accessible for public")
# class sbi(rbi):
#     def __init__(self):#first sbi class const called
#         rbi.__init__(self)#second parent class constr called
#     def callingpublicmethod(self):#child class public method
#         print("\n inside child class")#
#         self.publicpolicy()#calling parent class public method
#     def callingprivatemethod(self):#child class public method
#         self.__privatepolicy()#calling parent class private method
# # obj1=sbi()
# # obj1.callingpublicmethod()
# # obj1.callingprivatemethod()
# # obj1.publicpolicy()
# # obj1.__privatepolicy()
# # obj2=rbi()  
# # obj2.publicpolicy()
# # obj2.__privatepolicy()
# # obj2=rbi()
# # obj2.publicpolicy()
# obj2._rbi__privatepolicy()      



# # Read input
# n = int(input("Enter number of elements: "))
# arr = list(map(int, input("Enter elements: ").split()))

# # Separate even and odd numbers
# even = []
# odd = []

# for num in arr:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# # Combine even + odd
# result = even + odd

# # Print output
# print("Output:")
# print(*result)




#======================= data structure and algorithm ==============================

#stack
# without stack limit

# import sys
# class stack:
#     def __init__(self):
#         self.stacklist=[]#stack created
#     def push(self,value):
#         self.stacklist.append(value)
#     def displaystack(self):
#         print(self.stacklist) 
#     def isEmpty(self):
#         if self.stacklist==[]:
#             return True
#         else:
#             return False  
#     def pop(self):
#         if self.isEmpty():
#             return " stack is empty"
#         else:
#             return self.stacklist.pop() 
#     def deletestack(self):
#         self.stacklist=None  
#         return "stack is deleted"  
#     def peek(self):
#         if self.isEmpty():
#             return "stack is empty"
#         else:
#             return self.stacklist[-1]            
# stackobj=stack()
# while True:
#     print("1.push element in stack")
#     print("2. display stack element:")
#     print("3.check is empty:")
#     print("4.pop element in stack:")
#     print("5.delete stack")
#     print("6.peek operation")
#     print("7.exit")
#     choice=int(input("enter your choice:"))
#     if choice==1:
#         val=int(input("enter the value for stack:"))
#         stackobj.push(val)
#     elif choice==2:
#         stackobj.displaystack() 
#     elif choice==3:
#         print(stackobj.isEmpty())      
#     elif choice==4:
#         print(stackobj.pop())  
#     elif choice==5:
#         print(stackobj.deletestack())  
#     elif choice==6:
#         print(stackobj.peek())    

#     elif choice==7:
#         sys.exit()     




#with stack limit


# import sys
# class stack:
#     def __init__(self,stacksize):#parametarize constructor
#         self.stacklist=[]#stack created
#         self.stacksize=stacksize
#     def isfull(self):
#         if len(self.stacklist)==self.stacksize:
#             return True
#         else:
#             return False   
#     def push(self,value):
#         if self.isfull():
#             print("stack is full")
#         else:
#             self.stacklist.append(value)    
#     def displaystack(self):
#         print(self.stacklist) 
#     def isEmpty(self):
#         if self.stacklist==[]:
#             return True
#         else:
#             return False  
#     def pop(self):
#         if self.isEmpty():
#             return " stack is empty"
#         else:
#             return self.stacklist.pop() 
#     def deletestack(self):
#         self.stacklist=None  
#         return "stack is deleted"  
#     def peek(self):
#         if self.isEmpty():
#             return "stack is empty"
#         else:
#             return self.stacklist[-1]   
# size=int(input("enter the size of stack:"))                 
# stackobj=stack(size)
# while True:
#     print("1.push element in stack")
#     print("2. display stack element:")
#     print("3.check is empty:")
#     print("4.pop element in stack:")
#     print("5.delete stack")
#     print("6.peek operation")
#     print("7.exit")
#     choice=int(input("enter your choice:"))
#     if choice==1:
#         val=int(input("enter the value for stack:"))
#         stackobj.push(val)
#     elif choice==2:
#         stackobj.displaystack() 
#     elif choice==3:
#         print(stackobj.isEmpty())      
#     elif choice==4:
#         print(stackobj.pop())  
#     elif choice==5:
#         print(stackobj.deletestack())  
#     elif choice==6:
#         print(stackobj.peek())    
#     elif choice==7:
#         sys.exit()     

#===========simple rule to play game=============
# 1.we can move only one disk at a Time
# 2.we have to pick upper disk from any one pipe

# Tower of Hanoi Game
# import time

# class Tower:

#     def __init__(self):
#         print("WELCOME TO TOWER OF HANOI GAME")
#         print()

#         print("Given Problem  A = [3,2,1]    B = []    C = []")
#         print()

#         print("Expected Output  A = []    B = []    C = [3,2,1]")
#         print()

#         self.A = []
#         self.B = []
#         self.C = []

#     def tower(self, n):
#         # Initialize tower A
#         for i in range(n, 0, -1):
#             self.A.append(i)

#         print("Initial State:")
#         print("A =", self.A, "B =", self.B, "C =", self.C)
#         print()

#         self.solve(n, self.A, self.B, self.C, 'A', 'B', 'C')

#     def solve(self, n, source, helper, destination, s, h, d):
#         if n == 1:
#             disk = source.pop()
#             destination.append(disk)
#             print(f"Move disk {disk} from {s} to {d}")
#             print("A =", self.A, "B =", self.B, "C =", self.C)
#             print()
#             time.sleep(1)
#             return

#         self.solve(n-1, source, destination, helper, s, d, h)

#         disk = source.pop()
#         destination.append(disk)
#         print(f"Move disk {disk} from {s} to {d}")
#         print("A =", self.A, "B =", self.B, "C =", self.C)
#         print()
#         time.sleep(1)

#         self.solve(n-1, helper, source, destination, h, s, d)


# # Run Program
# t = Tower()
# n = int(input("Enter number of disks: "))
# t.tower(n)

