''''
stu_name=input("Enter the student name:")
if stu_name not in students:

    age=int(input("Enter the age:"))
    Python_marks=int(input("Enter the python marks"))
    maths_marks=int(input("Enter the maths marks"))
    AI_marks=int(input("Enter the AI marks"))

    students[stu_name]={
        "age":age,
        "marks":{
            "python":Python_marks,
            "maths":maths_marks,
            "AI":AI_marks

        }
    }
    print("student added successfully!")

else:
    print("Student alredy exists!")

print("\nUpdated student Records:")
print(students)'''

''''n=int(input("Enter the num:"))
for i in range(1,n+1):
    row='* '*i
    print(row)'''

#Right angle triangle

'''n=int(input("Enter the num:"))
for i in range(1,n+1):

    row="* "*i
    print(row)'''

'''n=int(input("Enter the num:"))
for i in range(1,n+1):'''
'''row=(str(i)+" ")*n
print(row)
'''
'''row=(str(i)+" ")*i
print(row)'''

'''m=int(input())
n=int(input())
sum=0
for i in range(m,n+1):
    sum=sum+i
print(sum)
'''

'''n=int(input("Enter the num:"))
for i in range(1,n):
    print("* "*i)
print("+ "*n)'''

''''
n=int(input("Enter the num:"))
m=int(input("enter the no:"))

for i in range(n):
    for i in range(1,m+1):
        row=str(i)*i
        print(row)'''
'''
m=int(input("Enter the num:"))
n=int(input("enter the no:"))
# for i in range(n):
for i in range(1,m+1):
        row="*"*n
        print(row)'''

'''m=int(input("Enter the num:"))
n=int(input("enter the no:"))
sum=0
for i in range(m,n+1):
    i=i*i
    sum=sum+i
print(sum)'''


'''m=int(input("Enter the num:"))
n=int(input("enter the no:"))
sum=0
for i in range(m,n+1):
    if i%2==0:
        sum=sum+i
print(sum)'''
'''
m=int(input("Enter the num:"))
n=int(input("enter the no:"))
product=1
for i in range(m,n+1):
    if i%2==1:
        product=product*i
print(product)
'''


'''n=int(input("enter the no:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)
'''

'''n=input("enter the no:").strip()
sum=0
for i in n:
    sum=sum+int(i)
print(sum)'''

'''
m=int(input("Enter the num:"))
n=int(input("enter the no:"))

for i in range(m,n+1):
    if i%2==1:
        print(i,end=" ")'''

'''n=input("enter the no:")
result=''

for i in n:
    result=result+i+" "
print(result)
'''
'''n=int(input("Enter :"))
sum=0
for i in range(1,n+1):
    m=int(input("Enter the no:"))
    sum=sum+m
    avg=sum/n
print(sum)
print(avg)
'''

'''m=int(input("Enter the num:"))
n=int(input("enter the no:"))
sum=0
for i in range(m,n+1):
    if i%2==1:
        sum=sum+i
print(sum)
'''
'''
n=int(input("Enter the num:"))
t=int(input("enter the no:"))
for i in range(1,n+1):
    if i%t==0:
        print(i)'''

'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    row="* "*(n-i+1)
    print(row)
'''

'''str=input("Enter the name:")
for i in str:
    if i in "aeiou":
        print(i)
'''
'''
text=input("enter the :")
for i in text:
    if i in "za":
        print(i)'''


'''n=int(input("Enter the num:"))
count=0
for i in range(1,n+1):
    if i%2==0 and i%3==0:
        count+=1
print(count)
'''

'''m=int(input("Enter the num:"))
n=int(input("enter the no:"))
for i in range(n,m-1,-1):
    print(i)
'''
'''
n=int(input("Enter the num:"))

for i in range(0,n):
    row="* "*(n-i)
    print(row)'''


#print characters in reverse

'''text=input("enter the name:")
length=len(text)
for i in range(1,length+1):
    index=length-i
    
    print(text[index])'''
'''
text=input("enter the name")
length=len(text)
for i in range(length-1,0,-1):
    print(text[i])
print(text[0])'''


#sum of k powers

'''n=int(input("Enter the num:"))
k=int(input("enter the no:"))
sum=0
for i in range(1,n+1):
    i=i**k
    sum=sum+i
print(sum)'''

#10A 
#1.sum of all n factors

'''n=int(input("enter the num:"))
sum=0
for i in range(1,n+1):
    if n%i==0:
        sum=sum+i
print(sum)
        '''
# q2
# REVESE THE STRING
'''text=input("Enter the text:")
length=len(text)-1
for i in range(length,0,-1):

    print(text[i],end="")

