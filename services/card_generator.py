"""
Proof Card Generator Service
Creates beautiful proof cards with certification details and QR code.
Enhanced with modern design and LinkedIn support.
"""

import io
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# Try to import QR generator
try:
    from services.qr_generator import generate_simple_qr
except ImportError:
    from qr_generator import generate_simple_qr


def get_font(size: int, bold: bool = False):
    """Get a font, falling back to default if custom fonts unavailable."""
    # Try different font paths for cross-platform support
    font_paths = []
    
    if bold:
        font_paths = [
            "arialbd.ttf",  # Windows
            "Arial Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",  # Linux
            "/System/Library/Fonts/SFNSText-Bold.otf",  # macOS
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    else:
        font_paths = [
            "arial.ttf",  # Windows
            "Arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",  # Linux
            "/System/Library/Fonts/SFNSText-Regular.otf",  # macOS
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    
    for font_path in font_paths:
        try:
            return ImageFont.truetype(font_path, size)
        except (OSError, IOError):
            continue
    
    # Fallback to default
    return ImageFont.load_default()


def draw_rounded_rectangle(draw, coords, radius, fill=None, outline=None, width=1):
    """Draw a rounded rectangle."""
    x1, y1, x2, y2 = coords
    
    # Draw the main rectangle
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    
    # Draw the four corners
    draw.ellipse([x1, y1, x1 + 2*radius, y1 + 2*radius], fill=fill)
    draw.ellipse([x2 - 2*radius, y1, x2, y1 + 2*radius], fill=fill)
    draw.ellipse([x1, y2 - 2*radius, x1 + 2*radius, y2], fill=fill)
    draw.ellipse([x2 - 2*radius, y2 - 2*radius, x2, y2], fill=fill)


def generate_proof_card(cert_data: dict, proof_id: str, base_url: str) -> bytes:
    """
    Generate a proof card image.
    
    Args:
        cert_data: Certification data dictionary
        proof_id: The unique proof ID
        base_url: Base URL for the QR code
    
    Returns:
        PNG image bytes
    """
    # Card dimensions (larger for better quality)
    width = 700
    height = 450
    
    # Modern color palette
    bg_color = (250, 251, 252)  # Light gray
    primary_color = (99, 102, 241)  # Indigo
    primary_dark = (79, 70, 229)  # Darker indigo
    text_color = (15, 23, 42)  # Near black
    text_secondary = (71, 85, 105)  # Gray
    text_muted = (148, 163, 184)  # Light gray
    success_color = (16, 185, 129)  # Green
    white = (255, 255, 255)
    
    # Create image with slight gradient effect
    img = Image.new('RGB', (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Draw subtle gradient background
    for y in range(height):
        factor = y / height
        r = int(bg_color[0] * (1 - factor * 0.03))
        g = int(bg_color[1] * (1 - factor * 0.02))
        b = int(bg_color[2] * (1 - factor * 0.01))
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    # Draw header with gradient
    header_height = 85
    for y in range(header_height):
        factor = y / header_height
        r = int(primary_color[0] + (primary_dark[0] - primary_color[0]) * factor)
        g = int(primary_color[1] + (primary_dark[1] - primary_color[1]) * factor)
        b = int(primary_color[2] + (primary_dark[2] - primary_color[2]) * factor)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    # Draw header text
    header_font = get_font(26, bold=True)
    draw.text((28, 28), "CERTIFICATION PROOF", font=header_font, fill=white)
    
    # Draw proof ID badge
    id_font = get_font(13)
    id_text = f"ID: {proof_id}"
    id_bbox = draw.textbbox((0, 0), id_text, font=id_font)
    id_width = id_bbox[2] - id_bbox[0]
    
    badge_x = width - id_width - 50
    badge_y = 27
    draw_rounded_rectangle(draw, [badge_x - 10, badge_y - 5, badge_x + id_width + 10, badge_y + 25], 
                          radius=6, fill=(255, 255, 255, 200))
    draw.text((badge_x, badge_y), id_text, font=id_font, fill=primary_color)
    
    # Draw verification badge
    badge_y = 105
    
    # Green badge background
    draw_rounded_rectangle(draw, [25, badge_y, 145, badge_y + 32], radius=8, fill=(236, 253, 245))
    
    # Checkmark circle
    draw.ellipse([(32, badge_y + 6), (52, badge_y + 26)], fill=success_color)
    check_font = get_font(14, bold=True)
    draw.text((38, badge_y + 8), "✓", font=check_font, fill=white)
    
    verified_font = get_font(12, bold=True)
    draw.text((58, badge_y + 9), "VERIFIED", font=verified_font, fill=success_color)
    
    # LinkedIn indicator if URL present
    if cert_data.get('linkedin_url'):
        li_x = 160
        draw_rounded_rectangle(draw, [li_x, badge_y, li_x + 110, badge_y + 32], 
                              radius=8, fill=(239, 246, 255))
        li_font = get_font(11, bold=True)
        draw.text((li_x + 12, badge_y + 9), "💼 LINKEDIN", font=li_font, fill=(29, 78, 216))
    
    # Draw certification details
    name_font = get_font(28, bold=True)
    detail_font = get_font(15)
    label_font = get_font(11)
    
    y_pos = 155
    
    # Owner name
    draw.text((28, y_pos), cert_data['owner_name'], font=name_font, fill=text_color)
    y_pos += 45
    
    # Certification type and name
    draw.text((28, y_pos), "CERTIFICATION", font=label_font, fill=text_muted)
    y_pos += 18
    cert_text = f"{cert_data['cert_type']} - {cert_data['cert_name']}"
    # Truncate if too long
    if len(cert_text) > 50:
        cert_text = cert_text[:47] + "..."
    draw.text((28, y_pos), cert_text, font=detail_font, fill=text_secondary)
    y_pos += 35
    
    # Two column layout for ID and dates
    col2_x = 220
    
    # Cert ID
    if cert_data.get('cert_id') and cert_data['cert_id'] != 'N/A':
        draw.text((28, y_pos), "CREDENTIAL ID", font=label_font, fill=text_muted)
        draw.text((28, y_pos + 16), cert_data['cert_id'], font=detail_font, fill=text_secondary)
    
    # Issue date
    if cert_data.get('issue_date') and cert_data['issue_date'] != 'N/A':
        draw.text((col2_x, y_pos), "ISSUE DATE", font=label_font, fill=text_muted)
        draw.text((col2_x, y_pos + 16), cert_data['issue_date'], font=detail_font, fill=text_secondary)
    
    y_pos += 50
    
    # Expiry date if present
    if cert_data.get('expiry_date') and cert_data['expiry_date'] != 'N/A':
        draw.text((28, y_pos), "EXPIRY DATE", font=label_font, fill=text_muted)
        draw.text((28, y_pos + 16), cert_data['expiry_date'], font=detail_font, fill=text_secondary)
    
    # Skills badges if present
    skills = cert_data.get('skills', [])
    if skills:
        skills_y = y_pos
        skills_x = col2_x
        draw.text((skills_x, skills_y), "SKILLS", font=label_font, fill=text_muted)
        
        skill_font = get_font(10)
        skills_x = col2_x
        skills_row_y = skills_y + 18
        
        for i, skill in enumerate(skills[:4]):  # Max 4 skills
            skill_bbox = draw.textbbox((0, 0), skill, font=skill_font)
            skill_width = skill_bbox[2] - skill_bbox[0]
            
            if skills_x + skill_width + 20 > width - 160:
                break
            
            draw_rounded_rectangle(draw, 
                                  [skills_x, skills_row_y, skills_x + skill_width + 14, skills_row_y + 22],
                                  radius=5, fill=(241, 245, 249))
            draw.text((skills_x + 7, skills_row_y + 4), skill, font=skill_font, fill=text_secondary)
            skills_x += skill_width + 22
    
    # Generate and add QR code
    proof_url = f"{base_url.rstrip('/')}/proof/{proof_id}"
    qr_bytes = generate_simple_qr(proof_url, size=130)
    qr_img = Image.open(io.BytesIO(qr_bytes))
    
    # Position QR code with white background
    qr_x = width - 155
    qr_y = height - 175
    
    # Draw QR background
    draw_rounded_rectangle(draw, [qr_x - 10, qr_y - 10, qr_x + 140, qr_y + 155], 
                          radius=10, fill=white)
    
    img.paste(qr_img, (qr_x, qr_y))
    
    # QR code label
    qr_label_font = get_font(10)
    draw.text((qr_x + 20, qr_y + 135), "Scan to verify", font=qr_label_font, fill=text_muted)
    
    # Draw footer
    footer_y = height - 35
    draw.line([(25, footer_y - 12), (width - 25, footer_y - 12)], fill=(226, 232, 240), width=1)
    
    footer_font = get_font(10)
    footer_text = f"Generated by CertProof • {datetime.utcnow().strftime('%Y-%m-%d')}"
    draw.text((28, footer_y), footer_text, font=footer_font, fill=text_muted)
    
    # View count
    view_count = cert_data.get('view_count', 0)
    view_text = f"👁 {view_count} views"
    view_bbox = draw.textbbox((0, 0), view_text, font=footer_font)
    view_width = view_bbox[2] - view_bbox[0]
    draw.text((width - view_width - 170, footer_y), view_text, font=footer_font, fill=text_muted)
    
    # Draw outer border
    draw.rectangle([(0, 0), (width - 1, height - 1)], outline=(226, 232, 240), width=2)
    
    # Convert to bytes
    buffer = io.BytesIO()
    img.save(buffer, format='PNG', quality=95)
    buffer.seek(0)
    
    return buffer.getvalue()


if __name__ == "__main__":
    # Test the card generator
    test_cert = {
        'owner_name': 'John Doe',
        'cert_type': 'Microsoft Azure',
        'cert_name': 'AZ-900: Azure Fundamentals',
        'cert_id': 'ABC123XYZ',
        'issue_date': '2025-01-15',
        'expiry_date': '2027-01-15',
        'linkedin_url': 'https://linkedin.com/learning/certificates/abc123',
        'skills': ['Cloud Computing', 'Azure', 'DevOps', 'Security'],
        'view_count': 42
    }
    
    card_bytes = generate_proof_card(test_cert, 'TEST1234', 'https://certproof.azurewebsites.net/')
    
    with open('test_card.png', 'wb') as f:
        f.write(card_bytes)
    
    print("Test card generated: test_card.png")
