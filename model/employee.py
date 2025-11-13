"""Employee model."""


class Employee:
    """Employee entity class."""
    
    def __init__(self, employee_id, name, department, salary, age):
        """
        Initialize an Employee instance.
        
        Args:
            employee_id: The unique identifier for the employee
            name: The employee's name
            department: The employee's department
            salary: The employee's salary
            age: The employee's age
        """
        self.id = employee_id
        self.name = name
        self.department = department
        self.salary = salary
        self.age = age
    
    def to_dict(self):
        """
        Convert employee to dictionary.
        
        Returns:
            dict: Dictionary representation of the employee
        """
        return {
            'id': self.id,
            'name': self.name,
            'department': self.department,
            'salary': float(self.salary) if self.salary else None,
            'age': self.age
        }
    
    def __repr__(self):
        """Return string representation of employee."""
        return f"Employee(id={self.id}, name='{self.name}', department='{self.department}')"
