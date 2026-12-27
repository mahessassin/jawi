# Bangun ~/alih-aksara-jawi/index.html dari halaman Jawa (pola yang sama dengan buat-burung.py di repo Burung)
# Jawi ditulis dari kanan ke kiri: kotak hasil, kartu ungkapan, dan editor gambar diberi arah rtl.
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def jawi(*teks):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(JUDUL, TERIMA, UNGKAPAN_A, HURUF_A, KHAS_A, EJA_A, BACA_A, TANYA_A, GAMBAR_A, SALAM) = jawi(
    'Jawi', 'Terima kasih', 'Pesan', 'Huruf', 'Huruf khas Jawi', 'Contoh ejaan', 'Tanda baca', 'Tanya jawab', 'Gambar', 'Selamat datang')
C = dict(zip(['kata', 'mata', 'nama', 'cuba', 'tanda', 'makan', 'sampan', 'masuk', 'empat', 'boleh', 'anak', 'rumahnya', 'dimakan', 'ilmu', 'allah', 'kitab', 'baca'],
             jawi('kata', 'mata', 'nama', 'cuba', 'tanda', 'makan', 'sampan', 'masuk', 'empat', 'boleh', 'anak-anak', 'rumahnya', 'dimakan', 'ilmu', 'Allah', 'kitab', 'baca')))
