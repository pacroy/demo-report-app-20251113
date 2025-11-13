// Main application JavaScript
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('reportForm');
    const questionInput = document.getElementById('questionInput');
    const generateBtn = document.getElementById('generateBtn');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const errorSection = document.getElementById('errorSection');
    const errorMessage = document.getElementById('errorMessage');
    const resultSection = document.getElementById('resultSection');
    const sqlQuery = document.getElementById('sqlQuery');
    const rowCount = document.getElementById('rowCount');
    const resultsTable = document.getElementById('resultsTable');

    // Form submission handler
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const question = questionInput.value.trim();
        
        if (!question) {
            showError('Please enter a question');
            return;
        }

        // Reset UI
        hideError();
        hideResults();
        showLoading();
        generateBtn.disabled = true;

        try {
            // Call API to generate report
            const response = await fetch('/generate-report', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question: question })
            });

            const data = await response.json();

            if (data.success) {
                displayResults(data);
            } else {
                showError(data.error || 'Failed to generate report');
            }

        } catch (error) {
            showError('Network error: ' + error.message);
        } finally {
            hideLoading();
            generateBtn.disabled = false;
        }
    });

    // Show loading indicator
    function showLoading() {
        loadingIndicator.style.display = 'block';
    }

    // Hide loading indicator
    function hideLoading() {
        loadingIndicator.style.display = 'none';
    }

    // Show error message
    function showError(message) {
        errorMessage.textContent = message;
        errorSection.style.display = 'block';
    }

    // Hide error message
    function hideError() {
        errorSection.style.display = 'none';
    }

    // Hide results section
    function hideResults() {
        resultSection.style.display = 'none';
    }

    // Display query results
    function displayResults(data) {
        // Display SQL query
        sqlQuery.textContent = data.sql_query;

        // Display row count
        rowCount.textContent = `(${data.row_count} row${data.row_count !== 1 ? 's' : ''})`;

        // Display results table
        if (data.results && data.results.length > 0) {
            const table = createTable(data.results);
            resultsTable.innerHTML = '';
            resultsTable.appendChild(table);
        } else {
            resultsTable.innerHTML = '<div class="no-results">No results found</div>';
        }

        // Show results section
        resultSection.style.display = 'block';

        // Scroll to results
        resultSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // Create HTML table from results
    function createTable(results) {
        const table = document.createElement('table');
        
        // Create header
        const thead = document.createElement('thead');
        const headerRow = document.createElement('tr');
        
        const columns = Object.keys(results[0]);
        columns.forEach(column => {
            const th = document.createElement('th');
            th.textContent = column;
            headerRow.appendChild(th);
        });
        
        thead.appendChild(headerRow);
        table.appendChild(thead);

        // Create body
        const tbody = document.createElement('tbody');
        
        results.forEach(row => {
            const tr = document.createElement('tr');
            
            columns.forEach(column => {
                const td = document.createElement('td');
                const value = row[column];
                
                // Format value
                if (value === null || value === undefined) {
                    td.textContent = 'NULL';
                    td.style.color = '#999';
                    td.style.fontStyle = 'italic';
                } else if (typeof value === 'number') {
                    // Format numbers with commas for thousands
                    td.textContent = value.toLocaleString();
                } else {
                    td.textContent = value;
                }
                
                tr.appendChild(td);
            });
            
            tbody.appendChild(tr);
        });
        
        table.appendChild(tbody);
        
        return table;
    }

    // Add example questions as suggestions (optional enhancement)
    const exampleQuestions = [
        "Show me all employees",
        "What is the average salary by department?",
        "List employees older than 30",
        "Find employees in the IT department with salary greater than 60000"
    ];

    // You can add a UI element to show these examples if desired
});
