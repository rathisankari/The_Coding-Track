def First_NonRepeating_Character(s):
    for i in s:
        if s.count(i)==1:
            return i
s=input().lower()
print(First_NonRepeating_Character(s))
