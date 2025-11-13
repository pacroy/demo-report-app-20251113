# Copilot Instructions for Web application with Python and [Flask 3.1.2](https://flask.palletsprojects.com/en/stable/)

This repository contains Web application with Python and Flask. When generating code, please follow these guidelines:
1. **Project Structure**: Adhere to the standard Python and Flask project structure. Place controllers in the `controller` package, services in the `service` package, repositories in the `repository` package, and entities in the `model` package.
2. **Dependency Management**: Use `pip` and `requirements.txt` for managing dependencies. Ensure that all required packages are listed with specific versions.
3. **Code Style**: Follow PEP 8 guidelines for Python code style. Use meaningful variable and function names, and maintain proper indentation.
4. **Configuration**: Use environment variables or a `config.py` file for configuration settings. Avoid hardcoding values in the code.
5. **Error Handling**: Implement global error handling using Flask's error handlers. Create custom error classes where necessary.
6. **Database Integration**: Use SQLite 3 for database integration, use sqlite3 module for database operations. Ensure proper connection handling and use parameterized queries to prevent SQL injection.
7. **Testing**: Write unit tests for controllers, services, and repositories using `unittest` or `pytest`. Ensure that tests cover various scenarios and edge cases.
8. **Documentation**: Include docstrings for all classes and functions. Provide a README.md file with setup instructions


By adhering to these additional guidelines, you will further enhance the maintainability and scalability of the Python Flask projects in this repository.

