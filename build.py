class student:
    def __init__(self,name,grade,age):
        print("creating the student identity")
        self.name=name
        self.grade=grade
        self.age=age
        print(f"student {name} with grade {grade} of age {age} has been created") 

#when you craete va student _init_ runs authomatically
Bola= student("Bola wura","60","17")
sinaalao= student("sina alao","70","14")

#giving a student a random id
class Nigerianstudent:
    def _init_(self,name,location):
        print("creating your identity no.")
        self.name=name
        self.location=location
        self.student_id=self.generate_id()
        print(f"student {name} and student location{location}")
def generate_id(self):
    import random
    return f"PRS{random.randint(2-1997)}"
ayo= Nigerianstudent("Ayo Daniel","Lagos")
print(ayo.name)        
print(ayo.student_id)  
