# PROJECT AND MEMBER MANAGEMENT  
# • Add, update, and remove members and projects.  
# • Display the status of a project.  ??
# • Show members who have worked on projects funded by a given grant.  
# • Show  mentorship  relations  among  members  who  have  worked  on  the  same project.

from table_creation import *
from tabulate import tabulate

def read_member():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("Use projectdmsd")
        cursor.execute("Select * from lab_member")
        results  = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        print('---lab_member table ---')
        print(tabulate(results, headers=column_names, tablefmt="grid"))
        print()
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while Reading Member Table: {e}")
        connection.rollback()
    finally:
        if connection:
            connection.close()

def read_project():
    try:
        connection= connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute("SELECT * FROM PROJECT")
        results = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        print("---Project Table---")
        print(tabulate(results,headers=column_names, tablefmt='grid'))
        print()
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while Reading Project Table: {e}")
        connection.rollback()
    finally:
        if connection:
            connection.close()

def insert_into_member(MID,NAME,JOINDATE,MTYPE,MENTOR,DEPT='NULL',AFFILIATION='NULL',BIOGRAPHY="",SID=0,LEVEL="PhD",MAJOR='NULL'):
    try:
        connection= connect_to_database()
        cursor=connection.cursor()
        cursor.execute("Use projectdmsd")
        if MENTOR==0:
            cursor.execute(f"INSERT INTO LAB_MEMBER (MID, NAME, JOINDATE, MTYPE, MENTOR) values ({MID},'{NAME}','{JOINDATE}','{MTYPE}',NULL)")
        else:
            cursor.execute(f"INSERT INTO LAB_MEMBER values ({MID},'{NAME}','{JOINDATE}','{MTYPE}',{MENTOR})")
        if MTYPE.lower()=='student':
            cursor.execute(f"INSERT INTO STUDENT (MID, SID, LEVEL, MAJOR) values ({MID},{SID},'{LEVEL}','{MAJOR}')")
        elif MTYPE.lower()=='faculty':
            cursor.execute(f"INSERT INTO FACULTY (MID, DEPARTMENT) VALUES ({MID},'{DEPT}')")
        elif MTYPE.lower()=='collaborator':
            cursor.execute(f"INSERT INTO COLLABORATOR (MID, AFFILIATION, BIOGRAPHY) VALUES ({MID},'{AFFILIATION}','{BIOGRAPHY}')")
        print(f"A {MTYPE} has been inserted successfully.")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while Inserting into Lab_Member Table: {e}")
        connection.rollback()
    finally:
        if connection:
            connection.close()

def insert_into_project(PID,TITLE,SDATE,EDATE,LEADER):
    try:
        connection=connect_to_database()
        cursor=connection.cursor()
        cursor.execute("Use projectdmsd")
        cursor.execute(f"INSERT INTO PROJECT (PID, TITLE, SDATE, EDATE, LEADER) values ({PID},'{TITLE}','{SDATE}','{EDATE}',{LEADER})")
        print("A project has been inserted successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while inserting in the Project Table: {e}")
        connection.rollback()
    finally:
        if connection:
            connection.close()

def delete_from_lab_member(MID):
    try:
        connection=connect_to_database()
        cursor=connection.cursor()
        cursor.execute("Use projectdmsd")
        cursor.execute(f"DELETE FROM LAB_MEMBER where MID = {MID}")
        print(f"A lab_member with MID={MID} has been deleted successfully.")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while deleting from Lab_Member Table: {e}")
        connection.rollback()
    finally:
        if connection:
            connection.close()
def delete_from_project(PID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"DELETE FROM PROJECT where PID = {PID}")
        print(f"A project with PID={PID} has been deleted successfully.")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occured while deleting from Project Table: {e}")
    finally:
        if connection:
            connection.close()

def update_lab_member(MID,Attribute,Value):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
        if Attribute.lower()=='mid' or Attribute.lower()=='mentor':
            cursor.execute(f"UPDATE LAB_MEMBER set {Attribute}={Value} where MID={MID}")
        else:
            cursor.execute(f"UPDATE LAB_MEMBER set {Attribute}='{Value}' where MID={MID}")
        cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
        print(f"Lab_Member({MID})'s {Attribute} has been updated to {Value} successfully.")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while updating the Lab_Member Table: {e}")
    finally:
        if connection:
            connection.close()

