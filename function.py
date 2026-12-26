###Q Write a function greet(name) that returns a greeting for the given name.
# def greet(a):
#     print("good moring",(a))
# greet("dhruv")
# greet("somya")
# greet("pathak")


###Q (2)Write a function `is_even(number)` that returns `True` if the number is even and `False` otherwise. 
# def is_even(a):
#     if a%2==0:
#         print("true")
#     else:
#         print("flase")

# is_even(4)
# is_even(5)
    
###Q (3)Write a function largest(a, b, c) that returns the largest of three numbers without using max().
# def biggest(a,b,c):
#     if a>b and a>c:
#         print(a)
#     elif b>a and b>c:
#         print(b)
#     elif c>a and c>b:
#         print(c)

# biggest(6,7,8)
# biggest(0,12,3)

##Q (4)Write a function `count_vowels(text)` that returns the number of vowels in a string.
#  It should count both uppercase and lowercase letters.

# def count_vowel(a):
#     count=0
#     for k in a:
#         if k in "aeiouAEIOU":
#             count=count+1
#     print(count)

# count_vowel("aeiou")
# count_vowel("gnvtinrhv")
# count_vowel("somya")

#q(5)Write a function `remove_duplicates(items)` that returns a new list without duplicates, keeping the original order.


# def remove_dulication(l):
#     res =[]
#     for i in l:
#          if i not in res:
#               res.append(i)
#     return res

# n1=[11,1,1,1,4,4,4,5,5]
# n2=[12,13,11,12,13]

# print(remove_dulication(n1))
# print(remove_dulication(n2))



# #Q (6)Write a function factorial(n) that returns the factorial of a non-negative integer using a loop.
# def factorial(a):
#     fact=1
#     for i in range(1,a+1):
        
#         fact=fact*i
#     print(fact)

# factorial(1)
# factorial(2)
# factorial(3)
# factorial(4)
# factorial(5)
# factorial(6)




