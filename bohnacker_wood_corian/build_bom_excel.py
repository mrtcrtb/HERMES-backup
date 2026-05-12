#!/usr/bin/env python3
"""
Bohnacker Wood Corian - VS DrawerBase V3 Satin Pink 53
Oluşturulma: 12.05.2026
Kaynak: 01_71096623_VS_DRAWER_BASE_V3_HOP_HG_BOM.xlsx (Sheet2)
openpyxl ile yazılmıştır.
"""
from openpyxl import Workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              GradientFill)
from openpyxl.utils import get_column_letter

# ─── SABİTLER ────────────────────────────────────────────────────────────────
DIZIN = "/mnt/c/Users/mrtcr/Documents/HERMES/bohnacker_wood_corian"
CIKIS = f"{DIZIN}/BOM_Analiz_71096623_VS_DrawerBase.xlsx"

EUR_TL = 51.0
FIRE_ORAN = 0.04
KOMISYON_ORAN = 0.10

# Renkler
PINK   = PatternFill("solid", fgColor="D9A0B0")   # açık pembe
BLUE_H = PatternFill("solid", fgColor="1F4E79")   # koyu mavi (header)
WHITE  = PatternFill("solid", fgColor="FFFFFF")
GREY   = PatternFill("solid", fgColor="F2F2F2")
YELLOW = PatternFill("solid", fgColor="FFF2CC")
GREEN  = PatternFill("solid", fgColor="E2EFDA")
SECT   = PatternFill("solid", fgColor="D6DCE4")   # section header

def thin_border():
    s = Side(style="thin", color="000000")
    return Border(left=s, right=s, top=s, bottom=s)

def wrap_center(cell):
    cell.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")

def wrap_left(cell):
    cell.alignment = Alignment(wrap_text=True, horizontal="left", vertical="center")

def set_row_height(ws, row, h):
    ws.row_dimensions[row].height = h

def header_cell(cell, text, bg=BLUE_H, fg="FFFFFF", bold=True, size=11):
    cell.value = text
    cell.font = Font(bold=bold, color=fg, size=size)
    cell.fill = bg
    cell.border = thin_border()
    wrap_center(cell)

def data_cell(cell, value, bold=False, align="left", bg=None, number_format=None):
    cell.value = value
    cell.font = Font(bold=bold)
    cell.fill = bg if bg else PatternFill("solid", fgColor="FFFFFF")
    cell.border = thin_border()
    if align == "center":
        wrap_center(cell)
    elif align == "right":
        cell.alignment = Alignment(wrap_text=True, horizontal="right", vertical="center")
    else:
        wrap_left(cell)
    if number_format:
        cell.number_format = number_format

def section_row(ws, row_num, text, ncols=13):
    ws.row_dimensions[row_num].height = 20
    for c in range(1, ncols+1):
        cell = ws.cell(row=row_num, column=c)
        cell.fill = SECT
        cell.border = thin_border()
    ws.cell(row=row_num, column=1).value = text
    ws.cell(row=row_num, column=1).font = Font(bold=True, size=10)
    ws.cell(row=row_num, column=1).alignment = Alignment(wrap_text=True, horizontal="left", vertical="center")

