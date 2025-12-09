# Tarix Taqdimotlari Generatori

Bu loyiha tarix mavzulari bo'yicha avtomatik ravishda PowerPoint taqdimotlari yaratish uchun mo'ljallangan.

## 📋 Loyiha Haqida

Ushbu loyiha yordamida JSON formatidagi ma'lumotlardan professional va zamonaviy dizayndagi PowerPoint taqdimotlari yaratiladi. Loyiha O'zbekiston va jahon tarixi mavzulari uchun maxsus ishlab chiqilgan.

## 📁 Loyiha Tuzilishi

```
5-semestr/
├── main.py                          # Asosiy PPTX generator dasturi
├── generate_pptx.py                 # Wikimedia rasmlar bilan generator
├── add_images.py                    # JSON fayllariga rasm URL qo'shish
├── generate_historiography.py       # Tarixshunoslik mavzulari generatori
├── theme_src/                       # Mavzular ro'yxati
│   ├── jahon-tarixi.md             # Jahon tarixi mavzulari (15 ta)
│   ├── uzbek-tarixi.md             # O'zbekiston tarixi mavzulari (15 ta)
│   └── uz.md                       # Tarixshunoslik mavzulari (10 ta)
├── presentations/                   # Jahon tarixi JSON fayllari (15 ta)
├── presentations_uzbek/             # O'zbekiston tarixi JSON fayllari (15 ta)
├── presentations_historiography/    # Tarixshunoslik JSON fayllari (10 ta)
└── results/                        # Yaratilgan PPTX fayllar
```

## 🎯 Asosiy Fayl: main.py

`main.py` - bu loyihaning asosiy dasturi bo'lib, JSON formatidagi ma'lumotlardan PowerPoint taqdimotlari yaratadi.

### Xususiyatlar:

#### 1. **Zamonaviy Dizayn**
- Yashil ranglar palitrasida professional dizayn
- Gradient fonlar va dekorativ elementlar
- Har bir slayd turi uchun maxsus dizayn

#### 2. **Slayd Turlari**
- **TITLE_SLIDE** - Muqova slayd (sarlavha, talaba, universitet)
- **SECTION_HEADER** - Bo'lim sarlavhasi (mavzu rejasi)
- **TITLE_AND_CONTENT** - Mazmunli slaydlar (matn + rasm)
- **TIMELINE** - Xronologik voqealar chizig'i
- **COMPARISON** - Ikki tomon taqqoslash
- **QUOTE** - Iqtibos slayd
- **SUMMARY** - Xulosa slayd (✅ belgilar bilan)

#### 3. **Avtomatik Rasmlar**
- Placeholder rasmlar (placehold.co xizmati)
- Keywords asosida avtomatik rasm qo'shish
- Rasm mavjud bo'lmasa, matn kengroq joylanadi

#### 4. **Footer va Formatlash**
- Har bir slaydda talaba nomi, fan, sahifa raqami
- To'g'ri matn o'rash (word wrap)
- Professional shrift va o'lchamlar

### Rang Sxemasi:

```python
THEME_COLORS = {
    "primary": RGBColor(26, 77, 46),      # To'q yashil
    "secondary": RGBColor(45, 106, 79),   # O'rta yashil
    "accent": RGBColor(255, 140, 0),      # To'q sariq
    "text_dark": RGBColor(40, 40, 40),    # Qora matn
    "text_light": RGBColor(255, 255, 255) # Oq matn
}
```

## 📄 JSON Fayllar Tuzilishi

Har bir JSON fayl quyidagi tuzilishga ega:

```json
{
  "metadata": {
    "university": "Universitet nomi",
    "group": "Guruh",
    "student": "Talaba ismi",
    "subject": "Fan nomi",
    "topic": "Mavzu",
    "min_slides": 10,
    "language": "uz"
  },
  "slides": [
    {
      "slide_number": 1,
      "layout_type": "TITLE_SLIDE",
      "title": "Sarlavha",
      "subtitle": "Qo'shimcha sarlavha",
      "author_block": { ... }
    },
    {
      "slide_number": 2,
      "layout_type": "SECTION_HEADER",
      "title": "Mavzu Rejasi",
      "content_type": "ORDERED_LIST",
      "content": ["1-band", "2-band", ...]
    },
    ...
  ]
}
```

### Slayd Turlari va Parametrlari:

#### TITLE_SLIDE (Muqova)
```json
{
  "layout_type": "TITLE_SLIDE",
  "title": "Asosiy sarlavha",
  "subtitle": "Qo'shimcha sarlavha",
  "author_block": {
    "student": "Talaba",
    "group": "Guruh",
    "university": "Universitet"
  }
}
```

#### TIMELINE (Xronologiya)
```json
{
  "layout_type": "TIMELINE",
  "title": "Voqealar chizig'i",
  "timeline_items": [
    {"year": "1492", "event": "Voqea tavsifi"},
    {"year": "1500", "event": "Boshqa voqea"}
  ]
}
```

#### COMPARISON (Taqqoslash)
```json
{
  "layout_type": "COMPARISON",
  "title": "Taqqoslash",
  "left_title": "Chap tomon",
  "left_points": ["Nuqta 1", "Nuqta 2"],
  "right_title": "O'ng tomon",
  "right_points": ["Nuqta 1", "Nuqta 2"]
}
```

#### SUMMARY (Xulosa)
```json
{
  "layout_type": "SUMMARY",
  "title": "Xulosa",
  "summary_points": [
    "Birinchi xulosa",
    "Ikkinchi xulosa",
    "Uchinchi xulosa"
  ]
}
```

## 📚 Mavzular (Themes)

