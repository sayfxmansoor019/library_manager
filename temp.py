from abc import ABC, abstractmethod

class School(ABC):

    def students(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def students_fees(self, fees):
        pass


class Ravi(School):

    def details(self, domain: str, cgpa: float):
        self.domain = domain
        self.cgpa = cgpa

        print(f"CGPA: {cgpa} and domain: {domain}")


rav1 = Ravi()
rav1.details('CSE', 9.8)
# rav1.students_fees(19000)