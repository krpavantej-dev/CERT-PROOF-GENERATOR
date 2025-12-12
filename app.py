"""
CertProof Generator - Main Flask Application
A web app to generate verification proof cards for certifications.
Enhanced with better features and security.
"""

import os
import uuid
import io
import base64
import re
from datetime import datetime, timedelta
from functools import wraps

from flask import Flask, request, jsonify, render_template, send_file, redirect, url_for

# Initialize Flask app
app = Flask(__name__, 
            template_folder='templates',
            static_folder='static')

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max upload
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'pdf'}

# In-memory storage (will be replaced with Azure Table Storage)
certifications_db = {}


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def generate_proof_id():
    """Generate a unique proof ID."""
    return str(uuid.uuid4())[:8].upper()


def validate_url(url):
    """Validate URL format."""
    if not url:
        return True  # Empty is OK (optional field)
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain
        r'localhost|'  # localhost
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return bool(url_pattern.match(url))


def sanitize_input(text, max_length=500):
    """Sanitize text input."""
    if not text:
        return ''
    # Strip whitespace and limit length
    text = str(text).strip()[:max_length]
    # Remove potentially dangerous characters
    text = re.sub(r'[<>]', '', text)
    return text


# =============================================================================
# API ENDPOINTS
# =============================================================================

@app.route('/')
def home():
    """Landing page."""
    return render_template('index.html')


@app.route('/upload')
def upload_page():
    """Upload certification page."""
    return render_template('upload.html')


@app.route('/proof/<proof_id>')
def proof_page(proof_id):
    """Display proof verification page."""
    cert = certifications_db.get(proof_id)
    if not cert:
        return render_template('404.html', message="Proof not found"), 404
    
    # Increment view count
    cert['view_count'] += 1
    cert['last_viewed'] = datetime.utcnow().isoformat()
    
    # Check if expired
    is_expired = False
    if cert.get('expiry_date') and cert['expiry_date'] != 'N/A':
        try:
            expiry = datetime.fromisoformat(cert['expiry_date'])
            is_expired = datetime.utcnow() > expiry
        except:
            pass
    
    return render_template('proof.html', cert=cert, proof_id=proof_id, is_expired=is_expired)


@app.route('/dashboard')
def dashboard():
    """User dashboard showing all their proofs."""
    return render_template('dashboard.html', certifications=certifications_db)


# =============================================================================
# REST API
# =============================================================================

@app.route('/api/health')
def health_check():
    """Health check endpoint for Azure monitoring."""
    return jsonify({
        'status': 'healthy',
        'service': 'CertProof Generator',
        'version': '2.0.0',
        'timestamp': datetime.utcnow().isoformat(),
        'features': ['qr_codes', 'proof_cards', 'view_tracking', 'linkedin_verify']
    })


@app.route('/api/certifications', methods=['POST'])
def create_certification():
    """Create a new certification proof."""
    try:
        # Get and sanitize form data
        owner_name = sanitize_input(request.form.get('owner_name', ''), 100)
        cert_type = sanitize_input(request.form.get('cert_type', ''), 50)
        cert_name = sanitize_input(request.form.get('cert_name', ''), 200)
        cert_id = sanitize_input(request.form.get('cert_id', ''), 100)
        issue_date = sanitize_input(request.form.get('issue_date', ''), 20)
        expiry_date = sanitize_input(request.form.get('expiry_date', ''), 20)
        linkedin_url = sanitize_input(request.form.get('linkedin_url', ''), 500)
        skills = sanitize_input(request.form.get('skills', ''), 500)
        
        # Validate required fields
        if not owner_name or not cert_type or not cert_name:
            return jsonify({
                'error': 'Missing required fields',
                'required': ['owner_name', 'cert_type', 'cert_name']
            }), 400
        
        # Validate LinkedIn URL if provided
        if linkedin_url and not validate_url(linkedin_url):
            return jsonify({
                'error': 'Invalid LinkedIn verification URL format'
            }), 400
        
        # Handle file upload (optional)
        image_data = None
        if 'cert_image' in request.files:
            file = request.files['cert_image']
            if file and file.filename and allowed_file(file.filename):
                image_data = base64.b64encode(file.read()).decode('utf-8')
        
        # Generate proof
        proof_id = generate_proof_id()
        
        # Parse skills into list
        skills_list = [s.strip() for s in skills.split(',') if s.strip()] if skills else []
        
        # Create certification record
        certification = {
            'proof_id': proof_id,
            'owner_name': owner_name,
            'cert_type': cert_type,
            'cert_name': cert_name,
            'cert_id': cert_id or 'N/A',
            'issue_date': issue_date or 'N/A',
            'expiry_date': expiry_date or 'N/A',
            'linkedin_url': linkedin_url or None,
            'skills': skills_list,
            'created_at': datetime.utcnow().isoformat(),
            'last_viewed': None,
            'view_count': 0,
            'image_data': image_data,
            'verified': True  # For demo purposes
        }
        
        # Save to database
        certifications_db[proof_id] = certification
        
        # Generate proof URL
        base_url = request.host_url.rstrip('/')
        proof_url = f"{base_url}/proof/{proof_id}"
        
        return jsonify({
            'success': True,
            'proof_id': proof_id,
            'proof_url': proof_url,
            'message': 'Certification proof created successfully!'
        }), 201
        
    except Exception as e:
        app.logger.error(f"Error creating certification: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': 'Failed to create certification proof'
        }), 500


