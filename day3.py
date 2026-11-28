age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible for vote.")
else:
    print("Not eligible for vote.")

marks = int(input("Enter your marks: "))
if marks < 0 or marks > 100:
    print("Invalid marks.")
elif marks >= 95:
    print("Grade: A")
elif marks >= 76:
    print("Grade: B")
elif marks >= 63:
    print("Grade: C")
elif marks >= 45:
    print("Grade: D")
else:
    print("Fail")


purchase_amount = float(input("Enter purchase amount: "))
customer_membership = input("Are you a member? (yes/no): ").strip().lower()
if purchase_amount >= 1000 and customer_membership == "yes":
    discount = 20 / 100 * purchase_amount
    final_amount = purchase_amount - discount
    print("You are eligible for a 20% discount.")
    print("Final amount to pay:", final_amount)
else:
    print("No discount applicable.")
    print("Final amount to pay:", purchase_amount)


