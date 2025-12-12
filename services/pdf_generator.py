"""
PDF Generator Service
Creates PDF documents from proof card images.
"""

import io
from datetime import datetime

try:
    from PIL import Image
except ImportError:
    Image = None


def create_pdf_from_image(image_bytes: bytes, cert_data: dict, proof_id: str) -> bytes:
    """
    Create a PDF document containing the proof card image.
    
    Args:
        image_bytes: PNG image bytes of the proof card
        cert_data: Certification data dictionary
        proof_id: The unique proof ID
    
    Returns:
        PDF file bytes
    """
    if Image is None:
        raise ImportError("Pillow is required for PDF generation")
    
    # Open the image
    img = Image.open(io.BytesIO(image_bytes))
    
    # Convert to RGB if necessary (PDF doesn't support RGBA)
    if img.mode == 'RGBA':
        # Create white background
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])  # Use alpha channel as mask
        img = background
    elif img.mode != 'RGB':
        img = img.convert('RGB')
    
    # Create PDF
    pdf_buffer = io.BytesIO()
    
    # Calculate dimensions for A4-ish aspect (but keeping image proportions)
    # Standard proof card is 600x400, we'll scale it up for better print quality
    scale = 2
    new_size = (img.width * scale, img.height * scale)
    img_resized = img.resize(new_size, Image.Resampling.LANCZOS)
    
    # Save as PDF
    img_resized.save(
        pdf_buffer, 
        format='PDF',
        resolution=150.0,
        title=f'CertProof - {cert_data.get("cert_name", "Certificate")}',
        author=cert_data.get('owner_name', 'Unknown'),
        subject=f'Certification Proof ID: {proof_id}',
        creator='CertProof Generator'
    )
    
    pdf_buffer.seek(0)
    return pdf_buffer.getvalue()


if __name__ == "__main__":
    # Test the PDF generator
    from card_generator import generate_proof_card
    
    test_cert = {
        'owner_name': 'John Doe',
        'cert_type': 'Microsoft Azure',
        'cert_name': 'AZ-900: Azure Fundamentals',
        'cert_id': 'ABC123XYZ',
        'issue_date': '2025-01-15',
        'view_count': 42
    }
    
    # Generate card first
    card_bytes = generate_proof_card(test_cert, 'TEST1234', 'https://certproof.example.com/')
    
    # Convert to PDF
    pdf_bytes = create_pdf_from_image(card_bytes, test_cert, 'TEST1234')
    
    with open('test_proof.pdf', 'wb') as f:
        f.write(pdf_bytes)
    
    print(f"Test PDF generated: test_proof.pdf ({len(pdf_bytes)} bytes)")

