#!/usr/bin/env python3
"""
Katalog Excel → master-catalog.json Dönüştürücü
=================================================
Kullanım:
  python katalog-to-master-catalog.py

Girdi:  /mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx
Çıktı:  /mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/data/master-catalog.json

Fiyat formülleri:
  Discounted = EXW × 1.1
  Standard   = Discounted × 1.1  (yani EXW × 1.21)

Adımlar:
  1. Katalog Excel okunur (zipfile + ElementTree — openpyxl yok)
  2. Her satırdan EXW alınır → Discounted ve Standard hesaplanır
  3. master-catalog.json güncellenir
"""

import zipfile, xml.etree.ElementTree as ET, json, re, sys

# ── Yollar ──────────────────────────────────────────────────────────────
EXCEL_PATH = "/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx"
OUTPUT_PATH = "/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/data/master-catalog.json"

# Standart ebat tablosu: poster size → (w, h)
STANDARD_SIZES = {
    "A10": (26, 37), "A9": (37, 52), "A8": (52, 74), "A7": (74, 105),
    "A6": (105, 148), "A5": (148, 210), "A4": (210, 297), "A3": (297, 420),
    "A2": (420, 594), "A1": (594, 841), "A0": (841, 1189),
    "B10": (31, 44), "B9": (44, 62), "B8": (62, 88), "B7": (88, 125),
    "B6": (125, 176), "B5": (176, 250), "B4": (250, 353), "B3": (350, 500),
    "B2": (500, 700), "B1": (700, 1000), "B0": (1000, 1400),
}

def parse_dimensions(ps: str):
    """Poster size string'inden (w, h) tuple döner."""
    if ps in STANDARD_SIZES:
        return STANDARD_SIZES[ps]
    m = re.match(r"(\d+)\s*[xX]\s*(\d+)", ps)
    if m:
        return int(m.group(1)), int(m.group(2))
    return None, None

def read_excel(path: str) -> list[dict]:
    """Katalog Excel'i okur, dict listesi döner."""
    with zipfile.ZipFile(path) as z:
        ss = ET.parse(z.open("xl/sharedStrings.xml"))
        ns = {"ns": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        strings = []
        for si in ss.findall(".//ns:si", ns):
            text = "".join(t.text or "" for t in si.findall(".//ns:t", ns))
            strings.append(text)

        ws = ET.parse(z.open("xl/worksheets/sheet1.xml"))
        rows = ws.findall(".//ns:row", ns)

        products = []
        for row in rows[1:]:  # skip header
            cells = row.findall("ns:c", ns)
            row_data = []
            for c in cells:
                t = c.get("t", "")
                v = c.find("ns:v", ns)
                if v is not None:
                    row_data.append(strings[int(v.text)] if t == "s" else v.text)
                else:
                    row_data.append("")
            if len(row_data) >= 17:
                exw = float(row_data[14]) if row_data[14] else None
                if exw is None:
                    continue
                # Formül: Discounted = EXW × 1.1, Standard = Discounted × 1.1
                discounted = round(exw * 1.1, 2)
                standard   = round(discounted * 1.1, 2)

                products.append({
                    "code":           row_data[0],
                    "masterCategory": row_data[1],
                    "familyCode":     row_data[2],
                    "familyName":     row_data[3],
                    "description":    row_data[4],
                    "posterSize":     row_data[5],
                    "perimeter":      float(row_data[6])  if row_data[6]  else None,
                    "area":           float(row_data[7])  if row_data[7]  else None,
                    "boyaFaktoru":    float(row_data[8])  if row_data[8]  else None,
                    "prePainted":     row_data[9],
                    "mekan":          row_data[10],
                    "isik":           row_data[11],
                    "taraf":          row_data[12],
                    "malzemeMaliyet": float(row_data[13]) if row_data[13] else None,
                    "exw":           exw,
                    "discounted":     discounted,
                    "standard":      standard,
                    "image":         row_data[17] if len(row_data) > 17 else "",
                })
    return products

def convert(products: list[dict]) -> dict:
    """Product list → master-catalog.json format."""
    master = {}
    for p in products:
        mc = p["masterCategory"]
        if mc not in master:
            master[mc] = {"i": p["image"] or "", "p": []}
        elif p["image"] and not master[mc]["i"]:
            master[mc]["i"] = p["image"]

        w, h = parse_dimensions(p["posterSize"])
        entry = {
            "c": p["code"],
            "b": p["posterSize"],
            "e": p["discounted"],   # Discounted → master-catalog "e"
            "s": p["standard"],     # Standard  → master-catalog "s"
        }
        if w and h:
            entry["w"] = w
            entry["h"] = h

        master[mc]["p"].append(entry)
    return master

def main():
    print(f"📖 Okunuyor: {EXCEL_PATH}")
    products = read_excel(EXCEL_PATH)
    print(f"   → {len(products)} ürün okundu")

    print(f"🔄 Dönüştürülüyor (EXW×1.1=Discounted, Discounted×1.1=Standard)...")
    master = convert(products)
    total_products = sum(len(v["p"]) for v in master.values())
    print(f"   → {len(master)} aile, {total_products} ürün")

    print(f"💾 Yazılıyor: {OUTPUT_PATH}")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False, indent=2)

    # Demo: ilk ürünü göster
    first_fam = list(master.values())[0]
    first_prod = first_fam["p"][0]
    print(f"\n   Örnek ilk ürün:")
    print(f"   {first_prod['c']}")
    print(f"     Discounted (e): {first_prod['e']}€")
    print(f"     Standard  (s): {first_prod['s']}€")

    print(f"\n✅ Bitti! master-catalog.json güncellendi.")

if __name__ == "__main__":
    main()