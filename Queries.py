from table_creation import connect_to_database
import datetime

def get_results_as_list_of_dicts(cursor):
    """Converts a cursor result set (list of tuples) into a list of dictionaries."""
    try:
        column_names = [i[0] for i in cursor.description]
    except TypeError:
        return []
    
    results = cursor.fetchall()
    
    list_of_dicts = []
    for row in results:
        row_dict = dict(zip(column_names, row))
        new_row = {}
        for key, value in row_dict.items():
            if isinstance(value, (datetime.date, datetime.datetime)):
                new_row[key] = value.strftime('%Y-%m-%d')
            else:
                new_row[key] = value
                
        list_of_dicts.append(new_row)
    
    return list_of_dicts



def insert_into_member(MID, NAME, JOINDATE, MTYPE, MENTOR, DEPT='NULL', AFFILIATION='NULL', BIOGRAPHY="", SID=0, LEVEL="PhD", MAJOR='NULL'):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("Use projectdmsd")
        cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
        # Insert into LAB_MEMBER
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
        cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Member {NAME} (MID {MID}) added successfully."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error adding member: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def insert_into_project(PID, TITLE, SDATE, EDATE, LEADER):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("Use projectdmsd")
        cursor.execute(f"INSERT INTO PROJECT (PID, TITLE, SDATE, EDATE, LEADER) values ({PID},'{TITLE}','{SDATE}','{EDATE}',{LEADER})")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Project '{TITLE}' (PID {PID}) added successfully."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error adding project: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def delete_from_lab_member(MID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("Use projectdmsd")
        cursor.execute(f"DELETE FROM LAB_MEMBER where MID = {MID}")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Member MID {MID} deleted successfully."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error deleting member: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def delete_from_project(PID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"DELETE FROM PROJECT where PID = {PID}")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Project PID {PID} deleted successfully."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error deleting project: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def update_lab_member(MID, Attribute, Value):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
        

        if Attribute.lower() == 'mentor' and Value ==0:
            cursor.execute(f"UPDATE LAB_MEMBER set {Attribute}=NULL where MID={MID}")
        elif Attribute.lower() in ['mid', 'mentor']:
            cursor.execute(f"UPDATE LAB_MEMBER set {Attribute}={Value} where MID={MID}")
        else:
            cursor.execute(f"UPDATE LAB_MEMBER set {Attribute}='{Value}' where MID={MID}")
            
        cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Member MID {MID} updated {Attribute} to '{Value}'."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error updating member: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def update_project(PID, Attribute, Value):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        
        if Attribute.lower() in ['title', 'sdate', 'edate']:
            cursor.execute(f"UPDATE PROJECT SET {Attribute}='{Value}' where PID = {PID}")
        else:
            cursor.execute(f"UPDATE PROJECT SET {Attribute}={Value} where PID = {PID}")
            
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Project PID {PID} updated {Attribute} to '{Value}'."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error updating project: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def display_status_project(PID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            SELECT PID, TITLE, SDATE, EDATE, LEADER, 
                   count(MID) AS Number_Of_Member_Working_On_Project 
            FROM Project NATURAL JOIN works 
            WHERE PID = {PID} 
            GROUP BY PID, TITLE, SDATE, EDATE, LEADER
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error displaying project status: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def show_members_who_have_worked_on_project_funded_by_a_given_grant(GID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            SELECT DISTINCT NAME 
            FROM ((LAB_MEMBER NATURAL JOIN WORKS) NATURAL JOIN FUNDS) 
            NATURAL JOIN GRANTS 
            WHERE GID = {GID}
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error showing members by grant: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def show_mentorship_relations_among_members_who_have_worked_on_the_same_projects():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            select M1.NAME as Mentor, M2.Name as Mentee, TITLE as Project_Name
                       from (LAB_MEMBER M1 JOIN LAB_MEMBER M2 on M1.MID = M2.MENTOR)
                       JOIN (WORKS JOIN PROJECT ON WORKS.PID = PROJECT.PID)
                       ON WORKS.MID=M2.MID 
                       WHERE WORKS.PID in (SELECT PID FROM WORKS WHERE WORKS.MID = M1.MID)
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error displaying Mentors: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

# --- EQUIPEMENT USAGE TRACKING ---

def add_equipment(EID, ETYPE, ENAME, STATUS, PDATE):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"INSERT INTO EQUIPMENT (EID, ETYPE, ENAME, STATUS, PDATE) VALUES ({EID},'{ETYPE}','{ENAME}','{STATUS}','{PDATE}')")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Equipment EID {EID} added."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error adding equipment: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def update_equipment(EID, Attribute, Value):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        
        if Attribute.lower() == 'eid':
            cursor.execute(f"UPDATE EQUIPMENT SET {Attribute} = {Value} where EID = {EID}")
        else:
            cursor.execute(f"UPDATE EQUIPMENT SET {Attribute} = '{Value}' where EID = {EID}")
            
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Equipment EID {EID} updated {Attribute}."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error updating equipment: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def delete_equipment(EID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"Delete from EQUIPMENT where EID = {EID}")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Equipment EID {EID} deleted."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error deleting equipment: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def add_uses(MID, EID, SDATE, EDATE):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"INSERT INTO USES (MID, EID, SDATE, EDATE) VALUES ({MID},{EID},'{SDATE}','{EDATE}')")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Use log added for MID {MID} on EID {EID}."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error adding use log: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def update_uses(EID, MID, Attribute, Value):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        
        if Attribute.upper() in ['SDATE', 'EDATE']:
            cursor.execute(f"UPDATE USES SET {Attribute} = '{Value}' where EID = {EID} AND MID = {MID}")
        else:
            cursor.execute(f"UPDATE USES SET {Attribute} = {Value} where EID = {EID} AND MID = {MID}")
            
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Use log (EID {EID}, MID {MID}) updated {Attribute}."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error updating use log: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def delete_uses(EID, MID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"Delete from USES where EID = {EID} AND MID = {MID}")
        connection.commit()
        cursor.close()
        return {"status": "success", "message": f"Use log (EID {EID}, MID {MID}) deleted."}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error deleting use log: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def show_equipment_status(EID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            SELECT equipment.eid, etype, ename, 
                   count(uses.mid) AS Number_Of_Member_Using_Equipment 
            FROM equipment LEFT JOIN uses ON equipment.EID = uses.EID 
            WHERE equipment.EID={EID} 
            GROUP BY equipment.eid, etype, ename
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error showing equipment status: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def show_member_project_on_equipment(EID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            SELECT NAME, Title
            FROM (LAB_MEMBER JOIN WORKS ON LAB_MEMBER.MID = WORKS.MID) 
            JOIN PROJECT ON WORKS.PID = Project.PID
            WHERE LAB_MEMBER.MID IN (SELECT MID FROM USES WHERE USES.EID = {EID})
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error showing members on equipment: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

# --- GRANT AND PUBLICATION REPORTING ---

def show_member_with_max_publications():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute("""
            SELECT NAME, COUNT(*)
FROM LAB_MEMBER
WHERE MID in (
SELECT MID
FROM PUBLISHES
GROUP BY MID
HAVING COUNT(*) = (SELECT COUNT(*) FROM PUBLISHES GROUP BY MID ORDER BY COUNT(*) DESC LIMIT 1)
)
        """)
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error finding member with max publications: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def show_avg_student_publications_per_major():
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute("""
            select student.major, f.cnt/count(student.mid) as avg_student_publications
from student left join (Select Major,count(*) as cnt from student join publishes on student.mid = publishes.mid group by Major) as f on student.major = f.major
group by student.major,f.cnt
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error calculating avg publications: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def show_number_of_projects_funded_by_grant_active_in_given_time(StartDate, EndDate):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            select count(*) as Number_of_Projects_Funded_By_Grant_Active_in_Given_Time
from funds
where PID in (Select PID from project where sdate > '{StartDate}' and EDATE < '{EndDate}'); 
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error finding active funded projects: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

def three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant(GID):
    try:
        connection = connect_to_database()
        cursor = connection.cursor()
        cursor.execute("USE projectdmsd")
        cursor.execute(f"""
            select name from lab_member
join
works 
on lab_member.mid=works.mid
where pid = (select pid from funds where gid = {GID})
order by hours desc limit 3;
        """)
        
        results = get_results_as_list_of_dicts(cursor)
        connection.commit()
        cursor.close()
        return {"status": "success", "data": results}
    except Exception as e:
        connection.rollback()
        return {"status": "error", "message": f"Database error finding top prolific members: {e}"}
    finally:
        if 'connection' in locals() and connection: connection.close()

if __name__ == "__main__":
    print("Queries Module Loaded. Functions return dictionaries now.")