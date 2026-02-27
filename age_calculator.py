from datetime import datetime
def calculate_age(dob):
    today = datetime.today()
    age_years = today.year - dob.year
    age_months = today.month - dob.month
    age_days = today.day - dob.day

    if age_days<0:
        age_months-=1
        age_days += 30

    if age_months<0:
        age_years -= 1
        age_months += 12

    print(f"You are {age_years} years, {age_months} months, and {age_days} days old.") 

dob_input = input("Enter your Date of Birth (dd-mm-yyyy): ")
dob = datetime.strptime(dob_input, "%d-%m-%Y")

calculate_age(dob)