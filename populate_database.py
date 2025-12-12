from table_creation import create_database_and_tables, connect_to_database, close_database_connection

def populate_database_LAB_MEMBER(connection):
    cursor = connection.cursor()
    #POPULATES LAB_MEMBER TABLE
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM LAB_MEMBER')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("LAB_MEMBER table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0') 
    cursor.execute('''
INSERT INTO LAB_MEMBER (MID, NAME, JOINDATE, MTYPE, MENTOR)
VALUES 
(1, 'Jack Ryan', '2023-03-05', 'FACULTY', NULL),
(2, 'Ryan King', '2024-02-18', 'FACULTY', NULL),
(3, 'Marcus Brown', '2024-03-10', 'FACULTY', NULL), 


(4, 'Olivia West', '2022-09-30', 'FACULTY', 1),
(5, 'Chloe Davis', '2023-11-05', 'COLLABORATOR', 1),


(6, 'Grace Keller', '2024-05-15', 'FACULTY', 2),
(7, 'Quinn White', '2023-12-01', 'STUDENT', 2),


(8, 'Mia Stone', '2024-01-25', 'COLLABORATOR', 3),
(9, 'Uma Thurman', '2023-07-07', 'FACULTY', 3),


(10, 'Ivy Chen', '2024-07-20', 'STUDENT', 4),
(11, 'Tom Cruz', '2024-08-28', 'STUDENT', 4),


(12, 'Ethan Hunt', '2023-08-01', 'STUDENT', 5),
(13, 'Patrick Hill', '2024-06-12', 'COLLABORATOR', 5),


(14, 'Noah Black', '2023-10-08', 'STUDENT', 6),
(15, 'Victor Gray', '2024-09-09', 'COLLABORATOR', 6)

''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_STUDENT(connection):
    cursor = connection.cursor()
    #POPULATES STUDENT TABLE
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM STUDENT')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("STUDENT table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0') 
    cursor.execute('''
INSERT INTO STUDENT (MID, SID, LEVEL, MAJOR)
VALUES 
-- Quinn White (MID: 7)
(7, 1,'PhD', 'Physics'),

-- Ivy Chen (MID: 10)
(10, 2,'Masters', 'Biochemistry'),

-- Tom Cruz (MID: 11)
(11, 3,'Undergraduate', 'Computer Science'),

-- Ethan Hunt (MID: 12)
(12, 4,'PhD', 'Mathematics'),

-- Noah Black (MID: 14)
(14, 5,'Masters', 'Electrical Engineering')
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_COLLABORATOR(connection):
    cursor = connection.cursor()
    #POPULATES COLLABORATOR TABLE
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM COLLABORATOR')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("COLLABORATOR table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0') 
    cursor.execute('''
INSERT INTO COLLABORATOR (MID, AFFILIATION, BIOGRAPHY)
VALUES 
-- Chloe Davis (MID: 5)
(5, 'Tech Innovators Inc.', 'Specializes in computational modeling.'),

-- Mia Stone (MID: 8)
(8, 'Global Research Institute', 'Focuses on large-scale data analysis and visualization.'),

-- Patrick Hill (MID: 13)
(13, 'University of New Haven', 'Expert in materials science and nanotechnology.'),

-- Victor Gray (MID: 15)
(15, 'BioPharm R&D', 'Contributes expertise in genetic sequencing and analysis.')
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_faculty(connection):
    cursor = connection.cursor()
    #POPULATES FACULTY TABLE
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM FACULTY')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("FACULTY table already populated. Skipping population step.")
        cursor.close()
        return 
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO FACULTY (MID, DEPARTMENT)
VALUES 
-- Jack Ryan (MID: 1)
(1, 'Chemistry'),

-- Ryan King (MID: 2)
(2, 'Computer Science'),

-- Marcus Brown (MID: 3)
(3, 'Biology'),

-- Olivia West (MID: 4)
(4, 'Physics'),

-- Grace Keller (MID: 6)
(6, 'Engineering'),

-- Uma Thurman (MID: 9)
(9, 'Mathematics')
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()
    
def populate_database_project(connection):
    cursor = connection.cursor()
    #POPULATES PROJECT TABLE
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM PROJECT')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("PROJECT table already populated. Skipping population step.")
        cursor.close()
        return 
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute(''' 
INSERT INTO PROJECT (PID, TITLE, SDATE, EDATE, LEADER)
VALUES 
-- Original Projects (One per Faculty member)
(101, 'Advanced Catalysis Study', '2024-01-15', '2025-06-30', 1),    -- LEADER: Jack Ryan (1)
(102, 'Secure Network Modeling', '2023-11-01', '2025-05-01', 2),     -- LEADER: Ryan King (2)
(103, 'Bio-Luminescence Research', '2024-03-20', '2026-08-15', 3),    -- LEADER: Marcus Brown (3)
(104, 'Quantum Field Simulations', '2023-09-01', '2024-12-31', 4),    -- LEADER: Olivia West (4)
(105, 'Sustainable Material Design', '2024-07-01', '2026-01-31', 6),   -- LEADER: Grace Keller (6)
(106, 'Algebraic Topology Theory', '2023-10-10', '2025-10-10', 9),    -- LEADER: Uma Thurman (9)
(107, 'Novel Sensor Development', '2025-02-01', '2026-06-01', 1),      -- LEADER: Jack Ryan (1) - 2nd Project
(108, 'AI Traffic Optimization', '2024-11-15', '2026-03-15', 2),      -- LEADER: Ryan King (2) - 2nd Project
(109, 'Exoplanet Data Analysis', '2024-10-01', '2025-11-30', 4)      -- LEADER: Olivia West (4) - 2nd Project
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()
    
def populate_database_works(connection):
    cursor = connection.cursor()
    #POPULATES WORKS TABLE
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM WORKS')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("WORKS table already populated. Skipping population step.")
        cursor.close()
        return 
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO WORKS (PID, MID, ROLE, HOURS)
VALUES 
--
-- PROJECT 101: Advanced Catalysis Study (Leader: Jack Ryan, MID 1)
--
(101, 1, 'Principal Investigator', 15),     -- Faculty (Jack Ryan)
(101, 7, 'Research Assistant', 30),         -- Student (Quinn White)
(101, 14, 'Student Researcher', 25),        -- Student (Noah Black)
(101, 15, 'External Consultant', 10),       -- Collaborator (Victor Gray)

--
-- PROJECT 102: Secure Network Modeling (Leader: Ryan King, MID 2)
--
(102, 2, 'Principal Investigator', 18),     -- Faculty (Ryan King)
(102, 11, 'Junior Programmer', 35),         -- Student (Tom Cruz)
(102, 13, 'Security Analyst', 20),          -- Collaborator (Patrick Hill)
(102, 1, 'Senior Consultant', 5),           -- Faculty (Jack Ryan) - Member works on multiple projects

--
-- PROJECT 104: Quantum Field Simulations (Leader: Olivia West, MID 4)
--
(104, 4, 'Principal Investigator', 22),     -- Faculty (Olivia West)
(104, 12, 'Simulation Specialist', 40),     -- Student (Ethan Hunt)
(104, 8, 'Data Processing Lead', 15),       -- Collaborator (Mia Stone)
(104, 7, 'Data Entry', 10),                 -- Student (Quinn White) - Member works on multiple projects

--
-- PROJECT 107: Novel Sensor Development (Leader: Jack Ryan, MID 1)
--
(107, 1, 'Project Manager', 25),            -- Faculty (Jack Ryan) - Member works on multiple projects
(107, 10, 'Lab Technician', 30),            -- Student (Ivy Chen)
(107, 5, 'Materials Advisor', 12),          -- Collaborator (Chloe Davis)
(107, 4, 'Co-Investigator', 8),             -- Faculty (Olivia West)

--
-- PROJECT 108: AI Traffic Optimization (Leader: Ryan King, MID 2)
--
(108, 2, 'Senior Developer', 20),           -- Faculty (Ryan King) - Member works on multiple projects
(108, 11, 'Intern', 15),                    -- Student (Tom Cruz) - Member works on multiple projects
(108, 13, 'Algorithm Designer', 25),        -- Collaborator (Patrick Hill) - Member works on multiple projects

--
-- PROJECT 109: Exoplanet Data Analysis (Leader: Olivia West, MID 4)
--
(109, 4, 'Data Lead', 15),                  -- Faculty (Olivia West) - Member works on multiple projects
(109, 10, 'Analysis Support', 20),           -- Student (Ivy Chen) - Member works on multiple projects
(109, 3, 'Scientific Reviewer', 5)           -- Faculty (Marcus Brown)
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_grants(connection):
    cursor = connection.cursor()
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM GRANTS')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("GRANTS table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0') 
    cursor.execute('''
INSERT INTO GRANTS (GID, SOURCE, BUDGET, STARTDATE, DURATION)
VALUES 
-- Project 101: Advanced Catalysis Study
(1,'National Science Foundation', 150000, '2024-02-01', 36),
(2,'Petroleum Research Fund', 75000, '2024-03-01', 24),  -- Second grant for PID 101

-- Project 102: Secure Network Modeling
(3,'Defense Advanced Research', 300000, '2023-11-05', 48),

-- Project 103: Bio-Luminescence Research
(4,'Health and Human Services', 180000, '2024-04-01', 30),

-- Project 104: Quantum Field Simulations
(5,'Department of Energy', 250000, '2023-09-15', 18),
(6,'University Seed Funding', 50000, '2023-10-01', 12),  -- Second grant for PID 104

-- Project 105: Sustainable Material Design
(7,'Environmental Protection Agency', 220000, '2024-08-01', 42),

-- Project 106: Algebraic Topology Theory
(8,'National Endowment for Mathematics', 90000, '2023-10-15', 24),

-- Project 107: Novel Sensor Development
(9,'Industrial Partner XYZ', 120000, '2025-03-01', 36),

-- Project 108: AI Traffic Optimization
(10,'State DOT Grant', 175000, '2024-12-01', 30),

-- Project 109: Exoplanet Data Analysis
(11,'NASA Astrophysics', 400000, '2024-10-05', 60)
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_funds(connection):
    cursor = connection.cursor()
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM FUNDS')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("FUNDS table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO FUNDS (GID, PID)
VALUES 
(1, 101),
(2, 101),
(3, 102),
(4, 103),
(5, 104),
(6, 104),
(7, 105),
(8, 106),
(9, 107),
(10, 108),
(11, 109)
''') 
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()
    
