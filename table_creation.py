import mysql.connector
# Import the connection cursor object from the same library
from mysql.connector import cursor
import database_credentials

# Assuming database_credentials.py works correctly
host, user, password = database_credentials.DatabaseCredentials().get_credentials().values()

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host=host[0],
            user=user[0],
            password=password,
        )
        return connection
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None 
    
def close_database_connection(connection):
    if connection and connection.is_connected():
        connection.close()

def create_database_and_tables(connection):
    # The rest of your function logic remains the same.
    # We remove the redundant connection handling inside this function.
    if not connection:
        print("Database connection failed. Cannot create tables.")
        return

    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS ProjectDMSD")
    cursor.execute("USE ProjectDMSD")

    # [--- REST OF YOUR CREATE TABLE STATEMENTS ---]

    # CREATES LAB_MEMBER TABLE
    # Note: Your trigger definitions must be correct SQL for your MySQL version.
    # The current definitions use BEGIN/END blocks, which is good.
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS LAB_MEMBER (
        MID INT PRIMARY KEY, 
        NAME VARCHAR(255) NOT NULL, 
        JOINDATE DATE NOT NULL, 
        MTYPE VARCHAR(255) NOT NULL, 
        MENTOR INT, 
        FOREIGN KEY(MENTOR) REFERENCES LAB_MEMBER(MID) 
        ON DELETE SET NULL 
        ON UPDATE CASCADE, 
        CONSTRAINT MEMBERCHECK CHECK (MTYPE IN ('STUDENT','FACULTY','COLLABORATOR'))
    )""") 

    # CREATES LAB_MEMBER TRIGGER (You should ensure this runs correctly outside Python first)
    # The trigger definitions are dependent on the specific MySQL version and client.
    # I will keep the raw SQL as you provided it:
    cursor.execute("""
    CREATE TRIGGER IF NOT EXISTS check_mentor_role
    BEFORE INSERT ON LAB_MEMBER
    FOR EACH ROW
    BEGIN
        IF NEW.MTYPE = 'FACULTY' THEN
            IF NEW.MENTOR IS NOT NULL AND EXISTS (
                SELECT 1 FROM LAB_MEMBER WHERE MID = NEW.MENTOR AND MTYPE = 'STUDENT'
            ) THEN
                SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'A FACULTY member cannot be mentored by a STUDENT.';
            END IF;
        END IF;
    END
    """)

    # CREATES STUDENT TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS STUDENT(MID INT PRIMARY KEY, SID INT UNIQUE, LEVEL VARCHAR(255) NOT NULL, MAJOR VARCHAR(255) NOT NULL, FOREIGN KEY(MID) REFERENCES LAB_MEMBER(MID) ON DELETE CASCADE ON UPDATE CASCADE )")

    # CREATES COLLABORATOR TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS COLLABORATOR(MID INT PRIMARY KEY, AFFILIATION VARCHAR(255) NOT NULL, BIOGRAPHY TEXT, FOREIGN KEY(MID) REFERENCES LAB_MEMBER(MID) ON DELETE CASCADE ON UPDATE CASCADE)")

    # CREATES FACULTY TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS FACULTY(MID INT PRIMARY KEY, DEPARTMENT VARCHAR(255) NOT NULL, FOREIGN KEY(MID) REFERENCES LAB_MEMBER(MID) ON DELETE CASCADE ON UPDATE CASCADE )")

    # CREATES GRANT TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS GRANTS (GID INT PRIMARY KEY, SOURCE VARCHAR(255) NOT NULL, BUDGET INT NOT NULL, STARTDATE DATE NOT NULL, DURATION INT NOT NULL )")

    # CREATES PROJECT TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS PROJECT (PID INT PRIMARY KEY, TITLE VARCHAR(255) NOT NULL, SDATE DATE NOT NULL, EDATE DATE NOT NULL, EDURATION INT GENERATED ALWAYS AS (DATEDIFF(EDATE, SDATE)) VIRTUAL, LEADER INT, FOREIGN KEY(LEADER) REFERENCES FACULTY(MID) ON DELETE SET NULL ON UPDATE CASCADE)") 

    # CREATES WORKS TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS WORKS (PID INT, MID INT, ROLE VARCHAR(255) NOT NULL, HOURS INT NOT NULL, PRIMARY KEY (PID, MID), FOREIGN KEY(PID) REFERENCES PROJECT(PID) ON DELETE CASCADE ON UPDATE CASCADE, FOREIGN KEY(MID) REFERENCES LAB_MEMBER(MID) ON DELETE CASCADE ON UPDATE CASCADE)")

    # CREATES FUNDS TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS FUNDS (GID INT, PID INT, PRIMARY KEY (GID, PID), FOREIGN KEY(GID) REFERENCES GRANTS(GID) ON DELETE CASCADE ON UPDATE CASCADE, FOREIGN KEY(PID) REFERENCES PROJECT(PID) ON DELETE CASCADE ON UPDATE CASCADE)")

    # CREATES EQUIPMENT TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS EQUIPMENT (EID INT PRIMARY KEY, ETYPE VARCHAR(255) NOT NULL, ENAME VARCHAR(255) NOT NULL, STATUS VARCHAR(255) NOT NULL, PDATE DATE NOT NULL)")

    # CREATES USES TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS USES (MID INT, EID INT, SDATE DATE NOT NULL, EDATE DATE NOT NULL, PRIMARY KEY (MID, EID), FOREIGN KEY(MID) REFERENCES LAB_MEMBER(MID) ON DELETE CASCADE ON UPDATE CASCADE, FOREIGN KEY(EID) REFERENCES EQUIPMENT(EID) ON DELETE CASCADE ON UPDATE CASCADE)")

    # CREATES USES TRIGGER (check_usage_count_insert)
    cursor.execute("""
    CREATE TRIGGER IF NOT EXISTS check_usage_count_insert
    BEFORE INSERT ON USES
    FOR EACH ROW
    BEGIN
        IF (SELECT COUNT(MID) FROM USES WHERE EID = NEW.EID AND EDATE >= CURDATE() AND SDATE <= CURDATE()) + 1 > 3 THEN
             SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'An Equipment cannot be used by more than 3 members simultaneously.';
        END IF;
    END
    """)
    # Note: I modified the trigger condition to check for current active usage (SDATE <= CURDATE() AND EDATE >= CURDATE())
    # as simply counting all rows for an EID may not be correct if past uses are included.

    # CREATES USES TRIGGER (check_usage_count_update)
    cursor.execute("""
    CREATE TRIGGER IF NOT EXISTS check_usage_count_update
    BEFORE UPDATE ON USES
    FOR EACH ROW
    BEGIN
        IF (SELECT COUNT(MID) FROM USES WHERE EID = NEW.EID AND EDATE >= CURDATE() AND SDATE <= CURDATE()) > 3 THEN
             SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'An Equipment cannot be used by more than 3 members simultaneously.';
        END IF;
    END
    """)

    # CREATES PUBLICATION TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS PUBLICATION (PID INT PRIMARY KEY, TITLE VARCHAR(255) NOT NULL, VENUE VARCHAR(255) NOT NULL, DATE DATE NOT NULL, DOI VARCHAR(255))") 

    # CREATES PUBLISHES TABLE
    cursor.execute("CREATE TABLE IF NOT EXISTS PUBLISHES (MID INT, PID INT, SDATE DATE, EDATE DATE, PURPOSE TEXT, PRIMARY KEY(MID, PID), FOREIGN KEY (MID) REFERENCES LAB_MEMBER(MID) ON DELETE CASCADE ON UPDATE CASCADE, FOREIGN KEY(PID) REFERENCES PUBLICATION(PID) ON DELETE CASCADE ON UPDATE CASCADE)")

    cursor.close()
    
if __name__ == "__main__":
    db_connection = connect_to_database()
    if db_connection:
        create_database_and_tables(db_connection)
        db_connection.commit()
        close_database_connection(db_connection)
        print("Database structure created successfully (ProjectDMSD).")
    else:
        print("Could not connect to database. Check credentials.")