"""Service for generating SQL queries using OpenAI."""
from openai import OpenAI
from typing import Optional


class OpenAIService:
    """Service class for interacting with OpenAI API."""
    
    def __init__(self, api_key: str, model: str, database_schema: str):
        """
        Initialize OpenAI service.
        
        Args:
            api_key: OpenAI API key
            model: Model name to use (e.g., 'gpt-3.5-turbo')
            database_schema: Database schema definition
        """
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.database_schema = database_schema
    
    def generate_sql_query(self, user_question: str) -> str:
        """
        Generate SQL query from user's natural language question.
        
        Args:
            user_question: Natural language question from user
            
        Returns:
            str: Generated SQL query
            
        Raises:
            Exception: If there's an error calling OpenAI API
        """
        prompt = self._create_prompt(user_question)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a SQL expert. Generate only the SQL query without any explanation or markdown formatting."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0,
                max_tokens=500
            )
            
            sql_query = response.choices[0].message.content.strip()
            
            # Remove markdown code blocks if present
            sql_query = sql_query.replace("```sql", "").replace("```", "").strip()
            
            return sql_query
            
        except Exception as e:
            raise Exception(f"Error generating SQL query: {str(e)}")
    
    def _create_prompt(self, user_question: str) -> str:
        """
        Create prompt template for OpenAI.
        
        Args:
            user_question: User's question
            
        Returns:
            str: Formatted prompt
        """
        prompt = f"""Here is the schema for a database:
{self.database_schema}

Given this schema, can you output a SQL query to answer the following question? 
Only output the SQL query and nothing else.

Question: {user_question}"""
        
        return prompt