@app.route('/api/proofs/<proof_id>', methods=['GET'])
def get_proof(proof_id):
    """Get certification proof details."""
    cert = certifications_db.get(proof_id)
    
    if not cert:
        return jsonify({
            'error': 'Proof not found',
            'proof_id': proof_id
        }), 404
    
    # Don't return image data in API response (too large)
    response_data = {k: v for k, v in cert.items() if k != 'image_data'}
    response_data['has_image'] = cert.get('image_data') is not None
    
    return jsonify(response_data)


@app.route('/api/proofs/<proof_id>/card', methods=['GET'])
def get_proof_card(proof_id):
    """Generate and return proof card image."""
    from services.card_generator import generate_proof_card
    
    cert = certifications_db.get(proof_id)
    
    if not cert:
        return jsonify({'error': 'Proof not found'}), 404
    
    # Generate card
    card_image = generate_proof_card(cert, proof_id, request.host_url)
    
    return send_file(
        io.BytesIO(card_image),
        mimetype='image/png',
        as_attachment=True,
        download_name=f'certproof-{proof_id}.png'
    )


@app.route('/api/proofs/<proof_id>/pdf', methods=['GET'])
def get_proof_pdf(proof_id):
    """Generate and return proof card as PDF."""
    from services.card_generator import generate_proof_card
    from services.pdf_generator import create_pdf_from_image
    
    cert = certifications_db.get(proof_id)
    
    if not cert:
        return jsonify({'error': 'Proof not found'}), 404
    
    # Generate card image first
    card_image = generate_proof_card(cert, proof_id, request.host_url)
    
    # Convert to PDF
    pdf_bytes = create_pdf_from_image(card_image, cert, proof_id)
    
    return send_file(
        io.BytesIO(pdf_bytes),
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'certproof-{proof_id}.pdf'
    )


@app.route('/api/stats')
def get_stats():
    """Get overall statistics."""
    total_proofs = len(certifications_db)
    total_views = sum(c['view_count'] for c in certifications_db.values())
    
    # Count by cert type
    cert_types = {}
    for cert in certifications_db.values():
        cert_type = cert['cert_type']
        cert_types[cert_type] = cert_types.get(cert_type, 0) + 1
    
    # Most viewed
    most_viewed = None
    if certifications_db:
        most_viewed_cert = max(certifications_db.values(), key=lambda x: x['view_count'])
        if most_viewed_cert['view_count'] > 0:
            most_viewed = {
                'proof_id': most_viewed_cert['proof_id'],
                'cert_name': most_viewed_cert['cert_name'],
                'view_count': most_viewed_cert['view_count']
            }
    
    return jsonify({
        'total_proofs': total_proofs,
        'total_views': total_views,
        'cert_types': cert_types,
        'most_viewed': most_viewed
    })


# =============================================================================
# ERROR HANDLERS
# =============================================================================

@app.errorhandler(404)
def not_found(e):
    """Handle 404 errors."""
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Not found'}), 404
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 errors."""
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Internal server error'}), 500
    return render_template('500.html'), 500


@app.errorhandler(413)
def file_too_large(e):
    """Handle file too large errors."""
    return jsonify({
        'error': 'File too large',
        'message': 'Maximum file size is 5MB'
    }), 413


# =============================================================================
# MAIN
# =============================================================================

if __name__ == '__main__':
    # Create upload folder if needed
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Run the app
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'true').lower() == 'true'
    
    print(f"""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║   🛡️  CertProof Generator v2.0                           ║
    ║                                                           ║
    ║   Server running at: http://localhost:{port}               ║
    ║   Debug mode: {debug}                                      ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
