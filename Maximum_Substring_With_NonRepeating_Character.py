#input=aababbabc
#output=3
s=input()
left=0
length=0
seen=set()
for i in range(len(s)):
    while s[i] in seen:
        seen.remove(s[left])
        left+=1
    seen.add(s[i])
    length=max(length,i-left+1)
print(length)