def update_project(PID, Attribute,Value):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        if Attribute.lower() == 'title' or Attribute.lower() == 'sdate' or Attribute.lower == 'edate':
            cursor.execute(f"UPDATE PROJECT SET {Attribute}='{Value}' where PID = {PID}")
        else:    
            cursor.execute(f"UPDATE PROJECT SET {Attribute}={Value} where PID = {PID}")
        print(f"Project({PID})'s {Attribute} has been updated to {Value} successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while updating the Project Table: {e}")
    finally:
        if connection:
            connection.close()

def display_status_project(PID):
    try:
        connection=connect_to_database()
        cursor=connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"select PID, TITLE, SDATE, EDATE, LEADER, count(MID) as Number_Of_Member_Working_On_Project from Project Natural Join works where PID = {PID} group by PID,TITLE,SDATE,EDATE,LEADER")
        results = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        print("---Project Table---")
        print(tabulate(results,headers=column_names, tablefmt='grid'))
        print()
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while displaying project status: {e}")
    finally:
        if connection:
            connection.close()


#  Show members who have worked on projects funded by a given grant
def show_members_who_have_worked_on_project_funded_by_a_given_grant(GID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"Select NAME from ((LAB_MEMBER NATURAL JOIN WORKS) NATURAL JOIN FUNDS) NATURAL JOIN GRANTS where GID = {GID}")
        results= cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        print('---lab_member table ---')
        print(tabulate(results, headers=column_names, tablefmt="grid"))
        print()
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while showing members who have worked on projects funded by a given grant: {e}")
    finally:
        if connection:
            connection.close()

#  Show  mentorship  relations  among  members  who  have  worked  on  the  same project.
def show_mentorship_relations_among_members_who_have_worked_on_the_same_projects():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f'''select M1.NAME as Mentor, M2.Name as Mentee, TITLE as Project_Name
                       from (LAB_MEMBER M1 JOIN LAB_MEMBER M2 on M1.MID = M2.MENTOR)
                       JOIN (WORKS JOIN PROJECT ON WORKS.PID = PROJECT.PID)
                       ON WORKS.MID=M2.MID
                       WHERE WORKS.PID in (SELECT PID FROM WORKS WHERE WORKS.MID = M1.MID)
                       ''')
        results= cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        print('---MENTOR MENTEE RELATIONSHIP ---')
        print(tabulate(results, headers=column_names, tablefmt="grid"))
        print()
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while displaying the Mentors: {e}")
    finally:
        if connection:
            connection.close()

# EQUIPEMENT USAGE TRACKING  
# • Query, add, update, and remove equipment and equipment usage.  
# • Show status of a piece of equipment 
def add_equipment(EID,ETYPE,ENAME,STATUS,PDATE):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"INSERT INTO EQUIPMENT (EID, ETYPE, ENAME, STATUS, PDATE) VALUES ({EID},'{ETYPE}','{ENAME}','{STATUS}','{PDATE}')")
        print(f"Equipment {EID} added successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while adding an Equipment: {e}")
    finally:
        if connection:
            connection.close()
def update_equipment(EID,Attribute, Value):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        if Attribute.lower() == 'eid':
            cursor.execute(f"UPDATE EQUIPMENT SET {Attribute} = {Value} where EID = {EID}")
        else:
            cursor.execute(f"UPDATE EQUIPMENT SET {Attribute} = '{Value}' where EID = {EID}")
        print(f"Equipment{EID}'s {Attribute} has been updated to {Value} successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while updating the equipment table: {e}")
    finally:
        if connection:
            connection.close()
def delete_equipment(EID):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"Delete from EQUIPMENT where EID = {EID}")
        print(f"Equipment{EID} DELETED successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while deleting from equipment table: {e}")
    finally:
        if connection:
            connection.close()

def delete_uses(EID,MID):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"Delete from USES where EID = {EID} AND MID = {MID}")
        print("Uses Record DELETED successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while deleting from uses table: {e}")
    finally:
        if connection:
            connection.close()

def update_uses(EID,MID,Attribute, Value):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        if Attribute.upper() == 'SDATE' or Attribute.upper() == 'EDATE':
            cursor.execute(f"UPDATE USES SET {Attribute} = '{Value}' where EID = {EID} AND MID = {MID}")
        else:
            cursor.execute(f"UPDATE USES SET {Attribute} = {Value} where EID = {EID} AND MID = {MID}")
        print("Uses Record UPDATED successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexcpected error occurred while updating the uses table: {e}")
    finally:
        if connection:
            connection.close()

