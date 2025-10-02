### 1. Find nearest prime number:
def ip(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):  # check till sqrt(n)
        if n % i == 0:
            return False
    return True

n = 9
l = n - 1
r = n + 1

while True:
    if ip(l):        # check left side
        print(l)
        break
    if ip(r):        # check right side
        print(r)
        break
    l -= 1
    r += 1


### 3 . WAP to find repated values in a list:
l=[1,2,3,4,5,1,2,3,3]
rep=[]
for i in range(len(l)):
    if l.count(l[i])>1 and l[i] not in rep:
        print(l[i], end=" ")
        rep.append(l[i])


#### 4. wap to print hallow diamond:

n=5
for i in range(1, n + 1):
    s = " " * (n - i)
    if i == 1:
        print(s + "*")
    else:
        print(s + "*" + " " * (2 * (i - 1) - 1) + "*")

# for i in range(n-1,0,-1):
#     s = " " * (n - i)
#     if i == 1:
#         print(s + "*")
#     else:
#         print(s + "*" + " " * (2 * (i - 1) - 1) + "*")



##### WAP to product of 2 matrices
m1=[[1,2],
    [3,-1]]
m2=[[1,-2,3],
    [2,3,-1]]
n=len(m1)
m=len(m2[0])
m3=[[0]*m for i in range(n)]

for i in range(n):
    for j in  range(m):
        for k in range(n):
            m3[i][j]+=m1[i][k]*m2[k][j]
print(m3)



####### 5. WAP to replace built in function of string


def custom_replace(s, old, new):
    res = ""
    m=len(old)
    i = 0
    while i < len(s):
        if s[i:i+m] == old:
            res += new
            i += m 
        else:
            res += s[i]
            i += 1
    return res

s1 = "iam a java trainer"
print(custom_replace(s1, "java", "python"))   

s2 = "Sravan"
print(custom_replace(s2, "a", "b"))           
