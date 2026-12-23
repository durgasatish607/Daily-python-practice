'''print("om namo venkatesaya")'''

'''n=int(input("enter the nums:"))
i=1
while i<=n:
    cub=i**3
    print(cub)
    i+=1'''

'''n=int(input("enter no:"))
m=int(input("enter no:"))
i=n
while i<=m:
    print(i,end=" ")
    i+=1'''

'''n=int(input("enter the num:"))
i=0
while i<n:

    print("* "*n)
    i+=1'''

'''r=int(input("enter no:"))
c=int(input("enter no:"))
i=1
while i<=r:

    print("* "*c)
    i+=1'''


'''str=input("enter :")
i=0
while i<len(str):
    character=str[i]
    print(character)
    i+=1'''



'''str=input("enter
for i in str:
    print(i)'''




'''i=1
while i<=n:
    print(str(i)*n)
    i+=1'''

'''n=int(input("enter the no:"))'''

'''i=1
while i<=n:
    j=1
    while j<=n:
        print(i,end=" ")
        j+=1
    print()
    i+=1'''

'''i=1
while i<=n:
    print(str(i)*i)
    i+=1'''

'''nums = [2, -1, 5, 0, -3, 8]
count=0
for i in nums:
    if i>0:
        count=count+1
print(count)'''


'''nums = [3, 8, 5, 10, 7, 4]
sum=0
for i in nums:
    if i%2==0:
        sum=sum+i
print(sum)'''


'''nums = [4, 9, 2, 15, 6, 3]
largest=nums[0]
sec_largest=nums[0]
for i in nums:
    if i>largest:
        sec_largest=largest
        largest=i
    elif i>sec_largest and i!=largest:
        sec_largest=i
print(sec_largest)'''

'''nums = [4, 9, 2, 15, 6, 3]
largest=nums[0]
sec_largest=nums[0]
for i in nums:
    if i>largest:
        largest=i
for i in nums:
    if i>sec_largest and i!=largest:
        sec_largest=i
print(sec_largest)'''

'''nums = [2, 5, 2, 8, 2, 9]
target = int(input("Enter the num: "))
count=0
for i in nums:
    if i==target:
        count=count+1

print(count)
'''
'''nums = [5, 3, 8, 3, 9, 2, 5, 8]
target = int(input("Enter the number: "))
for i in range(len(nums)):
    if nums[i]==target:
        print(i)
        break'''

'''nums = [10, 20, 30, 40, 50]
avg=0
count=0
for i in nums:
    avg=avg+i
    avarege=avg/len(nums)
for i in nums:
    if i>avarege:
        count=count+1
print(count)
'''


'''nums = [0, 1, 0, 3, 12]

result=[]
for i in nums:
    if i!=0:
        result.append(i)
for i in nums:
    if i==0:
        result.append(i)            
print(result)'''

'''nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
sum=0
actual=0
for i in range(0,len(nums)+1):
    actual=actual+i
for i in nums:
    
    sum=sum+i
    missing=actual-sum
print(missing)'''


#Reverse a Number

'''n=input("enter the no:")
rev="" 
for i in n:
    rev=i+rev
print(rev)
'''

'''text = "PYTHON"
for i in range(0,len(text)):
    print(text[i],"->",i)'''

'''n=int(input("enter the no:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)'''

'''n=int(input("enter the no:"))
if (n%2!=0 and n%2!=1) or (n//n==1 and n//1==n):
    print("prime")
else:
    print("not a prime no")
if (n%2!=0 and n%2!=1) and (n//n==1 and n//1==n):
    print("prime")
else:
    print("not a prime no")'''


'''n=int(input("enter the no:"))
count=0
for i in range(1,n+1):
    if n%i==0:
        count=count+1
if count==2:
    print("prime")
else:
    print("not a primw")'''

'''n=(input("enter the no:"))
count=0
for i in n:
    count=count+1
print(count)
'''
'''n=int(input("enter the no:"))
for i in range(1,n+1):
    if n%i==0:
        print(i,end=" ")'''

'''n=int(input("enter the num:"))
for i in range(1,n+1):
    print("*"*i)'''

'''n=int(input("enter the num:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()

'''

'''n=int(input("enter the num:"))

result=""
for i in range(1,n+1):
    result=result+str(i)
    print(result)


'''

