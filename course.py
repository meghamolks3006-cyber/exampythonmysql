

import mysql.connector

class Course_enrollment:
    def __init__(self):
        try:
            self.con = mysql.connector.connect(
                host="localhost",
                user="root",
                password="megha",
                database="course_enrollment"
            )
            print(self.con)
        except:
            print("Database connection failed")

    def create(self, student_name, course_name, duration_months, enrollment_date, fee, status):
        try:
            cursor = self.con.cursor()
            query = "insert into enrollments(student_name,course_name,duration_months,enrollment_date,fee,status) values(%s,%s,%s,%s,%s,%s)"
            data = (student_name, course_name, duration_months, enrollment_date, fee, status)
            cursor.execute(query, data)
            self.con.commit()
            print("Enrollment added successfully")
        except:
            print("Failed to add enrollment")
        finally:
            cursor.close()

    def read(self):
        try:
            cursor = self.con.cursor()
            query = "select * from enrollments"
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("No enrollments available")
        except:
            print("Failed to read enrollments")
        finally:
            cursor.close()

    def retrieve(self, enrollment_id):
        try:
            cursor = self.con.cursor()
            query = "select * from enrollments where enrollment_id=%s"
            data = (enrollment_id,)
            cursor.execute(query, data)
            records = cursor.fetchone()
            if records:
                print(records)
            else:
                print("No enrollment found with ID", enrollment_id)
        except:
            print("Failed to retrieve enrollment")
        finally:
            cursor.close()

    def update(self, enrollment_id, status):
        try:
            cursor = self.con.cursor()
            query = "update enrollments set status=%s where enrollment_id=%s"
            data = (status, enrollment_id)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("Enrollment ID:", enrollment_id, "updated successfully")
            else:
                print("No enrollment found with id:", enrollment_id, "to update")
        except:
            print("Failed to update")
        finally:
            cursor.close()

    def delete(self, enrollment_id):
        try:
            cursor = self.con.cursor()
            query = "delete from enrollments where enrollment_id=%s"
            data = (enrollment_id,)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("Enrollment", enrollment_id, "deleted successfully")
            else:
                print("No enrollment found with id:", enrollment_id, "to delete")
        except:
            print("Failed to delete")
        finally:
            cursor.close()

    def summary(self):
        try:
            cursor = self.con.cursor()
            query = "select count(*),sum(fee),avg(duration_months) from enrollments"
            cursor.execute(query)
            records = cursor.fetchone()
            if records:
                print("Total enrollments:", records[0])
                print("Total fees:", records[1])
                print("Average duration:", records[2])
            else:
                print("No records found")
        except:
            print("Summary not available")
        finally:
            cursor.close()


e = Course_enrollment()

while(True):
    print("COURSE ENROLLMENT MANAGEMENT")
    print("1.Add Enrollment")
    print("2.View All Enrollments")
    print("3.Search Enrollment")
    print("4.Update Enrollment Status")
    print("5.Delete Enrollment")
    print("6.Enrollment Summary")
    print("7.Exit")

    ch = int(input("Enter your choice(1-7):"))

    if ch == 1:
        s = input("Enter student name:")
        c = input("Enter course name:")
        d = int(input("Enter duration in months:"))
        ed = input("Enter enrollment date (YYYY-MM-DD):")
        f = float(input("Enter fee:"))
        st = input("Enter status:")
        e.create(s, c, d, ed, f, st)

    elif ch == 2:
        e.read()

    elif ch == 3:
        i = int(input("Enter enrollment ID:"))
        e.retrieve(i)

    elif ch == 4:
        i = int(input("Enter enrollment ID:"))
        st = input("Enter new status:")
        e.update(i, st)

    elif ch == 5:
        i = int(input("Enter enrollment ID:"))
        e.delete(i)

    elif ch == 6:
        e.summary()

    elif ch == 7:
        exit()

    else:
        print("Invalid Input")