JA = 'ج'
LANG = 'ms-Arab'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke huruf Jawi (Arab-Melayu) secara langsung, mengikuti aturan ejaan Jawi: huruf khas چ ڠ ڤ ݢ ڽ, alif yang ditulis atau tidak, kata serapan Arab, dan uraian tiap kata. Bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Jawi · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Jawi Online: Latin ke Huruf Jawi (Arab-Melayu)</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Jawi: Latin → huruf Jawi (Arab-Melayu)')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/jawi')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/jawi'")
s = s.replace('aksara-jawa.png', 'aksara-jawi.png')
rep('content="#efe5d6" media', 'content="#eef0e2" media')
rep('content="#1e1712" media', 'content="#16180e" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Jawi: tulisan Jawi pada kitab terbuka di atas rehal"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoNaskhArabic-VF.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin (Rumi) ke huruf Jawi atau Arab-Melayu untuk bahasa Melayu dan Indonesia, mengikuti aturan ejaan Jawi tanpa harakat: huruf khas Jawi ca, nga, pa, ga, nya, va, alif yang ditulis atau dihilangkan, k akhir menjadi qaf, kata serapan Arab, kata ulang dengan angka dua, uraian tiap kata, editor gambar untuk meletakkan tulisan Jawi di atas foto, serta peribahasa Melayu dan Gurindam Dua Belas. Tampilannya berwarna hijau zaitun dan krem, dengan kitab terbuka di atas rehal.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Jawi';src:url('fonts/NotoNaskhArabic-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200C-200F,U+25CC,U+0600-06FF,U+0750-077F,U+FD3E-FD3F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Jawi','Noto Naskh Arabic'")
s = s.replace('"Aksara Jawa"', '"Aksara Jawi"')

# Palet hijau zaitun dan krem kertas kitab
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#eef0e2,#16180e);--g1:light-dark(#bcc394,#59602f);--g2:light-dark(#cdd3ad,#474d25);--g3:light-dark(#dde1c6,#373c1d);--g4:light-dark(#e7eada,#262914);\n'
       ' --aksen:light-dark(#5b6b1e,#c5d17c);\n'
       ' --lempeng-garis:light-dark(#23260f,#e9ecd2);--lempeng-isi:light-dark(#f6f1dc,#33361f);--kilau:light-dark(#ffffff,#eef2d6);--bulan:light-dark(#f7f8ef,#1f2213);--aksen-ink:light-dark(#ffffff,#171a08);\n'
       ' --kayu:light-dark(#7a5232,#b48a62);--tali:light-dark(#5b6b1e,#c5d17c);\n'
       ' --bg:light-dark(#f9faf3,#12140b);--card:light-dark(#fefffa,#1b1d12);--ink:light-dark(#23260f,#eef0dd);\n'
       ' --soft:light-dark(#6a6e52,#acb08d);--line:light-dark(#e3e6d0,#33361f);--hover:light-dark(#f0f2e2,#262918);\n'
       ' --aks:light-dark(#23260f,#f3f5e4);')
for a, b in [('#3a2717', '#23260f'), ('%233a2717', '%2323260f'), ('#8b5a2b', '#5b6b1e'), ('#e0b787', '#c5d17c'),
             ('#6e4520', '#23260f'), ('#f8f1e6', '#f6f7ee')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "kitab: ['#f3edd6', '#dcd0a6']")
rep("sogan: ['#5a3518', '#26140a']", "zaitun: ['#3d4716', '#161a06']")
s = s.replace("['#5b6b1e', 'soga']", "['#5b6b1e', 'hijau zaitun']").replace("['#23260f', 'cokelat sogan']", "['#23260f', 'tinta gelap']")

# ---------------- Hero: kitab terbuka di atas rehal ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 560px}\n'
    '.lempeng-svg text{font-family:\'Aksara Jawi\',\'Noto Naskh Arabic\',serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

KANAN = jawi('Bismillah', 'Mahésa', 'Muhammad Élba')
KIRI = jawi('Bahasa', 'jiwa bangsa', 'Jawi')
def teks(x, baris, y0=360, ukuran=(26, 22, 22)):
    return ''.join(f'<text x="{x}" y="{y0 + i * 52}" text-anchor="middle" direction="rtl" font-size="{u}">{t}</text>' for i, (t, u) in enumerate(zip(baris, ukuran)))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="410" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,230 C40,216 90,242 160,230 S280,216 340,230"/>
      <path d="M300,660 C360,646 410,674 470,660 S560,648 600,658"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Kitab terbuka di atas rehal (tempat kitab bersilang). Halaman kanan dibaca dulu:
           "Bismillah" dan nama pembuat "Mahesa Muhammad Elba"; halaman kiri: "Bahasa jiwa bangsa" dan "Jawi". -->
      <g id="lempeng" role="presentation">
        <g stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round">
          <path d="M150,520 L372,708 L392,690 L176,506 Z" fill="var(--kayu)"/>
          <path d="M374,520 L152,708 L132,690 L348,506 Z" fill="var(--kayu)"/>
        </g>
        <circle cx="262" cy="608" r="7" fill="var(--lempeng-garis)"/>
        <path d="M262,300 C222,280 160,280 108,300 L108,532 C160,512 222,512 262,532 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        <path d="M262,300 C302,280 364,280 416,300 L416,532 C364,512 302,512 262,532 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.4" stroke-linejoin="round"/>
        <path d="M128,318 C170,302 222,302 246,316 M278,316 C302,302 354,302 396,318 M128,510 C170,494 222,494 246,508 M278,508 C302,494 354,494 396,510" fill="none" stroke="var(--kayu)" stroke-width="1" opacity=".35"/>
        {teks(338, KANAN)}{teks(186, KIRI, ukuran=(24, 22, 30))}
        <rect x="108" y="282" width="308" height="252" fill="url(#kilau)" opacity=".9"/>
        <path d="M262,532 C258,560 268,590 254,630" fill="none" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: kitab memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik kitab: kilau menyapu halamannya")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 480;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Jawi';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../burung/" title="Alih aksara Burung">Aksara Burung</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{JA}</span>Alih aksara Jawi</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#ungkapan">Peribahasa</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}" dir="rtl">{SALAM}</span> Selamat datang</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Jawi</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#ungkapan">Peribahasa</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../burung/">Aksara Burung</a>')
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, tulisan Jawi (Arab-Melayu) langsung muncul, mengikuti aturan ejaan Jawi untuk bahasa Melayu dan Indonesia.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Arab-Melayu").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" dir="rtl" aria-label="Tulis Arab-Melayu di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di tanah Melayu.
Bahasa jiwa bangsa.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Peribahasa acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">', '      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju"><b>e</b> = pepet, tidak ditulis: <b>empat</b> → <span class="aks" dir="rtl">{C["empat"]}</span>; <b>é</b> = taling, ditulis ي (ketik .e atau è juga bisa). '
       f'Alif ditulis pada suku terbuka kedua terakhir (<b>makan</b> → <span class="aks" dir="rtl">{C["makan"]}</span>), tidak pada suku tertutup (<b>sampan</b> → <span class="aks" dir="rtl">{C["sampan"]}</span>). '
       f'a di akhir kata beralif, kecuali pola seperti <b>mata</b> → <span class="aks" dir="rtl">{C["mata"]}</span>. k di akhir kata menjadi ق: <b>masuk</b> → <span class="aks" dir="rtl">{C["masuk"]}</span>. '
       f'Kata ulang: <b>anak-anak</b> → <span class="aks" dir="rtl">{C["anak"]}</span>. Kata serapan Arab mengikuti ejaan aslinya: <b>ilmu</b> → <span class="aks" dir="rtl">{C["ilmu"]}</span>. Angka tetap 0–9; nyalakan <b>Angka Arab</b> untuk menulis <b>1945</b> → <span class="aks" dir="rtl">١٩٤٥</span>.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Huruf Jawi</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" dir="rtl" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Jawi di aplikasi lain?</b> Teks Jawi bisa langsung ditempel ke WhatsApp, Word, atau media sosial. Bila huruf <span class="aks" dir="rtl">ݢ</span>, <span class="aks" dir="rtl">ڽ</span>, atau <span class="aks" dir="rtl">ۏ</span> tampil kotak, pasang font Noto Naskh Arabic.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic">Font Noto</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Jawi','Noto Naskh Arabic',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')
# Jawi hanya satu arah (Latin → Jawi) dan selalu berspasi
rep('#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:1.9;',
    '.arah-bar,.lbl-hasil .seg{display:none!important}\n#g-wyanjana,#g-ngimbang,#g-pada{direction:rtl}\n#g-wyanjana .tile,#g-ngimbang .tile,#g-pada .tile{direction:ltr}\n#hasil{direction:rtl;text-align:right;min-height:240px;color:var(--aks);font-size:var(--ukuran,28px);line-height:2;')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik } = window.AksaraJawi;")
