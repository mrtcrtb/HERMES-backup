#!/usr/bin/env python3
"""
BOM Eslestirici - SIP siparis kodlarini BOM uretim kodlariyla eslestirir.
Kullanim: python bom_eslestirici.py

Ciktilar:
  - data/siparis_bom_eslesme.json: Eslesen siparisler
  - data/depo_ciktisi.csv: Toplam malzeme ihtiyaclari
"""

import openpyxl
import csv
import json
import re
from collections import defaultdict

# Yollar
SIP_PATH = '/mnt/c/Users/mrtcr/Downloads/Siparis_listesi 19.hafta.csv'
BOM_PATH = '/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Urun Bom Listeleri ve Malzeme fiyatları.xlsx'
OUTPUT_DIR = '/mnt/c/Users/mrtcr/Documents/HERMES/Uretim_Takip/data'

def normalize_code(code):
    """Kodu normalize eder"""
    if not code:
        return ''
    code = str(code).upper()
    code = re.sub(r'[-/\s]+', ' ', code)
    return ' '.join(code.split()).strip()

def eslestir_kod(sip, bom):
    """SIP satis kodunu BOM uretim koduna eslestirir"""
    sip_norm = normalize_code(sip)
    bom_norm = normalize_code(bom)
    
    if sip_norm == bom_norm:
        return True
    if sip_norm in bom_norm or bom_norm in sip_norm:
        return True
    
    sip_base = ''.join(c for c in sip_norm if c.isalpha() or c.isdigit())[:15]
    bom_base = ''.join(c for c in bom_norm if c.isalpha() or c.isdigit())[:15]
    return sip_base == bom_base

def load_siparis():
    """SIP CSV'den siparisleri yukler"""
    siparisler = []
    with open(SIP_PATH, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)
        for i, row in enumerate(reader):
            if i >= 20:  # Ilk 20 siparis
                break
            siparisler.append({
                'siparis_no': row[2].strip() if len(row) > 2 else '',
                'urun_kodu': row[6].strip() if len(row) > 6 else '',
                'miktar': float(row[9].replace(',', '.')) if len(row) > 9 and row[9] else 1,
                'musteri': row[4].strip() if len(row) > 4 else ''
            })
    return siparisler

def load_bom():
    """BOM Excel'den veriyi yukler"""
    bom_malzemeleri = defaultdict(list)
    bom_urunleri = {}
    
    wb = openpyxl.load_workbook(BOM_PATH, read_only=True, data_only=True)
    sheet = wb[wb.sheetnames[0]]  # Sheet1 = BOM detaylari
    
    for row in sheet.iter_rows(min_row=2):
        urun_kodu = str(row[0].value).strip() if row[0].value else ''
        if not urun_kodu:
            continue
        
        malzeme_kodu = str(row[3].value).strip() if row[3].value else ''
        if malzeme_kodu:
            bom_malzemeleri[urun_kodu].append({
                'kod': malzeme_kodu,
                'adi': str(row[4].value) if row[4].value else '',
                'birim': str(row[5].value) if row[5].value else 'adet',
                'miktar': float(row[6].value) if row[6].value else 0
            })
            
            if urun_kodu not in bom_urunleri:
                bom_urunleri[urun_kodu] = {
                    'urun_adi': str(row[1].value) if row[1].value else ''
                }
    
    wb.close()
    return bom_malzemeleri, bom_urunleri

def main():
    print("=" * 50)
    print("BOM ESLEStiRiCi")
    print("=" * 50)
    
    # SIP yukle
    print("\n1/3 SIP yukleniyor...")
    siparisler = load_siparis()
    print(f"   {len(siparisler)} siparis yuklendi")
    
    # BOM yukle
    print("\n2/3 BOM yukleniyor...")
    bom_malzemeleri, bom_urunleri = load_bom()
    print(f"   {len(bom_urunleri)} urun, {sum(len(v) for v in bom_malzemeleri.values())} malzeme")
    
    # Eslestir
    print("\n3/3 Eslestirme yapiliyor...")
    eslesmeler = []
    eslesmeyenler = []
    depo = defaultdict(lambda: {'kod': '', 'adi': '', 'birim': '', 'toplam': 0, 'siparisler': []})
    
    for sip in siparisler:
        sip_kod = sip['urun_kodu']
        best_match = None
        
        for bom_kod in bom_malzemeleri.keys():
            if eslestir_kod(sip_kod, bom_kod):
                best_match = bom_kod
                break
        
        if best_match:
            # Eslestirme skoru hesapla
            sip_norm = normalize_code(sip_kod)
            bom_norm = normalize_code(best_match)
            common = set(sip_norm.split()) & set(bom_norm.split())
            total = set(sip_norm.split()) | set(bom_norm.split())
            score = (len(common) / len(total) * 100) if total else 0
            
            eslesmeler.append({
                'siparis_no': sip['siparis_no'],
                'sip_urun_kodu': sip_kod,
                'bom_urun_kodu': best_match,
                'eslesme_skoru': round(score, 1),
                'miktar': sip['miktar'],
                'musteri': sip['musteri']
            })
            
            # Depo ciktisi hesapla
            for malzeme in bom_malzemeleri[best_match]:
                key = malzeme['kod']
                toplam_miktar = malzeme['miktar'] * sip['miktar']
                
                if not depo[key]['kod']:
                    depo[key] = {
                        'kod': malzeme['kod'],
                        'adi': malzeme['adi'],
                        'birim': malzeme['birim'],
                        'toplam': toplam_miktar,
                        'siparisler': [f"{sip['siparis_no']} ({sip['miktar']} ad)"]
                    }
                else:
                    depo[key]['toplam'] += toplam_miktar
                    depo[key]['siparisler'].append(f"{sip['siparis_no']} ({sip['miktar']} ad)")
        else:
            eslesmeyenler.append({
                'siparis_no': sip['siparis_no'],
                'sip_urun_kodu': sip_kod,
                'miktar': sip['miktar'],
                'musteri': sip['musteri']
            })
    
    # Kaydet
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    with open(f'{OUTPUT_DIR}/siparis_bom_eslesme.json', 'w', encoding='utf-8') as f:
        json.dump({'eslesmeler': eslesmeler, 'eslesmeyenler': eslesmeyenler}, f, ensure_ascii=False, indent=2)
    
    with open(f'{OUTPUT_DIR}/depo_ciktisi.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Stok Kodu', 'Malzeme Adi', 'Birim', 'Toplam Miktar', 'Siparisler'])
        for kod, data in sorted(depo.items()):
            writer.writerow([kod, data['adi'], data['birim'], round(data['toplam'], 2), '; '.join(data['siparisler'][:5])])
    
    # Sonuc
    print(f"\nSonuc:")
    print(f"   Eslesen: {len(eslesmeler)}")
    print(f"   Eslesmeyen: {len(eslesmeyenler)}")
    print(f"   Toplam depo kalemi: {len(depo)}")
    print(f"\nKaydedildi:")
    print(f"   - {OUTPUT_DIR}/siparis_bom_eslesme.json")
    print(f"   - {OUTPUT_DIR}/depo_ciktisi.csv")
    
    if eslesmeyenler:
        print(f"\nEslestirmeyenler:")
        for e in eslesmeyenler[:5]:
            print(f"   - {e['sip_urun_kodu']}")

if __name__ == '__main__':
    import os
    main()
