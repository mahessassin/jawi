# Bangun ~/alih-aksara-jawi/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Jawi: Tulis dalam Latin, Jadi Huruf Jawi (Arab-Melayu), Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam huruf Jawi (Arab-Melayu) langsung di browser. Ketik huruf Latin bahasa Melayu atau Indonesia, tulisan Jawinya muncul otomatis dari kanan ke kiri. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#eef0e2" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#16180e" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoNaskhArabic-VF.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Jawi';src:url('../fonts/NotoNaskhArabic-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200F,U+25CC,U+0600-06FF,U+0750-077F,U+FD3E-FD3F}")
# Palet emas dan krem kertas naskah dari halaman alih aksara Burung
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#eef0e2,#16180e);--g1:light-dark(#bcc394,#59602f);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#5b6b1e,#c5d17c);--aksen-ink:light-dark(#ffffff,#171a08);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f9faf3,#12140b);--card:light-dark(#fefffa,#1b1d12);--ink:light-dark(#23260f,#eef0dd);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#6a6e52,#acb08d);--line:light-dark(#e3e6d0,#33361f);--hover:light-dark(#f0f2e2,#262918);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#23260f,#f3f5e4);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e8ebd8,#0b0c06);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#23260f').replace('#c98a66', '#8d9a4e').replace('#d9bba8', '#cdd3ad').replace('#f6ede6', '#f0f2e2').replace('#55443a', '#50553a')
# Naskh: baris sedikit lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.1;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.1;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ج</span><h1>Dokumen Jawi</h1>')
# Jawi selalu berspasi: buang pilihan spasi
potong('      <div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '      <div class="papan" id="papan"', '')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (e taling), ditulis dengan ya" aria-label="Sisipkan é">é</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Ketik bahasa Melayu atau Indonesia dengan huruf Latin; Jawinya ditulis dari kanan ke kiri. <b>e</b> = pepet (tidak ditulis), <b>é</b> = e taling (ditulis ي). Kata ulang seperti <i>anak-anak</i> memakai angka ٢. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Gurindam Dua Belas"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', """    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam huruf Jawi di kertas, ditulis dari kanan ke kiri. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Ejaan mengikuti pedoman umum ejaan Jawi (Dewan Bahasa dan Pustaka), tanpa baris (harakat). Kata yang sering dipakai dan kata serapan Arab diambil dari kamus kecil: <i>yang</i> → <span class="aks" data-aks="yang"></span>, <i>ilmu</i> → <span class="aks" data-aks="ilmu"></span>.</li>
      <li><b>e</b> pepet tidak ditulis, <b>é</b> taling ditulis dengan ya: <i>besar</i> → <span class="aks" data-aks="besar"></span>, <i>boleh</i> → <span class="aks" data-aks="boleh"></span>.</li>
      <li>Vokal a di suku kata terbuka kedua dari belakang ditulis dengan alif: <i>kata</i> → <span class="aks" data-aks="kata"></span>, <i>makan</i> → <span class="aks" data-aks="makan"></span>.</li>
      <li>Kata ulang ditulis dengan angka dua: <i>anak-anak</i> → <span class="aks" data-aks="anak-anak"></span>. Awalan <i>di-</i> dan akhiran ditulis bersambung: <i>dimakan</i> → <span class="aks" data-aks="dimakan"></span>.</li>
      <li>Koma, titik koma, dan tanda tanya diganti tanda Arab: <span class="aks" data-aks=", ; ?"></span>. Angka tetap 0–9; untuk angka Arab seperti <span class="aks" dir="rtl">١٩٤٥</span>, buka <b>Pengaturan tampilan</b> lalu centang <b>Pakai angka Arab</b>.</li>
      <li>Hasilnya mengikuti aturan umum, jadi sebagian kata bisa berbeda dari ejaan kamus. Bila perlu, ubah ejaan Latinnya.</li>
    </ul>
""")
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', """    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dalam huruf Jawi (Unicode Arab). Di Word, pakai font Arab yang memuat huruf Jawi, misalnya <a href="https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic" target="_blank" rel="noopener">Noto Naskh Arabic</a>, dan atur paragraf kanan-ke-kiri. Untuk dikirim ke orang lain, PDF lebih aman.</p>
""")
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3), seperti kebiasaan Jawi masa kini, atau angka Arab bila pilihan <b>Pakai angka Arab</b> dicentang.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraJawi;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // Jawi selalu berspasi
  const putus = t => t;""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi, angka: !!dok.setelan.angka }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Gurindam Dua Belas' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Barang siapa tiada memegang agama, sekali-kali tiada boleh dibilangkan nama.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam huruf Jawi. Tulis dengan huruf Latin, tulisan Jawinya langsung muncul dari kanan ke kiri.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Noto Naskh Arabic dan paragraf kanan-ke-kiri.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraJawi;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'ms-Arab'; el.dir = 'rtl';")
rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi, angka: !!dok.setelan.angka });")
# Pilihan angka Arab (٠–٩), disimpan bersama setelan dokumen
rep('        <div class="baris"><label class="cek"><input type="checkbox" id="atur-latin"> Tampilkan tulisan Latin di bawah aksara</label></div>',
    '        <div class="baris"><label class="cek"><input type="checkbox" id="atur-latin"> Tampilkan tulisan Latin di bawah aksara</label></div>\n'
    '        <div class="baris"><label class="cek"><input type="checkbox" id="atur-angka"> Pakai angka Arab (<span lang="ar" style="font-family:\'Aksara Jawi\',\'Noto Naskh Arabic\',sans-serif">١٢٣</span>)</label></div>')
rep("    $('atur-latin').checked = !!s.latin;", "    $('atur-latin').checked = !!s.latin;\n    $('atur-angka').checked = !!s.angka;")
rep("  $('atur-latin').addEventListener('change', e => { dok.setelan.latin = e.target.checked; gambarKertas(); simpan(); });",
    "  $('atur-latin').addEventListener('change', e => { dok.setelan.latin = e.target.checked; gambarKertas(); simpan(); });\n"
    "  $('atur-angka').addEventListener('change', e => { dok.setelan.angka = e.target.checked; gambarKertas(); daftar.querySelectorAll('textarea').forEach(cuplik); simpan(); });")

# ---------- Arah kanan ke kiri ----------
rep('.kertas[data-rata=kanan] p.aks-teks{text-align:right}',
    '.kertas[data-rata=kanan] p.aks-teks{text-align:right}\n'
    '.kertas .aks-teks{direction:rtl;unicode-bidi:isolate}\n.kertas h3.aks-teks,.kertas p.aks-teks{text-align:right}\n.kertas[data-rata=kiri] p.aks-teks{text-align:left}\n'
    '.kertas[data-rata=tengah] p.aks-teks{text-align:center}\n.kertas[data-rata=rata] p.aks-teks{text-align:justify}\n'
    '.kertas .lat{direction:ltr;text-align:right}\n.kertas[data-rata=kiri] .lat{text-align:left}\n.kertas[data-rata=tengah] .lat,.kertas .b-judul .lat{text-align:center}\n'
    '.kertas .aks-daftar,.kertas .aks-tabel{direction:rtl}\n.kertas .aks-daftar{padding-left:0;padding-right:.4em}\n.kertas .aks-daftar .penanda{text-align:left}\n'
    '.kertas[data-tata=samping]>div:has(>.lat),.kertas[data-tata=samping] .aks-daftar .isi{direction:rtl}\n.kertas[data-tata=samping]>div>.lat,.kertas[data-tata=samping] .isi>.lat{text-align:left}\n'
    '.kertas .aks-tabel th,.kertas .aks-tabel td{text-align:right}\n.kertas figcaption,.kertas figcaption .lat{text-align:center}\n'
    '.dlg-isi .aks{direction:rtl;unicode-bidi:isolate}')
# Lukis gambar: kata Arab dilukis kanan ke kiri, rata kanan pada kotaknya
rep("ops.push({ j: 'teks', teks: m[0], font, warna: cs.color, garis, ...b });", "ops.push({ j: 'teks', teks: m[0], font, warna: cs.color, garis, rtl: cs.direction === 'rtl', ...b });")
rep("        x.fillText(o.teks, o.x, dasar);", "        x.direction = o.rtl ? 'rtl' : 'ltr'; x.textAlign = o.rtl ? 'right' : 'left';\n        x.fillText(o.teks, o.rtl ? o.x + o.w : o.x, dasar);")
# Bawaan rata kanan untuk tulisan kanan ke kiri
rep("  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kanan', latin: false };")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Jawi','Noto Naskh Arabic'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'berhuruf Jawi')
s = s.replace('Alih aksara Kawi', 'Alih aksara Jawi').replace('dalam aksara Kawi', 'dalam huruf Jawi').replace('aksara Kawi', 'huruf Jawi').replace('Aksara Kawi', 'Aksara Jawi')
s = s.replace('/kawi/', '/jawi/').replace('aksara-kawi', 'aksara-jawi').replace('dokumen-kawi', 'dokumen-jawi')
s = s.replace('kaw-Kawi', 'ms-Arab').replace('kaw-Latn', 'ms-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "ms"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F\U00011EE0-\U00011EFF]|prasasti|Śaka|ejaan ilmiah|pasangan|Lontara|Bugi|Burung|Makas).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))

# Penanda versi berkas bersama (hindari cache lama)
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import versi; versi.pasang()
