# Data Management System (Project Deliverable 3)

####  Chirag Sharma

## Phase III: Database Implementation and Application

## Development

#### Goals of Phase III

```
The primary objective of Phase III was to transition the project from the logical design
presented in Deliverable 2 into a complete, functional database system and client
application.
```
```
The key goals achieved in this phase were:
```
```
● Physical Schema Creation: Implementing the relational schema, including all
tables, keys, and advanced constraints (Triggers and Computed Columns), using
MySQL.
● Data Population: Populating the database with a robust set of sample data
designed to validate constraints and enable comprehensive testing of the
application's required queries.
● Application Development: Developing a working, menu-driven application
(Python/Flask backend and HTML/JavaScript frontend) that provides CRUD
capabilities and executes the required management reports.
```
#### 1. Database Instance Creation and Physical Implementation

The database instance, named ProjectDMSD, was implemented using the Python script
table_creation.py and the MySQL Database Management System.

A. Implementation of Advanced Constraints

To enforce complex business rules that extend beyond basic PRIMARY KEY and FOREIGN
KEY constraints, two sets of database Triggers were implemented directly into the physical
schema:


```
Trigger Name Table Business Rule
Enforced
```
```
Rationale
```
```
check_mentor_role LAB_MEMBER A FACULTY member
cannot be mentored by
a STUDENT.
```
```
This cross-subclass
constraint requires
querying the MTYPE of
the referenced
MENTOR within the
LAB_MEMBER table
before insertion, which
standard declarative
constraints cannot
perform.
```
check_usage_count
_insert/update

```
USES An EQUIPMENT item
cannot be used by more
than three members
simultaneously.
```
```
This rule necessitates
procedural logic to
check the count of
currently active users
(where $SDATE \le
CurrentDate \le
EDATE$) before
committing a new or
updated usage record.
```

#### 2. Data Population and Schema Validation

```
The database was populated via the script populate_database.py. This data was
designed to test every defined query and constraint.
```
```
A. Sample Data Rationale
● Constraint Testing: Data was structured to test boundary conditions. For instance,
Equipment EID 1 and EID 4 were each assigned exactly three simultaneous
users in the USES table, ensuring that any application attempting to add a fourth
user would correctly trigger the database constraint error.
● Role and Relationship Diversity: All member types (FACULTY, STUDENT,
COLLABORATOR) and their participation in complex relationships (WORKS,
PUBLISHES, MENTOR) were ensured to be represented.
```
```
B. SQL Command Files (Summary)
The following tables were populated: LAB_MEMBER (15 entries), STUDENT, FACULTY,
COLLABORATOR, PROJECT (9 entries), WORKS (18 entries), GRANTS, FUNDS,
EQUIPMENT (10 entries), USES (11 entries), PUBLICATION, and PUBLISHES.
```
#### 3. Development of the Menu-Driven Application System

A single-page, menu-driven application was built using a Python/Flask backend to host the API
and a HTML/JavaScript frontend to deliver the retro console interface.

```
A. Application Structure
```
```
Component Role Description
```
```
Backend (Flask) API & Data
Layer
```
```
Exposes database functions from Queries.py as REST API
endpoints (/api/crud/ and /api/query/). Handles database
connections, transaction management, and exception
forwarding.
```
```
Frontend
(HTML/JS)
```
```
User
Interface
(Menu)
```
```
Provides the required console interface, handles menu
navigation, dynamically generates input forms, and
displays query results in structured tables.
```

```
B. Application Menu Breakdown
```
The system successfully implements all required tasks via a tiered menu structure:

```
Menu Path Core
Functionality
```
```
Example Query (Implemented)
```
```
1) Project and
Member
Management
```
```
CRUD on
members/
projects; basic
reports.
```
```
Show Mentorship Relations Among Members who have Worked
on the Same Project
(show_mentorship_relations_among_members_who_have_work
ed_on_the_same_projects)
```
```
2) Equipment
Usage
Tracking
```
```
CRUD on
equipment/usag
e; usage
reports.
```
```
Show Members Currently using a Given Piece of Equipment &
the Projects they are Working on
(show_member_project_on_equipment)
```
```
3) Grant and
Publication
Reporting
```
```
Complex
Aggregation
and analytical
reports.
```
```
Find the Three Most Prolific Members who have Worked on a
Project Funded by a given Grant
(three_most_prolific_members_who_have_worked_on_a_project
_funded_by_grant)
```

