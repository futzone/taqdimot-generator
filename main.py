import json
import os
import requests
from io import BytesIO
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# --- DIZAYN KONFIGURATSIYASI ---
THEME_COLORS = {
    "primary": RGBColor(26, 77, 46),      # #1A4D2E (To'q yashil - Mavzuga mos)
    "secondary": RGBColor(45, 106, 79),   # #2D6A4F (O'rta yashil)
    "accent": RGBColor(255, 140, 0),      # #FF8C00 (To'q sariq - Urgu uchun)
    "text_dark": RGBColor(40, 40, 40),
    "text_light": RGBColor(255, 255, 255),
    "bg_light": RGBColor(245, 247, 250)
}

def get_placeholder_image(text, width=400, height=300):
    try:
        clean_text = text.replace(" ", "+")
        url = f"https://placehold.co/{width}x{height}/1A4D2E/FFFFFF/png?text={clean_text}"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return BytesIO(response.content)
    except:
        return None
    return None

class ModernPresentation:
    def __init__(self, json_data):
        self.prs = Presentation()
        self.data = json_data
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)

    def add_footer(self, slide, slide_number):
        left = Inches(0.5)
        top = Inches(7.0)
        width = Inches(12)
        height = Inches(0.4)
        
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        p = tf.paragraphs[0]
        student = self.data['metadata'].get('student', '')
        p.text = f"{student} | {self.data['metadata'].get('subject', 'Tarix')} | {slide_number}-sahifa"
        p.font.size = Pt(10)
        p.font.color.rgb = RGBColor(120, 120, 120)

    def create_title_slide(self, slide_data):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6]) 
        
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, self.prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = THEME_COLORS['primary']
        
        # Dekorativ element
        shape = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(9), Inches(-2), Inches(6), Inches(12))
        shape.rotation = 45
        shape.fill.solid()
        shape.fill.fore_color.rgb = THEME_COLORS['secondary']
        shape.line.fill.background()
        
        title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(3))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = slide_data.get("title", "").upper()
        p.font.size = Pt(48)
        p.font.bold = True
        p.font.color.rgb = THEME_COLORS['text_light']
        p.font.name = 'Arial Black'

        sub_box = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(8), Inches(1.5))
        tf = sub_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = slide_data.get("subtitle", "")
        p.font.size = Pt(24)
        p.font.color.rgb = RGBColor(220, 220, 220)

        auth = slide_data.get("author_block", {})
        auth_text = f"{auth.get('university', '')}\n{auth.get('group', '')} | {auth.get('student', '')}"
        
        auth_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(10), Inches(1))
        tf = auth_box.text_frame
        p = tf.paragraphs[0]
        p.text = auth_text
        p.font.size = Pt(14)
        p.font.color.rgb = THEME_COLORS['text_light']

    def create_standard_header(self, slide, title_text):
        header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, Inches(1.3))
        header.fill.solid()
        header.fill.fore_color.rgb = THEME_COLORS['primary']
        header.line.fill.background()

        tf = header.text_frame
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = THEME_COLORS['text_light']
        p.alignment = PP_ALIGN.LEFT
        tf.margin_left = Inches(0.5)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    def create_content_slide(self, slide_data, slide_num):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.create_standard_header(slide, slide_data.get("title", ""))

        content_type = slide_data.get("content_type")
        content = slide_data.get("content", [])
        
        keywords = slide_data.get("keywords", [])
        has_image = bool(keywords)
        
        text_width = Inches(7.5) if has_image else Inches(12)

        textbox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), text_width, Inches(5))
        tf = textbox.text_frame
        tf.word_wrap = True

        if content_type == "ORDERED_LIST":
            if isinstance(content, list):
                for i, item in enumerate(content, 1):
                    p = tf.add_paragraph()
                    p.text = f"{i}. {item}"
                    p.font.size = Pt(24)
                    p.font.bold = True
                    p.font.color.rgb = THEME_COLORS['text_dark']
                    p.space_after = Pt(20)
            else:
                p = tf.add_paragraph()
                p.text = str(content)

        elif content_type == "BULLET_POINTS":
            if isinstance(content, list):
                for item in content:
                    p = tf.add_paragraph()
                    p.text = f"➤  {item}"
                    p.font.size = Pt(22)
                    p.font.bold = True
                    p.font.color.rgb = THEME_COLORS['text_dark']
                    p.space_after = Pt(18)
            else:
                p = tf.add_paragraph()
                p.text = str(content)
        else: # PARAGRAPH
            p = tf.add_paragraph()
            p.text = "\n".join(content) if isinstance(content, list) else str(content)
            p.font.size = Pt(22)
            p.font.color.rgb = THEME_COLORS['text_dark']
            p.alignment = PP_ALIGN.JUSTIFY

        if has_image:
            img_stream = get_placeholder_image(keywords[0])
            if img_stream:
                try:
                    slide.shapes.add_picture(img_stream, Inches(8.2), Inches(1.8), width=Inches(4.5))
                except:
                    pass

        self.add_footer(slide, slide_num)

    # --- YANGI QO'SHILGAN: SUMMARY SLAYD UCHUN ALOHIDA FUNKSIYA ---
    def create_summary_slide(self, slide_data, slide_num):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.create_standard_header(slide, slide_data.get("title", "Xulosa"))

        # JSON da "summary_points" deb nomlangan, shuni o'qiymiz
        points = slide_data.get("summary_points", [])
        
        # Agar summary_points bo'sh bo'lsa, content ni tekshirib ko'ramiz
        if not points:
            points = slide_data.get("content", [])

        # Keng matn maydoni (rasmsiz)
        textbox = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11.3), Inches(5))
        tf = textbox.text_frame
        tf.word_wrap = True

        for point in points:
            p = tf.add_paragraph()
            # Summary uchun "Check" belgisi
            p.text = f"✅ {point}"
            p.font.size = Pt(24)
            p.font.bold = True
            p.font.color.rgb = THEME_COLORS['text_dark']
            p.space_after = Pt(24) # Qatorlar orasini kattaroq qilamiz
            p.level = 0

        self.add_footer(slide, slide_num)

    def create_timeline_slide(self, slide_data, slide_num):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.create_standard_header(slide, slide_data.get("title", ""))
        
        items = slide_data.get("timeline_items", [])
        start_y = 1.8
        
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2), Inches(start_y), Inches(0.05), Inches(5))
        line.fill.solid()
        line.fill.fore_color.rgb = THEME_COLORS['secondary']
        line.line.fill.background()

        for i, item in enumerate(items):
            current_y = start_y + (i * 0.9) # Biroz zichroq joylashtirish
            
            circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.6), Inches(current_y), Inches(0.85), Inches(0.85))
            circle.fill.solid()
            circle.fill.fore_color.rgb = THEME_COLORS['primary']
            
            cf = circle.text_frame
            cp = cf.paragraphs[0]
            # Agar yil uzun bo'lsa (YYYY-MM-DD), faqat yilni yoki oyni ko'rsatish mumkin,
            # lekin bu yerda sig'dirishga harakat qilamiz
            date_text = item.get("year", "")
            if len(date_text) > 7: # YYYY-MM-DD format bo'lsa
                cp.font.size = Pt(10)
            else:
                cp.font.size = Pt(14)
            
            cp.text = date_text
            cp.font.bold = True
            cp.font.color.rgb = THEME_COLORS['text_light']
            cp.alignment = PP_ALIGN.CENTER
            
            box = slide.shapes.add_textbox(Inches(2.7), Inches(current_y), Inches(10), Inches(0.8))
            tf = box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = item.get("event", "")
            p.font.size = Pt(18)
            p.font.bold = True
            p.font.color.rgb = THEME_COLORS['text_dark']

        self.add_footer(slide, slide_num)

    def create_comparison_slide(self, slide_data, slide_num):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.create_standard_header(slide, slide_data.get("title", ""))

        left_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.6), Inches(6), Inches(5.2))
        left_bg.fill.solid()
        left_bg.fill.fore_color.rgb = RGBColor(235, 240, 245)
        left_bg.line.color.rgb = THEME_COLORS['primary']
        
        ltf = left_bg.text_frame
        ltf.margin_top = Inches(0.2)
        ltf.margin_left = Inches(0.2)
        p = ltf.paragraphs[0]
        p.text = slide_data.get("left_title", "")
        p.font.bold = True
        p.font.size = Pt(22)
        p.font.color.rgb = THEME_COLORS['primary']
        p.alignment = PP_ALIGN.CENTER
        for point in slide_data.get("left_points", []):
            p = ltf.add_paragraph()
            p.text = "• " + point
            p.font.size = Pt(18)
            p.font.color.rgb = THEME_COLORS['text_dark']
            p.space_before = Pt(10)

        right_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(6), Inches(5.2))
        right_bg.fill.solid()
        right_bg.fill.fore_color.rgb = RGBColor(240, 250, 240)
        right_bg.line.color.rgb = THEME_COLORS['secondary']

        rtf = right_bg.text_frame
        rtf.margin_top = Inches(0.2)
        rtf.margin_left = Inches(0.2)
        p = rtf.paragraphs[0]
        p.text = slide_data.get("right_title", "")
        p.font.bold = True
        p.font.size = Pt(22)
        p.font.color.rgb = THEME_COLORS['secondary']
        p.alignment = PP_ALIGN.CENTER
        for point in slide_data.get("right_points", []):
            p = rtf.add_paragraph()
            p.text = "• " + point
            p.font.size = Pt(18)
            p.font.color.rgb = THEME_COLORS['text_dark']
            p.space_before = Pt(10)

        self.add_footer(slide, slide_num)

    def create_quote_slide(self, slide_data, slide_num):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, self.prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = THEME_COLORS['primary']
        
        box = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(10.3), Inches(3))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"“{slide_data.get('quote_text', '')}”"
        p.font.size = Pt(32)
        p.font.italic = True
        p.font.bold = True
        p.font.color.rgb = THEME_COLORS['text_light']
        p.alignment = PP_ALIGN.CENTER
        
        auth = slide.shapes.add_textbox(Inches(6), Inches(5.5), Inches(5), Inches(1))
        tf = auth.text_frame
        p = tf.paragraphs[0]
        p.text = f"— {slide_data.get('quote_author', '')}"
        p.font.size = Pt(20)
        p.font.color.rgb = THEME_COLORS['secondary']
        p.alignment = PP_ALIGN.RIGHT

        self.add_footer(slide, slide_num)

    def create_final_slide(self):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, self.prs.slide_width, self.prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = THEME_COLORS['primary']

        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.3), Inches(2))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = "E'TIBORINGIZ UCHUN RAHMAT!"
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = THEME_COLORS['text_light']
        p.alignment = PP_ALIGN.CENTER

        student_name = self.data['metadata'].get('student', 'Talaba')
        sub_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(11.3), Inches(1))
        tf = sub_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"Tayyorladi: {student_name}"
        p.font.size = Pt(24)
        p.font.color.rgb = THEME_COLORS['secondary']
        p.alignment = PP_ALIGN.CENTER

        ref_box = slide.shapes.add_textbox(Inches(1), Inches(6.5), Inches(11.3), Inches(1))
        tf = ref_box.text_frame
        p = tf.paragraphs[0]
        p.text = "Foydalanilgan adabiyotlar: Wikipedia, Ziyo.uz, WorldHistory.org va boshqa tarixiy manbalar."
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(200, 200, 200)
        p.alignment = PP_ALIGN.CENTER

    def generate(self, output_file):
        slides = self.data.get("slides", [])
        for s in slides:
            l_type = s.get("layout_type")
            s_num = s.get("slide_number")

            if l_type == "TITLE_SLIDE":
                self.create_title_slide(s)
            elif l_type == "TIMELINE":
                self.create_timeline_slide(s, s_num)
            elif l_type == "COMPARISON":
                self.create_comparison_slide(s, s_num)
            elif l_type == "QUOTE":
                self.create_quote_slide(s, s_num)
            # BU YERDA SUMMARY UCHUN ALOHIDA TEKSHIRUV:
            elif l_type == "SUMMARY":
                self.create_summary_slide(s, s_num)
            else:
                self.create_content_slide(s, s_num)
        
        self.create_final_slide()
        self.prs.save(output_file)

def batch_process():
    input_folder = "presentations_historiography"
    output_folder = "results/tarix-shunosligi"

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    if not os.path.exists(input_folder):
        print(f"❌ Xatolik: '{input_folder}' papkasi topilmadi.")
        return

    files = [f for f in os.listdir(input_folder) if f.endswith('.json')]

    if not files:
        print(f"⚠️ '{input_folder}' papkasida JSON fayllar topilmadi.")
        return

    print(f"📂 Topildi: {len(files)} ta JSON fayl. Jarayon boshlanmoqda...")

    for filename in files:
        json_path = os.path.join(input_folder, filename)
        pptx_name = filename.replace('.json', '.pptx')
        output_path = os.path.join(output_folder, pptx_name)
        
        print(f"⏳ Qayta ishlanmoqda: {filename}...")
        
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            generator = ModernPresentation(data)
            generator.generate(output_path)
            print(f"✅ Tayyor: {output_path}")
            
        except Exception as e:
            print(f"❌ Xatolik yuz berdi ({filename}): {e}")

if __name__ == "__main__":
    batch_process()