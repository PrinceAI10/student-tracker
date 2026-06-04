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

    def get_average(self):
        if not self.students:
            return 0
        total = sum(self.students.values())
        return total / len(self.students)
    
    def get_highest_lowest(self):
        if not self.students:
            print("No students found.")
            return
        highest_name = max(self.students, key=self.students.get)
        lowest_name = min(self.students, key=self.students.get)
        print(f"Highest: {highest_name} ({self.students[highest_name]})")
        print(f"Lowest: {lowest_name} ({self.students[lowest_name]})")
    
    def save_to_file(self, filename):
        try:
            with open(filename, "w") as file:
                json.dump(self.students, file)
            print(f"Data saved to {filename}")
        except:
            print("Error saving file.")
    
    def load_from_file(self, filename):
        try:
            with open(filename, "r") as file:
                self.students = json.load(file)
            print(f"Data loaded from {filename}")
        except FileNotFoundError:
            print("File not found.")
        except:
            print("Error loading file.")

if __name__ == "__main__":
    tracker = StudentTracker()
    tracker.add_student("Prince", 95)
    tracker.add_student("Kwame", 82)
    tracker.add_student("Ama", 78)
    tracker.add_student("Yaw", 91)
    tracker.view_all()
    
    print(f"\nClass Average: {tracker.get_average():.2f}")
    tracker.get_highest_lowest()
    
    tracker.save_to_file("students.json")
    print("\n--- Loading from file ---")
    tracker.load_from_file("students.json")
    tracker.view_all()