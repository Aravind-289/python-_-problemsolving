# name='aravind kukatla'
# # vowel='aeiouAEIOU'
# consonents="bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
# count=0
# for x in name:
#     if x in consonents:
#         count=count+1
# print(count)

# k="ankemmahesh"
# t=" "
# for x in k:
#     if x not in  t:
#         t+=x
# print(t)
 

# name='rajanakukatla'
# k=" "
# for x in name:
#     if x not in k:
#         k+=x
# print(k)


# name='madam'
# rev_name=" "
# for i in name:
#     rev_name=i+rev_name
# if name==rev_name:
#     print("palindrom")
# else:
#     print('not a palindrom')

# str=input('enter a string:') 
# res="" 
# for ch in str:
#     res=ch+res
# if str==res:
#     print('palindrome')
# else:
#     print('not palindrome')


# name=(input("enter the sting : "))
# rev=""
# for i in name:
#     rev=i+rev
# if name==rev:
#     print('palindrom')
# else:
#     print("not a palindrom")

# name="swetty"
# vowels=0
# for i in name:
#     if i in "aeiouAEIOU":
#         print("*")
#     else:
#         print(i)
    
# name="swetty"
# consonents=0
# for i in name:
#     if i in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
#         print("*")
#     else:
#         print(i)
# name="mahatmagandhi"
# freq={}
# for i in name:
#   if i in freq:
#     freq[i]+=1
#   else:
#     freq[i]=1
# print(freq)

name='shreyAAAA'
upper=0
lower=0
for ch in name:
    if 'A'<=ch<='Z':
        upper+=1
    elif 'a'<=ch<='z':
        lower+=1
print('upper',upper)
print("lower",lower)        