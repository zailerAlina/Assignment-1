a,b = map(int,input().split())
if a<b:
    if a%2==0:
        p=a+1
    else:
        p=a+2
    if b%2==0:
        q=b-1
    else:
        q=b-2
else:
    if b%2==0:
         p=b+1
    else:
        p=b+2

    if a%2==0:
        q=a-1
    else:
        q=a-2

print((q-p)//2+1)