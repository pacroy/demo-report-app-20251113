"""Flask application entry point."""
from flask import Flask
from config import Config
from repository.employee_repository import EmployeeRepository
from service.openai_service import OpenAIService
from service.report_service import ReportService
from controller.report_controller import report_bp, init_report_controller
import os


def create_app(config_class=Config):
    """
    Application factory function.
    
    Args:
        config_class: Configuration class to use
        
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Validate configuration
    if not app.config['OPENAI_API_KEY']:
        raise ValueError("OPENAI_API_KEY must be set in environment variables or .env file")
    
    # Initialize repository
    employee_repository = EmployeeRepository(app.config['DATABASE_PATH'])
    
    # Initialize services
    openai_service = OpenAIService(
        api_key=app.config['OPENAI_API_KEY'],
        model=app.config['OPENAI_MODEL'],
        database_schema=app.config['DATABASE_SCHEMA']
    )
    
    report_service = ReportService(
        employee_repository=employee_repository,
        openai_service=openai_service
    )
    
    # Initialize controllers
    init_report_controller(report_service)
    
    # Register blueprints
    app.register_blueprint(report_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        """Handle 404 errors."""
        return {'error': 'Resource not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        return {'error': 'Internal server error'}, 500
    
    return app


if __name__ == '__main__':
    # Load environment variables from .env file if present
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    
    app = create_app()
    
    # Check if database exists
    if not os.path.exists(app.config['DATABASE_PATH']):
        print(f"\nWarning: Database file '{app.config['DATABASE_PATH']}' not found.")
        print("Please run 'python init_db.py' to create the database.\n")
    
    print("Starting Flask application...")
    print(f"Database: {app.config['DATABASE_PATH']}")
    print(f"OpenAI Model: {app.config['OPENAI_MODEL']}")
    print("\nAccess the application at: http://localhost:5000\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
