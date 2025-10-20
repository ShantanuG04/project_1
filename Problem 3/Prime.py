# def is_prime(n):
#     if n <= 1 :
#         return False
#     d = 2 
#     while d * d <= n :
#         if n % d == 0 :
#             return False
#         d += 1
#     return True 

# n = int (input("Enter a number : "))
# if is_prime(n):
#     print(f"{n} is a prime number")
# else :
#     print(f"{n} is not a prime number ")

# Print prime numbers upto n 

# def is_prime(n):
#     if n <= 1:
#         return False
#     d =2 
#     while d * d <= n :
#         if n % d == 0 :
#             return False
#         d += 1
#     return True

# n = int(input("Enter the upper limit : "))
# print (f"Prime numbers upto {n} : ")
# for i in range (2,n+1):
#     if is_prime(i):
#         print(i , end = " ")


x = 1
def f():
  print(x)
x = 2
f()