class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    def display(self):
        print("Name:",self.name)
        print("Roll_no",self.roll_no)
        print("Marks:",self.marks)
l=[Student('Rathi',101,93),Student('Raghu',102,90),Student('Devi',103,95),Student('Harini',104,68),Student('Arun',105,82)]
l.sort(key=lambda i:i.marks)
for i in l:
    print(i.display())
    