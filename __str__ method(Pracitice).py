class student :
    def __init__(self,name,marks,age) :
        self.name = name
        self.marks = marks
        self.age = age

    def __str__(self):
        return f"{self.name}-{self.marks}-{self.age}"
    
student1 = student("Soniya",90,16)
print(student1 )

student2 = student("Rahul",85,17)
print(student2)