# ─── BOM KALEMLERİ ──────────────────────────────────────────────────────────
# (parca_adi, malzeme_kodu, malzeme_tanim, en_m, boy_m, ozgul_ag, adet, psc, birim, birim_fiyat_eur, kaynak)
BOM_KALEMLERI = [
    # KASA GÖVDE ─────────────────────────────────────────────────────────────
    ("[Sh4/P1] Üst Panel — 53×21\" HoP HG MDF 2-yüz lake",
     "hammdf18", "Ham MDF 18mm — gövde üst (Shroud altı)",
     1.346, 0.534, 13.5, 1, 0.718764, "m²", 6.81, "RAW"),
    ("[Sh4/P1] Alt Panel — 53×21\" HoP HG MDF 2-yüz lake",
     "hammdf18", "Ham MDF 18mm — gövde alt taban",
     1.346, 0.534, 13.5, 1, 0.718764, "m²", 6.81, "RAW"),
    ("[Sh4/P1] Sol Yan Panel — 21×37.5\" HoP HG MDF 2-yüz",
     "hammdf18", "Ham MDF 18mm — sol yan duvar",
     0.534, 0.953, 13.5, 1, 0.508902, "m²", 6.81, "RAW"),
    ("[Sh4/P1] Sağ Yan Panel — 21×37.5\" HoP HG MDF 2-yüz",
     "hammdf18", "Ham MDF 18mm — sağ yan duvar",
     0.534, 0.953, 13.5, 1, 0.508902, "m²", 6.81, "RAW"),
    ("[Sh3/P3] Arka Panel — 51×38\" HDF 6mm HoP 1-yüz",
     "hammdf6", "Ham MDF/HDF 6mm — arka panel (M-2 Nova White)",
     1.295, 0.965, 4.5, 1, 1.249675, "m²", 2.49, "RAW"),
    # ÇEKMECE KUTULARI ×4 ────────────────────────────────────────────────────
    ("[Sh4/P2] Çekmece Ön Panel 51×5\" (×8 ad — 4 çekmece × 2 ön+arka)",
     "kontrplak12-bm", "Kontrplak Birch/Maple 12mm — çekmece ön/arka",
     1.295, 0.127, 8.4, 8, 1.315720, "m²", 9.80, "WEB"),
    ("[Sh4/P2] Çekmece Yan Panel 19.813×5\" (×8 ad — 4 çekmece × 2 yan)",
     "kontrplak12-bm", "Kontrplak Birch/Maple 12mm — çekmece yan",
     0.503, 0.127, 8.4, 8, 0.511048, "m²", 9.80, "WEB"),
    ("[Sh4/P2] Çekmece Taban 51×19.813\" (×4 ad — HDF 3mm)",
     "hammdf3", "Ham MDF/HDF 3mm — çekmece tabanı",
     1.295, 0.503, 2.25, 4, 2.605540, "m²", 2.04, "RAW"),
    ("[Sh4/P8] Çekmece Yüzü 51.108×5.5\" PW-2 HoP HG (×4)",
     "thermo-pvc-hg", "Thermoform PVC HG kaplama (Drawer Face PW-2)",
     1.298, 0.140, 1.5, 4, 0.726880, "m²", 24.0, "WEB"),
    # SHROUD ─────────────────────────────────────────────────────────────────
    ("[Sh4/P3] Shroud Blank 12L 145×21.063\" HoP-HG (×1)",
     "thermo-pvc-hg", "Thermoform PVC HG kaplama — üst kabuk (PW-1)",
     3.683, 0.535, 1.5, 1, 1.970405, "m²", 24.0, "WEB"),
    # BOYAMA ─────────────────────────────────────────────────────────────────
    ("[Sh1+4] Hint of Pink HG Lake — Kasa Dış Yüzey Boyama",
     "lake-hg-hop", "Lake Boya HoP HG (PNT-1 B.M. 90% Sheen)",
     1.0, 8.5, 0.3, 1, 8.500, "m²", 12.5, "EST"),
    # KENAR BANDI ────────────────────────────────────────────────────────────
    ("[Sh1+4] PVC Kenar Bandı 1mm Hint of Pink — Drawer Face 4×4 kenar",
     "pvc-eb-1mm-pnk", "PVC Kenar Bandı 1mm × 24mm geniş (EB-1)",
     None, 11.5, None, 1, 11.500, "mt", 0.55, "EST"),
    # FOREX ──────────────────────────────────────────────────────────────────
    ("[Sh1] Sintra White 6mm — iç plaka destek (S-1)",
     "forex6", "PVC Sintra/Forex Köpük 6mm beyaz",
     1.22, 0.5, 4.8, 1, 0.610, "m²", 18.0, "WEB"),
    ("[Sh1] Sintra White 3mm — destek iç parça (S-2)",
     "forex3", "PVC Sintra/Forex Köpük 3mm beyaz",
     0.6, 0.4, 2.4, 1, 0.240, "m²", 11.0, "WEB"),
    # DONANIM ────────────────────────────────────────────────────────────────
    ("[Sh4/P2] Çekmece Rayı Undermount 500mm (×4 çift)",
     "drawer-slide-500", "Çekmece Rayı Undermount tam-uzayan 500mm",
     None, None, None, 4, 4.0, "set", 11.2, "WEB"),
    ("[Sh1/ALU-1] Alüminyum Köşebent 1¼×1¼×⅛\" — montaj köşesi",
     "alu-kosebent-32", "Alüminyum Köşebent 32×32×3mm — kasa montaj",
     None, 2.0, None, 1, 2.0, "mt", 3.4, "RAW"),
    ("[Sh1/LF-1] BIN STRIP 60\" Beyaz S-A Aydınlatma",
     "led-strip-60", "BIN STRIP / LED Şerit 60in Beyaz Self-Adhesive",
     None, None, None, 1, 1.0, "adet", 18.0, "WEB"),
    ("[Sh4/P4] Vida M6 Pan Head 25mm — 1/4-20×1\" PHD ZC",
     "scw-m6-pan-25", "Vida M6 Pan Head 25mm — gövde birleştirme",
     None, None, None, 16, 16.0, "adet", 0.08, "RAW"),
    ("[Sh4/P5] Vida Drywall #6×32mm",
     "scw-dw-6-32", "Vida Drywall #6 × 1¼\" — sabitleme",
     None, None, None, 6, 6.0, "adet", 0.04, "RAW"),
    ("[Sh4/P6] Rondela M10 OD50mm — 2\" OD for 3/8",
     "washer-m10", "Rondela M10 OD~50mm",
     None, None, None, 4, 4.0, "adet", 0.06, "RAW"),
    ("[Sh4/P7] Insert Nut M6 Type D — 1/4-20 13M",
     "insert-nut-m6", "Insert Nut M6 Type D — gömme somun",
     None, None, None, 16, 16.0, "adet", 0.18, "RAW"),
    # BY OTHERS ──────────────────────────────────────────────────────────────
    ("[Sh4/NOT] Tekerlek Ø60mm — BY OTHERS (bilgi amaçlı, maliyet 0)",
     "caster-60", "Tekerlek (Algood S4002 muhtemelen) — DAHİL DEĞİL",
     None, None, None, 4, 4.0, "adet", 0.0, "NOTE"),
]

