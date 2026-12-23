'''x=input()
result=""
for i in x:
    result=result+i
    print(result)'''
'''x=input()
for i in range(1,len(x)+1):
    result=x[:i]
    print(result)'''

'''text=input()
result=""
for i in range(len(text)):
    index=int(input())
    result=result+text[index]
print(result)'''

'''num=int(input("Enteer the no:"))
for i in range(1,num+1):
    pass
if (i==1 or i==num) and (num%i==0):
    print("Prinme no")
elif num%i!=0:
    print("not a prime no")'''

'''num=int(input("Enteer the no:"))
fact=0
for i in range(2,num):
    if num%i==0:
        fact+=1
if fact==0:
    print("Prinme no")
else:
    print("not a prime no")'''


#coding practice 12

#1.word triangle
'''name=input()
result=""
for i in name:
    result+=i
    print(result)'''

'''name=input()
for i in range(1,len(name)+1):
    print(name[:i])'''

# 2.shuffle string

'''name = input()
result=''
for i in range(len(name)):
    x=int(input())
    result=result+name[x]
print(result)'''

#3prime no

'''num=int(input("enter the number:"))
count=0
if num<2:
    print("not prime no")
else:
    for i in range(2,num):
        if num%i==0:
            count+=1
    if count==0:
        print(" prime no")
    else:
        print("not prime no")
'''
# 4.sq

'''n=int(input())
for i in range(n):
    row=(str(i)+" ")*n
    print(row)'''

'''n=int(input())
for i in range(n):
    for j in range(n):
        print(i,end=" ")
    print()
    '''

# 5.right angle triangle

'''n=int(input())
for i in range(1,n+1):
    row="* "*(i)+"* "*(i-1)
    print(row)'''

#6.no.of even digits
'''n=int(input())
n=str(n)
count=0
for i in n:
    if int(i)%2==0:
        count+=1

if count>2:
    print("count greter then two")
else:
    print("not ")'''

'''n=input()
count=0
for i in n:
    if int(i)%2==0:
        count+=1
print(count)
if count>2:
    print("count greter then two")
else:
    print("not ")'''

# 7q.kollow sq

'''n=int(input())
for i in range(n+2):
    if (i==0 or i==(n+1)):
        print("+ "+"- "*n + "+ ")
    else:
        print("| "+"  "*n+"| ")'''

#8q no in rectangler pattern
'''m=int(input("enter the row"))
n=int(input("entr the coloum"))
for i in range(m):
    for j in range(1,n+1):
        print(j,end=" ")
    print()'''

#q9

'''m=int(input("enter the row"))
n=int(input("entr the coloum"))
for i in range(n):
    for j in range(m,m+n):
        print(j,end=" ")
    print()'''

'''s=input()
result=""
for i in s:
    if i.isupper():
        result=result+"-"+i.lower()
       
    else:
        result=result+i
print(result)'''

'''text = input()
result = ""

for char in text:
    if char.isupper():
        result += "-" + char.lower()
    else:
        result += char

print(result.lstrip("-"))'''

#ASSIGNMENT

'''text=input()
result=text'''
'''for i in range(len(text),0,-1):
    print(text[:i])'''

'''x=int(input())
for i in range(x):
    print("  "*(2*(i))+"* "*(2*(x-i)-1))'''

#Q 3
'''str1=input()
str2=input()
result=""
for i in range(len(str1)):
    if i%2==0:
        result+=str1[i]
    else:
        result+=str2[i]
print(result)
'''
#Q4
'''
n=int(input())
sum=0
for i in range(1,n+1):
    if i%2==0:
        sum=sum+i
print(sum)'''

'''
n=int(input())
sum=0
for i in range(1,n+1):
    if i%2==1:
        sum=sum+i
print(sum)
'''

#Q6
'''n=int(input())
count=0
for i in range(1,n+1):
    if i%2==0:
        count+=1
if count>2:
    print("composite no")
else:
    print("not a composite no")'''

'''m=int(input("enter the row"))
n=int(input("entr the coloum"))
for i in range(1,m+1):
    if i%2==1:
        print("+ "*n)

    else:
        print("- "*n)'''