#### 4. Challenges Encountered and Rationale

The primary challenges involved transitioning the advanced logical design constraints into
verifiable implementation.

```
Challenge Rationale Solution and Implementation
```
```
Enforcing
Cross-Subclass
Constraints
(Student
$\not\to$
Faculty Mentor)
```
```
Standard SQL FKs
only check existence,
not related attributes
(like MTYPE) in the
parent table.
```
```
Database Trigger (check_mentor_role): The
constraint was implemented via a MySQL
BEFORE INSERT trigger on LAB_MEMBER. The
trigger queries the mentor's role and, if the rule is
violated, uses SIGNAL SQLSTATE '45000' to block
the operation, which is then caught by the Flask
backend.
```
```
Handling
Concurrent
Usage Limits
(Max 3
Equipment
Users)
```
```
This is a
time-dependent
concurrency rule that
requires complex
conditional counting.
```
```
Database Triggers
(check_usage_count_insert/update): Implemented
using BEFORE INSERT and BEFORE UPDATE
triggers on the USES table. The trigger condition
specifically checks: COUNT(MID) WHERE EID =
NEW.EID AND EDATE >= CURDATE() AND
SDATE <= CURDATE().
```
```
Atomic
Multi-Table
Inserts
```
```
Inserting a new
STUDENT requires
inserting into
LAB_MEMBER first,
then obtaining the
MID (Primary Key) to
insert into the
STUDENT subclass
table, all within a safe
transaction.
```
```
Python Transaction Management: All complex
CRUD operations in Queries.py use explicit
transaction management (connection.commit() or
connection.rollback()) to ensure that if any of the
cascaded INSERT statements fail, the entire
operation is safely rolled back, maintaining data
integrity.
```

## Appendix: Implementation Code Summary

The complete project includes:

```
● database_credentials.py: Stores connection parameters securely.
● table_creation.py: Defines database connection logic and all CREATE TABLE and
CREATE TRIGGER statements.
● populate_database.py: Contains SQL statements and Python functions to populate all
tables with sample data.
● Queries.py: Contains all Python functions required for CRUD and reporting, executing
SQL commands via the database connector.
● main_application.py: The Flask application serving the API and initialization.
● templates/index.html: The fully functional menu-driven frontend interface.
```

### Screenshots of Application


**a) Landing Page**
<img width="1111" height="850" alt="Screenshot 2025-12-12 172240" src="https://github.com/user-attachments/assets/8c3ab315-1a51-4218-b10f-fd4471315bec" />


**b) Project And Member Management**
<img width="1118" height="841" alt="Screenshot 2025-12-12 172402" src="https://github.com/user-attachments/assets/4dfdaefc-434c-4584-893e-0ddff9b574f3" />


**c) Query Execution**
<img width="871" height="857" alt="Screenshot 2025-12-12 172540" src="https://github.com/user-attachments/assets/86ec77e4-c09e-445d-8d0f-46049a6243a8" />


**d) Forms to Insert Update / Remove Data**
<img width="878" height="934" alt="Screenshot 2025-12-12 172614" src="https://github.com/user-attachments/assets/79e256f5-0e1f-45f8-971e-7c04236f1e14" />


**e) Grant Reporting Page Query Execution:**
<img width="870" height="869" alt="Screenshot 2025-12-12 172753" src="https://github.com/user-attachments/assets/7e683400-9d22-4cad-9bc3-366ad9fd7664" />


**f) Equipment Reporting Query Execution:**
<img width="888" height="621" alt="Screenshot 2025-12-12 172853" src="https://github.com/user-attachments/assets/7a0e2c3f-de07-411c-9bca-784819a5a811" />


**g) Ending The Application:**
<img width="895" height="677" alt="Screenshot 2025-12-12 172936" src="https://github.com/user-attachments/assets/21478aca-7f3f-451a-ac57-f82648fa00b0" />



