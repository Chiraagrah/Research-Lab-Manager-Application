from populate_database import db_seed
from table_creation import connect_to_database
from Queries import *

if __name__=='__main__':
    print("Welcome To The Research Lab Manager Database")
    connection = connect_to_database()
    db_seed(connection)
    connection.commit()
    connection.close()

    while True:
        try:
            choice=int(input('''
What do you want to do ?
1) PROJECT AND MEMBER MANAGEMENT 
2) EQUIPEMENT USAGE TRACKING
3) GRANT AND PUBLICATION REPORTING
4) End
                             
Your Choice: '''))
            if choice == 1:
                choice2 = int(input('''
What do you want to do in Project and Member Management ?
1) Add, update, and remove members and projects.  
2) Display the status of a project.  
3) Show members who have worked on projects funded by a given grant.  
4) Show  mentorship  relations  among  members  who  have  worked  on  the  same  project                             

Your Choice: '''))
                if choice2 == 1:
                    choice3 = int(input('''What do you want to perform ?
1) Add
2) Update
3) Remove

Your Choice: '''))
                    if choice3 == 1:
                        tableinput = int(input(''' In Which table you want to add:
1) Project
2) Lab_Member
Your Choice: '''))
                        if tableinput==1:
                            PID = int(input("Enter the PID of the Project: "))
                            Title = input("Enter the Title of Project: ")
                            SDATE = input("Enter the Starting Date of Project in YYYY-MM-DD format: ")
                            EDATE = input("Enter the Ending Date of Project in YYYY-MM-DD format: ")
                            LEADER = int(input("Enter the MID of the Leader of Project: "))
                            insert_into_project(PID,Title,SDATE,EDATE,LEADER)
                        elif tableinput==2:
                            MID = int(input("Enter the MID of the Member: "))
                            NAME = input("Enter the Name of the Member: ")
                            JOINDATE = input("Enter the Joining Date of Member in YYYY-MM-DD format: ")
                            MTYPE = input("Enter the MemberType (STUDENT, COLLABORATOR, FACULTY): ")
                            MENTOR = int(input("Enter the MentorID of Member (0 if Null): "))
                            if MTYPE.lower()=='faculty':
                                DEPT=input("Enter the Department of Faculty: ")
                                insert_into_member(MID=MID,NAME=NAME,JOINDATE=JOINDATE,MTYPE=MTYPE, MENTOR=MENTOR,DEPT=DEPT)
                            elif MTYPE.lower()=='collaborator':
                                AFFILIATION=input("Enter the Affiliation of the Collaborator: ")
                                BIOGRAPHY = input("Enter the Biography of the Collaborator: ")
                                insert_into_member(MID=MID,NAME=NAME,JOINDATE=JOINDATE,MTYPE=MTYPE, MENTOR=MENTOR,AFFILIATION=AFFILIATION, BIOGRAPHY=BIOGRAPHY)
                            elif MTYPE.lower()=='student':
                                SID=int(input("Enter the SID of The Student: "))
                                LEVEL= input("Enter the LEVEL of Student (PHD, Masters, Undergraduate): ")
                                MAJOR = input("Enter the Major of The Student: ")
                                insert_into_member(MID=MID,NAME=NAME,JOINDATE=JOINDATE,MTYPE=MTYPE, MENTOR=MENTOR,SID=SID, LEVEL=LEVEL, MAJOR=MAJOR)
                            else:
                                print("Enter a valid Member Type")
                                continue
                        else:
                            print("Enter a Valid Input")
                            continue
                    elif choice3 == 2:
                        tableinput = int(input(''' In Which table you want to Update:
1) Project
2) Lab_Member 
                                               
Your Choice: '''))
                        if tableinput==1:
                            PID = int(input("Enter the PID of the element you want to UPDATE: "))
                            attribute = input("Enter the Attribute you want to update ( PID, TITLE, SDATE, EDATE, LEADER): ")
                            value = input(f"Enter the New value of {attribute}: ")
                            update_project(PID=PID,Attribute=attribute,Value=value)
                        elif tableinput==2:
                            MID = int(input("Enter the MID of the Member you want to UPDATE: "))
                            attribute = input("Enter the Attribute you want to update ( MID, NAME, JOINDATE, MTYPE, MENTOR): ")
                            value = input(f"Enter the New value of {attribute}: ")
                            update_lab_member(MID,attribute,value)
                        else:
                            print("Enter a Valid Input")
                            continue
                    elif choice3==3:
                        tableinput = int(input(''' In Which table you want to Update:
1) Project
2) Lab_Member 
                                            
Your Choice: '''))
                        if tableinput==1:
                            PID=int(input("Enter the PID of the Project You Want to Delete: "))
                            delete_from_project(PID)
                        elif tableinput==2:
                            MID = int(input("Enter the MID of the Member you want to Delete: "))
                            delete_from_lab_member(MID)
                        else:
                            print("Enter a valid Input")
                            continue
                elif choice2 == 2:
                    PID = int(input("Enter the PID of the Project whose status you want to see: "))
                    display_status_project(PID)
                elif choice2 == 3:
                    GID = int(input("Enter the GID of The Grant: "))
                    show_members_who_have_worked_on_project_funded_by_a_given_grant(GID)
                elif choice2 == 4:
                    show_mentorship_relations_among_members_who_have_worked_on_the_same_projects()
                else:
                    print("Enter a Valid Number")
                    continue
            elif choice == 2:
                choice2 = int(input('''Enter what do you want to do under Equipment Usage Tracking: 
1) add, update, and remove equipment and equipment usage.  
2) Show status of a piece of equipment 
3) Show members currently using a given piece of  equipment and the projects they are working on.

Your Choice: '''))
                if choice2==1:
                    choice3 = int(input('''Enter what action you want to perform:
1) Add
2) Update
3) Remove

Your Choice: '''))
                    if choice3==1:
                        tableinput = int(input('''Enter the table in which you want to add: 
1) Equipment
2) Use

Your Choice: '''))
                        if tableinput==1:
                            EID = int(input("Enter the EID of the Equipment: "))
                            ETYPE = input("Enter the Equipment Type: ")
                            ENAME = input("Enter the Equipment Name: ")
                            STATUS = input("Enter the Equipment current Status: ")
                            PDATE = input("Enter the Equipment Purchase Date in YYYY-MM-DD format: ")
                            add_equipment(EID,ETYPE,ENAME,STATUS,PDATE)
                        elif tableinput==2:
                            MID = int(input("Enter the MID of The Member: "))
                            EID = int(input("Enter the Equipment EID: "))
                            SDATE = input("Enter the Starting Date in YYYY-MM-DD format: ")
                            EDATE = input("Enter the Ending Date in YYYY-MM-DD format: ")
                            add_uses(MID,EID,SDATE,EDATE)

                    elif choice3==2:
                        tableinput = int(input('''Enter the table in which you want to Update: 
1) Equipment
2) Use

Your Choice: '''))
                        if tableinput==1:
                            EID = int(input("Enter the Equipment EID: "))
                            attribute = input("Enter the Attribute you want to Update (EID, ETYPE, ENAME, STATUS, PDATE): ")
                            value = input(f"Enter the new Value of {attribute}: ")
                            update_equipment(EID,attribute,value)
                        elif tableinput==2:
                            MID = int(input("Enter the MID of the Member: "))
                            EID = int(input("Enter the Equipment EID: "))
                            attribute = input("Enter the Attribute you want to Update( MID, EID, SDATE, EDATE ): ")
                            value = input(f"Enter the new Value of {attribute}: ")
                            update_uses(EID,MID,attribute,value)
                    elif choice3==3:
                        tableinput = int(input('''Enter the table in which you want to Delete: 
1) Equipment
2) Use

Your Choice: '''))
                        if tableinput==1:
                            eid=int(input("Enter the EID of equipment you want to delete: "))
                            delete_equipment(eid)
                        elif tableinput==2:
                            mid=int(input("Enter the MID of the Member: "))
                            eid= int(input("Enter the EID of the Equipment: "))
                            delete_uses(eid,mid)
                    else:
                        print("Enter a Valid Choice")
                        continue
    
                elif choice2==2:
                    EID= int(input("Enter the EID of the Equipment: "))
                    show_equipment_status(EID)
                elif choice2==3:
                    EID = int(input("Enter the EID of the Equipment: "))
                    show_member_project_on_equipment(EID)
                else:
                    print("Enter a valid Choice")
                    continue
            elif choice == 3 :
                choice2=int(input('''
What do you want to Do in Grant and Publication Reporting: 
1) Identify the name of the member(s) with the highest number of publications.  
2) Calculate the average number of student publications per major.  
3) Find the number of projects that were funded by a grant and were active during a given period of time.  
4) Find the three most prolific members who have worked on a project funded by a given grant.

                                  
Your Choice: '''))
                if choice2 == 1:
                    show_member_with_max_publications()
                elif choice2 == 2:
                    show_avg_student_publications_per_major()
                elif choice2 == 3:
                    SDATE = input("Enter the Start Date of the Duration in YYYY-MM-DD format: ")
                    EDATE = input("Enter the Etart Date of the Duration in YYYY-MM-DD format: ")
                    show_number_of_projects_funded_by_grant_active_in_given_time(SDATE,EDATE)
                elif choice2 == 4:
                    GID = int(input("Enter the GID of the Grant: "))
                    three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant(GID)
                else:
                    print("Enter a Valid Input")
                    continue
            elif choice == 4:
                print('-- THANKS FOR USING OUR SOFTWARE --')
                break
            else:
                print("Enter a Valid Choice")
                continue
        except:
            print("Try Again")