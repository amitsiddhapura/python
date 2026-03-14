# Get details of loan
money_owed = float(input("How much money do you owe, in dollars?\n"))
apr = float(input("What is the annual percentage rate of loan?\n"))
payment = float(input("what is the monthly payment?\n"))
months = int(input("What is total duration of monthly payment"))

monthly_interest = apr/100/12

for i in range(months):
    interest_paid = money_owed * monthly_interest
    money_owed = money_owed + interest_paid

    if(money_owed - payment < 0):
        print("The last payment is", money_owed)
        print("Total number of months were", i+1)
        break

    money_owed = money_owed - payment
    print("Paid", payment, "of which", interest_paid, "was interest", end= "\n")


    



