# # Code	                Output
# # range(5)	            0, 1, 2, 3, 4
# # range(1, 6)	            1, 2, 3, 4, 5
# # range(2, 10)	        2, 3, 4, 5, 6, 7, 8, 9
# # range(1, 11, 2)	        1, 3, 5, 7, 9
# # range(10, 0, -1)	    10, 9, 8, ..., 1
# # range(start, stop, step)

for i in range(1, 20):
    print(i)

for i in range(10, 1, -1):
    print(i)

for i in range(2, 20):
    if i % 2 == 0:
        print(i, "is even")
    else:
        print(i, "is odd")

for i in range(5):
    print("Pthon is fun!")


skills = ["Python", "Java", "C++", "JavaScript"]
for skill in skills:
    print("I am learning", skill)

name = input("Enter your name: ")
for letter in name:
    print(letter)

prices = input("Enter prices separated by commas: ")
price_list = prices.split(",")
total = 0
for price in price_list:
    # total += float(price)
    total = total + float(price)
print("Total:", total)

for i in range(5):
    print(i)

    total = 0
for i in range(1, 5):
    total += i
print("Total:", total)

for i in range(2, 5, 2):
    print(i)

correct_password = "python123"
attempts = 0

while attempts < 3:
    password = input("Enter your password: ")
    if password == correct_password:
        print("Login successful!")
        break
    else:
        attempts += 1
        print("Incorrect password. Attempts left:", 3 - attempts)

print("Program finished.")



##------------------- ATM SIMULATION -------------------

balance =  5000
print("Initial balance:", balance)

withdraw_amount = int(input("How much money do you want to withdraw?\nPls enter the amount: "))
if withdraw_amount <= balance:
    balance -= withdraw_amount
    print("Withdrawal successful.\n Remaining balance:", balance ,"₹")
else:
    print("Insufficient balance.")