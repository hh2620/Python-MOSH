# temperature = 35

# if temperature > 30:
#     print("its warm")

# elif temperature > 20:
#     print("its good")

# else:
#     print("its cold")

age = 11

# if age >= 18:
#     message = "Eligible"
# else:
#     message = "Not Eligible"

# message = "Eligible" if age >= 18 else "Not Eligible" # Ternary operator

# print(message)

# LOGICAL OPERATORS

high_income = True
good_credit = False
student = False

# if high_income and good_credit:
#     print("Eligible")
# else:
#     print("Not Eligible")


# if high_income or good_credit:
#     print("Eligible")
# else:
#     print("Not Eligible")

# if not student:
#     print("Eligible")
# else:
#     print("Not Eligible")

#SHORT CIRCUIT EVALUATION

if (high_income or good_credit) and not student:
    print("Eligible")
else:
    print("Not Eligible")

#CHAINING COMPARISION OPERATOR

age = 122
if 18 <= age < 65:
    print("Eligible")
else:
    print("Not Eligible")


