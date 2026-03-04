from flask import Flask, request, jsonify, send_from_directory, render_template_string
import os
import sys
from pathlib import Path

# Ensure the backend directory is in the Python path
backend_dir = Path(__file__).parent
if str(backend_dir) not in sys.path:
    sys.path.insert(0, str(backend_dir))

from engine.risk_engine import RiskEngine
from services.job_recommender import get_safe_jobs

# Initialize Flask app
app = Flask(__name__, 
            static_folder='../frontend',
            static_url_path='')

# Load risk engine
risk_engine = RiskEngine()

# Get the frontend path
FRONTEND_PATH = Path(__file__).parent.parent / 'frontend'


@app.route("/")
def serve_frontend():
    """Serve the main frontend page."""
    try:
        frontend_file = FRONTEND_PATH / 'index.html'
        if frontend_file.exists():
            with open(frontend_file, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            return "Frontend files not found. Please ensure frontend/index.html exists.", 404
    except Exception as e:
        return f"Error loading frontend: {str(e)}", 500


@app.route('/<path:filename>')
def serve_static(filename):
    """Serve static files (CSS, JS, images).

    NOTE: This catch‑all is placed early in the file, so we need to ensure
    it doesn't swallow API requests (which would cause a 405 on POST because
    only GET is allowed).  We simply ignore any path that begins with "api/".
    """
    # do not serve anything under /api; let the API routes handle those
    if filename.startswith('api/'):
        return not_found(None)

    try:
        # Security: prevent directory traversal
        if '..' in filename or filename.startswith('/'):
            return "Invalid file path", 400
        
        file_path = FRONTEND_PATH / filename
        
        if file_path.exists() and file_path.is_file():
            # Determine the directory to serve from
            if filename.startswith('assets/'):
                return send_from_directory(FRONTEND_PATH, filename)
            else:
                return send_from_directory(FRONTEND_PATH, filename)
        else:
            return "File not found", 404
    except Exception as e:
        return f"Error loading file: {str(e)}", 500


@app.route("/api/health", methods=["GET"])
def health():
    """Health check endpoint for monitoring."""
    return jsonify({
        "status": "healthy",
        "service": "InternTrust Fraud Detection Backend"
    }), 200


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Main fraud detection endpoint.
    
    Expected JSON payload:
    {
        "title": "Job title",
        "description": "Full job description",
        "email": "contact@company.com",
        "website": "https://company.com",
        "company_name": "Company Name" (optional)
    }
    
    Returns comprehensive risk assessment with detailed signals.
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ["title", "description", "email", "website"]
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            return jsonify({
                "error": "Missing required fields",
                "missing_fields": missing_fields,
                "success": False
            }), 400
        
        # Extract data
        title = str(data.get("title", "")).strip()
        description = str(data.get("description", "")).strip()
        email = str(data.get("email", "")).strip()
        website = str(data.get("website", "")).strip()
        company_name = str(data.get("company_name", "")).strip()
        
        # Validate non-empty fields
        if not title or not description or not email or not website:
            return jsonify({
                "error": "Required fields cannot be empty",
                "success": False
            }), 400
        
        # Run analysis
        result = risk_engine.analyze(
            title=title,
            description=description,
            email=email,
            website=website,
            company_name=company_name
        )
        
        return jsonify({
            "success": True,
            "data": result
        }), 200
    
    except Exception as e:
        print(f"Error in analyze endpoint: {str(e)}")
        return jsonify({
            "error": str(e),
            "success": False
        }), 500


# --------------------------------------------------
# Recommendation endpoint
# --------------------------------------------------

@app.route("/api/recommend", methods=["POST"])
def recommend():
    """Return a list of safe job links matching the student's interests.

    Request JSON:
        { "interests": ["tech", "business", ...] }

    Response:
        { "success": True, "jobs": [ {title, link, category}, ... ] }
    """
    try:
        data = request.get_json() or {}
        interests = data.get("interests", [])
        if not isinstance(interests, list):
            return jsonify({"error": "interests must be a list", "success": False}), 400

        jobs = get_safe_jobs(interests)
        return jsonify({"success": True, "jobs": jobs}), 200
    except Exception as e:
        print(f"Error in recommend endpoint: {str(e)}")
        return jsonify({"error": str(e), "success": False}), 500


@app.before_request
def before_request():
    """Handle CORS headers."""
    if request.method == 'OPTIONS':
        return '', 204


@app.after_request
def after_request(response):
    """Add CORS headers to all responses."""
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
    response.headers['Access-Control-Allow-Credentials'] = 'true'
    return response


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        "error": "Endpoint not found",
        "success": False
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return jsonify({
        "error": "Internal server error",
        "success": False
    }), 500


if __name__ == "__main__":
    print("=" * 60)
    print("InternTrust Backend & Frontend Starting")
    print("=" * 60)
    print("Frontend: http://localhost:5000")
    print("API Endpoint: http://localhost:5000/analyze")
    print("Health Check: http://localhost:5000/api/health")
    print("=" * 60)
    
    app.run(debug=True, host="0.0.0.0", port=5000)
    