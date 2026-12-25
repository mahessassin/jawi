/*!
 * Alih aksara Jawi: mesin alih aksara Latin → huruf Jawi (Arab-Melayu)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/jawi
 */
// Alih aksara Latin (Rumi) → Jawi mengikuti aturan umum ejaan Jawi bahasa Melayu, tanpa harakat:
// - huruf khas Jawi: چ ca, ڠ nga, ڤ pa, ݢ ga, ڽ nya, ۏ va; k di akhir suku kata = ق
// - e pepet tidak ditulis (kecuali di awal kata: ا); é taling, i = ي; o, u = و
// - a pada suku kedua terakhir yang terbuka ditulis alif (ماکن), pada suku tertutup tidak (سمڤن)
// - a di akhir kata ditulis alif, kecuali pola Ca.Ca dengan konsonan akhir salah satu dari 12 huruf
//   "betapa segannya cik jam" (ب ت ڤ س ݢ ن ڽ چ ک ج م ي): mata مات, nama نام, tetapi cuba چوبا, tanda تندا
// - akhiran -kan -an -nya -lah -kah -ku -mu dieja terpisah dari kata dasarnya; awalan di- = د
// - kata serapan Arab dan kata umum mengikuti kamus kecil (KAMUS); kata ulang anak-anak = انق٢
// - angka tetap 0–9; dengan opsi angka (atau aturAngka(true)) menjadi angka Arab ٠١٢٣٤٥٦٧٨٩
(function (root) {
  const HURUF = {
    b: 'ب', c: 'چ', d: 'د', f: 'ف', g: 'ݢ', h: 'ه', j: 'ج', k: 'ک', l: 'ل', m: 'م', n: 'ن', p: 'ڤ', q: 'ق', r: 'ر',
    s: 'س', t: 'ت', v: 'ۏ', w: 'و', y: 'ي', z: 'ز', ng: 'ڠ', ny: 'ڽ', sy: 'ش', kh: 'خ', gh: 'غ', x: 'کس'
  };
  const ALIF = 'ا', YA = 'ي', WAU = 'و', HAMZAH = 'ء', ULANG = '٢';
  const DUA_BELAS = new Set(['b', 't', 'p', 's', 'g', 'n', 'ny', 'c', 'k', 'j', 'm', 'y']);
  const GUGUS_AWAL = new Set(['tr', 'pr', 'kr', 'br', 'dr', 'gr', 'fr', 'pl', 'bl', 'kl', 'gl', 'fl', 'sl', 'st', 'sk', 'sp', 'sw', 'kw']);

  // Ejaan baku kata umum dan kata serapan Arab yang tidak bisa diturunkan dari aturan
  const KAMUS = {
    // kata tugas dan kata umum
    yang: 'يڠ', dan: 'دان', di: 'د', ke: 'ک', dari: 'دري', daripada: 'درڤد', pada: 'ڤد', kepada: 'کڤد', untuk: 'اونتوق',
    dengan: 'دڠن', ini: 'اين', itu: 'ايت', ada: 'اد', adalah: 'اداله', akan: 'اکن', tidak: 'تيدق', tiada: 'تيادا', tak: 'تق',
    juga: 'جوݢ', atau: 'اتاو', bagi: 'باݢي', oleh: 'اوليه', sebagai: 'سباݢاي', kita: 'کيت', kami: 'کامي', mereka: 'مريک',
    saya: 'ساي', aku: 'اکو', engkau: 'اڠکاو', kau: 'کاو', dia: 'دي', ia: 'اي', apa: 'اڤ', siapa: 'سياڤ', mana: 'مان',
    bila: 'بيلا', kerana: 'کران', karena: 'کارنا', sudah: 'سوده', telah: 'تله', belum: 'بلوم', hanya: 'هاڽ', lagi: 'لاݢي',
    suka: 'سوک', tiga: 'تيݢ', dua: 'دوا', satu: 'ساتو', empat: 'امڤت', lima: 'ليم', enam: 'انم', tujuh: 'توجوه',
    lapan: 'لاڤن', delapan: 'دلاڤن', sembilan: 'سمبيلن', sepuluh: 'سڤولوه', bahawa: 'بهاوا', bahwa: 'بهوا', pun: 'ڤون',
    jika: 'جک', kalau: 'کالاو', maka: 'مک', supaya: 'سوڤاي', agar: 'اݢر', tetapi: 'تتاڤي', tapi: 'تاڤي', namun: 'نامون',
    sangat: 'ساڠت', amat: 'امت', banyak: 'باڽق', semua: 'سموا', setiap: 'ستياڤ', para: 'ڤارا', sang: 'سڠ', sri: 'سري',
    tuhan: 'توهن', nama: 'نام', jam: 'جم', ya: 'يا', diri: 'ديري', sini: 'سيني', situ: 'سيتو', sana: 'سان',
    // kata dengan e taling yang biasa diketik e
    boleh: 'بوليه', leher: 'ليهر', ekor: 'ايکور', meja: 'ميجا', sate: 'ساتي', enak: 'ايناق', merah: 'ميره', kereta: 'کريتا',
    besok: 'بيسوق', nenek: 'نينيق', desa: 'ديسا', dewa: 'ديوا', dewan: 'ديوان', negeri: 'نݢري', merdeka: 'مرديکا',
    kemerdekaan: 'کمرديکاءن', teh: 'تيه', tempe: 'تيمڤي', bebek: 'بيبيق', sore: 'سوري', tengok: 'تيڠوق', perempuan: 'ڤرمڤوان',
    // nama tempat dan bangsa
    melayu: 'ملايو', riau: 'رياو', minangkabau: 'مينڠکباو', indonesia: 'ايندونيسيا', malaysia: 'مليسيا', brunei: 'بروني',
    aceh: 'اچيه', jawi: 'جاوي', arab: 'عرب', jawa: 'جاوا', sumatera: 'سوماترا', sumatra: 'سوماترا', jakarta: 'جاکرتا',
    pekanbaru: 'ڤکنبارو', johor: 'جوهر', melaka: 'ملاک', pahang: 'ڤهڠ', patani: 'ڤطاني', palembang: 'ڤاليمبڠ', inggeris: 'ايڠݢريس',
    // serapan Arab
    allah: 'الله', muhammad: 'محمد', islam: 'اسلام', iman: 'ايمان', ilmu: 'علمو', alam: 'عالم', adat: 'عادة', amal: 'عمل',
    akal: 'عقل', akhir: 'اخير', awal: 'اول', abad: 'عبد', salam: 'سلام', selamat: 'سلامت', masjid: 'مسجد', kitab: 'کتاب',
    doa: 'دعا', solat: 'صلاة', salat: 'صلاة', sembahyang: 'سمبهيڠ', puasa: 'ڤواسا', zakat: 'زکاة', haji: 'حاجي', waktu: 'وقتو',
    rakyat: 'رعيت', raja: 'راج', sultan: 'سلطان', kerajaan: 'کراجاءن', hukum: 'حکوم', hak: 'حق', insan: 'انسان',
    manusia: 'مانوسيا', dunia: 'دنيا', akhirat: 'اخيرة', syukur: 'شکور', sabar: 'صبر', ikhlas: 'اخلاص', maaf: 'معاف',
    kasih: 'کاسيه', nikmat: 'نعمت', rahmat: 'رحمت', berkat: 'برکت', fikir: 'فيکير', khabar: 'خبر', kabar: 'خبر',
    jumaat: 'جمعة', jumat: 'جمعة', isnin: 'اثنين', selasa: 'ثلاث', rabu: 'رابو', khamis: 'خميس', kamis: 'خميس', sabtu: 'سبتو',
    ahad: 'احد', senin: 'سنين', quran: 'قرءان', nabi: 'نبي', rasul: 'رسول', sahabat: 'صحابت', wajib: 'واجب', sunat: 'سنة',
    halal: 'حلال', haram: 'حرام', adil: 'عادل', zalim: 'ظالم', jemaah: 'جماعة', jamaah: 'جماعة', umat: 'اومت', agama: 'اݢام',
    syarat: 'شرط', mesyuarat: 'مشوارت', musyawarah: 'مشاورة', kalimat: 'کليمة', huruf: 'حروف', saat: 'ساعة', zohor: 'ظهر',
    zuhur: 'ظهر', subuh: 'صبح', maghrib: 'مغرب', magrib: 'مغرب', isyak: 'عشاء', isya: 'عشاء', asar: 'عصر', sedekah: 'صدقه',
    tafsir: 'تفسير', hikayat: 'حکايت', syair: 'شعير', kisah: 'قصه', hati: 'هاتي', fasal: 'فصل', pasal: 'فصل', hal: 'حال',
    ibadah: 'عبادة', ibadat: 'عبادة', taat: 'طاعة', sifat: 'صيفت', jiwa: 'جيوا', bangsa: 'بڠسا', budi: 'بودي', bahasa: 'بهاس',
    soal: 'سوال', jawab: 'جواب', sebab: 'سبب', mungkin: 'مڠکين', makna: 'معنا', erti: 'ارتي', arti: 'ارتي', alim: 'عالم',
    ulama: 'علماء', guru: 'ݢورو', murid: 'موريد', kalam: 'قلم', kertas: 'کرتس', zaman: 'زمان', masa: 'ماس', tamat: 'تمت',
    barakah: 'برکه', syahadat: 'شهادة', tauhid: 'توحيد', takwa: 'تقوى', dosa: 'دوسا', pahala: 'ڤهالا', syurga: 'شرݢ',
    surga: 'سورݢا', neraka: 'نراک', insyaallah: 'ان شاء الله', alhamdulillah: 'الحمد لله', bismillah: 'بسم الله',
    subhanallah: 'سبحان الله', assalamualaikum: 'السلام عليکم', waalaikumsalam: 'وعليکم السلام', mashaallah: 'ماشاء الله',
    masyaallah: 'ماشاء الله', aamiin: 'امين', amin: 'امين', khas: 'خاص', khusus: 'خصوص', aksara: 'اکسارا', maksud: 'مقصود'
  };

  const AKHIRAN = ['nya', 'lah', 'kah', 'ku', 'mu', 'kan', 'an'];
  const JAWI_AKHIRAN = { nya: 'ڽ', lah: 'له', kah: 'که', ku: 'کو', mu: 'مو', kan: 'کن' };

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é').replace(/(?<=^|[\s\p{L}'^])\.E/gu, 'É')
      .replace(/[èêē]/g, 'é').replace(/[ÈÊĒ]/g, 'É').replace(/[ëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a')
      .replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u').replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/(?<=^|[\s\p{L}'^])\.([eE])/gu, (m, b) => b === 'E' ? 'É' : 'é');

  const VOKAL = /[aiueéo]/;
  // Pecah kata menjadi satuan bunyi: digraf konsonan dihitung satu
  const satuan = w => w.match(/ng|ny|sy|kh|gh|[aiueéo]|[^aiueéo]/g) || [];

  // Suku kata: [{o: [onset], v: vokal, k: [koda]}]
  function sukuKata(w) {
    const u = satuan(w), suku = [];
    let i = 0;
    while (i < u.length) {
      const o = [];
      while (i < u.length && !VOKAL.test(u[i])) o.push(u[i++]);
      if (i >= u.length) { if (suku.length) suku[suku.length - 1].k.push(...o); else suku.push({ o, v: '', k: [] }); break; }
      const v = u[i++];
      // konsonan sesudah vokal sampai vokal berikutnya
      let j = i; while (j < u.length && !VOKAL.test(u[j])) j++;
      const kons = u.slice(i, j);
      let k = [];
      if (j >= u.length) k = kons;                                   // akhir kata: semua koda
      else if (kons.length === 1) k = [];                            // V-CV
      else if (kons.length === 2) k = [kons[0]];                     // VC-CV
      else if (kons.length >= 3) k = GUGUS_AWAL.has(kons.slice(-2).join('')) ? kons.slice(0, -2) : kons.slice(0, -1);
      i += k.length;
      suku.push({ o, v, k });
    }
    // Diftong akhir ai/au (pantai, pulau): vokal i/u tanpa konsonan di akhir kata menyatu dengan suku sebelumnya
    const z = suku[suku.length - 1], y = suku[suku.length - 2];
    if (y && z && !z.o.length && !z.k.length && (z.v === 'i' || z.v === 'u') && y.v === 'a' && !y.k.length) { y.d = z.v; suku.pop(); }
    return suku;
  }

  // k di akhir kata (atau sebelum k: takkan) = ق; di tengah kata tetap ک (aksara اکسارا)
  const huruf = (c, qaf) => (qaf && c === 'k') ? 'ق' : (HURUF[c] || c);

  // Eja kata dasar (tanpa akhiran) menurut aturan; kembalikan {j, akhirAHilang, uraian}
  function ejaDasar(w) {
    if (KAMUS[w]) return { j: KAMUS[w], hilang: /[^ا]$/.test(KAMUS[w]) && /a$/.test(w), uraian: ['kamus'] };
    const s = sukuKata(w), n = s.length, out = [], uraian = [];
    let hilang = false;
    s.forEach((x, i) => {
      const lalu = s[i - 1], terbuka = !x.k.length, akhir = i === n - 1, kedua = i === n - 2;
      let a = x.o.map(c => huruf(c)).join(''), vk = '';
      const sesudahA = lalu && !lalu.k.length && lalu.v === 'a' && !lalu.d;
      const sesudahE = lalu && !lalu.k.length && lalu.v === 'e';
      if (x.v === 'e') vk = !x.o.length ? (i === 0 ? ALIF : sesudahE ? 'أ' : '') : '';
      else if (x.v === 'i' || x.v === 'é' || x.v === 'u' || x.v === 'o') {
        const l = (x.v === 'u' || x.v === 'o') ? WAU : YA;
        if (!x.o.length) vk = i === 0 ? ALIF + l : sesudahE ? 'أ' + l : (sesudahA && !(akhir && terbuka) ? HAMZAH + l : l);
        else vk = l;
      } else if (x.v === 'a') {
        if (!x.o.length) vk = i === 0 ? ALIF : sesudahE ? 'أ' : (sesudahA ? HAMZAH : (terbuka || !lalu || !lalu.k.length ? ALIF : ''));
        else if (!terbuka) vk = (n === 1 && x.o[0] === 'w') ? ALIF : '';
        else if (x.d) vk = ALIF + (x.d === 'u' ? WAU : YA);                // diftong: تاي، لاو
        else if (akhir) {
          if (n === 1) vk = ALIF;
          else if (lalu && !lalu.k.length && lalu.v === 'a' && DUA_BELAS.has(x.o[x.o.length - 1])) { vk = ''; hilang = true; }
          else vk = ALIF;
        } else vk = kedua ? ALIF : '';
      }
      const lanjut = s[i + 1];
      const k = x.k.map((c, ci) => huruf(c, ci === x.k.length - 1 && (akhir || (lanjut && lanjut.o[0] === 'k')))).join('');
      out.push(a + vk + k);
      uraian.push(`${x.o.join('')}${x.v}${x.d || ''}${x.k.join('')} ${a + vk + k}`);
    });
    return { j: out.join(''), hilang, uraian };
  }

  // Eja satu kata Latin (huruf kecil) → {j, k: keterangan}
  function ejaKata(w) {
    if (KAMUS[w]) return { j: KAMUS[w], k: 'kamus: ejaan baku' };
    const jumlahSuku = t => t ? sukuKata(t).filter(x => x.v).length : 0;
    const AWALAN = /^(meng|meny|mem|men|me|ber|be|ter|per|peng|peny|pem|pen|pe|se|ke)/;
    const tanpaAwalan = t => t.replace(AWALAN, '');
    const kupas = t => {                                                    // akhiran (bisa bertumpuk: makanannya)
      let dasar = t; const akh = [];
      for (let ulang = 0; ulang < 2; ulang++) {
        const a = AKHIRAN.find(x => {
          if (!dasar.endsWith(x) || KAMUS[dasar]) return false;
          const sisa = dasar.slice(0, -x.length);
          if (jumlahSuku(sisa) < 2) return false;
          // -an dan -kan: jangan kupas bila sisanya, tanpa awalan, tinggal satu suku (berjalan = ber + jalan)
          return !((x === 'an' || x === 'kan') && jumlahSuku(tanpaAwalan(sisa)) < 2);
        });
        if (!a) break;
        akh.unshift(a); dasar = dasar.slice(0, -a.length);
      }
      return { dasar, akh };
    };
    let { dasar, akh } = kupas(w), awal = '';
    // Awalan di- (dimakan, diikuti), kecuali kata dasar yang memang diawali di (diri, dinding)
    if (!KAMUS[dasar] && /^di/.test(w) && jumlahSuku(w.slice(2)) >= 2) {
      const k2 = kupas(w.slice(2));
      awal = "د"; ({ dasar, akh } = k2);
    }
    const d = ejaDasar(dasar);
    let j = awal + (awal && d.j.startsWith(ALIF) ? 'أ' + d.j.slice(1) : d.j);
    const ket = [];
    if (awal) ket.push('awalan di- = د');
    ket.push(d.uraian[0] === 'kamus' ? `${dasar}: kamus` : d.uraian.join(' · '));
    akh.forEach((a, i) => {
      if (a === 'an') {
        const akhirDasar = dasar.slice(-1);
        if (i === 0 && d.hilang) j += ALIF + HAMZAH + 'ن';                   // kerajaan: alif kembali + hamzah
        else if (akhirDasar === 'a' && i === 0) j += HAMZAH + 'ن';
        else if ((akhirDasar === 'u' || akhirDasar === 'o') && i === 0) j += ALIF + 'ن';
        else j += 'ن';
        ket.push('akhiran -an');
      } else { j += JAWI_AKHIRAN[a]; ket.push(`akhiran -${a} = ${JAWI_AKHIRAN[a]}`); }
    });
    return { j, k: ket.join(' + ') };
  }

  const TOKEN = /[\p{L}'’]+(?:-[\p{L}'’]+)*|[0-9]+|[\s\S]/gu;
  const TANDA = { ',': '،', ';': '؛', '?': '؟', '%': '٪' };

  // Angka Arab (Arab-Indic) ٠–٩: bawaannya mati, karena tulisan Jawi masa kini juga lazim memakai 0–9
  const ANGKA_ARAB = '٠١٢٣٤٥٦٧٨٩';
  let angkaAktif = false;
  const aturAngka = p => { angkaAktif = !!p; return angkaAktif; };
  const keArab = t => t.replace(/[0-9]/g, d => ANGKA_ARAB[d]);

  function analisis(teks, { spasi = true, angka = angkaAktif } = {}) {
    const seg = [];
    for (const t of siapkan(teks).match(TOKEN) || []) {
      if (/\p{L}/u.test(t)) {
        const kata = t.toLowerCase().replace(/[’']/g, '');
        const bagian = kata.split('-');
        // kata ulang penuh (anak-anak = انق٢) dan berimbuhan (sekali-kali, berlari-lari = سکالي٢، برلاري٢)
        if (bagian.length === 2 && bagian[1].length >= 2 && bagian[0].endsWith(bagian[1])) {
          const e = ejaKata(bagian[0]);
          seg.push({ a: e.j + ULANG, l: t, k: e.k + ' + kata ulang = ٢' });
        } else {
          const e = bagian.map(ejaKata);
          seg.push({ a: e.map(x => x.j).join('-'), l: t, k: e.map(x => x.k).join(' | ') });
        }
      } else if (/^[0-9]+$/.test(t)) seg.push(angka ? { a: keArab(t), l: t, k: 'angka Arab' } : { a: t, l: t, k: 'angka' });
      else if (t in TANDA) seg.push({ a: TANDA[t], l: t, k: 'tanda baca' });
      else if (!spasi && /^[ \t]$/.test(t)) continue;
      else seg.push({ a: t, l: t, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Jawi → Latin hanya perkiraan huruf demi huruf: Jawi tidak menulis semua vokal
  const BALIK = { 'ا': 'a', 'ب': 'b', 'ت': 't', 'ث': 's', 'ج': 'j', 'چ': 'c', 'ح': 'h', 'خ': 'kh', 'د': 'd', 'ذ': 'z', 'ر': 'r', 'ز': 'z',
    'س': 's', 'ش': 'sy', 'ص': 's', 'ض': 'd', 'ط': 't', 'ظ': 'z', 'ع': '', 'غ': 'gh', 'ڠ': 'ng', 'ف': 'f', 'ڤ': 'p', 'ق': 'k', 'ک': 'k',
    'ك': 'k', 'ݢ': 'g', 'ڬ': 'g', 'ل': 'l', 'م': 'm', 'ن': 'n', 'و': 'u', 'ۏ': 'v', 'ه': 'h', 'ة': 'h', 'ء': "'", 'ي': 'i', 'ى': 'a',
    'ڽ': 'ny', '،': ',', '؛': ';', '؟': '?', '٢': '-2' };
  // ٢ sesudah huruf = tanda kata ulang; angka Arab lainnya kembali menjadi 0–9
  const balik = teks => [...String(teks)].map((c, i, a) => {
    const n = ANGKA_ARAB.indexOf(c);
    if (n >= 0 && !(c === '٢' && /\p{L}/u.test(a[i - 1] || ''))) return String(n);
    return c in BALIK ? BALIK[c] : c;
  }).join('');

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Jawi',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/jawi',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraJawi = { alihAksara, analisis, balik, siapkan, latinRapi, ejaKata, sukuKata, aturAngka, ANGKA_ARAB, KAMUS, HURUF, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraJawi;
})(typeof window !== 'undefined' ? window : globalThis);
