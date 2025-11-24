import re

def extract_info(sql_text):
    info = {}

    # Extract database name
    db_match = re.search(r'CREATE\s+DATABASE\s+([a-zA-Z_][a-zA-Z0-9_]*)', sql_text, re.IGNORECASE)
    info['database'] = db_match.group(1) if db_match else None

    # Extract table definitions
    tables = re.findall(
        r'CREATE\s+TABLE\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\((.*?)\);',
        sql_text,
        re.IGNORECASE | re.DOTALL
    )

    table_info = {}
    for table_name, columns_block in tables:
        columns = [
            col.strip()
            for col in columns_block.split(",")
        ]
        table_info[table_name] = columns
    info["tables"] = table_info

    # Extract INSERT records
    inserts = re.findall(
        r'INSERT\s+INTO\s+([a-zA-Z_][a-zA-Z0-9_]*)\s+VALUES\s*\((.*?)\);',
        sql_text,
        re.IGNORECASE | re.DOTALL
    )

    insert_info = {}
    for table, values in inserts:
        values_list = [v.strip().strip("'") for v in values.split(",")]
        insert_info.setdefault(table, []).append(values_list)
    info["inserts"] = insert_info

    # Extract stored procedures
    procedures = re.findall(
        r'CREATE\s+PROCEDURE\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\((.*?)\)\s*BEGIN(.*?)END;',
        sql_text,
        re.IGNORECASE | re.DOTALL
    )

    proc_info = []
    for name, params, body in procedures:
        proc_info.append({
            "name": name,
            "parameters": params.strip(),
            "body": body.strip()
        })

    info["stored_procedures"] = proc_info

    return info
