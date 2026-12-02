#Ignore Alphanumeric
# input=ra3,mar;.
#output=ra3mar
def isValid_Palindrome(s):
    left=0
    right=len(s)-1
    while left<right:
        if (s[left]!=s[right]):
            return False
        left+=1
        right-=1
    return True
s=input().lower()
s=list(s)
for i in s:
    if i.isalnum()==False:
        s.remove(i)
s="".join(s)
print(isValid_Palindrome(s))
