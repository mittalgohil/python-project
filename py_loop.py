# n = 1
# while n <=100:
#     print (n)
#     n += 1
print("*" * 20)

# i = 100
# while i >= 1:
#     print (i)
#     i -= 1

print("*" * 20)

# n = int(input("Enter Your Number: "))
# i = 1
# while i <= 10: 
#     print (n,"*",i,"=",n * i)
#     i += 1

# print("Sorry You Enter Invalid No..")
# i = 1
# n = 1
# m = []
# while i <= 100 and n <= 100:
#     n = i * i
#     i += 1
#     print (m.insert(n,1), end= " ")

    # print (n, end= " ")

# def oe():
#     n = int(input("Enter no: "))
#     if(n%2 == 0):
#         s = print("No is even")
#     else:
#         s = print("no is odd")
#     return s
# oe()

# with open("practice.txt","w") as f:
#     f.write("This is my first file")

# class student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def welcome(abc):
#         print("welcome , " ,abc.name)

# s1 = student("mittz",96)
# s1.welcome()
        
# class student():
#     def __init__(self,name,maths,sci,php):
#         self.name=name
#         self.maths=maths
#         self.sci=sci
#         self.php=php
#         print("Here your score is: ")
#     def avg(self):
#         avgg = ((self.maths + self.sci + self.php) / 3)
#         return avgg
# m1 = student("mittz",95,25,63) 
# print(m1.avg())       

# class student():
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#         print("Here your score is: ")
#     def avg(self):
#         sum = 0
#         for value in self.marks:
#             sum += value
#         print("hi, " , self.name , "your avg score is: " ,sum/3)

      
# m1 = student("mittz",[95,25,63]) 
# m1.avg()      
class Account:
    def __init__(self,name,bal,ac_no):
        self.name = name
        self.bal = bal
        self.ac_no = ac_no
    def debit(self):
        d = int(input("Enter amount for debit: "))
        self.bal -= d
        print("Hi , " , self.name , "Your Final Balance after debited Is: " , self.bal)
        # return final_amt
    def credit(self):
        d = int(input("Enter amount for credit: "))
        self.bal += d
        print("Hi , " , self.name , "Your Final Balance Is after credited : " , self.bal)
    # def final(self):
    #     print("Hi , " , self.name , "Your Final Balance Is: " , self.final_amt)
m1 = Account("mittz",54000,53480100000406)
m1.debit()
m1.credit()
# m1.final()
m2 = Account("lilaben",100000,53480100000406)
m2.debit()
m2.credit()

# class Account:
#     def __init__(self,bal,ac):
#         self.balance = bal
#         self.acc = ac
#     def debit(self,amount):
#         self.balance -= amount
#         print("Rs.",amount,"was Debited")
#         print("Final Balance = ",self.get_balance())
#     def credit(self,amount):
#         self.balance += amount
#         print("Rs.",amount,"was credited")
#         print("Final Balance = ",self.get_balance())
#     def get_balance(self):
#         return self.balance
# acc1 = Account(10000,123456)
# print(acc1.balance)
# print(acc1.acc)
# acc1.debit(2000)
# acc1.credit(20000)