def hesapla():
    rows = []
    toplam_eur = 0.0
    toplam_fire_eur = 0.0
    toplam_kg = 0.0

    for item in BOM_KALEMLERI:
        (parca_adi, mal_kodu, mal_tanim, en, boy, ozgul_ag, adet, psc, birim, bf_eur, kaynak) = item

        if kaynak == "NOTE":
            top_e = 0.0
            top_fe = 0.0
            top_kg = 0.0
        elif birim == "m²":
            top_e = round(psc * bf_eur, 2)
            top_fe = round(top_e * (1 + FIRE_ORAN), 2)
            top_kg = round(psc * ozgul_ag, 2)
        elif birim == "mt":
            top_e = round(psc * bf_eur, 2)
            top_fe = round(top_e * (1 + FIRE_ORAN), 2)
            top_kg = 0.0
        else:  # adet / set
            top_e = round(psc * bf_eur, 2)
            top_fe = round(top_e * (1 + FIRE_ORAN), 2)
            top_kg = 0.0

        toplam_eur += top_e
        toplam_fire_eur += top_fe
        toplam_kg += top_kg

        # Ölçü string
        if en and boy:
            olcu = f"{en*1000:.0f} × {boy*1000:.0f} mm"
        elif boy:
            olcu = f"{boy:.3f} mt"
        elif psc > 0:
            olcu = f"{psc:.0f} adet"
        else:
            olcu = "—"

        # Durum
        if kaynak == "RAW":
            durum = "Kesin ✓"
        elif kaynak == "EST":
            durum = "Tahmini ±15-25%"
        elif kaynak == "NOTE":
            durum = "BY OTHERS"
        else:
            durum = "WEB ±20%"

        rows.append({
            "parca": parca_adi,
            "kod": mal_kodu,
            "tanim": mal_tanim,
            "olcu": olcu,
            "adet": adet,
            "psc": psc,
            "birim": birim,
            "bf_eur": bf_eur,
            "top_eur": top_e,
            "top_fire_eur": top_fe,
            "kg": top_kg,
            "kaynak": kaynak,
            "durum": durum,
        })

    return rows, round(toplam_eur, 2), round(toplam_fire_eur, 2), round(toplam_kg, 2)