s = s.replace("'aksj-'", "'aksjw-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Jawi')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = 'Tulisan Latin';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = 'Huruf Jawi';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = '{LANG}';\n    latin.lang = 'ms';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Melayu', 'Riau', 'Pekanbaru', 'Pontianak', 'Kuala Lumpur', 'pantun', 'gurindam', 'Terima kasih', 'Assalamualaikum'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")
rep("const URAI_AWAL = matchMedia('(pointer: coarse)').matches ? 'Sentuh aksara untuk melihat bacaannya.' : 'Sorot atau sentuh suku kata untuk melihat cara membacanya.';",
    "const URAI_AWAL = matchMedia('(pointer: coarse)').matches ? 'Sentuh kata untuk melihat ejaannya.' : 'Sorot atau sentuh kata untuk melihat cara mengejanya.';")
rep('<p class="urai hanya-maju" id="urai">Sorot atau sentuh suku kata untuk melihat cara membacanya.</p>', '<p class="urai hanya-maju" id="urai">Sorot atau sentuh kata untuk melihat cara mengejanya.</p>')

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks" dir="rtl">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const MELAYU = [['ا', 'a', 'alif'], ['ب', 'b', 'ba'], ['ت', 't', 'ta'], ['ج', 'j', 'jim'], ['د', 'd', 'dal'], ['ر', 'r', 'ra'], ['س', 's', 'sin'],
    ['ک', 'k', 'kaf'], ['ل', 'l', 'lam'], ['م', 'm', 'mim'], ['ن', 'n', 'nun'], ['و', 'w', 'wau'], ['ه', 'h', 'ha'], ['ي', 'y', 'ya'], ['ق', 'k', 'qaf (k akhir)', 'masuk'], ['ء', "'", 'hamzah', 'daun']];
  const KHAS = [['چ', 'c', 'ca'], ['ڠ', 'ng', 'nga'], ['ڤ', 'p', 'pa'], ['ݢ', 'g', 'ga'], ['ڽ', 'ny', 'nya'], ['ۏ', 'v', 'va']];
  const ARAB = [['ث', 's', 'tsa'], ['ح', 'h', 'ha besar'], ['خ', 'kh', 'kha'], ['ذ', 'z', 'zal'], ['ز', 'z', 'zai'], ['ش', 'sy', 'syin'], ['ص', 's', 'sad'],
    ['ض', 'd', 'dad'], ['ط', 't', 'ta besar'], ['ظ', 'z', 'za'], ['ع', "'", 'ain'], ['غ', 'gh', 'ghain'], ['ف', 'f', 'fa']];
  $('g-wyanjana').innerHTML = MELAYU.map(([a, l, n, s]) => tile(a, l, n, s || l)).join('') + ARAB.map(([a, l, n]) => tile(a, l, n + ' · serapan Arab', '')).join('');
  $('g-ngimbang').innerHTML = KHAS.map(([a, l, n]) => tile(a, l, n)).join('');
  $('g-sandhangan').innerHTML = ['kata', 'kita', 'buku', 'besar', 'boleh', 'makan', 'tanda', 'empat'].map(w => tile(alihAksara(w), w, '')).join('');
  $('g-pada').innerHTML = tile('،', ',', 'koma') + tile('؟', '?', 'tanya') + tile('؛', ';', 'titik koma') + tile(alihAksara('anak-anak'), 'anak-anak', 'kata ulang = ٢') + tile('١٢٣', '123', 'angka Arab (pilihan)');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = 'Tersalin. Tempel langsung ke WhatsApp atau Word.';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Peribahasa dan Gurindam (pengganti paribasan) ----------------