#NESTED LOOP

'''n=int(input())
result=""
for i in range(1,n+1):
    result=result+str(i)+" "
    print(result)'''

'''n=int(input())
for i in range(1,n+1):
    result=""
    for j in range(1,i+1):
        result=result+str(i)+" "
    print(result)'''
#no of prime num
'''n=int(input())
for i in range(2,n+1):
    count=0
    for j in range(2,i):
        if i%j==0:
            count=count+1
    if count==0:
        print(i)           '''

#patterns

'''n=int(input())
for i in range(1,n+1):
   
    for j in range(n):
        print("* ",end="")
    print()
'''

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print("* ",end="")
    print()'''

'''n=int(input())
for i in range(1,n+1):
    result=""
    for j in range(1,i+1):
       
       print(j,end=" ")
    print()'''

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end=" ")
    print()'''

'''n=int(input())
k=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(k,end=" ")
        k+=1
    print()'''

#coding practice
 
# 13A

'''n=int(input("Enter the no:"))

for i in range(1,n+1):
    for j in range(1,i+1):
           print(j,end=" ")
    print()'''

# 2q
'''
n=int(input("Enter the no:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        row=str(j)
        print(row,end=" ")
    print()'''

#3Q
'''
n=int(input("Enter the no:"))
k=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(k,end=" ")
        k+=1
    print()'''

#Q4
'''
n=int(input("Enter the no:"))
for i in range(n):
    for j in range(1,n-i+1):
        print(j,end=" ")
    print()'''

#Q5
# amstrong no 1 to n

'''n=int(input("Enter the no:"))
m=str(n)
k=len(m)
sum=0
# for i in range(k):
#     sum=sum+(int(m[i]))**k
for i in m:
    sum+=int(i)**k
if sum==n:
    print("Armstong no")
else:
    print("not an ARmstong no ")'''

'''n=int(input("enter the no:"))

for i in range(1,n+1):
    m=str(i)
    k=len(m)
    total=0
    for j in m:
        total+=int(j)**k
        if total==i:
            print(i)

'''
        
'''m=int(input())
n=int(input())
k=1
for i in range(1,m+1):
    for j in range(1,n+1):
        
        print(k,end=" ")
        k=k+1
    print()
'''

#Q7
''''
m=int(input())
n=int(input())
for i in range(m,n+1):
    if (i%1==0 and i%i==0):
        pass
    else:
        print(i)'''

#Q8
# print prime num from 1 to n

'''=int(input())
for i in range(2,n+1):
    fact=0
    for j in range(1,i+1):
        if i%j==0:
            fact+=1
    if fact==2:
        print(i)'''

#Q9
'''
n=int(input("enter the num rows:"))
s=int(input("eNTER THE STARTING NO"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(s,s+i):
        print(str(j),end=" ")
    print()'''

#13B
'''
n=int(input("Enter the no:"))
k=1

for i in range(1,n+1):
    for j in range(1,n+1):
        print(k,end=" ")
        k=k+1
    print()'''

#Q2

'''n=int(input("Enter the no:"))
k=n**2
for i in range(1,n+1):
    for j in range(n,0,-1):
        print(k,end=" ")
        k-=1
    print()'''

'''m=int(input("Enter the no:"))
n=int(input("Enter the no:"))
k=m*n
for i in range(1,m+1):
    for j in range(1,n+1):
        print(k,end=" ")
        k-=1
    print()'''

#3q

'''n=int(input())
count=0
for i in range(1,n+1):
   for j in range(i+1,n):
      #k=n-i-j
      for k in range(j+1,n+1):
            if (i<j<k) and i+j+k==n:
                count+=1
print(count)
        '''

# Q4
'''
n=int(input())
count=0
for i in range(1,n+1):
    j=n-i
    if i+j==n:
        print(i,j)'''

'''
n=int(input())
s=int(input())
k=s
for i in range(1,n+1):
    for j in range(2*i):
        print(k,end=' ')
        k+=1
    print()'''

#Q6

'''
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    for j in range(1,i):
        print(j,end=" ")
    print()'''

#Q7
# no in inverted right angled triangle