def olustur_excel():
    wb = Workbook()

    # ── SAYFA 1: BOM DETAY ────────────────────────────────────────────────────
    ws1 = wb.active
    ws1.title = "BOM Detay"

    # Sütun genişlikleri
    col_widths = [4, 52, 16, 38, 22, 5, 14, 6, 10, 12, 14, 10, 18]
    for i, w in enumerate(col_widths, 1):
        ws1.column_dimensions[get_column_letter(i)].width = w

    # Header satırı
    headers = ["#", "Parça Adı", "Malzeme Kodu", "Malzeme Tanımı", "Ölçü",
               "Adet", "Pcs (m²/mt/ad)", "Birim", "Birim €", "Toplam €",
               "Toplam € (Fire Dahil)", "Kg", "Durum"]
    ws1.row_dimensions[1].height = 36
    for c, h in enumerate(headers, 1):
        header_cell(ws1.cell(1, c), h, bg=BLUE_H)

    # BOM satırları
    bom_rows, top_eur, top_fire_eur, top_kg = hesapla()

    # Kategori bilgileri (0-indexed)
    kateg = {
        0:  ("▸ Sh1+4 / P1+4 — KASA GÖVDE (HoP HG MDF Lake)",          0),
        5:  ("▸ Sh4/P2 — ÇEKMECE KUTULARI ×4 (Birch/Maple Plywood)",    5),
        9:  ("▸ Sh1+4/P3 — SHROUD ÜST KABUK (Thermoform PVC HG)",       9),
        11: ("▸ Sh1+4 — KENAR BANDI ve PVC LEVHA",                      11),
        14: ("▸ Sh4/P4-7 — DONANIM & MEKANİZMA",                         14),
    }

    excel_row = 2
    for i, r in enumerate(bom_rows):
        # Kategori satırı?
        if i in kateg:
            section_row(ws1, excel_row, kateg[i][0])
            excel_row += 1

        ws1.row_dimensions[excel_row].height = 40

        data_cell(ws1.cell(excel_row, 1), i+1, align="center", bg=GREY)
        data_cell(ws1.cell(excel_row, 2), r["parca"])
        data_cell(ws1.cell(excel_row, 3), r["kod"], bg=GREY)
        data_cell(ws1.cell(excel_row, 4), r["tanim"])
        data_cell(ws1.cell(excel_row, 5), r["olcu"], align="center", bg=GREY)
        data_cell(ws1.cell(excel_row, 6), r["adet"], align="center")
        data_cell(ws1.cell(excel_row, 7), r["psc"], align="right", bg=GREY, number_format='#,##0.000')
        data_cell(ws1.cell(excel_row, 8), r["birim"], align="center")
        data_cell(ws1.cell(excel_row, 9), r["bf_eur"], align="right", number_format='#,##0.00')
        data_cell(ws1.cell(excel_row, 10), r["top_eur"], align="right", bg=GREY, number_format='#,##0.00')
        data_cell(ws1.cell(excel_row, 11), r["top_fire_eur"], align="right", number_format='#,##0.00')
        data_cell(ws1.cell(excel_row, 12), r["kg"], align="right", bg=GREY, number_format='#,##0.00')
        data_cell(ws1.cell(excel_row, 13), r["durum"], align="center")

        excel_row += 1

    # Toplam satırı
    ws1.row_dimensions[excel_row].height = 22
    for c in range(1, 14):
        cell = ws1.cell(excel_row, c)
        cell.fill = PatternFill("solid", fgColor="1F4E79")
        cell.font = Font(bold=True, color="FFFFFF", size=11)
        cell.border = thin_border()

    ws1.cell(excel_row, 2).value = "TOPLAM"
    ws1.cell(excel_row, 9).value = ""
    ws1.cell(excel_row, 10).value = top_eur
    ws1.cell(excel_row, 10).number_format = '#,##0.00'
    ws1.cell(excel_row, 10).alignment = Alignment(horizontal="right", vertical="center")
    ws1.cell(excel_row, 11).value = top_fire_eur
    ws1.cell(excel_row, 11).number_format = '#,##0.00'
    ws1.cell(excel_row, 11).alignment = Alignment(horizontal="right", vertical="center")
    ws1.cell(excel_row, 12).value = top_kg
    ws1.cell(excel_row, 12).number_format = '#,##0.00'
    ws1.cell(excel_row, 12).alignment = Alignment(horizontal="right", vertical="center")

    # Freeze panes
    ws1.freeze_panes = "A2"

    # ── SAYFA 2: ÖZET & FİYATLANDIRMA ────────────────────────────────────────
    ws2 = wb.create_sheet("Özet & Fiyat")
    ws2.column_dimensions["A"].width = 32
    ws2.column_dimensions["B"].width = 58

    # Başlık
    ws2.merge_cells("A1:B1")
    ws2.row_dimensions[1].height = 32
    cell = ws2.cell(1, 1)
    cell.value = "VS DrawerBase V3 Satin Pink 53 — BOM Analiz Özeti"
    cell.font = Font(bold=True, size=14, color="FFFFFF")
    cell.fill = BLUE_H
    cell.alignment = Alignment(horizontal="center", vertical="center")

    def ozet_row(ws, row, label, value, bg=None, bold_val=False):
        ws.row_dimensions[row].height = 18
        lc = ws.cell(row, 1)
        lc.value = label
        lc.font = Font(bold=True, size=10)
        lc.fill = bg or PatternFill("solid", fgColor="D6DCE4")
        lc.border = thin_border()
        lc.alignment = Alignment(vertical="center")
        vc = ws.cell(row, 2)
        vc.value = value
        vc.font = Font(bold=bold_val, size=10)
        vc.fill = bg or PatternFill("solid", fgColor="FFFFFF")
        vc.border = thin_border()
        vc.alignment = Alignment(vertical="center", wrap_text=True)

    r = 2
    ws2.row_dimensions[r].height = 20
    ws2.merge_cells(f"A{r}:B{r}")
    h = ws2.cell(r, 1)
    h.value = "PROJE BİLGİLERİ"
    h.font = Font(bold=True, size=11, color="FFFFFF")
    h.fill = PatternFill("solid", fgColor="2E75B6")
    h.alignment = Alignment(horizontal="center", vertical="center")
    r += 1

    ozet_row(ws2, r, "Proje", "VS DrawerBase V3 Satin Pink 53"); r += 1
    ozet_row(ws2, r, "Çizim No", "71096623 (Arch: VDB4-V3-HoPHG)"); r += 1
    ozet_row(ws2, r, "Müşteri", "Victoria's Secret / Bohnacker"); r += 1
    ozet_row(ws2, r, "Tarih", "12.05.2026"); r += 1
    ozet_row(ws2, r, "Boyutlar (m)", "1346 × 622 × 965 mm"); r += 1
    ozet_row(ws2, r, "Boyutlar (inç)", "53\" × 24.5\" × 38\""); r += 1
    ozet_row(ws2, r, "EUR/ TL Kur", "51"); r += 1
    ozet_row(ws2, r, "Fire Oranı", "%4 (oto hesaplanır)"); r += 1
    ozet_row(ws2, r, "Komisyon Oranı", "%10"); r += 1
    r += 1

    ws2.row_dimensions[r].height = 20
    ws2.merge_cells(f"A{r}:B{r}")
    h = ws2.cell(r, 1)
    h.value = "MALİYET ÖZETİ"
    h.font = Font(bold=True, size=11, color="FFFFFF")
    h.fill = PatternFill("solid", fgColor="2E75B6")
    h.alignment = Alignment(horizontal="center", vertical="center")
    r += 1

    ozet_row(ws2, r, "Toplam Malzeme (EUR)", f"€ {top_eur:,.2f}", bold_val=True); r += 1
    fire_tl = (top_fire_eur - top_eur)
    komisyon_tl = top_fire_eur * KOMISYON_ORAN
    ozet_row(ws2, r, "Fire (EUR)", f"€ {fire_tl:,.2f}  (+%{FIRE_ORAN*100:.0f})"); r += 1
    ozet_row(ws2, r, "TOPLAM / Adet (EUR)", f"€ {top_fire_eur:,.2f}", bold_val=True,
             bg=PatternFill("solid", fgColor="E2EFDA")); r += 1
    ozet_row(ws2, r, "Toplam Ağırlık", f"{top_kg:.2f} kg"); r += 1
    r += 1

    ws2.row_dimensions[r].height = 20
    ws2.merge_cells(f"A{r}:B{r}")
    h = ws2.cell(r, 1)
    h.value = "PAZARLAMA"
    h.font = Font(bold=True, size=11, color="FFFFFF")
    h.fill = PatternFill("solid", fgColor="2E75B6")
    h.alignment = Alignment(horizontal="center", vertical="center")
    r += 1

    satis_fiyat = top_fire_eur * (1 + KOMISYON_ORAN)
    tl_fiyat = satis_fiyat * EUR_TL
    ozet_row(ws2, r, "Komisyon Oran", "%10"); r += 1
    ozet_row(ws2, r, "Birim Satış Fiyatı (EUR)", f"€ {satis_fiyat:,.2f}", bold_val=True); r += 1
    ozet_row(ws2, r, "Birim Satış Fiyatı (TL)", f"₺ {tl_fiyat:,.2f}"); r += 1
    r += 1

    ws2.row_dimensions[r].height = 20
    ws2.merge_cells(f"A{r}:B{r}")
    h = ws2.cell(r, 1)
    h.value = "PARÇA ÖZETİ"
    h.font = Font(bold=True, size=11, color="FFFFFF")
    h.fill = PatternFill("solid", fgColor="2E75B6")
    h.alignment = Alignment(horizontal="center", vertical="center")
    r += 1

    parca_ozet = [
        ("Toplam Malzeme Kalemi", "22"),
        ("Kasa Gövde Paneli (Ham MDF 18mm)", "4 panel — 1.346×0.534m (üst/alt) + 0.534×0.953m (sol/sağ)"),
        ("Arka Panel (Ham MDF/HDF 6mm)", "1 panel — 1.295×0.965m"),
        ("Çekmece Sayısı", "4 adet (her birinde ön/arka/2×yan/taban)"),
        ("Çekmece Ön Panel (Kontrplak 12mm)", "8 adet — 1.295×0.127m"),
        ("Çekmece Yan Panel (Kontrplak 12mm)", "8 adet — 0.503×0.127m"),
        ("Çekmece Taban (MDF/HDF 3mm)", "4 adet — 1.295×0.503m"),
        ("Çekmece Yüzü (Thermoform PVC HG)", "4 adet — 1.298×0.140m"),
        ("Shroud Blank (Thermoform PVC HG)", "1 adet — 3.683×0.535m"),
        ("Lake Boya (Hint of Pink HG)", "8.5 m²"),
        ("Kenar Bandı (PVC 1mm Hint of Pink)", "11.5 mt"),
        ("Sintra 6mm + 3mm", "0.61 + 0.24 m²"),
        ("Çekmece Rayı Undermount 500mm", "4 set"),
        ("Alüminyum Köşebent 32×32mm", "2 mt"),
        ("LED / Bin Strip 60\"", "1 adet"),
        ("Vida + Somun + Rondela", "16+6+4+16 adet"),
        ("Tekerlek Ø60mm", "4 adet — BY OTHERS (dahil değil)"),
    ]
    for label, val in parca_ozet:
        ozet_row(ws2, r, label, val); r += 1

    ws2.freeze_panes = "A2"

    # ── SAYFA 3: MALZEME FİYAT LİSTESİ ────────────────────────────────────────
    ws3 = wb.create_sheet("Malzeme Fiyatları")
    col_w3 = [20, 52, 8, 12]
    for i, w in enumerate(col_w3, 1):
        ws3.column_dimensions[get_column_letter(i)].width = w

    ws3.row_dimensions[1].height = 36
    headers3 = ["Malzeme Kodu", "Malzeme Adı", "Birim", "Birim €"]
    for c, h in enumerate(headers3, 1):
        header_cell(ws3.cell(1, c), h, bg=BLUE_H)

    malzeme_fiyatlari = [
        ("hammdf18",       "Ham MDF 18mm",                                       "m²",    6.81),
        ("hammdf6",        "Ham MDF/HDF 6mm (arka panel)",                        "m²",    2.49),
        ("hammdf3",        "Ham MDF/HDF 3mm (çekmece tabanı)",                    "m²",    2.04),
        ("mdflam12",       "Melamin MDF 12mm (Nova White M-1)",                    "m²",    6.33),
        ("mdflam16",       "Melamin MDF 16mm (Nova White M-2)",                    "m²",    6.33),
        ("kontrplak12-bm", "Kontrplak Birch/Maple 12mm (WD-1)",                   "m²",    9.80),
        ("forex6",         "PVC Sintra/Forex 6mm Beyaz (S-1)",                    "m²",   18.00),
        ("forex3",         "PVC Sintra/Forex 3mm Beyaz (S-2)",                    "m²",   11.00),
        ("pvc-eb-1mm-pnk", "PVC Kenar Bandı 1mm Hint of Pink",                     "mt",    0.55),
        ("pvc-eb-0.4-wht", "PVC Kenar Bandı 0.4mm Beyaz",                        "mt",    0.32),
        ("lake-hg-hop",    "Lake Boya Hint of Pink HG (PNT-1)",                   "m²",   12.50),
        ("thermo-pvc-hg",  "Thermoform PVC HG kaplama (PW-1/PW-2)",               "m²",   24.00),
        ("alu-kosebent-32","Alüminyum Köşebent 32×32×3mm",                         "mt",    3.40),
        ("led-strip-60",   "LED Strip / Binning Strip 60\" beyaz",                 "adet", 18.00),
        ("drawer-slide-500","Çekmece Rayı Undermount 500mm/çift",                  "set",  11.20),
        ("caster-60",      "Tekerlek Ø60mm (BY OTHERS — bilgi)",                   "adet",  0.00),
        ("scw-m6-pan-25", "Vida M6 Pan Head 25mm (1/4-20×1\")",                   "adet",  0.08),
        ("scw-dw-6-32",   "Vida Drywall #6×32mm",                                 "adet",  0.04),
        ("insert-nut-m6",  "Insert Nut M6 Type D",                                 "adet",  0.18),
        ("washer-m10",     "Rondela M10 OD50mm",                                   "adet",  0.06),
    ]

    for i, (kod, ad, birim, bf) in enumerate(malzeme_fiyatlari, 2):
        ws3.row_dimensions[i].height = 18
        bg = GREY if i % 2 == 0 else PatternFill("solid", fgColor="FFFFFF")
        data_cell(ws3.cell(i, 1), kod, bg=bg)
        data_cell(ws3.cell(i, 2), ad, bg=bg)
        data_cell(ws3.cell(i, 3), birim, align="center", bg=bg)
        c = ws3.cell(i, 4, bf)
        c.fill = bg
        c.border = thin_border()
        c.font = Font()
        c.alignment = Alignment(horizontal="right", vertical="center")
        c.number_format = '#,##0.00'

    ws3.freeze_panes = "A2"

    wb.save(CIKIS)
    print(f"✓ Excel oluşturuldu: {CIKIS}")
    print(f"  Toplam malzeme: €{top_eur:,.2f}  |  Fire dahil: €{top_fire_eur:,.2f}  |  Kg: {top_kg:.2f}")
    print(f"  BOM kalemi: {len(bom_rows)}")

if __name__ == "__main__":
    olustur_excel()
