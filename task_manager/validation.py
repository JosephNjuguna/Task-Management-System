from datetime import datetime

def validate_task_title(title):
    if not title:
        return False
    else:
        return title
    
def validate_task_description(description):
    if not description:
        return False
    else:
        return description   
    
def validate_due_date(due_date):
    while True:
        try:
            parsed_date = datetime.strptime(due_date, "%Y-%m-%d").date()
            break
        except ValueError:
            print("Invalid format. Use YYYY-MM-DD (e.g., 2025-2-09).")
    return parsed_date;