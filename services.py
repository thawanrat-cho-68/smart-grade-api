from abc import ABC, abstractmethod

class GradingRule(ABC):
    @abstractmethod
    def get_grade(self, val: float) -> str:
        pass

class UniversityGrading(GradingRule):
    def get_grade(self, val: float) -> str:
        if val >= 80: return "A"
        if val >= 75: return "B+"
        if val >= 70: return "B"
        if val >= 65: return "C+"
        if val >= 60: return "C"
        if val >= 55: return "D+"
        if val >= 50: return "D"
        return "F"

class GradeCalculator:
    def __init__(self, data):
        self.data = data
        self.logic = UniversityGrading()

    def get_summary(self):
        final_list = []
        total_p = 0
        
        for item in self.data.results:
            letter = self.logic.get_grade(item.raw_score)
            final_list.append({
                "subject": item.title,
                "score": item.raw_score,
                "grade": letter
            })
            total_p += item.raw_score
            
        gpa = total_p / len(self.data.results) if self.data.results else 0
        
        return {
            "student_name": self.data.name,
            "id": self.data.sid,
            "gpa": round(gpa, 2),
            "details": final_list
        }