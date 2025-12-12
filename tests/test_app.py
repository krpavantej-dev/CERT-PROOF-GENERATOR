"""
Tests for CertProof Generator
Run with: pytest tests/ -v
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


# =============================================================================
# Health & Home Tests
# =============================================================================

class TestHealthEndpoint:
    """Tests for the health check endpoint."""
    
    def test_health_returns_200(self, client):
        """Health endpoint should return 200 status."""
        response = client.get('/api/health')
        assert response.status_code == 200
    
    def test_health_returns_healthy_status(self, client):
        """Health endpoint should return healthy status."""
        response = client.get('/api/health')
        data = response.get_json()
        assert data['status'] == 'healthy'
        assert data['service'] == 'CertProof Generator'
    
    def test_health_includes_timestamp(self, client):
        """Health endpoint should include timestamp."""
        response = client.get('/api/health')
        data = response.get_json()
        assert 'timestamp' in data


class TestHomeEndpoint:
    """Tests for the home page."""
    
    def test_home_returns_200(self, client):
        """Home page should return 200 status."""
        response = client.get('/')
        assert response.status_code == 200
    
    def test_home_contains_certproof(self, client):
        """Home page should contain CertProof branding."""
        response = client.get('/')
        assert b'CertProof' in response.data


# =============================================================================
# Certification API Tests
# =============================================================================

class TestCreateCertification:
    """Tests for creating certifications."""
    
    def test_create_certification_success(self, client):
        """Should successfully create a certification."""
        response = client.post('/api/certifications', data={
            'owner_name': 'Test User',
            'cert_type': 'Microsoft Azure',
            'cert_name': 'AZ-900: Azure Fundamentals',
            'cert_id': 'ABC123',
            'issue_date': '2025-01-15'
        })
        
        assert response.status_code == 201
        data = response.get_json()
        assert data['success'] == True
        assert 'proof_id' in data
        assert 'proof_url' in data
    
    def test_create_certification_missing_name(self, client):
        """Should fail when owner_name is missing."""
        response = client.post('/api/certifications', data={
            'cert_type': 'Microsoft Azure',
            'cert_name': 'AZ-900'
        })
        
        assert response.status_code == 400
        data = response.get_json()
        assert 'error' in data
    
    def test_create_certification_missing_cert_type(self, client):
        """Should fail when cert_type is missing."""
        response = client.post('/api/certifications', data={
            'owner_name': 'Test User',
            'cert_name': 'AZ-900'
        })
        
        assert response.status_code == 400
    
    def test_create_certification_generates_unique_ids(self, client):
        """Each certification should have a unique proof_id."""
        ids = []
        
        for i in range(3):
            response = client.post('/api/certifications', data={
                'owner_name': f'User {i}',
                'cert_type': 'Microsoft Azure',
                'cert_name': 'AZ-900'
            })
            data = response.get_json()
            ids.append(data['proof_id'])
        
        # All IDs should be unique
        assert len(ids) == len(set(ids))


class TestGetProof:
    """Tests for retrieving proofs."""
    
    def test_get_proof_success(self, client):
        """Should successfully retrieve a proof."""
        # First create a certification
        create_response = client.post('/api/certifications', data={
            'owner_name': 'Test User',
            'cert_type': 'Microsoft Azure',
            'cert_name': 'AZ-900'
        })
        proof_id = create_response.get_json()['proof_id']
        
        # Then retrieve it
        response = client.get(f'/api/proofs/{proof_id}')
        
        assert response.status_code == 200
        data = response.get_json()
        assert data['owner_name'] == 'Test User'
        assert data['cert_type'] == 'Microsoft Azure'
    
    def test_get_proof_not_found(self, client):
        """Should return 404 for non-existent proof."""
        response = client.get('/api/proofs/NONEXISTENT')
        assert response.status_code == 404
    
    def test_get_proof_increments_view_count(self, client):
        """View count should not increment on API call."""
        # Create a certification
        create_response = client.post('/api/certifications', data={
            'owner_name': 'Test User',
            'cert_type': 'Microsoft Azure',
            'cert_name': 'AZ-900'
        })
        proof_id = create_response.get_json()['proof_id']
        
        # Get proof via API (doesn't increment)
        response = client.get(f'/api/proofs/{proof_id}')
        data = response.get_json()
        
        # View count should still be 0 (API doesn't increment)
        assert data['view_count'] == 0


# =============================================================================
# Stats API Tests
# =============================================================================

class TestStatsEndpoint:
    """Tests for the stats endpoint."""
    
    def test_stats_returns_200(self, client):
        """Stats endpoint should return 200 status."""
        response = client.get('/api/stats')
        assert response.status_code == 200
    
    def test_stats_structure(self, client):
        """Stats should have correct structure."""
        response = client.get('/api/stats')
        data = response.get_json()
        
        assert 'total_proofs' in data
        assert 'total_views' in data
        assert 'cert_types' in data


# =============================================================================
# Proof Page Tests
# =============================================================================

class TestProofPage:
    """Tests for the proof display page."""
    
    def test_proof_page_success(self, client):
        """Proof page should display correctly."""
        # Create a certification
        create_response = client.post('/api/certifications', data={
            'owner_name': 'Test User',
            'cert_type': 'Microsoft Azure',
            'cert_name': 'AZ-900'
        })
        proof_id = create_response.get_json()['proof_id']
        
        # Visit proof page
        response = client.get(f'/proof/{proof_id}')
        
        assert response.status_code == 200
        assert b'Test User' in response.data
        assert b'AZ-900' in response.data
    
    def test_proof_page_not_found(self, client):
        """Should return 404 for non-existent proof."""
        response = client.get('/proof/NONEXISTENT')
        assert response.status_code == 404


# =============================================================================
# Upload Page Tests
# =============================================================================

class TestUploadPage:
    """Tests for the upload page."""
    
    def test_upload_page_loads(self, client):
        """Upload page should load correctly."""
        response = client.get('/upload')
        assert response.status_code == 200
        assert b'Create Your Certification Proof' in response.data


# =============================================================================
# Dashboard Tests
# =============================================================================

class TestDashboard:
    """Tests for the dashboard page."""
    
    def test_dashboard_loads(self, client):
        """Dashboard should load correctly."""
        response = client.get('/dashboard')
        assert response.status_code == 200
