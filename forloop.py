# for number in range(1, 10, 2):
#     print("Attempt", number , number  * "." ) 

successful = True
for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:
    print("Attempted 3 times and failed")

#Even no between 1 to 10

count = 0
for number in range(1,10):
    if number % 2 == 0:
        count += 1
        print(number)

print(f"We have {count} even numbers")