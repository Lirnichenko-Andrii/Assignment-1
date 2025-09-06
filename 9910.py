a,b=map(int,input().split())
m=min(a,b)
M=max(a,b)
k=(M-1 + 1)//2-(m+1)//2
print(k)