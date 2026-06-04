import json

class StudentTracker:
    def __init__(self):
        self.students = {}
    
    def add_student(self, name, grade):
        self.students[name] = grade
        print(f"Added: {name} ({grade})")
    
    def view_all(self):
        if not self.students:
            print("No students found.")
            return
        print("\n--- All Students ---")
        for name, grade in self.students.items():
            print(f"{name}: {grade}")
    
    def search_student(self, name):
        if name in self.students:
            print(f"Found: {name} — Grade: {self.students[name]}")
        else:
            print(f"{name} not found.")
    
    def delete_student(self, name):
        if name in self.students:
            del self.students[name]
            print(f"Deleted: {name}")
        else:
            print(f"{name} not found.")


if __name__ == "__main__":
    tracker = StudentTracker()
    tracker.add_student("Prince", 95)
    tracker.add_student("Kwame", 82)
    tracker.view_all()
    tracker.search_student("Prince")
    tracker.delete_student("Kwame")
    tracker.view_all()