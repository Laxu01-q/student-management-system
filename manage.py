import json
print("---------Student Management System---------")


class Students:
   def __init__(self, Name, Roll_no, Age, Grade):
      
      self.Name = Name
      self.Roll_no = Roll_no
      self.Age = Age
      self.Grade = Grade
   def __str__(self):
        return f"Name: {self.Name}, Roll No: {self.Roll_no}, Age: {self.Age}, Grade: {self.Grade}"


class StudentManage:
   def __init__(self):
      self.Students = []

   def add_new_students(self):
        Name = input("Enter your name: ")
        Roll_no = input("Enter your roll no: ")
        Age = input("Enter your age: ")
        Grade = input("Enter your grade: ")
        student = Students(Name, Roll_no, Age, Grade)
        self.Students.append(student)
        print("SUCCESSFULLY ADDED NEW STUDENT ID")

   def Display_all_Students_data(self):
        if not self.Students:
            print("There is no data found!!")
            return
        print("\n all students")
        for student in self.Students:
            print(
                f"Name: {student.Name}, Roll No: {student.Roll_no}, Age: {student.Age}, Grade: {student.Grade}")
        print(student)


   def search_data(self):
        roll = input("Enter a roll number to search: ")
        for student in self.Students:
            if student.Roll_no == roll:
                print(
                    f"Found: Name:{student.Name},Roll: {student.Roll_no}, Age: {student.Age},Grade: {student.Grade}")
                return
           
        print("NOT FOUND!!")

   def delete_data(self):
        roll = input("Enter Roll No to delete: ")
        for student in self.Students:
            if student.Roll_no == roll:
                self.Students.remove(student)
                print(" Student deleted.")
                return
        print(" Student not found.")

   def save_file(self):
        with open("students.json", "w") as f:
            json.dump([student.__dict__ for student in self.Students], f)
        print("Data saved to 'students.json'.")
      

   def load_file(self):
      try:
         with open("students.json","r") as f:
            data = json.load(f)
            self.Students = [Students(**d) for d in data]
            print("data is loaded from 'students.json'.")
      except FileNotFoundError:
            print("no save data found!!")
               
   def main(self):
      self.load_file()
      while True:
         print("\nOptions: Add Student | Display | Search | Delete | Save | Exit")
         choice = input("Enter your choice: ").strip().lower()

         if choice == "exit":
               print("Thank you! Exiting...")
               break
         elif choice == "add student":
               self.add_new_students()
         elif choice == "display":
               self.Display_all_Students_data()
         elif choice == "search":
               self.search_data()
         elif choice == "delete":
               self.delete_data()
         elif choice == "save":
               self.save_file()
         else:
               print("Invalid option. Please try again.")
if __name__ == "__main__":
    sm = StudentManage()
    sm.main()
               