'''n=int(input())
k=0

for z in range(n):
    k=k+(n-z)
for i in range(n):
    print(" "*(2*i),end="")
    for j in range(n-i):
        print(k,end=" ")
        k-=1
    print()
'''

#Assignment
#1.pythagoras triplets
'''n=int(input())
count=0
for i in range(1,n+1):
    for j in range(i+1,n+1):
        for k in range(j+1,n+1):
            if (i<j<k) and (i**2)+(j**2)==(k**2):
                count+=1
print(count)'''

#2Q

'''n=int(input("Enter the row:"))
s=int(input())
k=(n*(n+1))//2
sn=k+s-1
for i in range(n):
    for j in range(n-i,0,-1):
        print(sn,end=" ")
        sn-=1

    print()'''

#3q

'''n=int(input())
for i in range(n):
    
    print(" "*i,end="")
    k=1
    for j in range(i+1,n+1):
        print(k,end=" ")
        k+=1
    print()
'''
'''n = int(input())

for i in range(n):
    print(" " * i, end="")
    for number in range(1, n - i + 1):
        print(number, end=" ")
    print()
'''

'''n=int(input())
for j in range(1,n):
    print(" "*(n-j),end="")
    k=1
    for num in range(j):
        print(k,end=' ')
        k+=1
    print()

for i in range(n):
    print(" " * i, end="")
    for number in range(1, n - i + 1):
        print(number, end=" ")
    print()
'''

#5Q 
# invertable  number
'''
n=int(input())
count=0
for i in range(1,n+1):
    for j in range(2,11):
        if i%j==0:
            break
    else:
        count+=1
print(count)'''

#6Q
#composite num in range
'''m=int(input())
n=int(input())
for i in range(m,n+1):
    fact=0

    for j in range(1,i+1):
        if i%j==0:
            fact=fact+1
    if fact>2:
        print(i)'''



#Q7 
# armstrong nub bw two intervals

'''m=int(input())
n=int(input())
for i in range(m,n+1):

    a=str(i)
    k=len(a)
    total=0
    for j in a:
        total=total+(int(j))**k

    if total==i:
        print(i)'''

'''n = int(input())
k = int(input())

number = n + (k * (k + 1) // 2) - 1

for row in range(1, k + 1):
    for _ in range(row):
        print(number, end=" ")
        number -= 1
    print()'''


#PROBLEM SOLVING 7
#n=int(input())
'''for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n or j==1 or j==n:
            print(j,end=" ")
        else:
            print(" ",end=" ")

    print()'''
'''
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n:
            print(j,end=' ')

        elif j==1 or j==n:
            print(j,end=' ')
        else:
            print("  ",end="")
    print()'''


'''for i in range(1,n+1):
    k=6
    if i==1:
        print((" "*(n-1))+"5 ")
    elif i==n:
        for j in range(5,5+n):
            print(str(j)+" ",end="")
    else:
        print(" "*(n-i)+"5 "+"  "*(i-2)+(str(i+4)))'''



#CODING PRACTICE
#  14A

#  1Q NUMBERS IN HOLLOW SQUARE

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n or j==1 or j==n:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
n=int(input())
for i in range(1,n+1):
    print(" "*(n-i),end="")
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''

#3q

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or i==n or j==i:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()'''
'''
n=int(input())
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,n+1):
        if j==1 or i==n or j==i:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()
'''
#q5
'''
n=int(input())
for i in range(1,n+1):
    if i==1:
        print(" "*(n-1)+"5 ")
    elif i==n:
        for j in range(5,5+n):
            print(j,end=" ")

    else:
        print(" "*(n-i)+"5 "+"  "*(i-2)+(str(5+i-1)+" "))'''


#q6

'''n=int(input())
for i in range(1,n+1):
    if i==1:
        for j in range(1,n+1):
            print(j,end=" ")
        print()

    elif i==n:
        print("1 ")
    
            
    else:
        print("1 "+("  "*(n-i-1))+(str(n-i+1)))'''

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1:
            print(j,end=" ")
        elif j==1 or j==n-i+1:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()'''

