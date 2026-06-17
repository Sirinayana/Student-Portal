import mysql.connector
import os
import base64
import traceback
# #connecting databse 
def connectdb():
    conn=None
    cursor=None
    try:
        conn=mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="your_password",
            database="student_portal"
        )
        return conn
    except mysql.connector.Error  as e:
        print("database connection  error",e)
        return None
#register student
def register_student():
    name=input("enter the name ").strip()
    email=input("enter the email").strip()
    course=input("enter the course").strip()
    image=input("enter the profile image").strip()
    if not name or not email or not course:
        print("fileds cannot be empty")
        return 
    if not os.path.exists(image):
        print("image filed not found")
        return
    try:
        with open(image, "rb") as file:
            image_data = file.read()
        encoded_image = base64.b64encode(image_data).decode('utf-8')
        conn = connectdb()
        if conn is None:
            return
        cursor = conn.cursor()
        query = """
        INSERT INTO student(name,email,course,encoded_image)
        VALUES(%s,%s,%s,%s)
        """
        values = (name, email, course, encoded_image)
        cursor.execute(query, values)
        conn.commit()
        print("Student registered successfully")
    except mysql.connector.IntegrityError:
        print("Email already exists")
    except mysql.connector.Error as e:
        print("Error:", e)
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
#view student details 
def view_students():
    try:
        conn=connectdb()
        if conn is None:
            return 
        cursor=conn.cursor()
        cursor.execute("""select student_id,name,email,course from student""")
        records = cursor.fetchall()
        if not records:
            print("No students found")
            return
        print("\n------ student------")
        for row in records:
            print(f"""
                  id={row[0]}
                  nmae={row[1]}
                  emial={row[2]}
                  course={row[3]}""")

    except Exception:
        traceback.print_exc()
    finally :
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
#search student 
def search_student():
    try:
        student_id=int(input("enter student id "))
        conn=connectdb()
        if conn is None:
            return 
        cursor=conn.cursor()
        query="""select name,email,course from student
        where student_id=%s"""
        cursor.execute(query, (student_id,))
        student=cursor.fetchone()
        if student:
            print("\nStudent Found")
            print(f"Name:",student[0])
            print(f"Email:",student[1])
            print(f"course:",student[2])
        else:
            print("student not found")
    except ValueError as e:
        print(e)

    except Exception:
        traceback.print_exc()
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()

#restore profile student
def restore_picture():
    try:
        student_id = int(input("Enter Student ID: "))

        conn = connectdb()

        if conn is None:
            return

        cursor = conn.cursor()

        query = """
        SELECT encoded_image
        FROM student
        WHERE student_id=%s
        """

        cursor.execute(query, (student_id,))

        result = cursor.fetchone()

        if result is None:
            print("Student not found")
            return
        image_data = base64.b64decode(result[0])
        outputfile = f"restored_student_{student_id}.jpg"

        with open(outputfile, "wb") as file:
            file.write(image_data)

        print("Image restored successfully")

    

    except Exception:
        traceback.print_exc()
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
# Update Student 
def update_student():
    try:
        student_id = int(input("Enter Student ID: "))

        name = input("Enter New Name: ").strip()
        email = input("Enter New Email: ").strip()
        course = input("Enter New Course: ").strip()

        conn = connectdb()

        if conn is None:
            return

        cursor = conn.cursor()

        # Check if student exists
        cursor.execute(
            "SELECT * FROM student WHERE student_id=%s",
            (student_id,)
        )

        record = cursor.fetchone()

        if record is None:
            print("Student ID Not Found")
            return

        query = """
        UPDATE student
        SET name=%s, email=%s, course=%s
        WHERE student_id=%s
        """

        print("Updating Student ID:", student_id)
        cursor.execute(
            query,
            (name, email, course, student_id)
        )

        print("Rows Affected:", cursor.rowcount)

        conn.commit()

        print("Rows Affected:", cursor.rowcount)

        if cursor.rowcount > 0:
            print("Student Updated Successfully")
        else:
            print("No Changes Made")

    except ValueError:
        print("Invalid Student ID")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    except Exception as e:
        print("Error:", e)

    finally:
        if  conn and conn.is_connected():
            cursor.close()
            conn.close()
# Delete Student
def delete_student():
    conn = None
    cursor = None
    try:
        student_id = int(input("Enter Student ID: "))

        conn = connectdb()

        if conn is None:
            return

        cursor = conn.cursor()

        # Check if student exists
        cursor.execute(
            "SELECT * FROM student WHERE student_id=%s",
            (student_id,)
        )
        record = cursor.fetchone()
        if record is None:
            print("Student ID Not Found")
            return
        query="""delete from student where student_id=%s"""
        cursor.execute(query, (student_id,))
        conn.commit()
        if cursor.rowcount > 0:
            print("Student Deleted Successfully")
        else:
            print("Delete Failed")

    except ValueError:
        print("Invalid Student ID")

    except mysql.connector.Error as e:
        print("Database Error:", e)

    except Exception as e:
        print("Error:", e)

    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()
while True:
    print("""---- student Registration Portal------
          1.register_student
          2.view_students
          3.search_student
          4.restore_picture
          5.update
          6.delete
          7.Exit""")
    choice=input("enter choice:")
    if choice=="1":
        register_student()
    elif choice=="2":
        view_students()
    elif choice=="3":
        search_student()
    elif choice=="4":
        restore_picture()
    elif choice=="5":
        update_student()
    elif choice=="6":
        delete_student()
    elif choice=="7":
        print("Thank You")
        break
    else:
        print("Invalid choice")