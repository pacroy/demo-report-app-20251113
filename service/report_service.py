"""Report generation service."""
from typing import Dict, List
from repository.employee_repository import EmployeeRepository
from service.openai_service import OpenAIService
import sqlite3


class ReportService:
    """Service class for generating reports."""
    
    def __init__(self, employee_repository: EmployeeRepository, openai_service: OpenAIService):
        """
        Initialize report service.
        
        Args:
            employee_repository: Employee repository instance
            openai_service: OpenAI service instance
        """
        self.employee_repository = employee_repository
        self.openai_service = openai_service
    
    def generate_report(self, user_question: str) -> Dict:
        """
        Generate report based on user's question.
        
        Args:
            user_question: Natural language question from user
            
        Returns:
            Dict: Report data containing SQL query, results, and status
        """
        try:
            # Generate SQL query using OpenAI
            sql_query = self.openai_service.generate_sql_query(user_question)
            
            # Execute query
            results = self.employee_repository.execute_query(sql_query)
            
            return {
                'success': True,
                'question': user_question,
                'sql_query': sql_query,
                'results': results,
                'row_count': len(results),
                'error': None
            }
            
        except sqlite3.Error as e:
            return {
                'success': False,
                'question': user_question,
                'sql_query': sql_query if 'sql_query' in locals() else None,
                'results': [],
                'row_count': 0,
                'error': f"Database error: {str(e)}"
            }
            
        except Exception as e:
            return {
                'success': False,
                'question': user_question,
                'sql_query': None,
                'results': [],
                'row_count': 0,
                'error': str(e)
            }
    
    def get_all_employees(self) -> List[Dict]:
        """
        Get all employees.
        
        Returns:
            List[Dict]: List of all employees as dictionaries
        """
        employees = self.employee_repository.get_all_employees()
        return [emp.to_dict() for emp in employees]
