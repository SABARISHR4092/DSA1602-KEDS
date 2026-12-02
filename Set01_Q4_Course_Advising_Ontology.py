"""Set 1 - Q4: University course-advising ontology.
Install: pip install owlready2
If Java/reasoner is unavailable, eligibility is also shown by direct rule checking.
"""
try:
    from owlready2 import *
    onto = get_ontology("http://example.org/course_advising.owl")
    with onto:
        class Course(Thing): pass
        class CoreCourse(Course): pass
        class ElectiveCourse(Course): pass
        class Topic(Thing): pass
        class DatabaseTopic(Topic): pass
        class SQL(DatabaseTopic): pass
        class Student(Thing): pass
        class hasCompleted(ObjectProperty):
            domain = [Student]; range = [Course]
        class requiresPrerequisite(ObjectProperty):
            domain = [Course]; range = [Course]
        class coversTopic(ObjectProperty):
            domain = [Course]; range = [Topic]
        dbms = CoreCourse("DBMS")
        sql_course = CoreCourse("SQL_Fundamentals")
        ai = ElectiveCourse("AI_Elective")
        ai.requiresPrerequisite = [dbms]
        dbms.coversTopic = [DatabaseTopic("Database_Topic")]
        student1 = Student("Anu")
        student1.hasCompleted = [dbms]
    print("Ontology classes and properties created.")
    try:
        sync_reasoner()
        print("Reasoner executed.")
    except Exception as e:
        print("Reasoner unavailable:", e)
    for s in onto.Student.instances():
        completed = set(s.hasCompleted)
        for c in onto.ElectiveCourse.instances():
            eligible = all(req in completed for req in c.requiresPrerequisite)
            print(s.name, "eligible for", c.name, ":", eligible)
except ImportError:
    print("Install owlready2 first: pip install owlready2")
    print("Fallback eligibility example:")
    completed_courses = {"DBMS"}
    elective_prerequisites = {"AI_Elective": {"DBMS"}, "Data_Mining": {"Statistics"}}
    for course, reqs in elective_prerequisites.items():
        print(course, "eligible:", reqs.issubset(completed_courses))
