
class Student:
    pass


class Module:
    pass


class School:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.modules = []  
        self.rules ="School rules: Be careful, be respectful, and be responsible."

    def add_student(self, student):
            if student.student_id in [s.student_id for s in self.students]:
                print("Student with this ID already exists.")
            else:
                    self.students.append(student)
                    print("Student added successfully.")
    
    def add_module(self, module):
            if module.module_code in [m.module_code for m in self.modules]:
                print("Module with this code already exists.")
            else:
                self.modules.append(module)
                print("Module added successfully.")
    
    def enroll_module(self,module):
            if module not in self.modules:
                self.modules.append(module)
    
    def display_info(self):
            print(f"School Name: {self.name}")
            print(f"Number of Students: {len(self.students)}")
            print(f"Number of Modules: {len(self.modules)}")
            for student in self.students:
                  print(student)

                  print("/nModules:")
                  for module in self.modules:
                      print(module)
                     
    def display_rules(self):
            print(self.rules)
            print("1. Be careful: Always be cautious and mindful of your surroundings.")
            print("2. Be respectful: Treat others with kindness and respect.")
    
    def display_teacher_info(self):
            print("Teacher Information:")
            print("Teachers are responsible for educating and guiding students. They play a crucial role in shaping the future of the students and the school.")
            print("Teachers should be knowledgeable, patient, and supportive to create a positive learning environment.")
    
    def display_timetable(self):
            print("Timetable:")
            print("Monday: 9:00 AM - 3:00 PM")
            print("Tuesday: 9:00 AM - 3:00 PM")
            print("Wednesday: 9:00 AM - 3:00 PM")
            print("Thursday: 9:00 AM - 3:00 PM")
            print("Friday: 9:00 AM - 3:00 PM")
        
    def display_course_teachers_temp(self):
            print("Course Teachers:")
            print("Mathematics: Mr. Smith")
            print("English: Ms. Johnson") 
            print("Science: Dr. Brown")  
            print("History: Mrs. Davis")
        


        
school1 = School("Greenwood High School")


print(school1)       
print ("New school created:"+ school1.name)
        
    
    
 module1 = Module("MATH101", "Mathematics")
 module2 = Module("ENG101", "English")
 module3 = Module("SCI101", "Science")
        

 student1 = Student(1, "Alice", 20) 
 student2 = Student(2,"Ini", 19)
 student3 = Student(3,"Dola", 24)
            
            
  school1.add_student(student1)
 school1.add_student(student2)
 school1.add_student(student3)
        
        print("Module added successfully")
        school1.add_module(module1)
        school1.add_module(module2)
        school1.add_module(module3)
        
        print(school1.display_info())
        
        school1.display_rules()
        
        school1.display_teacher_info()
        
        school1.display_timetable()
        
        school1.display_course_teachers_temp()



                            



