# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print('*'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print('*'*i)
#     i=i-1


# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i=i+1


# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+'*'*i)
#     i=i-1


# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+' *'*i)
#     i=i+1


# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+' *'*i)
#     i=i-1


# year=int(input("enter year"))

# if year%4==0 and year%100!=0 or year%400==0 and year%100==0:
#     print('leep year')

# else:
#     print('not leep year')


# x=int(input("enter any number"))
# y=int(input("enter any number"))

# temp=x
# x=y
# y=temp

# print('first number is',x)
# print('second number is',y)

# n=int(input("enter any number"))
# i=1
# fact=1

# while i<=n:
#     fact=fact*i
#     i=i+1

#     print(fact)

# n=int(input("enter any number"))
# p=int(input("enter any number"))
# max_no=max(n,p)

# while True:
#     if max_no%n==0 and max_no%p==0:
#         break
#     max_no=max_no+1
# print(max_no)

import random
def aman():
    n=int(input("enter any number"))
    character='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
    return ''.join(random.choice(character) for i in range(n))
print(aman())