#7q
'''n=int(input())

for i in range(1,n+1):
    print("  "*(n-i),end="")
    for j in range(i,0,-1):
        if i==n:
            print(j,end=" ")
        elif j==i:
            print(i,end=" ")
        elif j==1:
            print(1,end=" ")
            
        else:
            print(" ",end=" ")
    print()'''

#Q8

'''m=int(input())
n=int(input())'''
'''s=7
e=s+n-1
for i in range(1,m+1):
    for j in range(s,e+1):
        if i==1 or i==m:
            print(j,end=" ")
        elif j==s:
            print(j,end=" ")
        elif j==e:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()'''
'''
for i in range(m):
    for j in range(n):
        nu=7+j
        if i==0 or i==m-1 or j==0 or j==n-1:
            print(nu,end=" ")
        else:
            print(" ",end=" ")

    print()'''

#q9

'''n=int(input())
s=int(input())

for i in range(1,n+1):
    print(" "*(i-1),end="")
    if i==1:
        for j in range(s,s+n):
            print(j,end=" ")
        print()
    elif i==n:
        print(str(s))
    else:
        print((str(s)+" ")+("  "*(n-i-1))+str(2*n-i+1))'''

#14 b 
#armsrorng no 
'''
n=int(input())

for b in range(n):
    i=input()
    k=len(i)
    result=0
    for j in i:
        result+=int(j)**k
    if result==int(i):
        print(i)
        
n = int(input())
output = ""

for b in range(n):
    i = input()
    k = len(i)
    result = 0

    for j in i:
        result += int(j) ** k

    if result == int(i):
        output += i + "\n"

print(output, end="")
'''
'''

n= int(input())
s=int(input())
k=s
for i in range(1,n+1):
    for j in range(1,n+1):
        if i==1 or i==n or j==1 or j==n:
            print(k,end=" ")
            k+=1
        else:
            print(" ",end=" ")
    print()

'''
''''
m=int(input())
n=int(input())
k=m*n
for i in range(1,m+1):
    for j in range(1,n+1):
        if i==1 or i==m or j==1 or j==n:
            print(k,end=" ")
        else:
            print(" ",end=" ")
        k-=1
    print()'''

#QQ4
'''m=int(input())
s=int(input())

for i in range(1,m+1):
  
    for j in range(1,i+1):
        
        if i==1 or i==m or j==1 or j==i:
            print(s,end=" ")
            s+=1
        else:
            print(" ",end=" ")
        
    print()'''

'''m=int(input())
s=int(input())

for i in range(1,m+1):
    print("  "*(i-1),end="")
    
    for j in range(m,0,-1):
        if i==1 or j==m or j==i:
            print(s,end=" ")
            s+=1
        else:
            print(" ",end=" ")
    print()'''
'''
m=int(input())
s=1
for i in range(1,m+1):
    for j in range(1,m-i+2):
        if i==1 or j==1 or (j==m-i+1):
            print(s,end=" ")
            
        else:
            print("  ",end="")
        s+=1
    print()'''


#assignment

'''n=int(input())
s=int(input())
k=(n*(n+1)//2 )+s-1
for i in range(1,n+1):
    print("  "*(i-1),end="")
    for j in range(i,n+1):
        if i==1 or j==i or j==n:
            print(k,end=" ")
            k-=1
            
        else:
            print(" ",end=" ")
            k-=1
    print()'''
'''
s=int(input())
n=int(input())
for i in range(1,n+1):
    print(" "*(i-1),end="")
    for j in range(1,2*(n)):
        if (i==1 and i%j!=0) or i==j or j==(2*n)-i:
            print(s,end="")
            s+=1
        
        else:
            print(" ",end="")
    print()
'''


'''s = int(input())
n = int(input())

for i in range(1,n+1):
    print(" "*(i-1),end="")
    for j in range(1,n-i+2):
        if i==1 or j==1 or j==n-i+1:
            print(s,end=' ')
        else:
            print("  ",end=" ")
        s+=1
    print()'''

#3q

