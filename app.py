from flask import Flask, request, jsonify, render_template
import json
import sys


try:
    from table_creation import connect_to_database, create_database_and_tables 
    from populate_database import db_seed
    # Importing all functions from Queries
    from Queries import (
        insert_into_member, insert_into_project, update_lab_member, update_project, 
        delete_from_lab_member, delete_from_project, display_status_project, 
        show_members_who_have_worked_on_project_funded_by_a_given_grant, 
        show_mentorship_relations_among_members_who_have_worked_on_the_same_projects,
        
        add_equipment, update_equipment, delete_equipment, add_uses, update_uses, delete_uses,
        show_equipment_status, show_member_project_on_equipment,
        
        show_member_with_max_publications, show_avg_student_publications_per_major, 
        show_number_of_projects_funded_by_grant_active_in_given_time,
        three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant
    )
except ImportError as e:
    print(f"Error importing necessary local modules: {e}")
    print("Ensure all Python files are in the directory.")
    sys.exit(1)

app = Flask(__name__, static_url_path='/static')


def setup_database_and_seed():
    """Initializes and seeds the database once."""
    try:
        connection = connect_to_database()
        if connection is None:
            raise Exception("Failed to establish initial database connection.")
        
        #  Create Tables (Using function from table_creation.py)
        create_database_and_tables(connection)
        
        #  Seed Data
        db_seed(connection)
        
        connection.commit()
        connection.close()
        print("--- Database initialized and seeded successfully. Ready for requests. ---")
        return True
    except Exception as e:
        print(f"--- CRITICAL ERROR during database initialization: {e} ---")
        if 'connection' in locals() and connection:
            connection.rollback()
            connection.close()
        return False
    
# ---  Serve the HTML Page ---
@app.route('/')
def index():
    return render_template('index.html')


# ---  API ENDPOINTS ---

def handle_crud_api_call(func, data):
    try:
        func_name = func.__name__
        
        if func_name == 'add_uses':
            response = func( 
                MID=data.get('mid'),
                EID=data.get('eid'),
                SDATE=data.get('sdate'),
                EDATE=data.get('edate')
            )
        
        elif func_name in ['update_uses']:
            response = func(MID=data.get('mid'), EID=data.get('eid'),  
                            Attribute=data.get('attribute'), Value=data.get('value'))
        
        elif func_name in ['delete_uses']:
            response = func(MID=data.get('mid'), EID=data.get('eid'))

        elif func_name in ['insert_into_member']:
            response = func(MID=data.get('mid'), NAME=data.get('name'), JOINDATE=data.get('joindate'), 
                            MTYPE=data.get('mtype'), MENTOR=data.get('mentor'),
                            DEPT=data.get('dept'), AFFILIATION=data.get('affiliation'), 
                            BIOGRAPHY=data.get('biography'), SID=data.get('sid'), 
                            LEVEL=data.get('level'), MAJOR=data.get('major'))

        elif func_name in ['insert_into_project']:
             response = func(PID=data.get('pid'), TITLE=data.get('title'), 
                             SDATE=data.get('sdate'), EDATE=data.get('edate'), 
                             LEADER=data.get('leader'))

        if func_name in ['update_lab_member', 'update_project', 'update_equipment']:
            if 'mid' in data: 
                pk_arg = {'MID': data.get('mid')}
            elif 'pid' in data: 
                pk_arg = {'PID': data.get('pid')}
            elif 'eid' in data: 
                pk_arg = {'EID': data.get('eid')}
            else:
                raise ValueError("Missing primary key (MID, PID, or EID) for update.")

            kwargs = {
                'Attribute': data.get('attribute'),
                'Value': data.get('value')
            }
            response = func(**pk_arg, **kwargs)
            
        elif func_name in ['delete_from_lab_member', 'show_member_with_max_publications']:
            response = func(MID=data.get('mid')) if data.get('mid') is not None else func()
            
        elif func_name in ['delete_from_project', 'display_status_project']:
            response = func(PID=data.get('pid')) if data.get('pid') is not None else func()
            
        elif func_name in [ 'delete_equipment', 'show_equipment_status', 'show_member_project_on_equipment']:
            if 'eid' not in data:
                raise ValueError("Missing required key 'eid' for equipment operation.")
            response = func(EID=data.get('eid'))

        elif func_name in ['add_equipment']:
            response = func(EID=data.get('eid'), ETYPE=data.get('etype'), ENAME = data.get('ename'), STATUS = data.get('status'), PDATE = data.get('pdate'))
        
        
        elif func_name == 'show_number_of_projects_funded_by_grant_active_in_given_time':
            response = func(StartDate=data.get('sdate'), EndDate=data.get('edate'))
             
        elif func_name in ['show_members_who_have_worked_on_project_funded_by_a_given_grant', 
                           'three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant']:
             response = func(GID=data.get('gid'))
        
        elif func_name in ['show_mentorship_relations_among_members_who_have_worked_on_the_same_projects', 'show_avg_student_publications_per_major','show_member_with_max_publications']:
            response = func()
             
        if response.get('status') == 'success':
            return jsonify(response)
        else:
            return jsonify(response), 500 
            
    except Exception as e:
        return jsonify({"status": "error", "message": f"Internal Server Error processing {func_name}: {str(e)}"}), 500



# Endpoint for all CRUD operations

@app.route('/api/crud/<action_name>', methods=['POST'])
def crud_endpoint(action_name):
    data = request.get_json(silent=True) or {}
    func_map = {
        'insert_into_member': insert_into_member, 'insert_into_project': insert_into_project,
        'update_lab_member': update_lab_member, 'update_project': update_project,
        'delete_from_lab_member': delete_from_lab_member, 'delete_from_project': delete_from_project,
        'add_equipment': add_equipment, 'update_equipment': update_equipment, 'delete_equipment': delete_equipment,
        'add_uses': add_uses, 'update_uses': update_uses, 'delete_uses': delete_uses,
    }
    if action_name in func_map:
        return handle_crud_api_call(func_map[action_name], data)
    else:
        return jsonify({"status": "error", "message": f"Unknown action: {action_name}"}), 400


@app.route('/api/query/<query_name>', methods=['POST']) 
def query_endpoint(query_name):
    data = request.get_json(silent=True) or {}
    query_map = {
        'display_status_project': display_status_project,
        'show_members_who_have_worked_on_project_funded_by_a_given_grant': show_members_who_have_worked_on_project_funded_by_a_given_grant,
        'show_mentorship_relations_among_members_who_have_worked_on_the_same_projects': show_mentorship_relations_among_members_who_have_worked_on_the_same_projects,
        'show_equipment_status': show_equipment_status,
        'show_member_project_on_equipment': show_member_project_on_equipment,
        'show_member_with_max_publications': show_member_with_max_publications,
        'show_avg_student_publications_per_major': show_avg_student_publications_per_major,
        'show_number_of_projects_funded_by_grant_active_in_given_time': show_number_of_projects_funded_by_grant_active_in_given_time,
        'three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant': three_most_prolific_members_who_have_worked_on_a_project_funded_by_grant,
    }
    if query_name in query_map:
        return handle_crud_api_call(query_map[query_name], data)
    else:
        return jsonify({"status": "error", "message": f"Unknown query: {query_name}"}), 400


# --- Run the App ---
if __name__ == '__main__':
    
    if setup_database_and_seed():
        app.run(host='0.0.0.0', port=5000, debug=True)
    else:
        print("\nFATAL ERROR: Server not started due to database initialization failure.")
        sys.exit(1)