
# this script is to print prime numbers up to 250
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


print("Prime numbers between 1 and 250:")
for number in range(1, 200):
    if is_prime(number):
        print(number, end=" ")
