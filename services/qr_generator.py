"""
QR Code Generation Service
Generates QR codes for proof verification URLs.
"""

import io
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask


def generate_qr_code(data: str, size: int = 200) -> bytes:
    """
    Generate a QR code image for the given data.
    
    Args:
        data: The URL or text to encode in the QR code
        size: The size of the QR code in pixels
    
    Returns:
        PNG image bytes
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=2,
    )
    
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create styled QR code
    img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=RoundedModuleDrawer(),
        color_mask=RadialGradiantColorMask(
            back_color=(255, 255, 255),
            center_color=(0, 120, 212),  # Azure blue
            edge_color=(0, 78, 152)      # Darker Azure blue
        )
    )
    
    # Resize to desired size
    img = img.resize((size, size))
    
    # Convert to bytes
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    return buffer.getvalue()


def generate_simple_qr(data: str, size: int = 200) -> bytes:
    """
    Generate a simple black and white QR code.
    
    Args:
        data: The URL or text to encode
        size: The size in pixels
    
    Returns:
        PNG image bytes
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=2,
    )
    
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    img = img.resize((size, size))
    
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    return buffer.getvalue()
