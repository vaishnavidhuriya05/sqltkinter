from multiprocessing import connection
from tkinter import *
from tkinter import messagebox
import oracledb



conn = oracledb.connect(
    user="system",
    password="oracle",
    dsn="localhost:1521/XEPDB1"
)


def connect_db():
    try:
        connection=oracledb.connect(user="system",password="oracle",dsn="localhost:1521/XEPDB1")
        return connection
    except oracledb.DatabaseError as e:
        messagebox.showerror("Error",str(e))
        return None

def insert_data():
    conn=connect_db()
    if conn is None:
        return
    cursor=conn.cursor()

    try:
        #cursor.execute("INSERT INTO SCHOOL VALUES(:1,:2,:3,:4)",(int(txt,txtname.get(),int(txtage.get(),txtcourse.get()),int(txtage.get()),txtcourse.get(),txtemail.get()))))
        cursor.execute("INSERT INTO SCHOOL VALUES(:1,:2,:3,:4,:5)",(int(txtroll.get()),txtname.get(),int(txtage.get()),txtcourse.get(),txtemail.get()))
        conn.commit()
        messagebox.showinfo("Success","Data inserted")
    except oracledb.DatabaseError as e:
        print(e)

def fetch_data():
    conn=connect_db()
    if conn is None:
        return
    cursor=conn.cursor()
    result_text.delete("1.0",END)

    try:
        cursor.execute("SELECT * FROM SCHOOL")
        rows = cursor.fetchall()
        for row in rows:
            result_text.insert(END,f"{row}\n")

    except oracledb.DatabaseError as e:
        messagebox.showerror("Error",str(e))
    finally:
        cursor.close()
        conn.close()

def fetch_data_one():
    conn=connect_db()
    if conn is None:
        return
    cursor=conn.cursor()
    result_text.delete("1.0",END)


    try:
        cursor.execute("SELECT * FROM SCHOOL WHERE NAME='anita'")
        rows = cursor.fetchone()
        txtroll.delete("0",END)
        txtroll.insert(END,f"{rows[0]}\n")
        txtname.insert(END,f"{rows[1]}\n")
        txtcourse.insert(END,f"{rows[3]}\n")
        txtemail.insert(END,f"{rows[4]}\n")
        txtage.insert(END,f"{rows[2]}\n")
        for row in rows:
            result_text.insert(END,f"{row}\n")

    except oracledb.DatabaseError as e:
        messagebox.showerror("Error",str(e))
    finally:
        cursor.close()
        conn.close()

def clear_fields():
    txtroll.delete("0",END)
    txtname.delete("0",END)
    txtage.delete("0",END)
    txtcourse.delete("0",END)
    txtemail.delete("0",END)


def update_data():
    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE SCHOOL
            SET NAME = :1,
                AGE = :2,
                COURSE = :3,
                EMAIL = :4
            WHERE ROLL = :5
        """,
        (
            txtname.get(),
            txtage.get(),
            txtcourse.get(),
            txtemail.get(),
            txtroll.get()
        ))

        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Record updated successfully")
        else:
            messagebox.showwarning("Warning", "Roll Number not found")

    except oracledb.DatabaseError as e:
        messagebox.showerror("Error", str(e))

    finally:
        cursor.close()
        conn.close()


school = Tk()
school.geometry("600x600")
school.title("SCHOOL BOOK")
rolllb=Label(school,text="Roll No.")
rolllb.place(x=50,y=100)
txtroll=Entry(school)
txtroll.place(x=200,y=100)
namelb=Label(school,text="Name")
namelb.place(x=50,y=150)
txtname=Entry(school)
txtname.place(x=200,y=150)
agelb=Label(school,text="Age")
agelb.place(x=50,y=200)
txtage=Entry(school)
txtage.place(x=200,y=200)
courselb=Label(school,text="Course")
courselb.place(x=50,y=250)
txtcourse=Entry(school)
txtcourse.place(x=200,y=250)
emaillb=Label(school,text="Email")
emaillb.place(x=50,y=300)
txtemail=Entry(school)
txtemail.place(x=200,y=300)
insertbtn=Button(school,text='INSERT',command=insert_data)

insertbtn.place(x=50,y=350)
searchbtn=Button(school,text='SEARCH',command=fetch_data_one)
searchbtn.place(x=150,y=350)
deletebtn=Button(school,text='DELETE',command=clear_fields)
deletebtn.place(x=250,y=350)
updatebtn=Button(school,text='UPDATE',command=update_data)
updatebtn.place(x=350,y=350)
exitbtn=Button(school,text='EXIT')
exitbtn.place(x=450,y=350)
result_text=Text(school)
result_text.place(x=50,y=500)

school.mainloop()
