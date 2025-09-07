#def factorial(n):
#    if n <= 0:
#        return 1
#    else:
#        return n * factorial(n - 1)
#print(factorial(5))
try:
    a = int(input("задайте число"))
    b = int(input("задйте второе число"))
    c = a / b
    print(c)
except ZeroDivisionError:
    print("на ноль делить нельзя")
except ValueError:
    print("можно писать только числа")