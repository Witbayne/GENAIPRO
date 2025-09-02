class Student:
    def __init__(self, name, course, level):  # This runs automatically
        print("Creating a new student...")
        self.name = name
        self.course = course
        self.level = level
        print(f"Student {name} has been created!")

# When you create a student, __init__ runs automatically
kemiadebayo= Student("Kemi Adebayo", "Computer Science", 300)

class NigerianStudent:
    def __init__(self, name, state, course):
        print(f"Step 1: Creating student object...")
        self.name = name           # Step 2: Assign name to THIS object
        self.state_of_origin = state    # Step 3: Assign state to THIS object
        self.course = course       # Step 4: Assign course to THIS object
        self.student_id = self.generate_id()  # Step 5: Generate ID for THIS object
        print(f"Step 6: {self.name} from {self.state_of_origin} is ready!")
    
    def generate_id(self):
        import random
        return f"UNISAIL{random.randint(1000, 9999)}"
# When you create an object, here's what happens:
ayo = NigerianStudent("Ayo Daniel", "Lagos", "Street Statistics")
print(ayo.name)        
print(ayo.student_id)  

# Defining Attributes of a student
class Student:
    def __init__(self, name, course, level, state_of_origin):
        self.name = name                   
        self.course = course              
        self.level = level                
        self.state_of_origin = state_of_origin  
        self.cgpa = 0.0                    
# Creating a student object
Fathia = Student("Fathia Abdul", "Biochemistry", 300, "Ogun State")
# Accessing attributes
print(Fathia.name)             
print(Fathia.course)        
print(Fathia.state_of_origin)  
student1 = Student("Anthony Johnson", "Engineering", 200, "Ogun")
student2 = Student("Fadilat Hassan", "Medicine", 400, "Lagos")

print(student1.name)  
print(student2.name)

class Student:
    university = "Federal University of Technology Akure"  
    
    def __init__(self, name, course):
        self.name = name         
        self.course = course

print(Student.university)     

class Student:
    def __init__(self, name, course, level):
        # Attributes
        self.name = name
        self.course = course
        self.level = level
        self.cgpa = 0.0
        self.fees_paid = False
    

     # Method: action the student can do
    def pay_school_fees(self):                   
        self.fees_paid = True
        return f"{self.name} has paid school fees for {self.level} level"
    
    # Method: another action
    def register_courses(self):                   
        if self.fees_paid:
            return f"{self.name} has registered courses for {self.course}"
        else:
            return f"{self.name} must pay school fees first!"
    
      # Method: calculates CGPA
    def calculate_cgpa(self, grades):           
        if grades:
            self.cgpa = sum(grades) / len(grades)
            return f"{self.name}'s CGPA is now {self.cgpa:.2f}"
        return "No grades provided"
    # Using methods
Abiodun = Student("Abiodun Akinola", "Gistology", 600)
print(Abiodun.pay_school_fees())        
print(Abiodun.register_courses())       
print(Abiodun.calculate_cgpa([4.2, 3.8, 4.0, 3.5])) 