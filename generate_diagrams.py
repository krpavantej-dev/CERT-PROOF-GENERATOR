"""
PlantUML Diagram Generator Script
Generates PNG images from all PlantUML (.puml) files in the docs/diagrams folder.

Usage: python generate_diagrams.py

Requirements:
- Java Runtime (JRE) installed
- plantuml.jar (auto-downloaded if not present)
- Internet connection (for first run)
"""

import os
import subprocess
import urllib.request
from pathlib import Path

# Configuration
DIAGRAMS_DIR = Path(__file__).parent / "docs" / "diagrams"
OUTPUT_DIR = Path(__file__).parent / "docs" / "images"
PLANTUML_JAR = Path(__file__).parent / "tools" / "plantuml.jar"
PLANTUML_URL = "https://github.com/plantuml/plantuml/releases/download/v1.2024.7/plantuml-1.2024.7.jar"


def download_plantuml():
    """Download PlantUML jar if not present."""
    if PLANTUML_JAR.exists():
        print(f"✓ PlantUML jar found at {PLANTUML_JAR}")
        return True
    
    print(f"Downloading PlantUML jar...")
    PLANTUML_JAR.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        urllib.request.urlretrieve(PLANTUML_URL, PLANTUML_JAR)
        print(f"✓ Downloaded PlantUML to {PLANTUML_JAR}")
        return True
    except Exception as e:
        print(f"✗ Failed to download PlantUML: {e}")
        print("\nManual download instructions:")
        print(f"1. Download from: {PLANTUML_URL}")
        print(f"2. Save to: {PLANTUML_JAR}")
        return False


def check_java():
    """Check if Java is installed."""
    try:
        result = subprocess.run(
            ["java", "-version"],
            capture_output=True,
            text=True
        )
        print("✓ Java is installed")
        return True
    except FileNotFoundError:
        print("✗ Java is not installed!")
        print("Please install Java Runtime Environment (JRE)")
        print("Download from: https://adoptium.net/")
        return False


def generate_diagrams():
    """Generate PNG images from all PlantUML files."""
    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Find all .puml files
    puml_files = list(DIAGRAMS_DIR.glob("*.puml"))
    
    if not puml_files:
        print(f"No .puml files found in {DIAGRAMS_DIR}")
        return
    
    print(f"\nFound {len(puml_files)} PlantUML files:")
    for f in puml_files:
        print(f"  - {f.name}")
    
    print(f"\nGenerating PNG images...")
    
    # Generate each diagram
    for puml_file in puml_files:
        output_file = OUTPUT_DIR / f"{puml_file.stem}.png"
        
        try:
            result = subprocess.run(
                [
                    "java", "-jar", str(PLANTUML_JAR),
                    "-tpng",
                    "-o", str(OUTPUT_DIR.absolute()),
                    str(puml_file)
                ],
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                print(f"  ✓ Generated: {output_file.name}")
            else:
                print(f"  ✗ Failed: {puml_file.name}")
                print(f"    Error: {result.stderr}")
                
        except subprocess.TimeoutExpired:
            print(f"  ✗ Timeout: {puml_file.name}")
        except Exception as e:
            print(f"  ✗ Error: {puml_file.name} - {e}")
    
    print(f"\n✓ Diagrams saved to: {OUTPUT_DIR}")


def plantuml_deflate_encode(text):
    """Encode text using PlantUML's DEFLATE + custom base64 encoding."""
    import zlib
    
    # Use DEFLATE compression (raw, no header)
    compress_obj = zlib.compressobj(9, zlib.DEFLATED, -15)
    compressed = compress_obj.compress(text.encode('utf-8'))
    compressed += compress_obj.flush()
    
    # PlantUML's custom alphabet
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
    
    result = []
    i = 0
    while i < len(compressed):
        if i + 2 < len(compressed):
            b1, b2, b3 = compressed[i], compressed[i+1], compressed[i+2]
            result.append(alphabet[b1 >> 2])
            result.append(alphabet[((b1 & 0x3) << 4) | (b2 >> 4)])
            result.append(alphabet[((b2 & 0xF) << 2) | (b3 >> 6)])
            result.append(alphabet[b3 & 0x3F])
            i += 3
        elif i + 1 < len(compressed):
            b1, b2 = compressed[i], compressed[i+1]
            result.append(alphabet[b1 >> 2])
            result.append(alphabet[((b1 & 0x3) << 4) | (b2 >> 4)])
            result.append(alphabet[(b2 & 0xF) << 2])
            i += 2
        else:
            b1 = compressed[i]
            result.append(alphabet[b1 >> 2])
            result.append(alphabet[(b1 & 0x3) << 4])
            i += 1
    
    return ''.join(result)


def generate_with_online_server():
    """Alternative: Generate using PlantUML online server (no Java needed)."""
    
    print("\nUsing PlantUML online server (no Java required)...")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    puml_files = list(DIAGRAMS_DIR.glob("*.puml"))
    
    for puml_file in puml_files:
        try:
            # Read PlantUML source
            with open(puml_file, 'r', encoding='utf-8') as f:
                puml_source = f.read()
            
            # Encode using PlantUML's DEFLATE encoding
            encoded = plantuml_deflate_encode(puml_source)
            
            # Generate URL with ~1 prefix for DEFLATE encoding
            url = f"http://www.plantuml.com/plantuml/png/~1{encoded}"
            
            # Download image
            output_file = OUTPUT_DIR / f"{puml_file.stem}.png"
            urllib.request.urlretrieve(url, output_file)
            print(f"  [OK] Generated: {output_file.name}")
            
        except Exception as e:
            print(f"  [FAIL] {puml_file.name} - {e}")
    
    print(f"\n[OK] Diagrams saved to: {OUTPUT_DIR}")


def main():
    print("=" * 60)
    print("CertProof - PlantUML Diagram Generator")
    print("=" * 60)
    
    # Check if diagrams directory exists
    if not DIAGRAMS_DIR.exists():
        print(f"✗ Diagrams directory not found: {DIAGRAMS_DIR}")
        return
    
    # Try Java-based generation first
    if check_java() and download_plantuml():
        generate_diagrams()
    else:
        print("\nFalling back to online server method...")
        generate_with_online_server()
    
    print("\n" + "=" * 60)
    print("Done! You can now view the diagrams in docs/images/")
    print("=" * 60)


if __name__ == "__main__":
    main()
