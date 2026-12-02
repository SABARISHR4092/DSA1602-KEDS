"""Set 8 - Q1: Frame-based course representation with inheritance and procedural attachment."""
class Course:
    def __init__(self,code,credits,instructor,semester,assessment="Exam",prerequisite=None):
        self.code=code;self.credits=credits;self.instructor=instructor
        self.semester=semester;self.assessment=assessment;self.prerequisite=prerequisite or []
    @property
    def contact_hours(self): return self.credits*15
    def display(self):
        print({"type":self.__class__.__name__,"code":self.code,"credits":self.credits,
               "instructor":self.instructor,"semester":self.semester,"assessment":self.assessment,
               "prerequisite":self.prerequisite,"contact_hours":self.contact_hours})
class TheoryCourse(Course):
    def __init__(self,*args,**kwargs):kwargs.setdefault("assessment","Written Exam");super().__init__(*args,**kwargs)
class LabCourse(Course):
    def __init__(self,*args,**kwargs):kwargs.setdefault("assessment","Practical");super().__init__(*args,**kwargs)
    @property
    def contact_hours(self):return self.credits*30
class ProjectCourse(Course):
    def __init__(self,*args,**kwargs):kwargs.setdefault("assessment","Project Review");super().__init__(*args,**kwargs)
if __name__=="__main__":
    courses=[TheoryCourse("KE101",3,"Dr. Ravi",5),LabCourse("KE102",2,"Dr. Anu",5),
             ProjectCourse("KE103",4,"Dr. Kumar",6,prerequisite=["KE101"])]
    for c in courses:c.display()