### 1. Jahon Tarixi (15 mavzu)
**Fayl:** `theme_src/jahon-tarixi.md`  
**JSON papka:** `presentations/`

Mavzular:
- Geografik kashfiyotlar va mustamlakachilik
- Buyuk tadqiqotchilar (Kolumb, Da Gama, Magellan)
- Martin Lyuter va 95 tezisi
- Angliya burjua inqilobi
- Fransiya burjua inqilobi
- Inson va fuqaro huquqlari deklaratsiyasi
- va boshqalar...

### 2. O'zbekiston Tarixi (15 mavzu)
**Fayl:** `theme_src/uzbek-tarixi.md`  
**JSON papka:** `presentations_uzbek/`

Mavzular:
- Turkistonda muhtoriyatchilik harakatlari
- Istiqlolchilik harakatlari va basmachi
- Xiva va Buxoro tugatilishi
- Harbiy kommunizm siyosati
- Jamoatlashtirish va oqibatlari
- Ikkinchi jahon urushi
- va boshqalar...

### 3. Tarixshunoslik (10 mavzu)
**Fayl:** `theme_src/uz.md`  
**JSON papka:** `presentations_historiography/`

Mavzular:
- Buxoro xonligi siyosiy tarixi tarixshunosligi
- Xiva xonligi iqtisodiy tarixi tarixshunosligi
- Qo'qon xonligi diplomatik aloqalari tarixshunosligi
- va boshqalar...

## 🚀 Foydalanish

### 1. PPTX Yaratish

Barcha JSON fayllardan PPTX yaratish:

```bash
python main.py
```

Bu buyruq:
- `presentations_historiography/` papkasidagi barcha JSON fayllarni o'qiydi
- Har biridan PPTX taqdimot yaratadi
- Natijalarni `results/tarix-shunosligi/` papkasiga saqlaydi

### 2. Boshqa Papkalardan Yaratish

`main.py` faylidagi `batch_process()` funksiyasida papka nomini o'zgartiring:

```python
def batch_process():
    input_folder = "presentations"  # yoki "presentations_uzbek"
    output_folder = "results/jahon-tarixi"  # yoki boshqa nom
    ...
```

### 3. Wikimedia Rasmlar Bilan

Haqiqiy tarixiy rasmlar bilan taqdimot yaratish:

```bash
python generate_pptx.py
```

Bu dastur:
- Wikimedia Commons dan rasmlar qidiradi
- Keywords asosida mos rasmlarni yuklab oladi
- Professional taqdimotlar yaratadi

**Eslatma:** Internet aloqasi kerak va biroz ko'proq vaqt oladi.

## 🎨 Dizayn Xususiyatlari

### Muqova Slayd
- Gradient yashil fon
- Katta, qalin sarlavha (48pt)
- Dekorativ uchburchak shakl
- Universitet, guruh, talaba ma'lumotlari

### Mazmunli Slaydlar
- Yashil header (sarlavha qismi)
- Matn + rasm joylashuvi (agar rasm bo'lsa)
- Professional shriftlar va o'lchamlar
- To'g'ri matn o'rash

### Xronologiya Slayd
- Vertikal yashil chiziq
- Doira ichida yillar
- Voqealar tavsifi
- Ixcham va tushunarli

### Taqqoslash Slayd
- Ikki rangli panel (yashil va ko'k)
- Chap va o'ng tomonlar
- Aniq farqlar ko'rsatish

### Xulosa Slayd
- ✅ belgilar bilan
- Katta shrift (24pt)
- Barcha asosiy xulosalar

## 📊 Statistika

- **Jami JSON fayllar:** 40 ta (15 + 15 + 10)
- **Jami slaydlar:** ~450-500 ta
- **Tillar:** O'zbek
- **Format:** JSON → PPTX
- **Dizayn:** Zamonaviy, professional

## 🔧 Texnik Talablar

### Kerakli Kutubxonalar:

```bash
pip install python-pptx
pip install Pillow
pip install requests
```

yoki:

```bash
pip install -r requirements.txt
```

### Python Versiyasi:
- Python 3.7 yoki yuqori

## 📝 Yangi Mavzu Qo'shish

1. **Mavzu faylini yarating** (`theme_src/` papkada)
2. **JSON yarating** (template asosida)
3. **Tegishli papkaga joylashtiring**
4. **main.py ni ishga tushiring**

### JSON Template:

```json
{
  "metadata": {
    "university": "Universitet",
    "group": "Guruh",
    "student": "Talaba",
    "subject": "Fan",
    "topic": "Mavzu",
    "min_slides": 10,
    "language": "uz"
  },
  "slides": [
    // Slaydlar ro'yxati
  ]
}
```

## 🎓 Muallif
[qahorovz](https://t.me/qahorovz)

## 📞 Yordam

Agar savol yoki muammo bo'lsa:
1. `README.md` faylni qayta o'qing
2. JSON fayllar tuzilishini tekshiring
3. `main.py` dagi izohlarni o'qing

## 🔄 Yangilanishlar

### Versiya 2.0
- ✅ SUMMARY slayd turi qo'shildi
- ✅ Zamonaviy yashil dizayn
- ✅ Avtomatik rasmlar
- ✅ Tarixshunoslik mavzulari
- ✅ Batch processing

### Versiya 1.0
- ✅ Asosiy PPTX generator
- ✅ 6 xil slayd turi
- ✅ JSON dan o'qish
- ✅ Professional dizayn

---

**Loyiha muvaffaqiyatli yaratildi! 🎉**

Barcha taqdimotlar zamonaviy dizayn va to'liq mazmun bilan tayyor.