print(text[0])'''

'''text=input("Enter the text:")
length=len(text)
for i in range(1,length+1):
    index=text[length-i]
    print(index,end="")'''

#q3
'''n=int(input())
k=int(input())
for i in range(1,k+1):
    print(n,"X",i,"=",n*i)'''

# Q4
# armstong num or not(armstong no mean sum oo power of all no
#                     ex:1634=1^4+6^4+3^4+4^4)

'''num=input("Enter the num:")
n=len(num)
sum=0
for i in num:
    sum=sum+(int(i)**n)
if str(sum)==num:
    print("Armstorng num")
else:
    print("Not an Armstorng no")'''

# q5
# greatest amoung n nums
'''n=int(input("enter the no:"))
largrst=0
for i in range(1,n+1):
    m=int(input())
    if m>largrst:
        largrst=m
print(largrst)'''

# q6
# factors of n'''
'''n=int(input())
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")'''

# Q7 
# perfect num(sum of factors of n is equal to n)

'''n=int(input("Enter the num:"))
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if sum==n:
    print("perfect num")
else:
    print("not a perfect num")'''

# Q9
# vowels in str

'''text=input()
for i in text:
    if i in "aeiou":
        print(i)
'''

'''n=input("enter the num:")
k=len(n)
sum=0
for i in n:
    sum=sum+(int(i))**k
print(sum)
    '''





#10B


# q1
# 2series

'''n=int(input())
for i in range(1,n+1):
    row="2"*i
    row=int(row)
    print(row)
    print(type(row))
'''

# Q2.sum of N terms in X Series

'''x=int(input())
n=int(input())
sum=0
for i in range(1,n+1):
    row=int(str(x)*i)
    sum=sum+row
print(sum)'''

#q3

'''a=input()
length=len(a)
count=0
for i in range(length):
    if  a[i] in "aeiou":
        count=count+1
if count>2:
    print("String has more than two vowels")
else:
    print("String doesn't have more than two vowels")'''


# Q4.sum of n terms in x sq series

'''x=int(input())
n=int(input())
sum=0
for i in range(1,n+1):
    row=int(str(x)*i)
    row=row**2
    sum=sum+row
print(sum)'''

# Q5

'''n=int(input("Enter the nO:"))
count=0
for i in range(2,10):
    if n%i==0:
        count=count+1
if count==0:
    print("not divisible no")
elif count>0:
    print("devisible no")'''

'''n=int(input())
small=int(input())
for i in range(n-1):
    x=int(input("enter the num"))
    if x<small:
        small=x
print(small)
'''

'''m=int(input())
n=int(input())
result=""
count=0
for i in range(m,n+1):
    if i%6==0:
        result=result+str(i)+" "
        count=count+1

if count==0:
    print("not found")

else:
    print(result)

'''

'''n=int(input())
sum=0
for i in range(1,n+1):
    row=int(str(1)*i)
    sum=sum+row
# print(sum)'''

# q9
'''
n=int(input())
sum=0
for i in range(1,n+1):
    row=int(str(2)*i)
    sum=sum+row
print(sum)
'''

'''n=input("Enter the sentance:")
words=n.split()
count=0
for i in words:

    for j in i:

        if j=="t":
            count+=1
    print(i,":",count)'''


'''n=int(input())
for i in range(1,n+1):
    row="  "*(n-i)+" *"*i
    print(row)'''

'''n=int(input())
for i in range(1,n+1):
    star=i
    space=2*(n-i)
    row="* "*star+"  "*space+"* "*star
    print(row)
'''


''''n=int(input())
for i in range(1,n+1):
    row="  "*(n-i)+"* "*((2*i)-1)+"  "*(n-i)
    print(row)'''


'''n=int(input())
for i in range(1,n+1):
    space=" "*(n-i)
    star="* "*i
    row=space+star
    print(row)
for j in range(1,n):
    spacee=" "*j
    starr="* "*(n-j)
    roww=spacee+starr
    print(roww)'''

#10C
#SUM O F N TERMS IN power serios

'''k=int(input())
n=int(input())
sum=0
powr=0
for i in range(1,n+1):
    powr=powr+2
    term=k**powr
    if i%2==0:
         term=term*(-1)
    sum=sum+term
print(sum)'''

#q2

'''n=int(input())
for i in range(1,n+1):
    row="  "*(n-i)+" *"*i
    print(row)'''

#Q3

'''n=int(input())
for i in range(0,n):
    space=" "*i+(str(n-i)*(n-i))
    print(space)'''
#Q4

'''n=int(input())
for i in range(1,n+1):
    space=" "*(2*(n-i))+"* "*((2*i)-1)
    print(space)'''

#q5
'''
n=int(input())
for i in range(0,n):
    row="  "*i+(str(n-i)+" ")*(n-i)
    print(row)
'''

