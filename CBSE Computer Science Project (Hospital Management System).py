import mysql.connector
while True:
    print("""
            __________________________________________________________
           |                                                          |                                              
           |   Welcome To GEMS Hospital Database Management System !! |
           |__________________________________________________________|    """)
    passwd = input("            Enter the MySQL Password Please!!: ")

    mysql = mysql.connector.connect(host="localhost", user="root", password=passwd)
    mycursor = mysql.cursor()
    mycursor.execute("create database if not exists GEMS_hospitals")
    mycursor.execute("use GEMS_hospitals")
    mycursor.execute('''create table if not exists patient_detail(name varchar(30) primary key,
    sex varchar(15),age int,address varchar(50),contact varchar(15))''')
    mycursor.execute('''create table if not exists doctor_details(name varchar(30) primary key,
    specialisation varchar(40),age int,address varchar(30),contact varchar(15),fees int,monthly_salary int)''')
    mycursor.execute('''create table if not exists nurse_details(name varchar(30) primary key,age int,
    address varchar(30),contact varchar(15),monthly_salary int)''')
    mycursor.execute('''create table if not exists user_data(username varchar(30) primary key,
    password varchar(30) default'root')''')
    while True:
        print("""
            __________________________________________________________
           |                                                          |                                              
           |                         Home Page                        |
           |__________________________________________________________|  """)                                                           
        print("            1. Sign In\n            2. Registration")
        r = int(input("            Enter your Choice: "))
        if r == 2:
            print("""
            __________________________________________________________
           |                                                          |                                              
           |                     Registration Page                    |
           |__________________________________________________________| """)                                                   
            u = input("            Input your username!!: ")
            p = input("            Input the password (Password must be strong): ")
            mycursor.execute("insert into user_data values('{}','{}')".format(u,p))
            mysql.commit()
            print("""
            __________________________________________________________
           |                                                          |                                              
           |       Registration has been Succesfully Completed        |
           |__________________________________________________________| """)
            x = input("            Enter any key to continue:")
        elif r == 1:
            print("""
            __________________________________________________________
           |                                                          |                                              
           |                         Login Page                       |
           |__________________________________________________________| 
                                                        """)
            un = input("            Enter Username!!: ")
            ps = input("            Enter Password!!: ")

            mycursor.execute("select password from user_data where username='{}'".format(un))
            row = mycursor.fetchall()
            for i in row:
                a = list(i)
                if a[0] == str(ps):
                    while (True):
                        print("""
            __________________________________________________________
           |                                                          |                                              
           |                         Main Page                        |
           |__________________________________________________________| 
                                                        """)

                        print('''            1.Administration\n            2.Patient(Details)\n
                        3.Sign Out''')
                        a = int(input("            Enter your Choice: "))
                        if a == 1:
                            print("""
            __________________________________________________________
           |                                                          |                                              
           |                    Administrative Page                   |
           |__________________________________________________________| 
                                                        """)
                            print('''            1. Display the all records \n
                                2. Add a new member \n            3. Delete a member \n
                                4. Search a record \n            5. Make an exit\n ''')
                            b = int(input("            Enter your Choice: "))
                            if b == 1:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                      Display Details                     |
           |__________________________________________________________| 
                                                        """)
                                print('''            1. Doctors Details\n
                                      2. Nurse Details''')
                                c = int(input("            Enter your Choice: "))
                                if c == 1:
                                    mycursor.execute("select * from doctor_details")
                                    row = mycursor.fetchall()
                                    for i in row:
                                        b = 0
                                        v = list(i)
                                        k = ["NAME", "SPECIALISATION", "AGE", "ADDRESS", "CONTACT", "FEES", "MONTHLY_SALARY"]
                                        d = dict(zip(k, v))
                                        print('            ',d)
                                elif c == 2:
                                    mycursor.execute("select * from nurse_details")
                                    row = mycursor.fetchall()
                                    for i in row:
                                        v = list(i)
                                        k = ["NAME", "SPECIALISATION", "AGE", "ADDRESS", "CONTACT", "MONTHLY_SALARY"]
                                        d = dict(zip(k, v))
                                        print('            ',d)

                            elif b == 2:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                   New Staff Registration                 |
           |__________________________________________________________| 
                                                        """)
                                print("            1. Doctor Details\n            2. Nurse Details")
                                c = int(input("            Enter your Choice:"))
                                if c == 1:
                                    print("""
            __________________________________________________________
           |                                                          |                                              
           |                  Doctor Registration                     |
           |__________________________________________________________| 
                                                        """)
                                    name = input("            Enter the doctor's name: ")
                                    spe = input("            Enter the specilization: ")
                                    age = int(input("            Enter the age: "))
                                    add = input("            Enter the address: ")
                                    cont = int(input("            Enter Contact Details: "))
                                    fees = float(input("            Enter the fees: "))
                                    ms = float(input("            Enter Monthly Salary: "))
                                    mycursor.execute('''insert into doctor_details values
                                    ('{}','{}',{},'{}',{},{},{})'''.format(name,spe,age,add,cont,fees,ms))
                                    mysql.commit()
                                    print("            SUCCESSFULLY ADDED")
                                elif c == 2:
                                    print("""
            __________________________________________________________
           |                                                          |                                              
           |                     Nurse Registration                   |
           |__________________________________________________________| 
                                                        """)
                                    name = input("            Enter Nurse name: ")
                                    age = int(input("            Enter age: "))
                                    add = input("            Enter address: ")
                                    cont = int(input("            Enter Contact No: "))
                                    ms = float(input("            Enter Monthly Salary: "))
                                    mycursor.execute('''insert into nurse_details values
                                    ('{}',{},'{}',{},{})'''.format(name,age,add,cont,ms))
                                    mysql.commit()
                                    print("            SUCCESSFULLY ADDED")
                                
                            elif b == 3:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                        Remove Staff                      |
           |__________________________________________________________| 
                                                        """)
                                print("            1. Doctor Details\n            2. Nurse Details")
                                c = int(input("            Enter your Choice: "))
                                if c == 1:
                                    print("""
            __________________________________________________________
           |                                                          |                                              
           |                   Remove Doctor  Details                 |
           |__________________________________________________________| 
                                                        """)
                                    name = input("            Enter Doctor's Name: ")
                                    mycursor.execute("select * from doctor_details where name='{}'".format(name))
                                    row = mycursor.fetchall()
                                    print('            ',row)
                                    p = input("            Please confirm if the above selected data should be deleted (y/n):")
                                    if p == "y":
                                        mycursor.execute("delete from doctor_details where name='{}'".format(name))
                                        mysql.commit()
                                        print("            SUCCESSFULLY DELETED!!")
                                    else:
                                        print("            NOT DELETED")
                                elif c == 2:
                                    print("""
            __________________________________________________________
           |                                                          |                                              
           |                   Remove Nurse   Details                 |
           |__________________________________________________________| 
                                                        """)
                                    name = input("            Enter Nurse Name: ")
                                    mycursor.execute("select * from nurse_details where name='{}'".format(name))
                                    row = mycursor.fetchall()
                                    print('            ',row)
                                    p = input("            Please confirm if the above selected data should be deleted (y/n):")
                                    if p == "y":
                                        mycursor.execute("delete from nurse_details where name='{}'".format(name))
                                        mysql.commit()
                                        print("            SUCCESSFULLY DELETED!!")
                                    else:
                                        print("            NOT DELETED")
                            elif b == 4:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                      Search Records                      |
           |__________________________________________________________| 
                                                        """)
                                print("            1. Doctors Details\n            2. Nurse Details")
                                c = int(input("            Enter your Choice: "))
                                if c == 1:
                                    name=input("Enter the record to be searched: ")
                                    mycursor.execute("select * from doctor_details where name='{}'".format(name))
                                    v=mycursor.fetchall()
                                    k = ["NAME", "SPECIALISATION", "AGE",
                                         "ADDRESS", "CONTACT", "FEES", "MONTHLY_SALARY"]
                                    d = dict(zip(k, v))
                                    print('            ',d)
                                if c == 2:
                                    name=input("Enter the record to be searched")
                                    mycursor.execute("select * from nurse_details where name='{}'".format(name))
                                    v=mycursor.fetchall()
                                    k = ["NAME", "SPECIALISATION", "AGE", "ADDRESS",
                                         "CONTACT", "FEES", "MONTHLY_SALARY"]
                                    d = dict(zip(k, v))
                                    print('            ',d)
                            
                            elif b == 5:
                                break
                        elif a == 2:
                            print("""
            __________________________________________________________
           |                                                          |                                              
           |                       Patient Info                       |
           |__________________________________________________________| 
                                                        """)
                            print('''            1. Show Patients Info\n
                            2. Add New Patient\n            3. Search Patient Records\n
                            4. Delete Records \n 5. Discharge Summary\n 5. Exit''')
                            b = int(input("            Enter your Choice: "))
                            if b == 1:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                   Show Patient Details                   |
           |__________________________________________________________| 
                                                        """)
                                mycursor.execute("select * from patient_detail")
                                row = mycursor.fetchall()
                                for i in row:
                                    b = 0
                                    v = list(i)
                                    k = ["NAME", "SEX", "AGE", "ADDRESS", "CONTACT"]
                                    d = dict(zip(k, v))
                                    print('            ',d)
                            elif b == 2:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                        Add New Patient                   |
           |__________________________________________________________| 
                                                        """)
                                name = input("            Enter your name: ")
                                sex = input("            Enter the gender: ")
                                age = int(input("            Enter age: "))
                                address = input("            Enter address: ")
                                contact = int(input("            Contact Details: "))
                                mycursor.execute('''insert into patient_detail values
                                ('{}','{}',{},'{}',{})'''.format(name,sex,age,address,contact))
                                mysql.commit()
                                mycursor.execute("select * from patient_detail")
                                for i in mycursor:
                                    v = list(i)
                                    k = ['NAME', 'SEX', 'AGE', 'ADDRESS', 'CONTACT']
                                    print('            ',dict(zip(k, v)))
                                    print("""
            __________________________________________________________
           |                                                          |                                              
           |           Patient has been sucessfully added             |
           |__________________________________________________________| 
                                                        """)
                            if b == 3:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                       Search Records                     |
           |__________________________________________________________| 
                                                        """)
                                name=input("Enter the record to be searched: ")
                                mycursor.execute("select * from patient_detail where name='{}'".format(name))
                                v=mycursor.fetchall()
                                k = ["NAME", "SPECIALISATION", "AGE", "ADDRESS", "CONTACT", "FEES", "MONTHLY_SALARY"]
                                d = dict(zip(k, v))
                                print('            ',d)
                            if b == 4:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                      Delete Records                      |
           |__________________________________________________________| 
                                                        """)
                                name = input("            Enter Name: ")
                                mycursor.execute("select * from patient_detail where name='{}'".format(name))
                                row = mycursor.fetchall()
                                print('            ',row)
                                p = input('''            Please confirm if the above selected data
                                should be deleted (y/n):''')
                                if p == "y":
                                    mycursor.execute("delete from patient_detail where name='{}'".format(name))
                                    mysql.commit()
                                    print("            SUCCESSFULLY DELETED!!")
                                else:
                                    print("            NOT DELETED")

                            elif b == 5:
                                print("""
            __________________________________________________________
           |                                                          |                                              
           |                 Patient Discharge Summary                |
           |__________________________________________________________| 
                                                        """)
                                name = input("            Enter the Patient Name: ")
                                mycursor.execute("select * from patient_detail where name='{}'".format(name))
                                row = mycursor.fetchall()
                                print('            ',row)
                                bill = input("            Has he paid all the bills? (y/n):")
                                if bill == "y":
                                    mycursor.execute("select * from patient_detail where name='{}'".format(name))
                                    v=mycursor.fetchall()        
                                    mycursor.execute("delete from patient_detail where name='{}'".format(name))
                                    mysql.commit()
                                    print('Patient discharge summary\n')
                                    print('\tNAME:',v[0][0],'\n')
                                    print('\tSEX:',v[0][1],'\n')
                                    print('\tAGE:',v[0][2],'\n')
                                    print('\tADDRESS:',v[0][3],'\n')
                                    print('\tCONTACT:',v[0][4])
                                elif bill == "n":
                                    print('            For discharge to be complete all outstaning bills must be paid')
                            elif b == 4:
                                break
                        elif a == 3:
                            break
                else:
                    break
                