UNGKAPAN = [
    {'l': 'Bahasa jiwa bangsa', 'a': 'Bahasa adalah jiwa sebuah bangsa.', 's': 'Ungkapan Melayu'},
    {'l': 'Di mana bumi dipijak, di situ langit dijunjung', 'a': 'Hormati adat dan aturan di tempat kita tinggal.', 's': 'Peribahasa Melayu'},
    {'l': 'Barang siapa tiada memegang agama, sekali-kali tiada boleh dibilangkan nama',
     'a': 'Orang yang tidak berpegang pada agama tidak layak disebut sebagai orang yang bernama baik.', 's': 'Gurindam Dua Belas, Raja Ali Haji (Pulau Penyengat, 1847)'},
    {'l': 'Bersatu teguh, bercerai roboh', 'a': 'Bersatu membuat kuat, berpecah membuat runtuh.', 's': 'Peribahasa Melayu'},
    {'l': 'Hati gajah sama dilapah, hati kuman sama dicecah', 'a': 'Banyak atau sedikit, hasil dibagi sama rata.', 's': 'Peribahasa Melayu'},
    {'l': 'Takkan Melayu hilang di dunia', 'a': 'Orang Melayu tidak akan lenyap dari muka bumi.', 's': 'Ungkapan yang dinisbatkan kepada Hang Tuah'},
]
for k in UNGKAPAN:
    k['x'] = jawi(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}" dir="rtl">{html.escape(k['x'])}</p><p class="l" lang="ms">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(UNGKAPAN))
UNGKAPAN_HTML = f'''<section class="kt" id="ungkapan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" dir="rtl" aria-hidden="true">{UNGKAPAN_A}</span> Pesan leluhur</p>
    <h2>Peribahasa Melayu dan Gurindam Dua Belas</h2>
    <p class="isi">Peribahasa Melayu dan gurindam karya Raja Ali Haji dari Pulau Penyengat, Riau, yang dulu ditulis dalam huruf Jawi. Klik <b>Tulis di alat</b> untuk melihat ejaan tiap katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', UNGKAPAN_HTML)

UNGKAPAN_CSS = '''
/* Peribahasa */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.9;color:var(--aks);margin:0;text-align:right}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', UNGKAPAN_CSS + '\n/* Arah & uraian */')

