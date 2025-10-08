Username = "admin"
Password = "1234"
Max-Attempts = 3
for attempt in range (Max-Attempts):
    user_input = input("Enter username: ")
    pass_input = input("Enter password: ")
    if user_input == Username and pass_input == Password:
        print("Access Granted")
        break
    else:
        print("Access Denied... Incorrect Username or Password")
    else:
        print("Too many failed attempts. Access Locked.")
    exit()

    #Now for finding the prime numbers in a given range Number and tells if the number is prime or not
    
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
        else:
    return True

def prime_numbers_finder():
    N = int (input(" Enter a number N: "))
    print(f"Prime numbers between 2 and {N} are:")
    for number in range(2, N + 1):
        if is_prime(number):
            print(number)
            except ValueError:
                
            print("Invalid input. Please enter a valid integer.")
    