def populate_database_equipment(connection):
    cursor = connection.cursor()
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM EQUIPMENT')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("Equipment table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO EQUIPMENT (EID, ETYPE, ENAME, STATUS, PDATE)
VALUES 
-- Imaging & Analysis Equipment
(1,'Microscope', 'Confocal Laser Scanning Microscope', 'Operational', '2022-05-20'),
(2,'Spectrometer', 'Mass Spectrometer - Orbitrap', 'Operational', '2023-01-15'),
(3,'Analyzer', 'Gas Chromatograph', 'In Maintenance', '2024-03-01'),

-- Computing & Data Equipment
(4,'Server', 'High-Performance Computing Cluster', 'Operational', '2021-11-01'),
(5,'Workstation', 'Data Analysis Workstation 1', 'Operational', '2024-06-10'),

-- Basic Lab Equipment
(6,'Centrifuge', 'High-Speed Refrigerated Centrifuge', 'Operational', '2023-09-01'),
(7,'Incubator', 'CO2 Incubator', 'Operational', '2024-01-20'),
(8,'Freezer', '-80°C Ultra-Low Freezer', 'Operational', '2023-04-05'),
(9,'Synthesizer', 'Peptide Synthesizer', 'Operational', '2024-07-25'),

-- General Equipment
(10,'Printer', '3D Bioprinter', 'Under Calibration', '2024-08-15')
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_uses(connection):
    cursor = connection.cursor()
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM USES')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("Uses table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO USES (MID, EID, SDATE, EDATE)
VALUES 
--
-- EQUIPMENT 1: Confocal Microscope (Used by 3 people - MAX)
--
(1, 1, '2025-01-01', '2025-03-31'),   -- Jack Ryan (Faculty) uses EID 1
(7, 1, '2025-02-15', '2025-05-15'),   -- Quinn White (Student) uses EID 1
(10, 1, '2025-03-01', '2025-06-30'),  -- Ivy Chen (Student) uses EID 1

