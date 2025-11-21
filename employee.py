import sys

def get_employee_info(name, emp_id, department, salary):
    """
    Accepts employee details and returns a formatted string.
    """
    # formatting the string using f-strings for clarity
    return f"Employee: {name}, ID: {emp_id}, Dept: {department}, Salary: ${salary}"

if __name__ == "__main__":
    # Check if arguments are passed via command line (Jenkins/Automation)
    # Usage: python employee.py <Name> <ID> <Dept> <Salary>
    if len(sys.argv) == 5:
        n = sys.argv[1]
        i = sys.argv[2]
        d = sys.argv[3]
        s = sys.argv[4]
        print(get_employee_info(n, i, d, s))
    else:
        # Fallback for manual execution without arguments
        print("Running default test (No arguments provided):")
        print(get_employee_info("John Doe", 101, "Engineering", 75000))