#Shopping Bill
amount=float(input("Enter the final bill amount :"))
discount=0
if amount>10000:
    discount= amount*(20/100)
elif 10000>amount>5000:
    discount= amount*(10/100)
elif 2000<amount<5000:
    discount=amount*(5/100)
else:
    discount =0
print(f"Discount : {discount}")
print(f"Final Bill : {amount-discount}")

#Student Grade Cal
t=0
for i in range(5):
    marks= int(input(f"Enter Mark {i+1} :"))
    t+=marks
a = t/5
if a >= 90:
    g = "A"
elif a >= 80:
    g = "B"
elif a >= 70:
    g = "C"
elif a >= 60:
    g = "D"
elif a >= 50:
    g = "E"
else:
    g = "Fail"

print("Total =", t)
print(f"Average = {a:.2f}")
print("Grade =", g)

#ATM program
balance=float(input("Enter balance :"))
amount=float(input("Enter amount to withdraw :"))
if amount>0:
    if amount%100==0:
        if amount<balance:
            if (balance-amount)>=1000:
                print(f"Account Balance: {balance-amount}")
            else:
                print("Account balance less than 1000, thus withdrawal cancelled")
        else:
            print("Insufficient Balance")
    else:
        print("Withdrawal amount is not a multiple of 100")  
else:
    print("withdrawal cannot be zero or lesser than zero")

#Electricity bill
units=int(input("Enter the no of units consumed :"))
if units<=100:
    print("bill :",2*units)
elif units <=200:
    print("bill :",(100*2)+(units-100)*3)
elif units<=300:
    print("bill :",(100*2)+(100*3)+(units-200)*5)
elif units>300:
    print("bill :",(100*2)+(100*3)+(100*5)+(units-300)*7)
else:
    print("Inavlid input")

#Employee bonus
exp=int(input("Enter experience :"))
salary=float(input("Enter salary :"))
bonus=0
if exp>10:
    bonus=salary*0.2
elif 10>exp>6:
    bonus=salary*0.15
elif 5>exp>3:
    bonus=salary*0.1
elif exp<3:
    bonus=salary*0.05
else:
    bonus=0
print("Bonus :",bonus)
print("Final Salary :",salary+bonus)

#Movie ticket

age = int(input("Enter your age: "))
ticket= float(input("Enter ticket price: "))

if age < 12:
    discount = ticket*0.5
elif age <= 25:
    discount = ticket*0.2
elif age <= 59:
    discount =0
elif age>=60:
    discount =ticket*0.3
print("Final Ticket Price:", ticket-discount)

#leapyear
year=int(input("Enter Year :"))
if year%400==0 or (year%4==0 and year%100!=0):
    print(f"{year} is a leap year")
else :
    print(f"{year} is not a leap year")
