"""Report controller for handling HTTP requests."""
from flask import Blueprint, render_template, request, jsonify
from service.report_service import ReportService


report_bp = Blueprint('report', __name__)


def init_report_controller(report_service: ReportService):
    """
    Initialize report controller with service dependency.
    
    Args:
        report_service: Report service instance
    """
    report_bp.report_service = report_service


@report_bp.route('/')
def index():
    """
    Render the main page.
    
    Returns:
        Rendered HTML template
    """
    return render_template('index.html')


@report_bp.route('/generate-report', methods=['POST'])
def generate_report():
    """
    Generate report based on user's question.
    
    Returns:
        JSON response with report data
    """
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                'success': False,
                'error': 'Question is required'
            }), 400
        
        question = data['question'].strip()
        
        if not question:
            return jsonify({
                'success': False,
                'error': 'Question cannot be empty'
            }), 400
        
        # Generate report
        report = report_bp.report_service.generate_report(question)
        
        if report['success']:
            return jsonify(report), 200
        else:
            return jsonify(report), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500


@report_bp.route('/employees', methods=['GET'])
def get_employees():
    """
    Get all employees.
    
    Returns:
        JSON response with list of employees
    """
    try:
        employees = report_bp.report_service.get_all_employees()
        return jsonify({
            'success': True,
            'employees': employees
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
