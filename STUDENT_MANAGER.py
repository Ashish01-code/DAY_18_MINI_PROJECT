#!/usr/bin/env python
# coding: utf-8

# In[1]:


#MINI PROJECT ON STUDENT MANAGER
import os 
import csv
class StudentManager:
    def __init__(self,filename):
        self.filename=filename
        self.student={}
        self.load_student()
    def load_student(self):
        if not os.path.exists(self.filename):
            print("NO SUCH FILES EXISTS")
            return
        with open(self.filename,"r",newline="") as f:
            reader=csv.reader(f)
            next(reader,None)
            for row in reader:
                if row:
                    roll,name,marks=row
                    self.student[roll]=[name,marks]
    def save_student(self):
        file_exists=os.path.exists(self.filename)
        file_empty=(not file_exists) or os.path.getsize(self.filename)==0
        with open(self.filename,"w",newline="") as f:
            writer=csv.writer(f)
            if file_empty:
                writer.writerow(["Roll","Name","Marks"])
            for roll,(name,marks) in self.student.items():
                writer.writerow([roll,name,marks])
    def get_valid_roll(self):
        while True:
            roll=input("ENTER ROLL NUMBER").strip()
            if not roll.isdigit():
                print("ROLL NUMBER MUST BE NUMBERS")
            else:
                return roll
    def get_valid_name(self):
        while True:
            name=input("ENTER THE NAME").strip()
            if name=="":
                print("NAME MUST NOT BE EMPTY")
            else:
                return name
    def get_valid_marks(self):
        while True:
            marks=input("ENTER MARKS")
            if not marks.isdigit():
                print("MARKS MUST BE DIGITS")
            elif len(marks)>3:
                print("MARKS CANNOT BE MORE THAN 3 DIGITS ")
            else:
                return marks
    def add_student(self):
        roll=self.get_valid_roll()
        if roll in self.student:
            print("RECORDS ALREADY EXISTS")
            return
        name=self.get_valid_name()
        marks=self.get_valid_marks()
        self.student[roll]=[name,marks]
        self.save_student()
        print("STUDENT ADDED")
    def view_student(self):
        if not self.student:
            print("NO RECORDS EXISTS")
            return
        print("---STUDENT LIST----\n")
        for roll,(name,marks) in self.student.items():
            print(f"ROLL:{roll} | NAME:{name} | MARKS:{marks}")
    def search_student(self):
        roll=self.get_valid_roll()
        if roll in self.student:
            name,marks=self.student[roll]
            print(f"FOUND {roll} | {name} | {marks}")
        else:
            print("NO SUCH RECORDS EXISTS")
    def delete_student(self):
        roll=self.get_valid_roll()
        if roll not in self.student:
            print("NO SUCH RECORDS EXISTS")
            return
        del self.student[roll]
        self.save_student()
        print("STUDENT DELETED")
    def update_student(self):
        roll=self.get_valid_roll()
        if roll not in self.student:
            print("NO SUCH RECORDS EXISTS")
            return
        name=self.get_valid_name()
        marks=self.get_valid_marks()
        self.student[roll]=[name,marks]
        self.save_student()
        print("STUDENT UPDATED")
    def count_student(self):
        print("THE COUNT IS : ",len(self.student))
    def open_student(self):
        os.startfile(self.filename)
student=StudentManager(r"E:\TEST\STUDENT.csv")
while True:
    print("\n--- STUDENT PROFILE ---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Count Student")
    print("6. Update Student")
    print("7. Open Student Profile in Excel") 
    print("8. Exit")
    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid number")
        continue
    if choice == 1:
        student.add_student()
    elif choice == 2:
        student.view_student()
    elif choice == 3:
        student.search_student()
    elif choice == 4:
        student.delete_student()
    elif choice == 5:
        student.count_student()
    elif choice==6:
        student.update_student()
    elif choice==7:
        student.open_student()
    elif choice == 8:
        print("Exiting...")
        break
    else:
        print("Invalid choice")               


# In[ ]:




