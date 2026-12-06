# Blackball Arena — Devir Teslim (BURADAN BAŞLA)

> Bu dosya, projeyi **başka bir Claude hesabına / yeni bir sohbete** devretmek için yazıldı (6 Aralık 2026, surum-112).
> Yeni Claude: önce bu dosyayı, sonra `docs/PROJE_NOTLARI.md` → Bölüm 0 ve Bölüm 7'yi oku. Ayrıntıların tamamı oradadır.
> Depo **herkese açık (public)**: buraya şifre, anahtar, kişisel bilgi yazılmaz.
> **Kural (Furkan, 06.12.2026):** bu dosya **her işlemden sonra** güncellenir — §0 "Son durum" + §9 "İşlem günlüğü" (ne yapıldı, sırada ne var).

---

## 0. Son durum (her işlemde güncellenir)

- **Son güncelleme:** 06.12.2026 22:10
- **Son sürüm:** surum-114 (= 113 + denetçi düzeltmesi; testler 170) — test APK: `…/releases/download/surum-114/BilardoUstasi.apk`, yayın: `…/surum-114/BlackballArena-yayin.apk`
- **Az önce yapılan:** **Yeni top görünümü (TOP113)** — Furkan'ın 16 toplu referans görseline göre bütün toplar (masa, palet, skor, simgeler). Ayrıntı PROJE_NOTLARI Bölüm 3 "surum-113". Eski görünüm: `topGorunum('eski')`, yedek `docs/yedek/top_cizim_surum112.js`.
- **Şu an beklenen:** Furkan surum-114'ü telefonda dener (yeni toplar + 112 maddeleri, §6 → 0).
- **Sıradaki iş:** masa görseli (Furkan gönderince) → Dolar/Nakit kaldırma ("başla" bekliyor) → §6 sırası.
- **Bekleyen "not al" / yarım iş:** **YENİ MASALAR** (22:10: 3 masa kodla düzeltildi, `duzeltilmis_*.webp`; yeşil iyi, bordo/mavi orta cepler sorunlu — Furkan'ın kararı bekleniyor) — Furkan: "tüm masaları sil, bu masaları ekle; başlama, daha atacağım". 3 masa geldi, `docs/bekleyen_gorseller/masalar_06aralik/` içinde (masa1_bordo_altin, masa2_mavi_gumus, masa3_yesil_krom; 2400×1319). Furkan diğerlerini gönderip "başla" deyince yapılır (ayrıntı PROJE_NOTLARI Bölüm 7 → 1a). **Açık soru:** depo public; gizliye alınsın mı? (Claude değiştiremiyor, Furkan tarayıcıdan yapar; gizlenirse derleme kısaltılacak.)

---

## 1. Yeni hesapta ilk adımlar (Furkan için)

1. Yeni Claude hesabında GitHub bağlantısını kur ve Claude'a **`furkankaraman755-dotcom/bilardo-ustasi`** deposuna erişim ver (Claude GitHub uygulaması bu depoya kurulu olmalı; Claude'un commit/push yapabilmesi için **yazma izni** gerekir).
2. Yeni sohbete şu ilk mesajı yaz:
   **"docs/DEVIR_TESLIM.md ve docs/PROJE_NOTLARI.md dosyalarını oku, oradan devam et."**
3. Claude sana nerede kaldığımızı ve sıradaki işi söyleyecek. Sonra her zamanki gibi: "başla", "bekle / not al", "derle".

**Yeni Claude için:** Depoyu klonla, `CLAUDE.md` kurallarına uy, işe başlamadan `git pull` yap (başka sohbet de çalışıyor olabilir). Furkan sadece telefondan çalışıyor; bilgisayarı yok. Onunla **Türkçe**, kısa ve net konuş.

---

## 2. Proje bir bakışta