#Q6 inverted pyramad

'''n=int(input())  
for i in range(1,n+1):
    row=" "*(i-1)+"*"*((2*(n-i+1)-1))
    print(row)
'''

#q7

'''x=int(input())
n=int(input())
sum=0
pow=0
for i in range(1,n+1):
    pow=pow+2
    term=x**pow
    sum=sum+term
print(sum)

'''
'''n=int(input())
for i in range(1,n+1):

    row=" "*(n-i)
    if i==n:
        row1="#"*n
        print(row+row1)
    else:
        stars="*"*i
        print(row+stars)'''

'''n=int(input())
for i in range(1,n+1):
    space="  "*(n-i)
    text=(str(i)+" ")*((2*i)-1)
    print(space+text)'''

'''x=int(input())
n=int(input())
sum=0
for i in range(1,n+1):
    pow=(2*i)-1
    term=x**pow
    sum+=term
print(sum)'''


#10d

'''n=int(input())
for i in range(1,n+1):
    row="* "*i
    print(row)
for i in range(1,n+1):
    row1="* "*(n-i)
    print(row1)'''

'''n=int(input())
for i in range(1,n+1):
    row=" "*(n-i)+"* "*i
    print(row)
for j in range(n,0,-1):
    row2=" "*j+"* "*(n-j)
'''
'''
n=int(input())
for i in range(1,n):
    stars=i
    spaces=n-i
    print(" "*spaces+"* "*stars)
    
for i in range(n,0,-1):
    print(" "*(n-i)+"* "*i)'''


'''n=int(input())
for i in range(1,n+1):
    row=" "*(n-i)+(str(i)+" ")*(i)
    print(row)'''

# Q4 inverted pyramade3

'''n=int(input("Enter the no:"))
for i in range(0,n):
    if i==0:
        row=("+ ")*n
        print(row)
    elif i>0:
        row=" "*(i)+"* "*((n-i))
        print(row)'''


'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    row="* "*i+"  "*(2*(n-i))+"* "*i
    print(row)'''

'''
n=int(input("Enter the no:"))
for i in range(1,n+1):
    row=" "*(n-i)+"* "*i+"  "*(n-i)+"* "*i
    print(row)'''

'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    row="* "*i+"  "*(2*(n-i))+"* "*i
    print(row)
for i in range(1,n):
    row1="* "*(n-i)+"  "*(2*i)+"* "*(n-i)
    print(row1)
'''
'''
n=int(input("Enter the no:"))
for i in range(0,n):
    row="  "*(n-i)+"+ "*i+"# "*1
    print(row)

for i in range(n,0,-1):
    row1="  "*(n-i)+"+ "*i+"# "*1
    print(row1)
    
'''

'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    row=(str(i)+" ")*i
for i in range(n-1,0,-1):
    row1=(str(i)+" ")*(i)
    print(row1)'''

'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    row=" "*(n-i)+"* "*i
    print(row)'''

'''n=int(input("Enter the no:"))
for i in range(0,n):
    row=" "*i+"* "*(n-i)
    print(row)'''

'''
n=int(input("Enter the no:"))
count=0
for i in range(1,n+1):
    count=count+len(str(i))
print(count)'''

'''k=int(input("Enter the no:"))
n=int(input("Enter the no:"))
count=0
pow=1
for i in range(1,n+1):
    term=k**pow
    if i%2==0:
        count=count-term
    else:
        count=count+term
    pow+=2
print(count)'''


'''k=int(input())
n=int(input())
count=0
pow=1
for i in range(1,n+1):
    term=k**pow
    if i%2==0:
        count=count-term
    else:
        count=count+term
    pow+=2
print(count)'''

'''n=int(input())
for i in range(1,n+1):
    if (i==1 or i==n):
        row="* "*(n)
        print(row)
    else:
        row=("* ")+("  ")*(n-2)+("* ")
        print(row)'''

# n=int(input("Enter the num"))

'''for i in range(1,n+1):
    if i==1:
        row="  "*(n-i)+"* "*i
        print(row)
    elif i==n:
        row="* "*n
        print(row)
    else:
        row="  "*(n-i)+"* "+"  "*(i-2)+"* "
        print(row)'''

'''for i in range(1,n+1):
    if i==1:
        row=" "*(n-i)+"* "*i
        print(row)
    elif i==n:
        row="* "*n
        print(row)
    else:
        row=" "*(n-i)+"* "+"  "*(i-2)+"* "
        print(row)'''

# 10E 
# 1.hollow sq

'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    if (i==1 or i==n):
        row="* "*n
        print(row)
    else:
        row="* "+" "*(n)+"* "
        print(row)'''

'''m=int(input("Enter the noof row:"))
n=int(input("Enter the no:"))

