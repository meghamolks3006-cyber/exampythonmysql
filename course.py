
import mysql.connector

class Course_enrollment:
    def __init__(self):
        try:
            self.con = mysql.connector.connect(   host="localhost",  user="root",  password="megha", database="course_enrollment" )
            print("Database connected successfully!")
        except Exception:
            print("Database connection failed")
            self.con = None

    def create(self, student_name, course_name, duration_months, enrollment_date, fee, status):
        if self.con is None:
            return
        try:
            cursor = self.con.cursor()
            if duration_months <= 0:
                print("Duration must be positive")
                return
            if fee < 0:
                print("Fee cannot be negative")
                return
            if status not in ("Active", "Completed", "Cancelled"):
                print("Invalid status")
                return
            query = "INSERT INTO enrollments (student_name, course_name, duration_months, enrollment_date, fee, status) VALUES (%s, %s, %s, %s, %s, %s)"
            data = (student_name, course_name, duration_months,  enrollment_date, fee, status)

            cursor.execute(query, data)
            self.con.commit()
            print("Enrollment added successfully!")

        except Exception:
            print("Failed to create enrollment record")
        finally:
            cursor.close()

    def read(self):
        if self.con is None:
            return
        try:
            cursor = self.con.cursor()
            query = """SELECT enrollment_id, student_name, course_name, duration_months, enrollment_date, fee, status
            FROM enrollments"""
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("No records found.")
        except Exception:
            print("Failed to read enrollments")
        finally:
            cursor.close()

    def retrieve(self, enrollment_id):
        if self.con is None:
            return
        try:
            cursor = self.con.cursor()
            query = """SELECT enrollment_id, student_name, course_name,duration_months, enrollment_date, fee, status
            FROM enrollments WHERE enrollment_id = %s"""
            cursor.execute(query, (enrollment_id,))
            record = cursor.fetchone()
            if record:
                print(record)
            else:
                print("No enrollment found with ID:", enrollment_id)
        except Exception:
            print("Failed to retrieve enrollment")
        finally:
            cursor.close()

    def update(self, enrollment_id, status, fee):
        if self.con is None:
            return
        try:
            cursor = self.con.cursor()

            if status not in ("Active", "Completed", "Cancelled"):
                print("Invalid status")
                return

            if fee < 0:
                print("Fee cannot be negative")
                return

            query = "UPDATE enrollments SET status = %s, fee = %s WHERE enrollment_id = %s"
            data = (status, fee, enrollment_id)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("Enrollment ID", enrollment_id,
                      "updated successfully!")
            else:
                print("No enrollment found with ID", enrollment_id,
                      "to update.")
        except Exception:
            print("Failed to update enrollment")
        finally:
            cursor.close()

    def delete(self, enrollment_id):
        if self.con is None:
            return
        try:
            cursor = self.con.cursor()
            query = "DELETE FROM enrollments WHERE enrollment_id = %s"
            cursor.execute(query, (enrollment_id,))
            self.con.commit()
            if cursor.rowcount > 0:
                print("Enrollment ID", enrollment_id,
                      "deleted successfully!")
            else:
                print("No enrollment found with ID", enrollment_id,
                      "to delete.")
        except Exception:
            print("Failed to delete enrollment")
        finally:
            cursor.close()


b = Course_enrollment()

while True:
    try:
        print("COURSE ENROLLMENT MANAGEMENT SYSTEM")
        print("1. Create Enrollment")
        print("2. Read All Enrollments")
        print("3. Retrieve Enrollment by ID")
        print("4. Update Enrollment")
        print("5. Delete Enrollment")
        print("6. Exit")
        ch = int(input("Enter choice (1-6): "))
        if ch == 1:
            student_name = input("Enter Student Name: ")
            course_name = input("Enter Course Name: ")
            duration_months = int(input("Enter Duration in Months: "))
            enrollment_date = input("Enter Enrollment Date (YYYY-MM-DD): ")
            fee = float(input("Enter Fee: "))
            status = input("Enter Status (Active/Completed/Cancelled): ")
            b.create(student_name, course_name, duration_months, enrollment_date, fee, status)
        elif ch == 2:
            b.read()
        elif ch == 3:
            enrollment_id = int(input("Enter Enrollment ID: "))
            b.retrieve(enrollment_id)
        elif ch == 4:
            enrollment_id = int(input("Enter Enrollment ID: "))
            status = input("Enter New Status: ")
            fee = float(input("Enter New Fee: "))

            b.update(enrollment_id, status, fee)
        elif ch == 5:
            enrollment_id = int(input("Enter Enrollment ID to delete: "))
            b.delete(enrollment_id)
        else:
            exit()