'''
n = int(input())

for i in range(1, n + 1):
    left_spaces = "  " * (n - i)
    if i == 1:
        print(left_spaces + "1")
    else:
        mid_spaces = "  " * (2 * i - 3)
        print(left_spaces + "1 " + mid_spaces + str(i))

for i in range(n - 1, 0, -1):
    left_spaces = "  " * (n - i)
    if i == 1:
        print(left_spaces + "1")
    else:
        mid_spaces = "  " * (2 * i - 3)
        print(left_spaces + "1 " + mid_spaces + str(i))
'''

'''n=int(input())
total=0

for z in range(n):
    z=int(input())
    fact=0
    for i in range(1,z+1):
        if z%i==0:
            fact+=1
    if fact==2:
        total=total+z
print(total)'''


#coding practice
#  15A
'''
n=int(input())
for i in range(1,(n+1)):
    print("* "*i)
for j in range(n-1,0,-1):
    print("* "*j)
'''

'''n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        if i==j:
            print("* ",end="")
        else:
            print("* ",end="")
    print()
for i in range(n - 1, 0, -1):
    for j in range(1, i + 1):
        if j == i:
            print("*", end="")
        else:
            print("* ", end="")
    print()'''

'''n=int(input())
st="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i in range(n):
    for j in range(n):
        print(st[j],end=" ")
    print()
'''
'''n=int(input())
for i in range(1,n+1):
    for j in range(0,1):
        print(("0 "*(n-i)+"1 "*((2*i)-1)+"0 "*(n-i)),end="")
    print()'''

'''n=int(input())
for i in range(1,n):
    if i==1:
        print("* "*n)
    else:
        print("* ")
for j in range(1,n+1):
    for k in range(1,n+1):
        if k==1 or k==n or j==1 or j==n:
            print("* ",end="")
        else:
            print(" ",end=" ")
    print()'''

'''n=int(input())
for i in range(1,n):
    if i==1:
        print("* "*n)
    else:
        print("  "*(n-1)+"* ")
for j in range(1,n+1):
    for k in range(1,n+1):
        if k==1 or j==n or j==1 :
            print("* ",end="")
        else:
            print(" ",end=" ")
    print()'''

'''n=int(input())
for i in range(1,n+1):
    for j in range(1):
        print(("* "*i+"  "*(2*(n-i))+"* "*i),end="")
    print()
for l in range(1,n+1):
    for m in range(1):
        print(("* "*(n-l+1)+"  "*(2*(l-1))+"* "*(n-l+1)),end="")
    print()'''

#15B
'''n=int(input())
for i in range(n-1,0,-1):
    if n%i==0 :
        print(i)
        break'''
'''n=int(input())
lf=1
for i in range(2,int(n**0.5)+1):
    if n%i==0:
        lf=n//i
        break
    
print(lf)    '''    
'''
m=int(input())
n=int(input())
st="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
k=0
for i in range(1,m+1):
    for j in range(1,n+1):
        if i==1 or i==m or j==1 or j==n:
            print(st[k],end=' ')
        else:
            print(" ",end=" ")
        k+=1
    print()'''



'''
15B completed remaining should be do later

'''

#looping control statements

#Break and continoue

# n=int(input())
'''for i in range(1,n+1):
    if i==5:
        break
    print(i)'''
'''i=1
while i<10:
    if i==5:
        break
    print(i)
    i+=1
print("End")'''
'''
for i in range(10):
    print(i)
break
print("end")'''
'''
for i in range(2):
    print("outer:"+str(i))
    for j in range(4):
    
            print("inner:",str(j))'''

'''s=input("Enter the sentance:")
index=0
for i in s:
    if i==" ":
        break
    else:
        index+=1

first_word=s[0:index].upper()
out=first_word+s[index:]
print(out)'''




#coding practice 16
'''n=int(input())
fn=0
for _ in range(n):
    a=int(input())
    if a<0:
       fn=a
       break
print(fn)
'''

'''n=int(input())
fn=0
for i in range(n):
    a=int(input())
    if a>=0:
        continue
    fn=a
    
print(fn)'''



'''n=int(input())
fn=0
for i in range(n):
    a=int(input())
    if a%2==1 and fn!=0 :
        continue
    fn=a
print(fn)'''


#3.first upper case letter
'''
s=input()
for i in s:
    if  i.isupper():
        print(i)
        break'''

#4.First word in upper