for i in range(1,m+1):
    if (i==1 or i==m):
        row="* "*n
        print(row)
    else:
        row="* "+"0 "*(n-2)+"* "
        print(row)'''


'''
n=int(input("Enter the no:"))

for i in range(1,n+1):
    if i==1:
        row="* "
        print(row)
    elif i==n:
        row='* '*n
        print(row)
    else:
        row="* "+"  "*(i-2)+"* "
        print(row)
'''

'''n=int(input("Enter the no:"))

for i in range(1,n+1):
    if i==1:
        row=". "
        print(row)
    elif i==n:
        row='. '*n
        print(row)
    else:
        row=". "+"0 "*(i-2)+". "
        print(row)'''
'''n=int(input("Enter the no:"))

for i in range(1,n+1):
    if i==1:
        row="* "
        print(row)
    elif i==n:
        row='* '*n
        print(row)
    else:
        row="* "+"  "*(i-2)+"* "
        print(row)'''
'''
n=int(input("Enter the no:"))

for i in range(0,n+1):
    if i==0:
        print("- "*(n+1))
    elif i==n:
        print("| "+"/")
    else:
        print("| "+"  "*(n-i)+"/ ")'''








#10F

'''n=int(input())
for i in range(1,n+1):
    if i==1:
        print("  "*(n-i)+"* "*i)
    elif i==n:
        print("* "*n)
    else:
        print("  "*(n-i)+"* "+"  "*(i-2)+"* ")'''


'''for i in range(1,n+2):
    if i==1:
        print("# "*(n+1))
    elif i==2:
        print("+ "+" "*(n+1)+"+ ")
    elif i==(n+1):
        print("+ ")
    else:
        print("+ "+"  "*(n-i)+"+ ")'''

'''
n=int(input("Enter the no:"))

for i in range(1,n+1):
    if i==1:
        print("* "*(n))
    elif i==n:
        print("  "*(n-1)+"* ")
    else:
        print("  "*(i-1)+"* "+"  "*(n-i-1)+"* ")'''


'''n=int(input("Enter the no:"))
for i in range(1,n+1):
    if i==1:
        print(" "*(n-i)+"*")
    elif i==n:
        print("* "+"  "*(n-2)+"* ")
    else:
        print(" "*(n-i)+"* "+"  "*(i-2)+"* ")

for i in range(0,n):
    if i==0:
        print("* "(i+1)+(            ) )
    elif i==n:
        print("* "+"  "*(n-2)+"* ")
    else:
        print(" "*(n-i)+"* "+"  "*(i-2)+"* ")
'''

'''n=int(input())
for i in range(1,n+1):
    if i==1:
        print(i)
    elif i==n:
        print((str(i)+" ")+"  "*(i-2)+(str(i)+" "))
    else:
        print((str(i)+" ")+"  "*(i-2)+(str(i)+" "))
for i in range(n-1,0,-1):
    if i==1:
        print(i)
    else:    
        row=((str(i)+" ")+"  "*(i-2)+(str(i)+" "))
        print(row)'''



# ASSInMAent  10b

# 1.inverted hollow pyramid
'''
n=int(input("entee the no:"))
for i in range(1,n+1):
    if i==1:
        print("  "*(n-1)+str(i))
    else:
        print("  "*(n-i)+(str(i)+" ")+"  "*(i-2)+(str(i)+" "))

for i in range(n-1,0,-1):
    if i==1:
        print("  "*(n-1)+str(i))
    else:
        print("  "*(n-i)+(str(i)+" ")+"  "*(i-2)+(str(i)+" "))'''


'''n=int(input("entee the no:"))
for i in range(1,n+1):
    if i==1:
    
        print("* "*i+"  "*((2*n)-2)+"* "*i)

    elif i==n:
        print("* "*(2*n))
    else:
        print("* "+"  "*(i-2)+"* "+"  "*((2*(n-i)))+"* "+"  "*(i-2)+"* ")'''

'''n=int(input("entee the no:"))
for i in range(1,n+1):
    if i==1:
        print("* "+"  "*((2*n)-2)+"* ")
    else:
        print("* "+"  "*(i-2)+"* "+"  "*(2*(n-i))+"* "+"  "*(i-2)+"* ")
for i in range(1,n+1):
    if i==n:
        print("* "+"  "*((2*n)-2)+"* ")
    else:
        print("* "+"  "*(n-i-1)+"* "+"  "*(2*(i-1))+'* '+"  "*(n-i-1)+"* ")'''
'''
a=int(input("enter thr no:"))
b=int(input("enter thr no:"))
count=0
for i in range(a,b+1):
    root=int(i**0.5)
    if root*root==i:
    
        count+=1
print(count)'''
