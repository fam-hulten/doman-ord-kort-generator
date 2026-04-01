#!/usr/bin/env python3
"""
Doman Ord Kort - AI-genererade kort för språkinlärning

Usage:
    python doman_generator.py generate --ord "apa"
    python doman_generator.py generate --lista ./ord.txt
    python doman_generator.py pdf --images ./bilder --output ./kort.pdf
    
Dependencies:
    pip install Pillow reportlab
    
    # Eller med ImageMagick (om tillgängligt):
    # convert image1.png image2.png +page -resize 800x600 output.pdf
"""

import argparse
import os
import subprocess
import json
from pathlib import Path
from typing import List, Optional

# Standard-prompt mall för Doman-kort (STRUKTURERAD)
DOMAN_PROMPT = "ett realistiskt foto av {ord} på ren vit bakgrund, hög kontrast, barnvänlig, centrerad, skarp, inga shadow, inga reflektioner"

class DomanGenerator:
    def __init__(self, output_dir: str = "./output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.generated_images = []
    
    def generate_prompt(self, ordet: str) -> str:
        """Genererar en Doman-prompt för ett ord."""
        return DOMAN_PROMPT.format(ord=ordet)
    
    def generate_image(self, ordet: str) -> Path:
        """
        Genererar en Doman-bild för ett ord.
        
        OBS: Använder OpenClaw image_generate verktyget.
        Detta är bara en wrapper för att spara sökvägen.
        """
        prompt = self.generate_prompt(ordet)
        output_path = self.output_dir / f"{ordet}.png"
        
        print(f"🎨 Genererar: {ordet}")
        print(f"   Prompt: {prompt}")
        print(f"   → {output_path}")
        
        self.generated_images.append({
            "ord": ordet,
            "prompt": prompt,
            "path": str(output_path),
            "status": "pending"  # image_generate görsjälva genereringen
        })
        
        return output_path
    
    def generate_batch(self, ord_lista: List[str]) -> List[dict]:
        """Genererar batch av bilder."""
        for ordet in ord_lista:
            self.generate_image(ordet)
        return self.generated_images
    
    def create_pdf(self, images_dir: str, output_pdf: str, 
                   card_width: float = 10.0,  # cm
                   card_height: float = 7.0,  # cm
                   cards_per_row: int = 3) -> bool:
        """
        Skapar PDF med Doman-kort.
        
        Använder Pillow för bildbehandling och ReportLab för PDF.
        """
        try:
            from PIL import Image
            from reportlab.lib.pagesizes import A4
            from reportlab.pdfgen import canvas
        except ImportError as e:
            print(f"❌ Saknar beroende: {e}")
            print("   Installera med: pip install Pillow reportlab")
            return False
        
        images_path = Path(images_dir)
        image_files = sorted(images_path.glob("*.png"))
        
        if not image_files:
            print(f"❌ Inga bilder hittade i {images_dir}")
            return False
        
        # Skapa PDF
        c = canvas.Canvas(output_pdf, pagesize=A4)
        page_width, page_height = A4
        
        x_margin = 1.0  # cm
        y_margin = 1.0
        x_spacing = 0.3
        y_spacing = 0.3
        
        x = x_margin
        y = page_height - y_margin - card_height
        
        cards_on_row = 0
        
        for img_file in image_files:
            # Ladda och skalera bild
            img = Image.open(img_file)
            
            # Beräkna skalning för att passa kort-storleken
            aspect = img.width / img.height
            if aspect > card_width / card_height:
                # Bilden är för bred
                new_width = card_width
                new_height = card_width / aspect
            else:
                # Bilden är för hög
                new_height = card_height
                new_width = card_height * aspect
            
            # Rita bild
            c.drawImage(str(img_file), 
                       x * 72 / 2.54,  # cm to points
                       y * 72 / 2.54,
                       width=new_width * 72 / 2.54,
                       height=new_height * 72 / 2.54)
            
            x += card_width + x_spacing
            cards_on_row += 1
            
            if cards_on_row >= cards_per_row:
                x = x_margin
                y -= card_height + y_spacing
                cards_on_row = 0
                
                if y < y_margin:
                    c.showPage()
                    y = page_height - y_margin - card_height
        
        c.save()
        print(f"✅ PDF skapad: {output_pdf}")
        return True
    
    def save_manifest(self, manifest_path: Optional[str] = None) -> Path:
        """Sparar manifest med alla genererade bilder."""
        if manifest_path is None:
            manifest_path = self.output_dir / "manifest.json"
        
        with open(manifest_path, "w") as f:
            json.dump(self.generated_images, f, indent=2, ensure_ascii=False)
        
        print(f"📋 Manifest sparat: {manifest_path}")
        return manifest_path


def main():
    parser = argparse.ArgumentParser(description="Doman Ord Kort Generator")
    subparsers = parser.add_subparsers(dest="command", help="Kommandon")
    
    # Generate kommando
    gen_parser = subparsers.add_parser("generate", help="Generera en eller flera bilder")
    gen_parser.add_argument("--ord", help="Enstaka ord")
    gen_parser.add_argument("--lista", help="Fil med ord (ett per rad)")
    gen_parser.add_argument("--output", default="./output", help="Output-katalog")
    
    # PDF kommando
    pdf_parser = subparsers.add_parser("pdf", help="Skapa PDF från bilder")
    pdf_parser.add_argument("--images", required=True, help="Katalog med bilder")
    pdf_parser.add_argument("--output", default="./doman_kort.pdf", help="Output PDF")
    
    args = parser.parse_args()
    
    if args.command == "generate":
        generator = DomanGenerator(args.output)
        
        ord_lista = []
        if args.ord:
            ord_lista = [args.ord]
        elif args.lista:
            with open(args.lista) as f:
                ord_lista = [rad.strip() for rad in f if rad.strip()]
        else:
            print("Ange --ord eller --lista")
            return
        
        generator.generate_batch(ord_lista)
        generator.save_manifest()
        
    elif args.command == "pdf":
        generator = DomanGenerator()
        generator.create_pdf(args.images, args.output)
        
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
