import sqlite3
connection=sqlite3.connect("student.db")
cursor=connection.cursor()
table_info="""
create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25),MARKS INT);"""
cursor.execute(table_info)
cursor.execute('''Insert into STUDENT values('Divya','Data science','A',90)''')
cursor.execute('''Insert into STUDENT values('Riya','Data science','A',80)''')
cursor.execute('''Insert into STUDENT values('Rohit','MLOPS','B',70)''')
cursor.execute('''Insert into STUDENT values('Dipesh','DEVOPS','B',78)''')
cursor.execute('''Insert into STUDENT values('Rupesh','Data science','C',40)''')
print("The inserted records are:")
data=cursor.execute("SELECT * FROM STUDENT")
for row in data:
    print(row)
connection.commit()
connection.close()