n=int(input())
m=int(input())
p=int(input())
s=int(input())
if n>m and n>p and n>s:
    print(n,"is big")
elif m>p and m>n and m>s:
    print(m,"is big")
elif p>n and p>m and p>s:
    print(p,"is big")
else:
    print(s,"is big")
    