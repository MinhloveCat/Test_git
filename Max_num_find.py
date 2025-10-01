a ,b, c = map(int , input().split())
max = a
if max < b:
    max = b 
if max < c:
    max = c
print(max)
print('Hello world')

def find_min(m,n,p):
    min = m
    if min > n:
        min = n
    if min > p:
        min = p
    return min

m,n,p = map(int, input().split())
print(find_min(m,n,p))