| | |
|---|---|
| Oyun | **Blackball Arena** — mobil (Android) bilardo oyunu. Şimdilik çevrim dışı, rakip yapay zekâ. Online/çok oyunculu olacak. |
| Hedef | Önce Google Play (Türkiye), sonra **global**. Referans oyundan **daha iyi** olmak. Fark yaratacak şey: **8 Top, 9 Top, 10 Top, Snooker ve 3 Bant — hepsi online.** |
| En önemli öncelik (Furkan, 4 Aralık) | **Gerçekçi fizik ve gerçek bilardo hissi** (top, ıstaka, falso, vuruş kontrolleri). Referans oyun gibi "sade, net, tahmin edilebilir". |
| Paket adı | `com.blackballarena.game` (kalıcı) |
| Sunucu | Henüz yok. Karar: **Hetzner** (Firebase'in rolü sonra konuşulacak). |
| Para birimleri (6 Aralık kararı) | **AC** (yeni çip) ve **Elmas**. **Dolar/Nakit kaldırılacak** (kod tarafı henüz yapılmadı, "başla" bekliyor — bkz. §6). |
| Görseller | Furkan kendi yapay zekâ aracıyla üretir; Claude **resim üretmez**, gelen görselleri parçalar, temizler, hizalar, oyuna yerleştirir. |
| İleride | Furkan projeyi bir (insan) yazılımcıya da devretmeyi düşünüyor → kod ve belgeler herkesin anlayacağı şekilde tutulmalı. |

---

## 3. Furkan'la çalışma kuralları (kısa; tam liste PROJE_NOTLARI Bölüm 1)

1. **"Bekle / başlama / not al"** → sadece not al (PROJE_NOTLARI Bölüm 7'ye). **"Başla" / "yap"** → uygula. **"Derle"/"başla"** denmeden APK derlenmez.
2. **Başka hiçbir özelliğin ayarı bozulmaz.** Yeni özellikler mümkünse dosya sonuna eklenen sarmalayıcı betiklerle eklenir.
3. **Ekranlar Furkan'ın görsellerine birebir**, görsel parçalanarak, tam ekran yapılır; kodla çizilmiş taklit istenmez. Görseller `a/` klasörüne **dosya** olarak konur (HTML'e base64 gömülmez).
4. **Her işten sonra:** test → commit → push → CI (`surum-N`) → indirme bağlantısını ver → `PROJE_NOTLARI.md` ve `YOL_HARITASI.md` güncelle.
5. Belge/not commit'lerine **`[skip ci]`** yaz (yoksa CI boş bir sürüm numarası harcar). Görünüşü bilerek değiştiren commit'e **`[görünüş]`** yaz (yoksa CI derlemez).
6. **Büyük işlerde denetçi alt ajan** çalışır; Furkan'a haber vermeden kapatılmaz.
7. **"✅ yetmez":** iş bitti demek, o kısmın eksiksiz ve profesyonel olması demek.
8. **Token tasarrufu:** kısa cevap, aynı dosyayı tekrar tekrar okuma yok, az ekran görüntüsü, alt ajana sadece gereken kısım + kısa rapor. **Ama kalite/test asla düşürülmez.**
9. **Başka oyunun adı** kodda, yorumda, testte, notlarda **yazılmaz** → "referans oyun / referans video" denir. Tasarım bizim temamızda kalır.
10. Gerçek kişi benzerliği, telifli karakter, başka oyunun logosu kullanılmaz.
11. Fizik değerleri (Bölüm 0'daki liste) **Furkan'a sormadan değiştirilmez.**
12. **Her işlemden sonra bu dosya (DEVIR_TESLIM.md) güncellenir** — §0 ve §9: ne yapıldı, sırada ne var. Küçük iş, not alma, karar dahil. Commit `[skip ci]` + push.

---

## 4. Teknik yapı (kısa; ayrıntı PROJE_NOTLARI Bölüm 2)

- **Tek sayfa oyun:** `index.html` (~7.800 satır; HTML+CSS+JS). Görseller `a/` (~170 dosya). Capacitor ile Android'e sarılır (`capacitor.config.json`, `native/`).
- **Yapı:** çekirdek oyun dosyanın başında; sonraki her özellik dosyanın sonunda ayrı `<script>` bloklarında, eski fonksiyonları **sarmalayarak** eklenir (ör. `V6`, `MENU7`, `LOGIN8`, `TEN10`, `DONUSUM`, `AKICI112`). Blok başlıklarında hangi sürümde, neden eklendiği yazar.
- **Toplar (113):** dosya sonundaki `TOP113` bloğu `drawBall`/`ballTex`'i sarmalar (`ballTex113`, ışık önbelleği `lightLUT113`, rakam `glyph113`, renkler `COL113`). Eski çizim aynen duruyor (`topGorunum('eski')`).
- **Fizik:** sabit 1/60 sn adım (`stepFrame`, 20 alt adım), birikimli döngü (`loop`). Önemli sabitler: `MAXV`, `GEXP`, `MU_S`, `SPIN_K`, `SPIN_KE`, `ROLL_RES`, `CB8`, `RAIL_SPIN`, `CJ`/`SJ`, `JAW_E`/`JAW_T`, `BALL_E`. Masa: oyun alanı 760×380 birim, top yarıçapı `R` 11,75. Fizik çizgilerini görmek: `BANT_DEBUG=true`.
- **Kayıt:** telefonda `localStorage` (`save`). Test modu tek bayrak: `window.BBA_DEV` (test APK'da açık, yayın APK'da kapalı).
- **Testler:** `tests/` (pytest + Playwright, **170 test**). Hepsi ~13 dk sürer → parça parça çalıştırmak pratik. CI'da sadece pytest/playwright/pillow var: **testlerde numpy kullanma.** `test_gorunus` ekran görüntülerini önceki commit'le karşılaştırır.
- **Derleme (CI):** `.github/workflows/build.yml` → her push'ta test + APK; sürüm adı `surum-<çalıştırma no>`. İki APK:
  - Test: `https://github.com/furkankaraman755-dotcom/bilardo-ustasi/releases/download/surum-N/BilardoUstasi.apk`
  - Yayın hâli: `…/releases/download/surum-N/BlackballArena-yayin.apk`
  - Yeni APK'dan önce eskisi telefondan silinmeli (test imzası).
- **Ortam ipuçları (Claude'un bulut ortamı):** dış ağ kısıtlı; GitHub'a `gh` ile erişilir. `gh release view` (GraphQL) hata verebilir → `gh api repos/furkankaraman755-dotcom/bilardo-ustasi/releases/tags/surum-N` (REST) kullan. CI durumu: `gh api repos/…/actions/runs?per_page=2`.
- **Hata raporu:** oyunda Ayarlar → Hakkında → 📋 Hata raporunu kopyala (Furkan sohbete yapıştırır).
- **Araçlar:** `docs/araclar/` (ıstaka hizalama, video ölçüm araçları `docs/araclar/video/OKU.md`).

---

## 5. Şimdiye kadar yapılanlar (19 Kasım → 6 Aralık 2026, surum-1 → surum-112)

Tarih tarih ayrıntı: PROJE_NOTLARI **Bölüm 3**. Özet:

| Dönem | Sürüm | Yapılanlar |
|---|---|---|
| 06.12.2026 22:10 | Furkan "başla, GPT yapamıyor, kodla düzelt" → masa görselleri kodla fizik geometrisine oturtuldu (araç `docs/araclar/masa/`): bant hizası + delik boy/yer (radyal bükme) + cep ağzı düz çuha (Furkan: "işaretlediğim yerde çukur yapma, masa düz" → gölge kaldırıldı) + çene çizgisi. Sonuç `masalar_06aralik/duzeltilmis_{yesil,bordo,mavi}.webp`. **Yeşil: iyi.** Bordo/mavi: köşeler iyi, **orta ceplerin büyük kemerleri bozuluyor** (delik rayın içine 45 px kaymalı, kemere yer yok) → Furkan'a gösterildi, karar bekleniyor. Oyuna henüz eklenmedi. | Furkan: yeşili onaylar mı; bordo/mavi için orta kemeri küçük yeni görsel mi, bu hâli mi |
| 06.12.2026 21:40 | Yeşil masa v2 (ChatGPT düzeltmesi) ölçüldü → `masa3_yesil_krom_v2.webp`. Oyun alanı ✅ (bant iç kenarı x 112–2293, y 111–1200; olması gereken 118–2282 / 118–1202, fark ≤11 px). Delikler artık ≈%15 KÜÇÜK: köşe çap ≈110 (132 olmalı), merkez ≈(95,97) (85,85 olmalı); orta çap ≈89 (102), merkez ≈(1199,72)/(1199,1235) (1200,60/1260). Köşe çeneleri ≈30 px uzun (bant burnu x≈165 / y≈182'de bitiyor, 196 olmalı), orta ağız 1146–1253 (1137–1263 olmalı, ≈20 px dar). Başlanmadı. | Furkan: ChatGPT'de son düzeltme ya da Claude kodla düzeltsin |
| 06.12.2026 21:30 | Furkan ChatGPT'den 3. masayı (yeşil çuha, siyah-krom ray) getirdi, "doğru mu" dedi. Ölçüldü: 2400×1319 ✓, oyun alanı ≈%3 küçük (sorun değil), delikler hâlâ ≈%20 büyük (köşe ≈154 px, orta ≈122 px; olması gereken 132/102) ve masaya doğru kaymış (köşe merkez ≈(134,122), olması gereken (85,85); orta ≈(1200,86), olması gereken (1200,60)). Görsel `masalar_06aralik/masa3_yesil_krom.webp` olarak kaydedildi. Başlanmadı. | Furkan: ChatGPT'de düzeltme ya da Claude'un kodla küçültmesi kararı |
| 06.12.2026 20:55 | Furkan ChatGPT'de masa tasarlayacak → şablondan ölçüldü ve hazır komut verildi: görsel 2400×1319, bant iç kenarı x 118–2282 / y 118–1202 (oyun alanı 2164×1084, 2:1), köşe deliği merkez (85,85) çap 132, orta delik merkez (1200,60)/(1200,1260) çap 102, orta ağız bant hizasında x 1137–1263, köşe çeneleri 45°, top çapı 68 px; oranlar: köşe deliği alan genişliğinin %6,1'i, orta %4,7, top %3,1. | Furkan yeni masaları gönderir → ölçülür → "başla" |
| 06.12.2026 20:45 | Furkan: "delikler surum-113 gibi olacak, büyük/küçükse söyle, başlama". Ölçüldü: iki masada da delikler büyük (bordo ≈%35–40, mavi ≈%25–30). Doğru ölçü 2400×1319'da köşe çapı 132 px, orta 102 px. Karşılaştırma görseli Furkan'a gönderildi. Başlanmadı. | Furkan görselleri düzeltir / diğer masaları gönderir → "başla" |
| 06.12.2026 20:35 | NOT ALINDI (başlanmadı): Furkan 2 masa gönderdi (bordo-altın, mavi-gümüş; 2400×1319), "tüm masaları sil, bunları ekle, başlama, daha atacağım". Görseller `docs/bekleyen_gorseller/masalar_06aralik/` içine kaydedildi. | Furkan diğer masaları gönderir → "başla" → eski masalar silinir, yeniler hizalanıp eklenir |
| 06.12.2026 20:30 | Furkan masa ekleyecek, ölçü sordu → 2400×1319 px (yatay, rayla birlikte tam masa, PNG/WebP), şablon `docs/bekleyen_gorseller/masa_sablon_2400x1319.png` sohbete gönderildi. | Furkan masa görselini gönderir → Claude hizalar, tema olarak ekler |
| 06.12.2026 20:25 | CI: surum-113 ✅ ve surum-114 ✅ derlendi (testler yeşil, APK'lar yayında). Furkan'a 114 bağlantısı verildi. | Furkan 114'ü dener; masa görseli; Dolar kaldırma "başla" |
| 06.12.2026 20:05 | Denetçi alt ajan TOP113'ü inceledi: 1 görsel hata (sağ kenar çizgisi sol altta) + 1 önbellek notu → düzeltildi, yeni test; referansla tekrar karşılaştırıldı. Commit `[görünüş]` → surum-114. | Furkan 114'ü dener; masa görseli; Dolar kaldırma "başla" |
| 06.12.2026 19:45 | **surum-113: yeni top görünümü (TOP113)** yapıldı — referansla 6 tur karşılaştırma (renk farkı ort. 7/255), yuvarlanma/ayna testi, hız (eskisinden ~%45 hızlı), fizik dokunulmadı; yeni `tests/test_top113.py` (7 test), `test_beyaz_top` yeni ölçülere. Testler 168/168 + görünüş. Commit `[görünüş]` → CI. | Furkan 113'ü dener; masa görseli; Dolar kaldırma "başla" |
| 06.12.2026 18:55 | Furkan sordu: gizlersem neler değişir? Anlatıldı (görünürlük, APK indirme girişi, arkadaşın indirememesi, derleme hakkı, Claude erişimi aynı, geri alınabilir). GitHub Pages kullanılmıyor (kontrol edildi). | Furkan'ın gizli/açık kararı; surum-112 denemesi |
| 06.12.2026 18:45 | Furkan "depoyu sen gizle" dedi. Denendi: Claude'un bağlantısı depo ayarlarını değiştiremiyor (HTTP 403, ayar yazma izni yok). Furkan'a tarayıcıdan adımlar verildi. | Furkan gizlerse "gizledim" der → derleme kısaltılır (tam test sadece "derle"de) |
| 06.12.2026 18:40 | Furkan sordu: gizli depo neden ücretli? Anlatıldı: gizlemek bedava, ücret sadece GitHub'ın derleme makinesi (aylık hak aşılırsa). Öneri: gizliye alınırsa derleme kısaltılır (tam test takımı her push'ta değil) → hak yeter. Not: APK içindeki oyun kodu (index.html) gizli depoda da APK'dan okunabilir. | Furkan'ın gizli/açık kararı; surum-112 denemesi |
| 06.12.2026 18:35 | Furkan sordu: depoyu başkaları görebilir mi? Cevap: evet, depo public. Gizliye almanın yolu ve sonuçları anlatıldı (karar Furkan'da). | Furkan'ın gizli/açık kararı; surum-112 denemesi |
| 19–20 Kasım | ilk sürümler | Godot yerine web tabanlı oyun + GitHub Actions ile APK kararı. 8 Top oyunu, temel fizik, ıstakalar, masa temaları, mağaza. |
| 21–22 Kasım | 63–71 | Furkan'ın görsellerinden ekranlar (giriş, menü, hediyeler, logo), uygulama simgesi, siyah ekran düzeltmeleri, arka plandan 30 sn sonra yeniden başlatma (hile önleme), çip/nakit simgeleri, ıstaka standardı, 15+ masa teması, Özel Teklif, Sürpriz Kutuları efekti, 21 günlük lig sezonu. |
| 25–26 Kasım | 72–77 | Paket adı `com.blackballarena.game`, hata avı (22 düzeltme), görev haritası (`GOREV_HARITASI.md`), güvenlik ağı, V6 katmanı (12 yeni görsel: giriş, menü, mağaza, masalar), "çoğu buton çalışmıyor" acil düzeltmesi, kalite aşaması (AŞAMA K) eklendi. |
| 27 Kasım – 3 Aralık | 78–91 | Yeni ana ekran MENU7 (2400×1080), yeni giriş LOGIN8 (14 dil), açılış ekranı, **fizik yenilendi** (falso, kavis, massé — referans videolara göre), nişan çizgileri, **10 Top modu (WPA)**, bant yansıma hatası, profesyonel top/masa fiziği. |
| 4 Aralık | 92–98 | Referans maç videosu ölçümü → top fiziği; giriş pencereleri animasyonu; **Oluşturucu Modu** (masa düzenleyici); **Efsanevi ıstaka koleksiyonu** (Sakura Katana); bayraklar, ülke değiştirme. |
| 5 Aralık | 99–108 | 8 Top kuralları geri (surum-97 hâli), cebi oyuncu seçer; nişan çizgileri güçten bağımsız; ıstakanın Nişan/Güç değerleri çizgi boyu ve hıza bağlı; **Kızıl Taç** (şekil değiştiren efsanevi ıstaka); Çıkış Yap; vuruş hissi (ince ayar tekerleği, güç çubuğu, vuruş iptali); sapma çizgisi. |
| 6 Aralık | 109–111 | Referans video kıyası 1–2: açılışta üçgen tam dağılır, cebe giriş animasyonu, **yeni beyaz top** (6 nokta, 3B dönüş), **10 Top tam WPA** (cep seçimi, itme atışı, 3 faul), efsanevi ıstaka kazanma yolları, tam güç 3,0 masa boyu/sn, köşe ağzı 1,75 çap, ince nişan çizgisi + içi boş hayalet halka, bant sonrası kısa kayma. |
| 6 Aralık | 112 | Referans video kıyası 3 (iki MAX ıstaka videosu, kare kare ölçüm): **kayma sürtünmesi 4 kat** (`MU_S` 0,145 → toplar referanstaki gibi hemen düz yuvarlanır, uzaktan ortadan vuruş stop değil takip eder, kavisler kısaldı), **falso gerçekçi** (`SPIN_K` 1,0; kalkık ıstakada kavis/massé eski güçte `SPIN_KE` 1,7), **120 Hz telefonda akıcı çizim** (AKICI112), **köşe cepler incelendi** (fizik referansla aynı, fark sadece resimde), **masa şablonu** (`docs/bekleyen_gorseller/masa_sablon_2400x1319.png`). Denetçi: ONAY. Testler 162/162. |
| **6 Aralık akşam** | **113** | **Yeni top görünümü (TOP113)**: Furkan'ın referans görseli — doygun renkler, %45 numara dairesi + siyah serif rakam (6/9 altı çizgili), %55 şerit, beyaz top #F8F8F8 + 6 nokta %10, sabit önbellekli ışık (pencere yansıması + parlak nokta, kenar çizgileri, çuha yansıması), temas gölgesi. Renk/şerit/numara/nokta 3B döner. Fizik aynı. Eski görünüm `topGorunum('eski')`. |
| **6 Aralık akşam** | **114** | 113 + denetçi düzeltmesi: sağ kenardaki parlak çizgi sol alta düşüyordu (360°'yi aşan açı) → sağda; hazne/cebe düşmede doku önbelleği. |

---

## 6. Bundan sonra (TEK SIRA — PROJE_NOTLARI Bölüm 7 ile aynı)

> Furkan başka bir şey isterse o öne alınır. "Bekle/not al" → not; "başla" → yap.

**0. Furkan surum-114'ü telefonda dener** (113: yeni toplar referans görsele benziyor mu, numaralar okunuyor mu, ucuz telefonda kasma var mı; 109–112 dahil, kontrol listesi Bölüm 7 → 0). 112'den özellikle:
- Uzaktan ortadan vuruşta beyaz takip ediyor mu, toplar düz gidip "gerektiği yerde" duruyor mu?
- **Geri çekme yeterli mi?** Başlangıç ıstakasıyla uzaktan/yumuşak geri çekme artık zayıf (falso kaymayla söner). Zayıf gelirse **`SPIN_K`'yı artır, `MU_S`'e dokunma** (MU_S referans ölçümü; surum-81'deki "geri falso etkisiz" dersine bkz. Bölüm 5).
- Hareket akıcı mı (120 Hz)?

**1. Masa görselleri (2 geldi, Furkan devamını gönderecek, "başla" bekleniyor; mevcut bütün masalar silinecek — PROJE_NOTLARI Bölüm 7 → 1a)** — `masa_sablon_2400x1319.png` şablonuna göre: bant iç kenarı/çeneler kırmızı çizgide, delikler siyah dairelerde ve aynı büyüklükte, delik içi koyu ve derin (masaya bakan tarafta parlak halka yok), çeneler düz 45°. Ölçü tutmasa da Claude hizalar. Masa resmi oyunda 844×464 birime gerilir (`a/` içindeki masa resimleri 1350×742).

**2. Dolar/Nakit'i kaldırma ("başla" bekliyor)** — kararlar: dolarla alınanlar → **Elmas**; dolar veren ödüller → **AC ve Elmas** (oran başlarken sorulacak); mağazadaki Dolar sekmesinin yerine ne geleceğini **Furkan getirecek**; eski `save.cash` bakiyesi ne olacak (sorulacak). Kod yerleri listesi: Bölüm 7 → 2.

**3. Furkan'ın diğer kararları** — efsanevi eşikleri; 8 Top açılış kuralı (arkadaşın kararı); çene sekmesi (`JAW_E`); 8 Top'ta cebi elle seçme diğer odalarda da olsun mu.

**4. Görseller (Furkan gönderince)** — Kızıl Taç 1. form büyük görseli · 8 toplu yükleme ekranı görseli · 10 Top masa görseli · F-01 özel falso arayüzü.

**5. Istaka ekranı ve ödül bağlantıları** — sandık/kutu/turnuva ödülleri yeni ıstakalara bağlanmalı; boş sekmeler (Zafer, Sürpriz, Ülke).

**6. Ana ekrandan düşenler** (Görevler, Başarılar, Günlük Sandık, Özel Teklif, Sezon süresi) · Sıralama'ya ayrı ekran · pencere animasyonları diğer ekranlara.

**7. 8 Top gerçekçilik devamı (AŞAMA 8T, açık istekle)** — throw, squirt, bant teması (3 Bant öncesi şart), gerçek sesler, botların falso kullanması.

**8. Kalite (AŞAMA K)** — referans video ile ekran ekran karşılaştırma; eski mor ekranlar yeni tasarıma.

**9. Teknik (Aşama 1)** — bellek/APK boyutu/açılış süresi bütçeleri, bütün metinler 14 dile, CSS ayrı dosya.

**10. Büyük aşamalar** (ayrıntı `YOL_HARITASI.md`): Hetzner sunucu → giriş ve bulut kayıt → ekonomi sunucuda → **online 1'e 1** → gelir (AdMob + Google Play ödeme) → Play Store hazırlığı → kapalı test (12 kişi, 14 gün) → Türkiye'de yumuşak çıkış → global (8/9/10 Top, Snooker, 3 Bant online).

---

## 7. Belgeler haritası

| Dosya | Ne için |
|---|---|
| `CLAUDE.md` | Claude'un depo kuralları (her sohbette otomatik okunur) |
| `docs/DEVIR_TESLIM.md` | **Bu dosya** — devir teslim, başlangıç noktası |
| `docs/PROJE_NOTLARI.md` | Ana defter: Bölüm 0 tek bakış · 1 kimlik ve kurallar · 2 teknik · 3 tarihçe · 4 içerik · 5 hatalar ve dersler · 6 kararlar · **7 sıradaki işler** + referans video kıyasları |
| `docs/YOL_HARITASI.md` | Büyük fazlar (0–9), maliyetler, riskler, değişiklik günlüğü |
| `docs/GOREV_HARITASI.md` | Somut görevler (aşama aşama), "Sıradaki görev" bölümü |
| `docs/CIHAZ_TEST_LISTESI.md` | Telefonda deneme listesi |
| `docs/lig-sunucu.md` | Lig ve sunucu tasarımı |
| `docs/bekleyen_gorseller/` | Gelecek görseller için şablonlar/bekleyenler |
| `docs/araclar/` | Yardımcı betikler (ıstaka hizalama, video ölçümü) |

---

## 8. En önemli dersler (tamamı Bölüm 5)

- Furkan'ın görselleri birebir kullanılmazsa iş beğenilmiyor; kodla çizilmiş taklit yapma.
- Görselleri base64 gömmek siyah ekrana yol açtı → dosya olarak `a/`.
- `.click()` testleri görünmez katmanların dokunuşu yuttuğunu göremez → dokunuş testleri var, onları kullan.
- Satır ortasında `//` yorum kullanma (tek satır kod yutuluyor) → `/* */`.
- `const`'a tanımlanmadan erişim (TDZ) açılışı bozar → sona eklenen bloklarda `window.` / try-catch.
- Görünüş değişen commit'te `[görünüş]` unutulursa CI APK çıkarmaz; belge commit'inde `[skip ci]` unutulursa boş sürüm çıkar.
- Fizikte tek atıştan sonuç çıkarma; referans videoda birçok atış ölç (araçlar `docs/araclar/video/`).

---

## 9. İşlem günlüğü (en yeni en üstte — her işlemde bir satır)

| Tarih / saat | Yapılan | Sırada |
|---|---|---|
| 06.12.2026 18:30 | Yeni hesap GitHub'a bağlandı, depo klonlandı, DEVIR_TESLIM + PROJE_NOTLARI okundu. Furkan'ın kuralı eklendi: her işlemde DEVIR_TESLIM güncellenir (CLAUDE.md + bu dosya §0, §9, kural 12). | Furkan surum-112'yi dener; masa görseli; Dolar kaldırma "başla" |
| 06.12.2026 18:00 | Devir teslim dosyası yazıldı (eski hesap), defterler surum-112'ye güncellendi. | — |
