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
    
    while True:
        print("\n=== STUDENT TRACKER ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Class Average")
        print("6. Highest & Lowest")
        print("7. Save to File")
        print("8. Load from File")
        print("9. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            name = input("Student name: ")
            try:
                grade = float(input("Student grade: "))
                tracker.add_student(name, grade)
            except ValueError:
                print("Invalid grade. Must be a number.")
        
        elif choice == "2":
            tracker.view_all()
        
        elif choice == "3":
            name = input("Search name: ")
            tracker.search_student(name)
        
        elif choice == "4":
            name = input("Delete name: ")
            tracker.delete_student(name)
        
        elif choice == "5":
            avg = tracker.get_average()
            print(f"Class Average: {avg:.2f}")
        
        elif choice == "6":
            tracker.get_highest_lowest()
        
        elif choice == "7":
            filename = input("Filename (e.g., students.json): ")
            tracker.save_to_file(filename)
        
        elif choice == "8":
            filename = input("Filename (e.g., students.json): ")
            tracker.load_from_file(filename)
        
        elif choice == "9":
            print("Goodbye!")
            break
        
        else:
            print("Invalid option. Choose 1-9.")