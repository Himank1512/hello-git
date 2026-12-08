portion_down_payment = 0.20     # banks lend 80%; you pay 20% up front
annual_return = 0.07            # savings earn 7% a year

annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
semi_annual_raise = float(input("Semi-annual raise (e.g. 0.05): "))

down_payment = total_cost * portion_down_payment
current_savings = 0.0
months = 0

while current_savings < down_payment:
    current_savings += current_savings * (annual_return / 12)
    current_savings += (annual_salary / 12) * portion_saved
    months += 1
    if months % 6 == 0:
        annual_salary += annual_salary * semi_annual_raise

years = months / 12
print(f"Down payment: ₹{down_payment:,.0f}")
print(f"Number of months: {months} (about {years:.1f} years)")