UNGKAPAN_JS = '''<script>
{
  // Peribahasa: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = u => { const l = $('latin'); l.value = u.l; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const u = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(u); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(u.l, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Peribahasa acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([{'l': k['l']} for k in UNGKAPAN], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', UNGKAPAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan ejaan Jawi</h2>
    <span class="aks" dir="rtl" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf atau contoh untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran huruf Jawi</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Huruf <span class="aks" dir="rtl" aria-hidden="true">{HURUF_A}</span><small>huruf Arab yang dipakai untuk bahasa Melayu, lalu huruf yang hanya dipakai untuk kata serapan Arab</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf khas Jawi <span class="aks" dir="rtl" aria-hidden="true">{KHAS_A}</span><small>enam huruf tambahan untuk bunyi Melayu yang tidak ada dalam bahasa Arab</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Contoh ejaan <span class="aks" dir="rtl" aria-hidden="true">{EJA_A}</span><small>kapan alif, wau, dan ya ditulis</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda baca <span class="aks" dir="rtl" aria-hidden="true">{BACA_A}</span><small>koma, tanda tanya, dan titik koma Arab; angka dua untuk kata ulang</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}" dir="rtl">{t}</span>'
FAQ = [
    ('Apa itu huruf Jawi?',
     'Jawi, atau Arab-Melayu, adalah huruf Arab yang ditambah beberapa huruf untuk menulis bahasa Melayu. Huruf ini dipakai di seluruh dunia Melayu sejak abad ke-14: di Riau, Sumatra, Kalimantan, Semenanjung Malaya, Patani, dan Brunei. Hikayat, syair, surat raja, dan Gurindam Dua Belas karya Raja Ali Haji ditulis dalam Jawi. Kini Jawi masih diajarkan di Malaysia dan Brunei, dan di Indonesia masih dipakai di sekolah agama, papan nama di Riau, serta naskah-naskah lama.',
     'Jawi, atau <b>Arab-Melayu</b>, adalah huruf Arab yang ditambah beberapa huruf untuk menulis bahasa Melayu. Huruf ini dipakai di seluruh dunia Melayu sejak abad ke-14: di Riau, Sumatra, Kalimantan, Semenanjung Malaya, Patani, dan Brunei. Hikayat, syair, surat raja, dan <i>Gurindam Dua Belas</i> karya Raja Ali Haji ditulis dalam Jawi. Kini Jawi masih diajarkan di Malaysia dan Brunei, dan di Indonesia masih dipakai di sekolah agama, papan nama di Riau, serta naskah-naskah lama.'),
    ('Bagaimana cara mengubah tulisan Latin ke huruf Jawi?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Tulisan Jawi langsung muncul di sebelahnya, dari kanan ke kiri. Sorot atau sentuh sebuah kata untuk melihat cara mengejanya suku demi suku. Hasilnya bisa disalin langsung ke WhatsApp atau Word karena semua perangkat sudah punya huruf Arab.',
     'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Tulisan Jawi langsung muncul di sebelahnya, dari kanan ke kiri. Sorot atau sentuh sebuah kata untuk melihat cara mengejanya suku demi suku. Hasilnya bisa disalin langsung ke WhatsApp atau Word karena semua perangkat sudah punya huruf Arab.'),
    ('Kenapa ada vokal yang tidak ditulis?',
     'Jawi tidak memakai harakat, jadi vokal ditulis dengan alif, wau, dan ya, tetapi tidak selalu. Pepet tidak ditulis. Alif ditulis pada suku terbuka kedua terakhir, misalnya makan, tetapi tidak pada suku tertutup, misalnya sampan. a di akhir kata beralif, misalnya cuba dan tanda, kecuali kata dua suku berpola seperti kata, mata, nama, dan baca yang huruf akhirnya salah satu dari dua belas huruf "betapa segannya cik jam".',
     f'Jawi tidak memakai harakat, jadi vokal ditulis dengan alif, wau, dan ya, tetapi tidak selalu. <b>Pepet tidak ditulis</b>: <i>empat</i> {A_(C["empat"])}. Alif ditulis pada suku terbuka kedua terakhir, <i>makan</i> {A_(C["makan"])}, tetapi tidak pada suku tertutup, <i>sampan</i> {A_(C["sampan"])}. a di akhir kata beralif, <i>cuba</i> {A_(C["cuba"])} dan <i>tanda</i> {A_(C["tanda"])}, kecuali kata dua suku berpola seperti <i>kata</i> {A_(C["kata"])}, <i>mata</i> {A_(C["mata"])}, dan <i>baca</i> {A_(C["baca"])} yang huruf akhirnya salah satu dari dua belas huruf <i>betapa segannya cik jam</i> (ب ت ڤ س ݢ ن ڽ چ ک ج م ي).'),
    ('Apa saja huruf khas Jawi?',
     'Ada enam huruf yang ditambahkan untuk bunyi Melayu yang tidak ada dalam bahasa Arab: ca چ, nga ڠ, pa ڤ, ga ݢ, nya ڽ, dan va ۏ. Selain itu, k di akhir kata ditulis dengan qaf ق, misalnya masuk, dan e taling ditulis dengan ya, misalnya boleh.',
     f'Ada enam huruf yang ditambahkan untuk bunyi Melayu yang tidak ada dalam bahasa Arab: <b>ca</b> {A_("چ")}, <b>nga</b> {A_("ڠ")}, <b>pa</b> {A_("ڤ")}, <b>ga</b> {A_("ݢ")}, <b>nya</b> {A_("ڽ")}, dan <b>va</b> {A_("ۏ")}. Selain itu, k di akhir kata ditulis dengan qaf: <i>masuk</i> {A_(C["masuk"])}, dan e taling ditulis dengan ya: <i>boleh</i> {A_(C["boleh"])}.'),
    ('Bagaimana dengan kata serapan Arab?',
     'Kata serapan Arab ditulis menurut ejaan aslinya, misalnya ilmu, Allah, dan kitab. Alat ini memakai kamus kecil berisi kata serapan dan kata umum yang ejaannya tidak bisa diturunkan dari aturan. Kata yang tidak ada di kamus dieja menurut aturan umum, jadi untuk naskah resmi periksalah kembali dengan kamus Jawi.',
     f'Kata serapan Arab ditulis menurut ejaan aslinya: <i>ilmu</i> {A_(C["ilmu"])}, <i>Allah</i> {A_(C["allah"])}, <i>kitab</i> {A_(C["kitab"])}. Alat ini memakai kamus kecil berisi kata serapan dan kata umum yang ejaannya tidak bisa diturunkan dari aturan. Kata yang tidak ada di kamus dieja menurut aturan umum, jadi untuk naskah resmi periksalah kembali dengan kamus Jawi.'),
    ('Bagaimana menulis kata berimbuhan dan kata ulang?',
     'Akhiran -kan, -an, -nya, -lah, -kah, -ku, dan -mu ditulis bersambung tanpa mengubah ejaan kata dasarnya, misalnya rumahnya. Awalan di- ditulis د, misalnya dimakan, sedangkan kata depan di ditulis terpisah. Kata ulang ditulis sekali lalu diberi angka dua, misalnya anak-anak.',
     f'Akhiran -kan, -an, -nya, -lah, -kah, -ku, dan -mu ditulis bersambung tanpa mengubah ejaan kata dasarnya: <i>rumahnya</i> {A_(C["rumahnya"])}. Awalan di- ditulis د: <i>dimakan</i> {A_(C["dimakan"])}, sedangkan kata depan <i>di</i> ditulis terpisah. Kata ulang ditulis sekali lalu diberi angka dua: <i>anak-anak</i> {A_(C["anak"])}.'),
    ('Kenapa tidak ada arah Jawi ke Latin?',
     'Karena Jawi tidak menulis semua vokal, satu tulisan Jawi bisa dibaca beberapa cara. Misalnya کات bisa dibaca kata atau kati. Mengembalikannya ke Latin dengan tepat butuh kamus besar, jadi alat ini hanya menyediakan arah Latin ke Jawi.',
     'Karena Jawi tidak menulis semua vokal, satu tulisan Jawi bisa dibaca beberapa cara. Misalnya <span class="aks" lang="ms-Arab" dir="rtl">کات</span> bisa dibaca <i>kata</i> atau <i>kati</i>. Mengembalikannya ke Latin dengan tepat butuh kamus besar, jadi alat ini hanya menyediakan arah Latin ke Jawi.'),
    ('Apa beda Jawi, Arab-Melayu, dan Pegon?',
     'Jawi dan Arab-Melayu adalah nama yang sama untuk huruf Arab bahasa Melayu; di Indonesia lebih dikenal sebagai Arab-Melayu. Pegon adalah huruf Arab untuk bahasa Jawa, Sunda, dan Madura, dengan beberapa huruf berbeda, misalnya ga ڮ dan nya ۑ, dan biasanya berharakat. Pegon akan ditambahkan di situs ini kemudian.',
     'Jawi dan Arab-Melayu adalah nama yang sama untuk huruf Arab bahasa Melayu; di Indonesia lebih dikenal sebagai Arab-Melayu. <b>Pegon</b> adalah huruf Arab untuk bahasa Jawa, Sunda, dan Madura, dengan beberapa huruf berbeda, misalnya ga <span class="aks" lang="jv-Arab" dir="rtl">ڮ</span> dan nya <span class="aks" lang="jv-Arab" dir="rtl">ۑ</span>, dan biasanya berharakat. Pegon akan ditambahkan di situs ini kemudian.'),
    ('Apakah Jawi punya angka sendiri?',
     'Ya. Naskah dan kitab Jawi lama memakai angka Arab ٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩, ditulis dari kiri ke kanan seperti angka biasa. Tulisan Jawi masa kini juga lazim memakai angka 0–9, jadi alat ini memakai angka biasa sebagai bawaan. Nyalakan pilihan Angka Arab untuk mengubah 1945 menjadi ١٩٤٥. Tanda ulang ٢ pada anak-anak juga berasal dari angka 2 Arab.',
     'Ya. Naskah dan kitab Jawi lama memakai <b>angka Arab</b> <span class="aks" lang="ms-Arab" dir="rtl">٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩</span>, ditulis dari kiri ke kanan seperti angka biasa. Tulisan Jawi masa kini juga lazim memakai angka 0–9, jadi alat ini memakai angka biasa sebagai bawaan. Nyalakan pilihan <b>Angka Arab</b> untuk mengubah <i>1945</i> menjadi <span class="aks" lang="ms-Arab" dir="rtl">١٩٤٥</span>. Tanda ulang ٢ pada <i>anak-anak</i> juga berasal dari angka 2 Arab.'),
    ('Apakah alih aksara Jawi ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Jawi ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, dan Burung, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, dan <a href="../burung/">Burung</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar huruf Jawi</h2>
    <span class="aks" dir="rtl" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/jawi/'; node['image'] = 'https://aksara.terus.in/jawi/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/jawi/#aplikasi'; node['name'] = 'Alih Aksara Jawi'
        node['url'] = 'https://aksara.terus.in/jawi/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/jawi/og.png'
        node['featureList'] = ['Alih aksara Latin ke huruf Jawi (Arab-Melayu)', 'Aturan ejaan Jawi tanpa harakat', 'Kamus kata serapan Arab',
                               'Uraian ejaan tiap kata', 'Editor gambar tulisan Jawi', 'Peribahasa Melayu dan Gurindam Dua Belas']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/jawi/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}" dir="rtl">{TERIMA}<small dir="ltr">Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Huruf Jawi di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic">Noto Naskh Arabic</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Naskh Arabic © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20huruf%20Jawi%20(Arab-Melayu)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fjawi%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraJawi')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Tulisan Jawi juga lebih indah sebagai gambar.')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraJawi.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Jawi', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Selamat datang',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Bahasa\\njiwa bangsa', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
# Baris aksara selalu berspasi dan digambar dari kanan ke kiri
rep("runs: runs.map(r => ({ t: alihAksara(r.t, { pasangan: true, spasi: L.spasi === true }), font: huruf(r, L.tebal) })),",
    "runs: runs.map(r => ({ t: alihAksara(r.t), font: huruf(r, L.tebal) })),")
rep("dasar: huruf({}, L.tebal), s: L.ukuran, h: L.ukuran * 1.85, garis: 1, rapat: L.spasi !== true }));",
    "dasar: huruf({}, L.tebal), s: L.ukuran, h: L.ukuran * 1.85, garis: 1, rapat: false, rtl: true }));")
rep("      ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';\n",
    "      ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic'; ctx.direction = b.rtl ? 'rtl' : 'ltr';\n")
rep("const tulis = cara => { let x = x0; for (const g of b.runs) { ctx.font = g.font; ctx[cara](g.t, x, by); x += g.w; } };",
    "const tulis = cara => { let x = b.rtl ? x0 + b.w : x0; for (const g of b.runs) { ctx.font = g.font; if (b.rtl) x -= g.w; ctx[cara](g.t, x, by); if (!b.rtl) x += g.w; } };")
rep("$('g-spasi-baris').hidden = L.jenis === 'latin';", "$('g-spasi-baris').hidden = true;")
# Kata dalam satu baris aksara diurutkan dari kanan: balik urutan potongan per baris sebelum digambar
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = [...'ابتجچدرسشصطعغڠفڤقکݢلمنوهيڽ'];")
s = s.replace("measureText('ꦗ')", f"measureText('{JA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{JA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan huruf Jawi di aksara.terus.in/jawi';")
rep("document.fonts.load('400 100px \"Aksara Jawi\"', 'ꦗꦮ'),", "document.fonts.load('400 100px \"Aksara Jawi\"', 'جاوي'),")
rep("document.fonts.load('700 100px \"Aksara Jawi\"', 'ꦗ'),", "document.fonts.load('700 100px \"Aksara Jawi\"', 'ج'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Jawi').replace('alih aksara Jawa ini', 'alih aksara Jawi ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/jawi')
s = s.replace('aksara Jawa', 'huruf Jawi').replace('Aksara Jawa', 'Huruf Jawi')
s = s.replace('huruf <a href="../jawa/">Jawi</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /(?!)/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" dir="rtl" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian peribahasa */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
# Huruf Arab Naskh butuh baris lebih tinggi di tabel
rep('.tile .aks{font-size:38px;line-height:2.15;', '.tile .aks{font-size:34px;line-height:2.3;')

# Pilihan "Angka Arab": 0–9 menjadi ٠–٩ (bawaannya mati; tulisan Jawi masa kini lazim memakai 0–9)
rep(""".lbl .seg button{min-height:32px;padding:0 12px;font-size:13px}""",
    """.lbl .seg button{min-height:32px;padding:0 12px;font-size:13px}
.lbl .pil-angka{min-height:38px;padding:0 12px;font-size:13px;border:1px solid var(--line);border-radius:999px;margin-left:auto}
.lbl .pil-angka .ang{font-family:'Aksara Jawi','Noto Naskh Arabic',sans-serif;font-size:16px;margin-left:4px}
.lbl .pil-angka[aria-pressed=true]{background:var(--hover);color:var(--aksen);font-weight:600;border-color:var(--aksen)}""")
rep("""          <button type="button" id="m-spasi" aria-pressed="false" title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon">Berspasi</button>
        </div></div>""",
    """          <button type="button" id="m-spasi" aria-pressed="false" title="Kata dipisah spasi agar mudah dibaca">Berspasi</button>
        </div><button type="button" class="pil-angka hanya-maju" id="m-angka" aria-pressed="false" title="Tulis angka dengan angka Arab ٠–٩ seperti di naskah Jawi lama (pilihan, tidak wajib)">Angka Arab <span class="ang" lang="ar" aria-hidden="true">١٢٣</span></button></div>""")
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan">Tanpa spasi</button>', 'title="Kata disambung tanpa spasi">Tanpa spasi</button>')
rep("  $('m-spasi').addEventListener('click', () => setSpasi(true));",
    """  $('m-spasi').addEventListener('click', () => setSpasi(true));
  const setAngka = p => { window.AksaraJawi.aturAngka(p); $('m-angka').setAttribute('aria-pressed', p); simpan('angka', p ? 'ya' : 'tidak'); tulis(); window.editorAksara?.segarkan(); };
  $('m-angka').addEventListener('click', () => setAngka($('m-angka').getAttribute('aria-pressed') !== 'true'));""")
rep("  setSpasi(true);\n", "  setSpasi(true);\n  if (ambil('angka') === 'ya') setAngka(true);\n")
s = motif.pasang(s, 'jawi', '#23260f')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))

# Penanda versi berkas bersama (hindari cache lama)
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import versi; versi.pasang()
