#LOOPS
#FOR,WHILE,RANGE,BREAK,CONTINUE,PASS
#FOR
'''a=[1,2,3,4]
for i in a:
    print(i)'''
'''a=[1,2,3,4]
for i in a:
    print(i,end=" ,")'''

'''a=[1,2,3,4]
for i in a:
    print(a)'''
'''a=[1,2,3,4]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''
'''a=(1,2,3,4)
for u in a:
    print(u)
print(type(a))'''
'''a={1,2,3,4}
for i in a:
    print(i)
    print(type(i))
    print(type(a))'''
'''a={"Year":30000,"marks":99}
for _ in a:
     print(_)
     print(type(_))
     print(type(a))
for i in a.keys():
    print(i)
    print(type(i))
    print(type(i))
    for i in a.values:
        print(type(i))
        print(type(a))'''
'''a="codegnan"
for i in a:
    print(i,end="")'''
'''a=["apple","banaan"]
for  i in a:
    print(i)
    print(type(i))'''
'''a=[1+3j,7+6j]
for i in a:
    print(i)
    print(type(i))'''
#TASK
'''a=["codegnan","python","course"]
b=[]
for  i in a:
    b.append(i.upper())
print(b)'''
'''a=[70,90,80,47]

for i in a:
    t=sum(a)
    print("total marks",t)'''
'''m=[7,8,9]
count=0
for i in m:
    count+=i
    print("total marks",count)'''
#while
'''a=10
while a>1:
    print(a)'''
'''a=10
while a<1:
    print("true")'''
'''a=10
while a>1:
    print(a)
    a=a-1'''
'''a=10
while a>1:
   a=a-1
   print(a)'''
'''a=10
while a>5:
    print(a)
    a+=5'''
'''a=10
while a>1:
    print(a)
    a-=1'''
'''a=10
while a<40:
    print(a)
    a+=1'''

'''while 1:
    a=int(input())
    if a>18:
        print("your eligible")
    else:
        print("not")'''
#RANGE:THE  RANGE FUNCTION RETURNS A SEQUENCE OF NUMBERS,STARTING FROM '0' BY DEFAULT AND INCREMENTS BY ONE BY ONE AND STOPES BEFORE A SPESIFY NUMBER
#START-STOP-STEP
'''for i in range(32):
    print(i,end="")'''
'''for i in range(32,67):
    print(i,end="")'''

'''for _ in range(19):
    print(_,end="")'''
'''for _ in range(5,46):
    print(_,end="")'''
'''for _ in range(3,28,3):
    print(_)'''
#Task:
''''marks=int(input())
if marks in range(91,101):
    print("Grade A")
elif marks in range(81,91):
    print("Grade B")
elif marks in range(71,81):
    print("Grade c")
elif marks in range(50,71):
    print("Grade D")
else:
    print("fail")'''
#Task-2
#Attendence Report
'''s=int(input())
p=0
a=0
for i in range(1,s+1):
    print(f" s c{i}")
    c=input("p and a")
    if c=="p":
        p+=1
    elif c=="a":
        a+=1
print("total s",s)
print("total p",p)
print("total a",a)'''


          





    
    
    
