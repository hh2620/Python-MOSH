# def greet():
#     print("Hi there!")
#     print("How are you?")
#    greet()

#Arguments

# def greet(first_name , last_name):
#     print(f"Hi {first_name} {last_name}")
#     print("How are you?")

# greet("Hozaifa","Iqbal")

#Types of fuctions

# def greet(name):
#     print(f"Hi {name}")
          
          # OR

# def get_greeting(name):
#     return f"Hi {name}"

# message = get_greeting("Hozaifa")
# print(message)

   

 #Multiple Arguments

def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total

print(multiply(2,8,5,4))


