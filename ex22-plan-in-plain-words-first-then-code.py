annual_salary = 2_400_000
portion_saved = 0.30
total_cost = 15_000_000
annual_return = 0.07
portion_down_payment: 0.20
# TODO: the pseudocode, one line of Python for each line
down_payment = total_cost*0.2
monthly_income = annual_salary/12
monthly_savings = monthly_income*portion_saved
savings, months = 0,0

while savings<down_payment:
    savings+=monthly_savings
    if months%12 == 0:
        savings += savings*0.07
    months +=1
    
print(months)
