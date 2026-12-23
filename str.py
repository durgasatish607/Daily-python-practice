'''s=input()
t=input()
print(s[1:9:2])
print("O" in s)'''

"oakna ka ahk"
'''print(a.capitalize())
print(a.split())'''

'''print(a.upper())'''

'''name="sathish"
age=19
print(f"name is : {name},age is {age}")'''

'''print("mname is  {} and age is {}.".format("sathsih",23))'''


#11A string

'''a=input()'''
'''result=a.lower()
print(result)'''

'''print(a.replace("-","/"))'''
'''result=""
for i in a:
    if i.isupper():
        result=result+i
print(result)'''

#11B 
# first 6 questions

'''x.endswith(".py")
if tf==True:
    print("it is a oython file")
else:
    print("its not a python file")'''
'''
a=input()
tf=a.startswith("https")
if tf==True:
    print("it is a secure url")
else:
    print("its not a secure")'''

#3q

# swapcase reverse the uppercase to lower and vise versa

'''x=input()
print(x.swapcase())'''

#Q4 palandram

'''word=input("enter the word:").lower().strip()
if word==word[::-1]:
    print("its palandram")
else:
    print("its not palandram")'''


'''password = input()

has_upper = False
has_lower = False
has_digit = False

for i in password:
  if i.isupper():
    has_upper = True
  if i.islower():
    has_lower = True
  if i.isdigit():
    has_digit = True

if has_digit and has_lower and has_upper:
  print("Valid Password")
else:
  print("Invalid Password")'''

# password=input()
'''has_upper=False
for i in password:
    if i.isupper():
        has_upper=True

if has_upper:
      print("Valid Password")
else:
  print("Invalid Password")'''

'''has_upper=any(i.isupper() for i in password)
if has_upper:
      print("Valid Password")
else:
  print("Invalid Password") '''
#remaing should be done 



# 11b 

'''file=input()
print(file.endswith(".py"))
'''

'''url=input()
print(url.startswith("htt"))
'''
'''
password=input()

has_digit=False
has_upper=False
has_lower=False

for i in password:
    if i.isupper():
        has_upper=True
    if i.islower():
        has_lower=True
    if i.isdigit():
        has_digit=True

if has_digit & has_lower&has_upper:
    print("valied pass")
else:
    print("invald pss")'''
                 

    #assignment

'''word=input("enter the word")
word=word.lower()
wor=""
for i in word:
    if i!=" " and i != "'" and i != '"':
      wor=wor+i

if wor==wor[::-1]:
    print("True")
else:
    print("False")'''

'''
s = input()

cleaned = s.lower().replace(" ", "").replace("'", "").replace('"', "")

print(cleaned == cleaned[::-1])'''


#remove vowels form list


'''result=""
for i in word:
    if i not in "aeiouAEIOU":
        result=result+i
print(result)'''

#print(word.replace("a" or "e" or "i" or "o" or "u" or "A" or "E"or "I"or"O"or"U",""))
'''for i in "aeiouAEIOU":
    word=word.replace(i,"")
print(word)'''

'''s1=input()
s2=input()
if s1.endswith(s2) or s1.startswith(s2):
    print("True")
else:
    print("False")

print(s1.startswith(s2) or s1.endswith(s2))'''

'''c=input()
if c.isupper():
    print("upper case")
if c.islower():
    print("lower case")
if c.isdigit():
    print("digit")
else:
    print("special caracter")'''