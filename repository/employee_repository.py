"""Database repository for employee operations."""
import sqlite3
from typing import List, Optional
from model.employee import Employee


class EmployeeRepository:
    """Repository class for employee database operations."""
    
    def __init__(self, db_path: str):
        """
        Initialize the repository with database path.
        
        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path
    
    def _get_connection(self):
        """
        Create a database connection.
        
        Returns:
            sqlite3.Connection: Database connection object
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def execute_query(self, sql_query: str) -> List[dict]:
        """
        Execute a SQL query and return results.
        
        Args:
            sql_query: SQL query string to execute
            
        Returns:
            List[dict]: List of query results as dictionaries
            
        Raises:
            sqlite3.Error: If there's an error executing the query
        """
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            cursor.execute(sql_query)
            
            # Get column names
            columns = [description[0] for description in cursor.description]
            
            # Fetch all results
            rows = cursor.fetchall()
            
            # Convert to list of dictionaries
            results = []
            for row in rows:
                results.append(dict(zip(columns, row)))
            
            conn.close()
            return results
            
        except sqlite3.Error as e:
            raise sqlite3.Error(f"Database error: {str(e)}")
    
    def get_all_employees(self) -> List[Employee]:
        """
        Retrieve all employees from the database.
        
        Returns:
            List[Employee]: List of all employees
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees")
        
        employees = []
        for row in cursor.fetchall():
            employee = Employee(
                employee_id=row['id'],
                name=row['name'],
                department=row['department'],
                salary=row['salary'],
                age=row['age']
            )
            employees.append(employee)
        
        conn.close()
        return employees
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """
        Retrieve a specific employee by ID.
        
        Args:
            employee_id: The employee's ID
            
        Returns:
            Optional[Employee]: The employee if found, None otherwise
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees WHERE id = ?", (employee_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Employee(
                employee_id=row['id'],
                name=row['name'],
                department=row['department'],
                salary=row['salary'],
                age=row['age']
            )
        return None
    
    def create_employee(self, name: str, department: str, salary: float, age: int) -> int:
        """
        Create a new employee.
        
        Args:
            name: Employee name
            department: Employee department
            salary: Employee salary
            age: Employee age
            
        Returns:
            int: ID of the newly created employee
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO employees (name, department, salary, age) VALUES (?, ?, ?, ?)",
            (name, department, salary, age)
        )
        employee_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return employee_id