--
-- EQUIPMENT 2: Mass Spectrometer (Used by 2 people)
--
(3, 2, '2024-12-01', '2025-04-30'),   -- Marcus Brown (Faculty) uses EID 2
(12, 2, '2025-04-01', '2025-07-31'),  -- Ethan Hunt (Student) uses EID 2

--
-- EQUIPMENT 4: HPC Cluster (Used by 3 people - MAX)
--
(2, 4, '2024-11-15', '2026-11-15'),   -- Ryan King (Faculty) uses EID 4
(4, 4, '2025-01-20', '2026-10-20'),   -- Olivia West (Faculty) uses EID 4
(11, 4, '2025-03-01', '2025-12-31'),  -- Tom Cruz (Student) uses EID 4

--
-- EQUIPMENT 5: Data Analysis Workstation 1 (Used by 1 person)
--
(11, 5, '2025-04-01', '2025-09-30'),  -- Tom Cruz (Student) uses EID 5 (Uses multiple equipment)

--
-- EQUIPMENT 6: Refrigerated Centrifuge (Used by 2 people)
--
(5, 6, '2024-10-01', '2025-05-30'),   -- Chloe Davis (Collaborator) uses EID 6
(10, 6, '2025-06-01', '2025-08-31')  -- Ivy Chen (Student) uses EID 6 (Uses multiple equipment)
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()
    