'''word=input()
index=0
for i in word:
    if i !=" ":
        index+=1
    else:
        break
w1=word[:index].upper()
w2=word[index:]
print(w1+w2)'''

#5.L.C.M of two no

'''m=int(input())
n=int(input())
for i in range(1,n+1):
    x=m*i
    if x%n==0:
        print(x)
        break'''


 #6 GCD
'''m=int(input())
n=int(input())
z=min(m,n)
gcf=1

for i in range(1,z+1):
    if m%i==0 and n%i==0:
        gcf=i
print(gcf)'''

#7.first prime no
'''
m=int(input())
n=int(input())
for i in range(m,n+1):
    fact=0
    for j in range(1,i+1):
        if i%j==0:
            fact+=1
    if fact==2:
        print(i)
        break'''




#8
'''m=int(input())
k=int(input())
count=0
for i in range(m,0,-1):
    if m%i==0:
        count+=1
        if count==k:
            print(i)
            break'''
                    
                
#Assignment
 
# 1.kth largest no:

'''n=int(input())
k=int(input())
count=0
for i in range(n,0,-1):
    if n%i==0:
       count+=1
       if count==k:
           print(i)
           break
else:
    print(1)'''


#2.q 
# first prime no
'''
n=int(input())
fn=0
for _ in range(n):
    a=int(input())
    fact=0
    for j in range(1,a+1):
        if a%j==0:
            fact+=1
    if fact==2 and fn==0:
        fn=a
print(fn)
        '''


#3Q 
# mul of 5
'''n=int(input())
result=0
for _ in range(n):
    a=int(input())
    if a%5==0:
        break
    else:
        result=a
    print(result)'''

'''n = int(input())
result = ""

for i in range(n):
    a = int(input())
    if a % 5 == 0:
        break
    result += str(a) + "\n"

for j in range(i + 1, n):
    input()

print(result, end="")'''


#4q
'''n=int(input())
result=""
for _ in range(n):
    a=int(input())
    if a%3==0:
        result+=str(a)+"\n"

    else:
        continue
print(result)'''

#5q

'''n=int(input())
alp="ABCDEFGHI"
for i in range(1,n+1):
    print("  "*(n-i),end="")
    result=""
    for j in range(1,i+1):
        result+=alp[j-1]+' '

    print(result)   
    '''
    



#GRAND TEST 
# 1. even and odd

'''m=int(input())
n=int(input())
count=0
counto=0
for i in range(m,n+1):
    if i%2==0:
        count+=1 
    else:
        counto+=1
print(count)
print(counto)'''

#2q
'''s=input()
countv=0
countc=0
for i in s:
    if (i in "AEIOUaeiou") :
        countv+=1
    else:
        countc+=1
print(countv)
print(countc)'''
#3q
'''s=input()
countR=0
countG=0
for i in s:
    if i=="R":
        countR+=1
    else:
        countG+=1
if countR>countG:
    print(countG)
else:
    print(countR)'''
'''
s=input()
countR=s.count("R")
countG=s.count("G")
print(min(countR,countG))'''

#4Q
'''n=int(input())
alp="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
result=""
for i in range(1,n+1):
    for j in range(1):
        result+=alp[i-1]+" "
    print(result)        
    '''

#5q
'''n = int(input())

for i in range(1, n + 1):
    # Count up from 1 to i
    for j in range(1, i + 1):
        print(j, end="")
    # Count down from i-1 to 1
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()'''

#6q

#camel case to snake cace
'''s = input()
result = ""

for i in range(len(s)):
    if i == 0:
        result += s[i].lower()
    elif s[i].isupper():
        result += "_" + s[i].lower()
    else:
        result += s[i]

print(result)'''

#sum of non primes

'''n=int(input())
sum=0
for _ in range(1,n+1):
    a=int(input())
    fact=0
    for i in range(1,a+1):
        if a%i==0:
            fact+=1
    if fact!=2:
        sum=sum+a
print(sum)'''

'''n=int(input())
for i in range(n,1,-1):
    print(" "*(n-i)+"* "*i)
for j in range(1,n+1):
    print(" "*(n-j)+"* "*j)
'''





