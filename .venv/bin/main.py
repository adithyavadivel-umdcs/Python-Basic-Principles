import math
#takes user input for calculation
userRadius = float(input("Enter the sphere's radius: "))
# takes user input and does the specified calculations
diameter = userRadius * 2
circumference = 2 * (math.pi) * userRadius
surfaceArea = 4 * (math.pi) * (userRadius ** 2)
volume = (4/3) * (math.pi) * (userRadius ** 3)
#prints out the specific calculations that was stored in the respective variables
print("Diameter     :", diameter)
print("Circumference:", circumference)
print("Surface Area :", surfaceArea)
print("Volume.      :", volume)

#takes userInput information (wage, regular hours, and over time hours
#weeklyPay variable stores the calculated value through the forumla given in the problem
#prints out the weekly pay
userWage = float(input("Enter the wage: "))
userRegHours = float(input("Enter the regular hours: "))
userOverTimeHrs = float(input("Enter the overtime hours: "))
weeklyPay = ((userWage * userRegHours) + (userOverTimeHrs * (userWage * 1.5)))
print("The total weekly pay is: ", weeklyPay)


#takes input through user for purchase price
purchase_price = float(input("Enter the purchase price: "))
#calculate down payment, balance, and monthly payment
downPayment = 0.10 * purchase_price
purchase_price = purchase_price - downPayment
balance = purchase_price
monthlyPayment = 0.05 * balance
monthlyInterest_rate = 0.12/12
#print the header using %s spacing
print("%-8s %12s, %12s, %12s, %12s, %12s" % ("Month", "Balance", "Interest", "Principal", "Payment", "Remaining"))


month = 1
while balance > 0:
    # Calculate interest, principal, and remaining balance
    if monthlyPayment > balance:
        monthlyPayment = balance
        interest = 0
    else:
            interest = balance * monthlyInterest_rate
    principal = monthlyPayment - interest
    remainingBalance = balance - principal

    print("%-8d %12.2f %12.2f %12.2f %12.2f %12.2f" % (
    month, balance, interest, principal, monthlyPayment, remainingBalance))

    # update balance and increment the month
    balance = remainingBalance
    month += 1

    # If the balance is less than the monthly payment, adjust the final payment

# Prompt the user to input the filename
filename = input("Enter the filename: ")

# Open the file
file = open(filename, 'r')

# Print the header
print("%-15s %-15s %-15s" % ("Name", "Hours Worked", "Wages Paid"))

# Process each line in the file
for line in file:
    # Split the line into components
    data = line.split()
    last_name = data[0]
    hourly_wage = float(data[1])
    hours_worked = float(data[2])

    # Calculate the wages paid
    wages_paid = hourly_wage * hours_worked

    # Print the employee's details
    print("%-15s %-15.2f %-15.2f" % (last_name, hours_worked, wages_paid))

# Close the file
file.close()