def populate_database_publication(connection):
    cursor= connection.cursor()
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM PUBLICATION')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("Publication table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO PUBLICATION (PID, TITLE, VENUE, DATE, DOI)
VALUES 
-- Publication 1 (Inferred PID: 1)
(1,'Novel Synthesis of High-Purity Catalysts', 'Journal of Chemical Systems', '2024-10-15', '10.1002/jcs.2024015'),

-- Publication 2 (Inferred PID: 2)
(2,'Zero-Knowledge Proofs in Network Verification', 'IEEE Transactions on Security', '2025-01-20', '10.1109/tsn.2025002'),

-- Publication 3 (Inferred PID: 3)
(3,'Modeling Bio-luminescence Pathways in Deep-Sea Species', 'Nature Biology', '2024-05-10', NULL), -- DOI is NULL (Optional)

-- Publication 4 (Inferred PID: 4)
(4,'Simulating Entanglement in Multiqubit Systems', 'Physical Review Letters', '2024-02-28', '10.1103/physrevlett.132.090501'),

-- Publication 5 (Inferred PID: 5)
(5,'Durability Testing of Bamboo-Fiber Composites', 'Materials Science Quarterly', '2025-03-05', NULL),

-- Publication 6 (Inferred PID: 6)
(6,'Analysis of Gravitational Wave Data Noise Reduction', 'Astrophysical Journal', '2024-07-01', '10.3847/apj/ac9c10'),

-- Publication 7 (Inferred PID: 7)
(7,'Security Analysis of Federated Learning Architectures', 'ACM Computing Surveys', '2025-04-12', '10.1145/3600000'),

