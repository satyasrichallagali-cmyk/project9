
# Campus Festival Registration and Financial Audit

print("===== CAMPUS FESTIVAL REGISTRATION =====")

# Registration details
participants = ["101", "102", "103", "104", "102", "105"]
fees = [500, 500, 500, 500, 500, 500]

# Sponsorship contributions
sponsors = [5000, 3000, 2000]

# Festival expenses
expenses = [4000, 2500, 1500, 1000]

# Check duplicate registrations
unique_participants = []
duplicate_participants = []

for participant in participants:
    if participant in unique_participants:
        if participant not in duplicate_participants:
            duplicate_participants.append(participant)
    else:
        unique_participants.append(participant)

# Calculate registration fees
registration_total = 0

for participant in unique_participants:
    index = participants.index(participant)
    registration_total += fees[index]

# Calculate sponsorship
sponsorship_total = sum(sponsors)

# Calculate expenses
expense_total = sum(expenses)

# Calculate total income and balance
total_income = registration_total + sponsorship_total
final_balance = total_income - expense_total

# Display report
print("\nUnique Participants:", len(unique_participants))
print("Duplicate Registrations:", duplicate_participants)

print("\nRegistration Fees: Rs.", registration_total)
print("Sponsorship Contributions: Rs.", sponsorship_total)
print("Total Income: Rs.", total_income)

print("Total Expenses: Rs.", expense_total)
print("Final Financial Balance: Rs.", final_balance)

if final_balance > 0:
    print("Result: Festival made a PROFIT.")
elif final_balance < 0:
    print("Result: Festival made a LOSS.")
else:
    print("Result: No Profit No Loss.")
