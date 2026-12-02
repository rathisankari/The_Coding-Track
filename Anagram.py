def Anagram(s,s1):
    if sorted(s)==sorted(s1):
        return True
    return False
s=input().lower()
s1=input().lower()
print(Anagram(s,s1))