-- Publication 8 (Inferred PID: 8)
(8,'Optimizing Traffic Flow with Real-Time Data and CNNs', 'Transportation Research Part C', '2024-11-25', '10.1016/j.trc.2024.11.005')
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def populate_database_publishes(connection):
    cursor = connection.cursor()
    cursor.execute('use projectdmsd')
    cursor.execute('SELECT COUNT(*) FROM PUBLISHES')
    result = cursor.fetchall()
    if result[0][0] > 0:
        print("Publishes table already populated. Skipping population step.")
        cursor.close()
        return
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0')
    cursor.execute('''
INSERT INTO PUBLISHES (MID, PID, SDATE, EDATE, PURPOSE)
VALUES 
--
-- PUBLICATION 1: Catalysts (4 Authors: 1 Faculty, 3 Students/Collaborators)
--
(1, 1, '2023-01-01', '2024-09-01', 'Primary Supervisor and final editor.'),
(7, 1, '2023-05-01', '2024-07-01', 'Lead experimentalist and data contributor.'),
(10, 1, '2023-08-01', '2024-08-01', 'Co-author on methodology section.'),
(15, 1, '2023-10-01', '2024-09-01', 'Provided external validation and material sourcing.'), -- Collaborator Victor Gray (15)

--
-- PUBLICATION 2: Zero-Knowledge Proofs (2 Authors: 1 Faculty, 1 Student)
--
(2, 2, '2024-03-01', '2025-01-01', 'Designed the network model.'),
(11, 2, '2024-05-01', '2025-01-01', 'Implemented and tested the proof protocols.'),

--
-- PUBLICATION 3: Bio-luminescence (3 Authors: 1 Faculty, 2 Students)
--
(3, 3, '2023-10-01', '2024-05-01', 'Project Lead and lead manuscript writer.'), -- Marcus Brown (3)
(12, 3, '2023-11-01', '2024-04-01', 'Managed bio-assay data and analysis.'), -- Ethan Hunt (12)
(14, 3, '2024-01-01', '2024-05-01', 'Contributed genetic sequencing data.'), -- Noah Black (14)

--
-- PUBLICATION 4: Quantum Field Simulations (1 Author: 1 Faculty)
--
(4, 4, '2023-09-01', '2024-02-01', 'Sole author and primary investigator.'), -- Olivia West (4)

--
-- PUBLICATION 5: Bamboo-Fiber Composites (1 Author: 1 Faculty)
--
(6, 5, '2024-01-01', '2025-02-01', 'Lead researcher on composite testing.'), -- Grace Keller (6)

--
-- PUBLICATION 6: Gravitational Wave Data (2 Authors: 1 Faculty, 1 Collaborator)
--
(9, 6, '2023-10-01', '2024-06-01', 'Developed noise reduction algorithms.'), -- Uma Thurman (9)
(8, 6, '2024-01-01', '2024-06-01', 'Processed and curated raw telescope data.'), -- Mia Stone (8)

--
-- PUBLICATION 7: Federated Learning (3 Authors: 2 Faculty, 1 Collaborator)
--
(2, 7, '2024-02-01', '2025-03-01', 'Conceptualized the security architecture.'), -- Ryan King (2)
(4, 7, '2024-05-01', '2025-02-01', 'Co-investigator on theoretical physics aspects.'), -- Olivia West (4)
(5, 7, '2024-01-01', '2025-01-01', 'Provided industry-specific case studies.'), -- Chloe Davis (5)

--
-- PUBLICATION 8: Traffic Flow Optimization (2 Authors: 1 Student, 1 Collaborator)
--
(11, 8, '2024-04-01', '2024-11-01', 'Lead programmer for the CNN model.'),
(13, 8, '2024-05-01', '2024-10-01', 'Responsible for traffic data acquisition and labeling.')
    
''')
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1')
    cursor.close()

def db_seed(connection):
    
    create_database_and_tables(connection)
    populate_database_LAB_MEMBER(connection)
    populate_database_STUDENT(connection)
    populate_database_COLLABORATOR(connection)
    populate_database_faculty(connection)
    populate_database_project(connection)
    populate_database_works(connection)
    populate_database_grants(connection)
    populate_database_funds(connection)
    populate_database_equipment(connection)
    populate_database_uses(connection)
    populate_database_publication(connection)
    populate_database_publishes(connection)

if __name__ == "__main__":
    connection = connect_to_database()
    db_seed(connection)
    connection.commit()
    close_database_connection(connection)