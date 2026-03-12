from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
import os

class PDFGenerator:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        # Windows standard Japanese font
        self.font_path = "C:/Windows/Fonts/msgothic.ttc" # MS Gothic
        self.font_name = "MS-Gothic"
        
        if os.path.exists(self.font_path):
            pdfmetrics.registerFont(TTFont(self.font_name, self.font_path))
        else:
            self.font_name = "Helvetica" # Fallback (no Japanese support)

    def generate_notice(self, landlord_info, summary_data, detailed_sales):
        """
        Generates a 支払通知書 (Payment Notice) PDF for a specific landlord.
        """
        landlord_id = landlord_info['Landlord ID']
        filename = f"支払通知書_{landlord_info['Landlord Name']}_{landlord_id}.pdf"
        filepath = os.path.join(self.output_dir, filename)

        c = canvas.Canvas(filepath, pagesize=A4)
        width, height = A4

        # Title
        c.setFont(self.font_name, 20)
        c.drawCentredString(width/2, height - 50, "支払通知書")

        # Landlord Info
        c.setFont(self.font_name, 12)
        c.drawString(50, height - 100, f"宛先: {landlord_info['Landlord Name']} 様")
        c.drawString(50, height - 115, f"大家ID: {landlord_id}")

        # Summary Table
        c.setFont(self.font_name, 14)
        c.drawString(50, height - 160, "【支払概要】")
        
        data = [
            ["項目", "金額 (円)"],
            ["総売上", f"{summary_data['Sales']:,.0f}"],
            ["運営代行手数料", f"{summary_data['Commission Amount']:,.0f}"],
            ["お振込金額", f"{summary_data['Net Payment']:,.0f}"]
        ]
        
        table = Table(data, colWidths=[150, 100])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, -1), self.font_name),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        table.wrapOn(c, width, height)
        table.drawOn(c, 50, height - 260)

        # Bank Info
        c.setFont(self.font_name, 10)
        c.drawString(50, height - 300, f"振込先: {landlord_info.get('Bank Info', 'N/A')}")

        # Details Table
        c.setFont(self.font_name, 12)
        c.drawString(50, height - 350, "【売上詳細】")
        
        details = [["物件名", "売上", "手数料率"]]
        for _, row in detailed_sales.iterrows():
            details.append([row['Property Name'], f"{row['Sales']:,.0f}", f"{row['Commission %']*100}%"])

        detailed_table = Table(details, colWidths=[200, 100, 80])
        detailed_table.setStyle(TableStyle([
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('FONTNAME', (0, 0), (-1, -1), self.font_name),
        ]))
        detailed_table.wrapOn(c, width, height)
        detailed_table.drawOn(c, 50, height - 350 - (len(details)*20))

        c.save()
        return filepath