def add_uses(MID,EID,SDATE,EDATE):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"INSERT INTO USES (MID, EID, SDATE, EDATE) VALUES ({MID},{EID},'{SDATE}','{EDATE}')")
        print("Record ADDED in USES successfully")
        connection.commit()
    except Exception as e:
        print(f"An unexcpected error occurred while adding in uses table: {e}")
    finally:
        if connection:
            connection.close()

#  Show status of a piece of equipment 
def show_equipment_status(EID):
    try:
        connection = connect_to_database()
        cursor= connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"select equipment.eid, etype, ename, count(mid) as Number_Of_Member_Using_Equipment from equipment left join uses on equipment.EID = uses.EID where equipment.EID={EID} group by equipment.eid, etype, ename")
        results= cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        print('--- EQUIPMENT STATUS ---')
        print(tabulate(results, headers=column_names, tablefmt="grid"))
        print()
        connection.commit()
    except Exception as e:
        print(f"An unexcpected error occurred while showing equipment status: {e}")
    finally:
        if connection:
            connection.close()

# Show members currently using a given piece of equipment and the projects they are working on
def show_member_project_on_equipment(EID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f'''
SELECT NAME, Title
from (LAB_MEMBER JOIN WORKS ON LAB_MEMBER.MID = WORKS.MID) JOIN PROJECT ON WORKS.PID = Project.PID
where LAB_MEMBER.MID in (SELECT MID FROM USES where USES.EID = {EID})
''')
        results = cursor.fetchall()
        column = [description[0] for description in cursor.description]
        print(f"-- Details of Members Using Equipment {EID} --")
        print(tabulate(results,headers=column,tablefmt='grid'))
        connection.commit()
    except Exception as e:
        print(f"An unexcpected error occurred while showing members currently using a given piece of equipment and the projects they are working on: {e}")
    finally:
        if connection:
            connection.close()

# GRANT AND PUBLICATION REPORTING.  
# • Identify the name of the member(s) with the highest number of publications.  

def show_member_with_max_publications():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute('''
SELECT NAME
FROM LAB_MEMBER
WHERE MID in (
SELECT MID
FROM PUBLISHES
GROUP BY MID
HAVING COUNT(*) = (SELECT COUNT(*) FROM PUBLISHES GROUP BY MID ORDER BY COUNT(*) DESC LIMIT 1)
)
''')
        results = cursor.fetchall()
        columns = (description[0] for description in cursor.description)
        print("-- LAB MEMBER WITH HIGHEST PUBLICATION --")
        print(tabulate(results, headers=columns,tablefmt='grid'))
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while Identifying the name of the member(s) with the highest number of publications: {e}")
    finally:
        if connection:
            connection.close()

# • Calculate the average number of student publications per major.  
def show_avg_student_publications_per_major():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute('''
select student.major, f.cnt/count(student.mid)
from student left join (Select Major,count(*) as cnt from student join publishes on student.mid = publishes.mid group by Major) as f on student.major = f.major
group by student.major,f.cnt;
)
''')
        results = cursor.fetchall()
        columns = (description[0] for description in cursor.description)
        print("-- Average Number of Student Publications per Major --")
        print(tabulate(results, headers=columns,tablefmt='grid'))
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while calculating the average number of student publications per major: {e}")
    finally:
        if connection:
            connection.close()



# • Find the number of projects that were funded by a grant and were active during a given period of time.

def show_number_of_projects_funded_by_grant_active_in_given_time(StartDate,EndDate):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f'''
select count(*)
from funds
where PID in (Select PID from project where sdate > '{StartDate}' and EDATE < '{EndDate}'); 
''')
        results = cursor.fetchall()
        columns = (description[0] for description in cursor.description)
        print("-- Number of Projects that were Funded by a Grant and were active during a given period of time --")
        print(tabulate(results, headers=columns,tablefmt='grid'))
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while finding the number of projects that were funded by a grant and were active during a given period of time.: {e}")
    finally:
        if connection:
            connection.close()
  
# • Find the three most prolific members who have worked on a project funded by a given grant.
def three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant(GID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f'''
select name from lab_member
join
works 
on lab_member.mid=works.mid
where pid = (select pid from funds where gid = {GID})
order by hours desc limit 3;
''')
        results = cursor.fetchall()
        columns = (description[0] for description in cursor.description)
        print("-- Three most prolific members who have worked on a project funded by a given grant --")
        print(tabulate(results, headers=columns,tablefmt='grid'))
        connection.commit()
    except Exception as e:
        print(f"An unexpected error occurred while finding the three most prolific members who have worked on a project funded by a given grant.: {e}")
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    print("Hello World!!")
