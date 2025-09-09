from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

app = Flask(__name__)
CORS(app)

# Load the trained model
try:
    model = joblib.load('loan_pred.joblib')
    print("Model loaded successfully")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Mock data for dashboard
def generate_mock_applications():
    applications = []
    names = ["John Smith", "Sarah Davis", "Mike Johnson", "Lisa Brown", "David Wilson", 
             "Emily Chen", "Robert Taylor", "Maria Garcia", "James Anderson", "Jennifer Lee"]
    
    loan_types = ["Personal", "Business", "Mortgage", "Auto"]
    statuses = ["Approved", "Pending", "Rejected"]
    
    for i in range(10):
        app_id = f"LA{str(i+1).zfill(6)}"
        name = random.choice(names)
        email = f"{name.lower().replace(' ', '.')}@email.com"
        loan_amount = random.randint(10000, 500000)
        monthly_income = random.randint(4000, 15000)
        loan_type = random.choice(loan_types)
        credit_score = random.randint(580, 850)
        ai_risk = random.randint(60, 95)
        status = random.choice(statuses)
        
        applications.append({
            "id": app_id,
            "applicant": {
                "name": name,
                "email": email
            },
            "amount": loan_amount,
            "monthly_income": monthly_income,
            "type": loan_type,
            "credit_score": credit_score,
            "ai_risk": {
                "score": ai_risk,
                "level": "Low Risk" if ai_risk > 70 else "Medium Risk" if ai_risk > 50 else "High Risk"
            },
            "status": status,
            "submitted": (datetime.now() - timedelta(days=random.randint(1, 30))).strftime("%Y-%m-%d")
        })
    
    return applications

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "message": "SecureBank API is running"})

@app.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """Get dashboard statistics"""
    total_applications = 2847
    approved_loans = 1924
    total_volume = 45700000
    approval_rate = 67.6
    
    return jsonify({
        "total_applications": {
            "value": total_applications,
            "change": "+12.5%",
            "trend": "up"
        },
        "approved_loans": {
            "value": approved_loans,
            "change": "+8.3%",
            "trend": "up"
        },
        "total_volume": {
            "value": total_volume,
            "change": "+15.2%",
            "trend": "up"
        },
        "approval_rate": {
            "value": approval_rate,
            "change": "+2.1%",
            "trend": "up"
        }
    })

@app.route('/api/dashboard/charts', methods=['GET'])
def get_dashboard_charts():
    """Get chart data for dashboard"""
    # Weekly applications trend
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    applications = [45, 52, 58, 65, 48, 25, 18]
    approvals = [28, 32, 38, 42, 30, 12, 8]
    
    # Loan types distribution
    loan_types = [
        {"type": "Personal Loans", "percentage": 45, "color": "#3B82F6"},
        {"type": "Business Loans", "percentage": 35, "color": "#10B981"},
        {"type": "Home Mortgages", "percentage": 15, "color": "#F59E0B"},
        {"type": "Auto Loans", "percentage": 5, "color": "#EF4444"}
    ]
    
    return jsonify({
        "weekly_trend": {
            "days": days,
            "applications": applications,
            "approvals": approvals
        },
        "loan_types": loan_types
    })

@app.route('/api/applications', methods=['GET'])
def get_applications():
    """Get all loan applications"""
    applications = generate_mock_applications()
    
    # Add query parameters for filtering
    status_filter = request.args.get('status', 'all')
    type_filter = request.args.get('type', 'all')
    search = request.args.get('search', '')
    
    if status_filter != 'all':
        applications = [app for app in applications if app['status'].lower() == status_filter.lower()]
    
    if type_filter != 'all':
        applications = [app for app in applications if app['type'].lower() == type_filter.lower()]
    
    if search:
        applications = [app for app in applications if 
                       search.lower() in app['applicant']['name'].lower() or 
                       search.lower() in app['applicant']['email'].lower() or
                       search.lower() in app['id'].lower()]
    
    return jsonify({
        "applications": applications,
        "total": len(applications),
        "approved": len([app for app in applications if app['status'] == 'Approved']),
        "pending": len([app for app in applications if app['status'] == 'Pending']),
        "rejected": len([app for app in applications if app['status'] == 'Rejected'])
    })

@app.route('/api/applications/<app_id>', methods=['GET'])
def get_application(app_id):
    """Get specific application details"""
    applications = generate_mock_applications()
    application = next((app for app in applications if app['id'] == app_id), None)
    
    if not application:
        return jsonify({"error": "Application not found"}), 404
    
    # Add mock applicant details
    application['applicant_details'] = {
        "full_name": application['applicant']['name'],
        "email": application['applicant']['email'],
        "phone": "(555) 123-4567",
        "date_of_birth": "1985-06-15",
        "ssn": "***_**-1234",
        "address": "123 Oak Street, Springfield, IL 62701"
    }
    
    application['employment'] = {
        "employer": "Tech Solutions Inc.",
        "position": "Senior Software Engineer",
        "annual_salary": 95000,
        "years_employed": 3.5
    }
    
    return jsonify(application)

@app.route('/api/predict', methods=['POST'])
def predict_loan():
    """Predict loan approval using the ML model"""
    if not model:
        return jsonify({"error": "Model not loaded"}), 500
    
    try:
        data = request.json
        
        # Extract features in the order expected by the model
        features = [
            data.get('loan_amount', 0),
            data.get('interest_rate', 0),
            data.get('term', 0),
            data.get('property_value', 0),
            data.get('income', 0),
            data.get('credit_score', 0),
            data.get('debt_to_income_ratio', 0),
            data.get('loan_type_2', 0),
            data.get('loan_type_3', 0),
            data.get('age_35_44', 0),
            data.get('age_45_54', 0),
            data.get('age_55_64', 0),
            data.get('age_65_74', 0),
            data.get('age_under_25', 0),
            data.get('age_over_74', 0)
        ]
        
        # Make prediction
        prediction = model.predict([features])[0]
        probability = model.predict_proba([features])[0] if hasattr(model, 'predict_proba') else [0.5, 0.5]
        
        # Calculate AI risk score (mock calculation)
        ai_risk_score = min(100, max(0, int(70 + (prediction * 20) + random.randint(-10, 10))))
        
        return jsonify({
            "prediction": int(prediction),
            "approved": bool(prediction),
            "probability": float(probability[1] if len(probability) > 1 else 0.5),
            "ai_risk_score": ai_risk_score,
            "risk_level": "Low Risk" if ai_risk_score > 70 else "Medium Risk" if ai_risk_score > 50 else "High Risk",
            "recommendation": "APPROVE" if prediction else "REJECT",
            "risk_factors": [
                "Stable employment history" if data.get('income', 0) > 50000 else "Low income",
                "Good credit score" if data.get('credit_score', 0) > 700 else "Poor credit score",
                "Reasonable debt-to-income ratio" if data.get('debt_to_income_ratio', 0) < 0.4 else "High debt ratio"
            ]
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/applications/<app_id>/approve', methods=['POST'])
def approve_application(app_id):
    """Approve a loan application"""
    # In a real application, this would update the database
    return jsonify({
        "success": True,
        "message": f"Application {app_id} approved successfully",
        "status": "Approved"
    })

@app.route('/api/applications/<app_id>/reject', methods=['POST'])
def reject_application(app_id):
    """Reject a loan application"""
    # In a real application, this would update the database
    return jsonify({
        "success": True,
        "message": f"Application {app_id} rejected",
        "status": "Rejected"
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
