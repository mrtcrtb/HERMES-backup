# PDF Teknik Çizim Görüntüleme - Detaylar

## Kurulum

```bash
# pymupdf venv oluştur (yoksa)
uv venv ~/.hermes/pdf-venv --python python3
uv pip install --python ~/.hermes/pdf-venv/bin/python pymupdf
```

## PDF Çizimi PNG'ye Dönüştürme

### Tek sayfa (sayfa 1)
```bash
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf
import sys
pdf = sys.argv[1]
out = sys.argv[2]
doc = pymupdf.open(pdf)
pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
pix.save(out)
doc.close()
" '/path/to/ürün.pdf' '/tmp/çizim.png'
```

### Tüm sayfalar
```bash
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf
import sys
pdf = sys.argv[1]
out_dir = sys.argv[2]
doc = pymupdf.open(pdf)
for i, page in enumerate(doc):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
    pix.save(f'{out_dir}/sayfa_{i+1}.png')
doc.close()
" '/path/to/ürün.pdf' '/tmp/'
```

## Örnek Kullanım

```bash
# M02 SWSD KA 35 A1 WP çizimini dönüştür
PDF="/mnt/c/Users/mrtcr/Documents/HERMES/ores/1KATALOG ÜRÜNLERİ2/M02 Kaldırım Panoları/M02 SWSD KA 35 A1 WP/M02 SWSD KA 35 A1 WP.pdf"
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf
doc = pymupdf.open('$PDF')
pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
pix.save('/tmp/swsd_ka_35.png')
doc.close()
"
```

## Windows'a Kopyalama

```bash
cp /tmp/swsd_ka_35.png "/mnt/c/Users/mrtcr/Documents/HERMES/_temp_swsd_ka_35.png"
```

Kullanıcıya verilecek yol: `C:\Users\mrtcr\Documents\HERMES\_temp_swsd_ka_35.png`

## Dosya Boyutu Notları

- 13 sayfalık PDF ~30MB
- PNG dönüşüm: ~600KB/sayfa (1.5x zoom)
- Büyük PDF'ler için sadece ilk sayfayı dönüştür (hız için)
