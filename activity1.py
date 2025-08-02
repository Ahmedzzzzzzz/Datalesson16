# Program to reverse a number using recursion
def reversenumber(num):
    if(num > 0):
        # If the input number is not 0 then get the last difiyt and add to the
        # Current reversed number recieved
        last = num % 10
        if(num // 10):
            current_number = reversenumber((int)(num // 10))
            return last * pow(10, len(str(current_number))) + current_number
        return num
    return num

n = int(input("enter your number: "))
print("Reversed :", reversenumber(n))