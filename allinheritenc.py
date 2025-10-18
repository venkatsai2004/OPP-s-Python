class Sname:
    def __init__(self):
        self.name='Vsai'
    def Studenname(self):
        print(f"he is {self.name}")
            
            
class Study(Sname):
    
    def Class(self):
        print(f"{self.name} is studying in 10th standard")
        super().Class()
        

class Study2(Sname):
    def marks(self):
        print(f"{self.name} is  scored the 100% marks ")
        super().marks()
        
        
        
        
#using super method
class StudyAll(Study, Study2):
    def all_info(self):
        print("All info about the student:")
        super.all_info()
        
obj=StudyAll()
obj.all_info()

#common use case
# class Studyall(Study,Study2):
#     def all_info(self):
#         print("All info about the students")
#         self.Studenname()
#         self.Class()
#         self.marks()


#very rare use case
# class StudyAll(Study, Study2):
#     def all_info(self):
#         print("All info about the student:")
#         for cls in StudyAll.__mro__:
#             if hasattr(cls, "Studenname"):
#                 cls.Studenname(self)
#             if hasattr(cls, "Class"):
#                 cls.Class(self)
#             if hasattr(cls, "marks"):
#                 cls.marks(self)
