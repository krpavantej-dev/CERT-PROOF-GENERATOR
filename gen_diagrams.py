#!/usr/bin/env python3
"""
Simple PlantUML Diagram Generator using plantuml library.
"""

import plantuml
from pathlib import Path

DIAGRAMS_DIR = Path(__file__).parent / "docs" / "diagrams"
OUTPUT_DIR = Path(__file__).parent / "docs" / "images"

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Create server instance
    server = plantuml.PlantUML(url='http://www.plantuml.com/plantuml/png/')
    
    puml_files = sorted(DIAGRAMS_DIR.glob("*.puml"))
    print(f"Found {len(puml_files)} diagram files\n")
    
    for puml_file in puml_files:
        output_file = OUTPUT_DIR / f"{puml_file.stem}.png"
        print(f"Processing: {puml_file.name}...", end=" ")
        
        try:
            server.processes_file(str(puml_file), outfile=str(output_file))
            size_kb = output_file.stat().st_size / 1024
            print(f"OK ({size_kb:.1f} KB)")
        except Exception as e:
            print(f"FAIL: {e}")
    
    print(f"\nDone! Images saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
