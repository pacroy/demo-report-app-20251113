"""Database initialization script."""
import sqlite3
import os


def create_database(db_path='test_db.db'):
    """
    Create and initialize the employee database with sample data.
    
    Args:
        db_path: Path to the database file
    """
    # Remove existing database if present
    if os.path.exists(db_path):
        print(f"Removing existing database: {db_path}")
        os.remove(db_path)
    
    # Create connection
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print(f"Creating database: {db_path}")
    
    # Create employees table
    cursor.execute("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary NUMERIC(10, 2) NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    
    print("Created table: employees")
    
    # Insert sample data
    sample_employees = [
        ('John Smith', 'IT', 75000.00, 32),
        ('Jane Doe', 'HR', 65000.00, 28),
        ('Bob Johnson', 'IT', 80000.00, 35),
        ('Alice Williams', 'Finance', 70000.00, 30),
        ('Charlie Brown', 'IT', 85000.00, 40),
        ('Diana Prince', 'Marketing', 68000.00, 29),
        ('Edward Norton', 'Finance', 72000.00, 33),
        ('Fiona Apple', 'HR', 63000.00, 27),
        ('George Lucas', 'IT', 90000.00, 45),
        ('Helen Hunt', 'Marketing', 71000.00, 31),
        ('Ian McKellen', 'Finance', 78000.00, 38),
        ('Julia Roberts', 'HR', 67000.00, 34),
        ('Kevin Spacey', 'IT', 82000.00, 36),
        ('Laura Palmer', 'Marketing', 69000.00, 26),
        ('Michael Scott', 'Sales', 95000.00, 42),
        ('Nancy Drew', 'Sales', 88000.00, 35),
        ('Oscar Wilde', 'Finance', 76000.00, 39),
        ('Patricia Hill', 'HR', 64000.00, 25),
        ('Quentin Blake', 'IT', 87000.00, 41),
        ('Rachel Green', 'Marketing', 70000.00, 30),
    ]
    
    cursor.executemany(
        "INSERT INTO employees (name, department, salary, age) VALUES (?, ?, ?, ?)",
        sample_employees
    )
    
    print(f"Inserted {len(sample_employees)} sample employees")
    
    # Commit and close
    conn.commit()
    
    # Verify data
    cursor.execute("SELECT COUNT(*) FROM employees")
    count = cursor.fetchone()[0]
    print(f"Total employees in database: {count}")
    
    # Display sample data
    print("\nSample data (first 5 employees):")
    cursor.execute("SELECT * FROM employees LIMIT 5")
    for row in cursor.fetchall():
        print(f"  ID: {row[0]}, Name: {row[1]}, Department: {row[2]}, Salary: ${row[3]:,.2f}, Age: {row[4]}")
    
    conn.close()
    print(f"\nDatabase initialization complete: {db_path}")


if __name__ == '__main__':
    create_database()
