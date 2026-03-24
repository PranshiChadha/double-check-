# Double-Check Number Program

num = int(input("Enter a number: "))

if num > 50:
    print("The number is greater than 50.")
    
    if num % 2 == 0:
        print("It is an even number.")
    else:
        print("It is an odd number.")
        
else:
    print("The number is not greater than 50.")