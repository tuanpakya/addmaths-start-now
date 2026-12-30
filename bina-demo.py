"""Bina demo.html untuk Custom HTML BCL (form 28322) daripada draf.html.

Versi DEMO: semua label "Contoh" dan tag noindex mesti kekal. Untuk versi jualan sebenar,
ganti dahulu maklumat contoh dalam bina-draf.py, kemudian guna bina-live.py daripada skill bcl-auto.
"""
import re
from pathlib import Path

SHA = '6f7af45c68bf276d35e9c577e71b1ab56c524359'
ASET = f'https://cdn.jsdelivr.net/gh/tuanpakya/addmaths-start-now@{SHA}/aset/'
sini = Path(__file__).parent
h = (sini / 'draf.html').read_text(encoding='utf8')
assert '<meta name="robots" content="noindex">' in h
h = re.sub(r'<!-- DRAF:.*?-->', '<!-- DEMO: kandungan contoh, belum disahkan -->', h, flags=re.S)
h = re.sub(r'(?<=["\'(])aset/', ASET, h)
assert not re.search(r'(?<!/)\baset/', h.replace(ASET, '')), 'masih ada laluan tempatan'
label = len(re.findall(r'class="ctg">Contoh<', h))
kad = len(re.findall(r'<li class="wa-k', h))
assert label and label >= kad, f'label testimoni {label} daripada {kad}'
for t in ('<span class="ck-t">Contoh</span>', '<span class="ck-t">Gambar contoh</span>', '<span>Contoh keratan</span>'):
    assert t in h, 'label hilang: ' + t
(sini / 'demo.html').write_text(h, encoding='utf8', newline='\n')
print('demo.html', len(h), 'aksara, label', label, 'kad', kad)
