"""Configuration settings for the Flask application."""
import os


class Config:
    """Base configuration class."""
    
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DATABASE_PATH = os.environ.get('DATABASE_PATH') or 'test_db.db'
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    OPENAI_MODEL = os.environ.get('OPENAI_MODEL') or 'gpt-3.5-turbo'
    
    # Database schema for prompt template
    DATABASE_SCHEMA = """create table employees (
  id bigint primary key generated always as identity,
  name text,
  department text,
  salary numeric(10, 2),
  age int
);"""
