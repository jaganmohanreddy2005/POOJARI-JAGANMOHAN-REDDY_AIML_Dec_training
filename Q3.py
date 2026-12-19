
# Online Shopping Discount Eligibility

amount = float(input("Enter order amount: "))

membership = input("Are you a member? (yes/no): ")

membership = membership.lower()

# Validate order amount
if amount < 0 or amount > 100000:
    print("Invalid Order Amount")

else:
    # Calculate discount
    if amount >= 5000:
        discount = 15

    elif amount >= 2000 and membership == "yes":
        discount = 10

    else:
        discount = 0

    # Calculate discount amount
    discount_amount = amount * discount / 100

    # Calculate final amount
    final_amount = amount - discount_amount

    # Display results
    print("Original Amount: Rs.", amount)
    print("Discount Percentage:", discount, "%")
    print("Discount Amount: Rs.", discount_amount)
    print("Final Payable Amount: Rs.", final_amount)

    if discount > 0:
        print("Eligibility Status: Eligible")
    else:
        print("Eligibility Status: Not Eligible")
