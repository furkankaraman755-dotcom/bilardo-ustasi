# Blackball Arena — Proje Not Defteri

Bu defter, yeni bir sohbette her şeyi baştan anlatmamak için tutulur.
Yeni sohbette ilk mesaj: **"docs/PROJE_NOTLARI.md dosyasını oku, oradan devam et."** · Başka Claude hesabına devir: önce **`docs/DEVIR_TESLIM.md`**.

Son güncelleme: 6 Aralık 2026, 20:05 (surum-113/114: yeni top görünümü) · Son sürüm: **surum-114** · Sıradaki: **Furkan surum-114'ü telefonda dener** (toplar + 112 maddeleri) (kontrol listesi Bölüm 7 → 0) → bkz. **Bölüm 0** (tek bakışta) ve **Bölüm 7** (tek sıra)

**İçindekiler**
0. **Tek bakışta: neredeyiz** (yeni sohbette önce burası)
1. Projenin kimliği ve Furkan'ın kuralları
2. Teknik altyapı (kod, kayıt, ekranlar, testler, derleme)
3. Şimdiye kadar ne yaptık (19 Kasım → surum-113, tarih sırasıyla)
4. Oyunun içeriği (masalar, fiyatlar, sandıklar, lig)
5. Yaşanan hatalar ve dersler
6. Konuşulan kararlar (maliyet, sunucu, paket adı, dil, ıstaka, 10 Top WPA, bant fiziği, referans video fiziği, giriş, Antrenman, Efsanevi kazanma yolları, nişan çizgileri, cep seçimi, 8 Top kuralları, beyaz top, 6 Aralık fizik ayarları)
7. Bundan sonra ne yapacağız (TEK SIRA, bekleyen kararlar, eksikler listesi)

---

## BÖLÜM 0 — Tek bakışta: neredeyiz (6 Aralık 2026, surum-113)

**Oyun şu an ne durumda?** Telefonda çalışan, çevrim dışı (sunucusuz) bir bilardo oyunu. 8 Top, 9 Top, 10 Top (tam WPA), Turnuva, Antrenman (Serbest + Oluşturucu Modu) oynanıyor; rakip yapay zekâ. Giriş ekranları (14 dil), ülke seçimi, mağaza, masalar, ıstakalar (efsaneviler dahil), lig, günlük ödüller var. Online, hesap sunucusu, gerçek ödeme ve reklam **henüz yok** (Hetzner kurulunca). Testler **170/170**.

**Son günlerde yapılanlar (surum-96 → 112):**
| Sürüm | Ne yapıldı |
|---|---|
| 96 | Antrenman → **Oluşturucu Modu** (masa düzenleyici) |
| 97 | **Efsanevi koleksiyon**: Sakura Katana (animasyonlu ıstaka) |
| 98 | Bekleyen 7 madde: bayrak (profil/maç/sıralama), profilden ülke değiştirme (30 günde bir), dil/ülke satırları 110 px, "DİL SEÇ", ülke penceresinde ✕, "ÜYE OL", doğrula ekranı |
| 99 | 8 Top kuralları **surum-97'deki hâline birebir geri**; "Tüm Toplar Cep Seç" odalarında **cebi oyuncu seçer, 1 kez değiştirebilir**; ana ekranda bayrak |
| 100 | **Nişan çizgileri güçten bağımsız**; uzun isimde bayrak taşmaz; yapay zekânın seçtiği cep korunur |
| 101 | Hedef çizgisi boyu **ıstakanın Nişan değerine**, en yüksek hız **Güç değerine** bağlı (Başlangıç ıstakası en çok %85 hız) |
| 102 | Beyazın ilk çizgisi **sınırsız** (ilk topa ya da banda kadar); **ekranlar sabit** |
| 103→104 | **Kızıl Taç**: şekil ve renk değiştiren efsanevi ıstaka |
| 105 | Ayarlar → Hesap → **Çıkış Yap** · L = 2…4 çap (falsoya göre motor yolu 108'de kaldırıldı) |
| 106→107 | **Vuruş hissi:** ince ayar tekerleği 0,02°/px · güç çubuğu sarı→kırmızı + "Vuruş iptal edildi" · test sürümünde debug |
| 108 | **Sapma çizgisi** her zaman düz, 90° teğet, 1,5 çap |
| 109 | Referans video kıyası 1: açılışta üçgen tamamen dağılır (küme çözücü), referans videodaki gibi cebe giriş, çizgili topta numara dairesi %45, ıstaka vuruştan hemen sonra kaybolur |
| **110** | **Yeni beyaz top** (fildişi, 6 siyah nokta %12, 3B dönüş) · **10 Top tam WPA** (cep elle, açılış kuralı, itme atışı, 3 faul = kayıp, masadan çıkan top faul, süre dolması faul) · **efsanevi ıstaka kazanma yolları** (sezon Astra+, her 10 turnuva şampiyonluğu, 500 galibiyet, mağazada 5B 🪙) · **fizik:** tam güç 3,0 masa boyu/sn, köşe ağzı 1,75 çap, bant paralel 0,90, çene teması tek kez (ölçüldü) · 109 denetçi bulguları |
| **111** | Referans video kıyası 2: **nişan** ince beyaz çizgi + koyu kenar, ana çizgi hayalet topun **merkezine** kadar, hayalet **içi boş ince halka** · **bant sonrası kısa kayma** (sert çarpmada ek hız kaybı) |
| **112** | Referans video kıyası 3: **kayma `MU_S` 0,145** (referans gibi kısa kayma, düz yollar, uzaktan ortadan vuruş takip eder) · **falso `SPIN_K` 1,0** (kalkık ıstaka 1,7) · **120 Hz akıcı çizim** (AKICI112) · masa şablonu |
| **113** | **Yeni top görünümü (TOP113)** — Furkan'ın 16 toplu referans görseli: çok doygun renkler, numara dairesi %45 + siyah kalın serif rakam (6/9 altı çizgili), şerit %55, beyaz top #F8F8F8 + 6 siyah nokta %10, sol üst pencere yansıması + keskin parlak nokta, kenar çizgileri, altta çuha yansıması, temas gölgesi. Işık sabit ve önbellekli; renk/şerit/numara/noktalar 3B döner. Eski görünüm: `topGorunum('eski')` |
| **114** | 113 + **denetçi düzeltmesi**: sağ kenardaki parlak çizgi (360°'yi aşan açı aralığı) yanlışlıkla sol alta çiziliyordu → sağda; hazne/cebe düşmede top dokusu önbelleği yeniden kullanılıyor. Yeni test. |

**Şu an geçerli önemli kurallar ve değerler (değiştirmeden önce Furkan'a sor):**
- **8 Top kuralları** = surum-97 (bant faulü yok, masadan çıkan top cebe sayılır). Kural değişikliği sadece Furkan/arkadaş açıkça isterse.
- **Fizik (Furkan 06.12 gece onayı: "diğer değerler doğru, dokunma"):** tam güç `MAXV` = **3,0 masa boyu/sn** (≈97 çap/sn) · güç eğrisi `GEXP` 2,2 · Istaka hızı MAXV × (0,85 + 0,15 × Güç/10) · yuvarlanma 1,43 çap/sn² · kayma `MU_S` **0,145** (≈22 çap/sn², surum-112; önce 0,035) · falso `SPIN_K` **1,0** / kalkık `SPIN_KE` 1,7 · köşe ağzı **1,75 çap** (`CJ`), orta ağız 2,0 çap (`SJ` 23,4) · bant dik `CB8` hi/lo/v0 aynı, paralel `CB8.t` **0,90** · banttan sonra kayma `RAIL_SPIN` 0,4 / `RAIL_SPIN_V` 20 çap/sn · çene `JAW_E` 0,6 / `JAW_T` 0,85 (dokunulmadı) · açılış küme çözücü sadece açılışta · `BRK_MIN_F` 0,85 (etkisiz).
- **Nişan (111):** çizgi `LW` 2,4 beyaz + koyu kenar (siyah %75, LW+2,8) · ilk çizgi sınırsız ve **hayalet topun merkezinde** biter · hayalet = **içi boş ince halka** (beyaz 1,8 px, iki yanda ~1 px koyu) · hedef çizgisi L·cos θ, L = 2…4 çap (Nişan 0…10) · sapma çizgisi düz, 90°, 1,5 çap · çizgiler güçten bağımsız · HASSAS sadece açıyı inceltir · tekerlek 0,02°/px.
- **Toplar (113, TOP113 bloğu):** tek ortak çizim `drawBall → ballTex` (dosya sonundaki TOP113 sarmalayıcısı; `ballTex113`, ışık `lightLUT113` boyut başına önbellek, rakam `glyph113`, gölge `shadow113`). Renkler `COL113` (1/9 #F7B500 · 2/10 #0B3FD0 · 3/11 #E00A14 · 4/12 #5E12B0 · 5/13 #FF5A00 · 6/14 #0C9A3A · 7/15 #8A0A14 · 8 #0A0A0A), beyaz `CB113` #F8F8F8, nokta `CB113_DOT` 0,10, şerit `STRIPE113` 0,55, numara dairesi DR .893 (%45). Simgelerde beyaz top izometrik dönük (3 nokta kenarda). **Eski görünüm (110 beyaz top dahil) kodda duruyor:** `topGorunum('eski')`; yedek `docs/yedek/top_cizim_surum112.js`.
- **Cep seçimi:** 8 Top "Tüm Toplar Cep Seç" odalarında oyuncu seçer, 1 kez değiştirebilir · **10 Top'ta her atışta oyuncu cebe dokunarak seçer** (serbestçe değiştirir; itme atışında cep yok) · yapay zekâ kendi seçer.
- **10 Top:** tam WPA (Bölüm 6, 6 Aralık kararları). İtme atışı düğmesi `#t10Push` sadece açılıştan hemen sonraki atışta.
- **Efsanevi ıstakalar:** şansla (kutu/sandık) çıkmaz. `EFS_SEASON_LG` 'Astra', `EFS_TOUR_N` 10, `EFS_WINS_N` 500, `EFS_PRICE` 5B 🪙 (**AC = çip**; Furkan: "AC yeni çipimiz, Elmas da var, doları kaldırdık"). Her yol sıradaki alınmamış efsaneviyi verir (Kızıl Taç → Sakura).
- **Görünüş:** delikler lacivert; tasarım bizim temamız (ıstaka, güç çubuğu, tekerlek referanstan kopyalanmaz).
- **İsim kuralı:** kodda, yorumlarda, testlerde, notlarda başka oyunun adı yazılmaz; "referans video / referans oyun" denir.
- **Derleme:** Furkan "derle" ya da "başla" demeden APK derlenmez; "bekle / not al" → sadece not.

**Sıradaki (tek sıra, ayrıntı Bölüm 7):** 0) Furkan surum-114'ü telefonda dener (yeni toplar + 112: geri çekme yeterli mi?) → 1) masa görseli (şablona göre) → 2) Dolar/Nakit kaldırma ("başla" bekliyor) ve Furkan'ın diğer kararları (Bölüm 7 → 2) → 3) görseller (Kızıl Taç 1. form, 8 toplu yükleme ekranı, 10 Top masası, F-01 falso arayüzü) → 4) ödül bağlantıları ve boş ıstaka sekmeleri → … → büyük aşamalar (Hetzner sunucu, online 1'e 1, Play Store).

## BÖLÜM 1 — Projenin kimliği

| Konu | Bilgi |
|---|---|
| Oyunun adı | **Blackball Arena** (önce "Bilardo Ustası", kısa süre "8 Blackball Arena") |
| Tür | Mobil 8 top bilardo; online ve çok oyunculu olacak |
| Hedef | Google Play Store, sonra global (milyonlarca indirme hedefleniyor) |
| Örnek alınan | referans video |
| Sahibi | Furkan. Sadece telefondan çalışıyor, bilgisayar yok |
| Önemi | Furkan'ın sözü: "bu oyun umudumuz, son çaremiz". Para az; her harcama dikkatle seçilir |
| Depo | github.com/furkankaraman755-dotcom/bilardo-ustasi |
| APK indirme (test) | `https://github.com/furkankaraman755-dotcom/bilardo-ustasi/releases/download/surum-N/BilardoUstasi.apk` — test modu açık (5 milyar çip, kilitler açık) |
| APK indirme (yayın hâli) | `…/releases/download/surum-N/BlackballArena-yayin.apk` — test modu kapalı, gerçek oyuncu gibi (1.000 çip), ayrı kayıt |
| Paket adı | **`com.blackballarena.game`** (kalıcı, surum-72'den beri; eskisi `com.bilardoustasi.oyun`) |
| Tasarım dili | surum-76'dan beri: mavi ana menü + altın; giriş/mağaza/masalar Furkan'ın 3B görselleri. Eski ekranlarda siyah-altın-mor |
| Para birimleri | **AC** (yeni çip, oyun parası) ve **Elmas**. **Nakit/Dolar kaldırılacak** (6 Aralık kararı; kodda hâlâ var, "başla" bekliyor — Bölüm 7 → 2) |
| Sunucu | Henüz yok. Karar: **Hetzner**; Firebase'in rolü sonra konuşulacak |

### Furkan'ın kalıcı kuralları
1. **"Bekle / başlama / not al"** → sadece not alınır. **"Başla" / "yap"** → uygulanır.
2. **Başka hiçbir şeyin ayarı bozulmaz.** Sadece istenen değişir.
3. **Ekranlar Furkan'ın görsellerine birebir yapılır:** görsel parçalanır, yazılar silinip canlı yazı konur, ekran tam ekran olur, **her düğme çalışır**. Kodla çizilmiş taklit "acemice" bulundu, istenmiyor. Furkan "hepsi 3B olsun" dedi.
4. Masa görselleri toplu gelir; "yap" denince soru sormadan her biri ayrı tema olarak eklenir. Masalar ekranında mevcut masaların hepsi isimleriyle görünür.
5. Gerçek kişi benzerliği ve telifli karakter (Naruto, Goku vb.) yapılmaz.
6. Yeni APK kurmadan önce eskisi silinmeli (şu an test imzası kullanılıyor).
7. Test parası, kilit açmalar ve kısayollar tek bayrağa bağlı (`window.BBA_DEV`); yayın APK'sında kapalı. İsim TÜRKPATENT/WIPO'da kontrol edilecek.
8. Furkan görsel üretir (kendi yapay zekâ aracıyla). Claude resim üretmez; görselleri oyuna yerleştirir, temizler, parçalar ve hizalar.
9. Büyük işlerde **denetçi alt ajan** çalışır, işi adım adım izler, hata görünce uyarır. **Denetçi Furkan'a haber verilmeden asla kapatılmaz;** görevi bitince Furkan'a söylenir.
10. "✅ işareti yetmez": görev bitti demek, oyunun o kısmının **eksiksiz ve profesyonel** olması demek (AŞAMA K bunun için var).
11. Her işten sonra: test → commit → push → CI (`surum-N`) → indirme bağlantısı. Sonra bu defter ve `YOL_HARITASI.md` güncellenir. Başka sohbet de çalışıyor olabilir: işe başlamadan `git pull`.
12. **Token tasarrufu (30.11.2026, kalıcı):** kısa cevap, gereksiz tekrar yok (aynı dosyayı tekrar tekrar okuma yok, az ekran görüntüsü), alt ajanlara sadece değişen kısım verilir ve kısa rapor istenir. **Ama iş asla kötü yapılmaz:** test, denetçi onayı ve kalite kontrolünden ödün verilmez. Tam test takımı CI'da çalışır.
13. **Başka oyunun adı yazılmaz (05.12.2026, kalıcı):** kodda, yorumlarda, testlerde ve notlarda başka bir oyunun adı geçmez; "referans video" denir. Tasarım bizim temamızda kalır.

---

## BÖLÜM 2 — Teknik altyapı

### Kod
- **Oyun kodu:** Tek dosya `index.html` (~0,75 MB, ~6650 satır; çevirilerin ~47 KB'ı LOGIN8'de). HTML5 + JavaScript, Canvas 2D. Fizik motoru tamamen bize ait.
- **Görseller:** `a/` klasöründe 185 dosya (WebP + 3 MP4 kutu efekti + 2 Montserrat yazı tipi `.woff`). HTML'e gömülmez, dosya yoluyla yüklenir. Yeni V6 görsellerinin adı içeriğin sha1'inin ilk 12 harfi.
- **Yöntem:** Yeni özellik = dosyanın sonuna eklenen betik; eski fonksiyonlar sarmalanır (önce yenisi çalışır, sonra eskisi çağrılır). Eski kod silinmez, bozulmaz.
- **Yorum kuralı:** Satır içinde sadece `/* */`. `//` tek satırlık kodun devamını yutuyor (surum-73'te yaşandı).
- **Önemli kod parçaları:**
  - Çekirdek: `save`, `TABLES`, `ROOMS`, `ALL_CUES`, `LEAGUES`, `BOXES`, `show()`, `startGame()`, `gameOver()`, `drawTable()`, `drawCue()`, `resize()`, `loop()`
  - Para ve güvenlik: `antiCheat` (maçtan kaçan kaybeder), `feeGuard` (giriş ücreti iadesi, 16 sn bekçi), `_feeVoid`, `goDone`, `_boxLock`, `save.pendRw` (yarım kalan ödül), `cleanName`
  - Kararlılık: `lifecycle` (30 sn arka plan → yeniden başlat), `ensureScreen` (siyah ekran), `selfHeal` (ölçü), `freeGame` (bellek)
  - Görsel: `chipFly2`, `imgTables`, `cueStdDraw`, `boxFx`, `ofFit`, `fullFit`
  - Lig: `lgCredit`, `lgTick`, `renderLead`, `openLead`, `leadGoBack`
  - Geri tuşu: `bbaBack` (önce pencere kapanır, ana menüde uygulama arka plana)
  - Özel Teklif: `OFFER_PRICE`, `buyOffer`
  - Sona eklenen bloklar (sırasıyla): V6 → FREE6 → MENU7 → **TEN10** (10 Top) → **LOGIN8** (giriş + açılış yükleme ekranı). Hepsi `/* ===== AD */` yorumuyla başlar.

### Kayıt (telefonda, `localStorage`)
- İki yuva: `KEY` (ana) ve `KEY_B` (bir adım geride yedek). Bozuk ana kayıt `KEY_X`'e taşınır, yedekten açılır, "Kayıt kurtarıldı" notu düşer.
- Yayın sürümünde anahtarlara `_yayin` eklenir (`bilardo_ustasi_v1_yayin`), test ve yayın kayıtları karışmaz.
- `validSave` (doğrulama), `saveRepair` (NaN vb. onarım), `bbaTrim` + `BBA_LIM` (listelere üst sınır), `persist` (hafıza dolarsa temizleyip tekrar dener, olmazsa uyarır).
- Sıfırla / yedekten yükle: `window._bbaNoSave=1` (sayfa kapanırken eski kayıt geri yazılmasın).
- Yedek: yedek kodu, dosyaya kaydet (İndirilenler/BlackballArena/…txt), dosyadan yükle, paylaş (Drive/WhatsApp). Hepsi `validSave`'den geçer.
- **Hesaplar (surum-76):** `bba_acc` içinde, telefonda. Şifre PBKDF2-SHA256, 60.000 tur, tuzlu; açık saklanmaz. "Beni hatırla" kullanıcı adı `bba_remU`. Hesaplar henüz ayrı kayıt değil (tek `save`). Sunucu gelince taşınacak.
- Dil: `bba_lang` (tr, en, es, de, fr, ar).

### Teşhis
- `bbaLog` (son 50 hata), `bbaIz` (açılış izi; ilk 12 satır korunur, önceki açılış `bba_iz_onceki`), `bbaDevice` (Android, model, WebView, bellek), `bbaReport()`.
- Ayarlar → Hakkında → 📋 Hata raporunu kopyala / 📤 Paylaş. Oyuncu adı ve bakiye raporda yok.
- `BBA_SURUM`: CI `__SURUM__`'u derleme numarasıyla değiştirir.

### Telefon köprüsü
- `native/MainActivity.java`: tam ekran, Android geri tuşu, `setTextZoom(100)` (telefonun yazı boyutu oyunu bozmasın).
- `BbaNative` Capacitor eklentisi (`saveText`, `shareText`); `super.onCreate`'ten önce kaydedilir. JS'te `bbaNat()`, `bbaSaveFile()`, `bbaShare()`, `bbaCopy()`.

### V6 katmanı (surum-76: Furkan'ın 12 görseli)
- Kod: `index.html` sonunda `/* ===== V6 */` stil + betik bloğu. `IMG` haritası görsel adlarını tutar.
- Tasarım ölçüsü **1600×900**. `.v6` kapsayıcısı, `v6fit()` genişliğe göre ölçekler (`sx = ekran genişliği / 1600`); üst/alt güvenli bant `data-t` / `data-b`.
- `.v6h` = görselin üstündeki görünmez dokunma alanları; `.v6t` = canlı yazılar; `.v6m` = tam ekran görsel pencereler.
- **Dokunuş kuralı (surum-77 dersi):** tam ekran kaplayan katmanlar `pointer-events:none`, düğmeler `.v6 .v6h{pointer-events:auto!important}`. Genel `button` CSS'i `.v6 .v6h` için `!important` ile sıfırlanır (yoksa mor düğme görünür).
- Sınıf adları `v6` önekli (eski `.win/.nm/.pl/.fr/.bd/.lk` kurallarıyla çakışmasın).
- `inset:0` yerine açık `left/top/right/bottom` (eski WebView'lar `inset`i tanımıyor).
- Fonksiyonlar: `buildLogin/openGiris/openSifre/openUye/openDil`, `buildMenu/refreshMenu/quickPlay`, `buildShop/setTab/tlBuy/claimGift/buyChest/openDailyChest`, `buildTables/renderTables6/openTables6`.
- Sarmalananlar: `openShop` (`'free'` → eski ücretsiz ödüller, `'tables'` → 3B Masalar, kutu/teklif/paket eşlemesi), `show`, `refreshCoins`, `bbaBack`. Eski `#shopTabs` gizli.
- Dışa açık: `window.V6API`, `SHOP6`, `openShop6`, `openTables6`, `openDailyChest`.
- **3B masalar:** `homog(w,h,quad)` → CSS `matrix3d`. Üstten çizilmiş masa resmi görseldeki 3B gövdeye perspektifle oturtulur (`BIGQ` büyük önizleme, `CARDQ` kartlar). Yeni masa eklenince kendiliğinden 3B olur.
- RTL (Arapça): `[dir=rtl] .v6t.l{direction:rtl;justify-content:flex-end}`, şifre alanlarında sağ boşluk 70.
- **Efsane Sandıklar ekranı (`#free6`, surum-78):** dosya sonunda `FREE6` bloğu. `window.V6UI` (V6'nın el/hot/txt/toast/fit parçaları) ile kurulur. `openShop('free')` → `openFree6()`. Ödül mantığı eskisiyle aynı (`save.free`, `FREE`). Altında **SANDIKLARIM** (4 yuva: Kilidi Aç / Sırada / süre → elmasla aç / AÇ!). `renderSlots` ve `giftCounts` sarmalandı.
- **Eski `#shop` ekranı artık hiçbir yoldan açılmaz.** Kodda duruyor (silinmedi), sekme çubuğu `#shop #shopTabs,#shopTabs{display:none!important}` ile gizli.
- Görsel temizleme araçları (Claude'un çalışma klasöründe, depoda değil): `sil.py` (silme / yatay-dikey doldurma), `warp.py`, `assets.py`, `map.json`.

### Görsel ölçü standardı (3 Aralık kararı)
- Yeni görseller **2400×1080** (Furkan'ın telefonu 20:9). Görseller **asla gerilmez/sıkıştırılmaz**; tek oranla sığdırılır.
- Kart 408×374 · kaydırma düğmesi 450×100 · büyük düğme 500×140 · küçük simge 160×160 · para simgesi 256×256 · sandık/avatar 512×512 · masa 2400×1200 · ıstaka 2400×120 · uygulama simgesi 1024×1024 · Play tanıtım 1024×500.
- Önemli öğeler kenardan 120 px içeride. Değişen yazılar (isim, seviye, para, rozet sayısı) görselde **boş** bırakılır, oyun canlı yazar.

### Yeni ana ekran — MENU7 (surum-79…82)
- Kod: dosya sonunda `/* ===== MENU7 */` bloğu, `window.MENU7={build,refresh,fit,go}`. Eski V6 menüsü silinmedi: `#menu.m7on>.v6{display:none}`.
- Tasarım 2400×1080, `fit7`: tek oran `min(gen/2400, yük/1080)`, ortalı; farklı oranlı telefonda kenarda koyu şerit.
- Kaydırma: `.m7vp` ekran genişliğinde, iç boşluk 120; 7 kart 408×374, aralık 30, `STEP`=438, `END`=876 (2 kart). Doğal kaydırma + scroll-snap (2 durak) + `settle()` (yarıda kalırsa en yakın durağa) + düğmelerle 0,75 sn `slide()`. Kayarken tüm kartlar tam renk, dururken (`rest7`) 5'li alan dışındakiler gizli. Kayma sesi Web Audio (oyunun sessiz/ses ayarına bağlı).
- Canlı: avatar (yoksa baş harf), isim, SEVİYE, XP, çip (AC), elmas, posta rozeti, Ödüller rozeti, İstakalar "!".
- Bağlantılar: 8 Top → ülke odaları · 9 Top → 9 Top maçı · 10 Top/Snooker/3 Bant → "yakında" · Turnuvaya Katıl → turnuva · Egzersiz → egzersiz · profil/kalem → profil · çip + → mağaza · elmas → bilgi · posta · ayarlar · Arena Pass → "yakında" · Arkadaşlar → Özel Oyun · Klan → "yakında" · İstakalar · Masalar · Ligler ve Sıralama → lig · Ödüller → Hediyeler · Mağaza.
- Görseller `a/` içinde (sha1 adlı webp); kaynaklar `docs/bekleyen_gorseller/`.

### Yeni giriş — LOGIN8 (surum-85)
- Kod: dosya sonunda `/* ===== LOGIN8 */` betiği, `window.LOGIN8={open,build,setLang,fit,fitAll,state}`. Eski V6 giriş silinmedi: `#login.l8on>*:not(.l8){display:none}`.
- Tasarım 2400×1080, tek oran (MENU7 gibi). Sınıflar `l8` önekli (oyunun `.tile`, `.nm` gibi eski kuralları çakışıyordu).
- 14 görsel (giriş + 12 pencere + yükleme), yazılar silindi, hepsi canlı. Parçalar: ok işaretleri, bayraklar (5'i görselden, 9'u aynı kapsül biçiminde SVG), seçili satır çubuğu, kaydırma tutamakları, ses kaydırıcısı (dolgu + top), açık anahtar, yükleme çubuğu dolgusu. Montserrat yazı tipi `a/` içinde (woff).
- Pencereler: girisyap, sifre, gonderildi, uye, kosul, dogrula, olustu, misafir, diger, dil, dilok, ses, yukle. Her pencerede ses ve dil düğmesi çalışır; form yazıları pencereler arası korunur (`FS`).
- **Sunucu olmadan:** e-posta doğrulama ve şifre sıfırlama test APK'sında akışı gösterir (kod ekranda "TEST:" ile); yayın APK'sında "sunucu kurulunca açılacak" der, Üye Ol doğrudan Hesap Oluşturuldu'ya geçer.
- Diller (14 + Sistem Dili): en, de, es, fr, id, it, pt, pb (Brezilya), ru, tr, ja, ko, hi, vi. `bba_lang` = kod ya da `sys` (ilk açılışta telefonun dili). Arapça kaldırıldı. Uzun çeviri kutusuna sığmazsa küçülür (`fitT`). Oyunun geri kalanı hâlâ Türkçe (1-04).
- Ses Ayarları: Ses Efektleri = `save.set.vol`, Tüm Sesleri Kapat = `save.set.mute`, Müzik = `save.set.music` (oyunda henüz müzik yok, ayar saklanıyor).
- Yükleme ekranı: girişten sonra ~2,2 sn, canlı yüzde ve çubuk, sonra menü.
- Görsel kaynakları `docs/bekleyen_gorseller/giris8/`; temizleme betikleri Claude'un çalışma klasöründe (depoda değil).

### Uygulama simgesi (G-04, surum-85)
- Furkan'ın 1024×1024 amblemi. Uyarlanabilir simge: ön katmanda amblem 74 dp (108'in içinde), arka katman amblemin mavisi (#01246e). Dairede 9 ve 10 kesilmez, sadece köşeler gider. Eski tip `ic_launcher` (yuvarlak köşe) ve `ic_launcher_round` (daire) da amblem. Play için `docs/magaza/play_ikon_512.png`. Açılış efektindeki amblem (inImg) değişmedi.

### Açılış (surum-87)
- Eski amblem efekti (`introFx`, `#intro`) artık çalışmaz; kodu duruyor, `?intro=long` ile görülebilir. `introFx` `#intro`'yu boşaltıp `data-boot8` koyar; LOGIN8'deki `boot()` aynı kutuya yükleme ekranını kurar (~2,4 sn, canlı % ve çubuk), sonra kutu kaybolur ve altta zaten açılmış olan ekran görünür: giriş yapılmışsa **menü**, yapılmamışsa **giriş**.
- Girişten (Giriş Yap / Hesap Oluşturuldu / Misafir) sonra da yükleme ekranı gelir (`enter()`), sonra menü. Furkan: "bu hep tekrar edecek".
- `#intro` varken geri tuşu yok sayılır, `ensureScreen` beklemede. LOGIN8 çökerse `#intro` 4 sn sonra kendiliğinden kalkar (oyun kilitlenmez).
- Testlerde (webdriver) açılış ekranı atlanır; `?boot=1` ile zorlanır (`test_acilista_yukleme_ekrani_sonra_menu`).

### Istakalar (surum-87)
- Furkan: "bütün ıstakaları sil, sadece Başlangıç kalsın, görevlere/ödüllere dokunma". `ALL_CUES` (listeler, seçim, ıstaka ekranı) içinde sadece `basic` var. Kayıtta `save.cues` yeni listeye süzülür, `save.cue='basic'`.
- Tanım dizileri (`CUES`, `CHEST_CUES`, `BOX_CUES`, `EVENT_CUES`, `ULKE_CUES`) **silinmedi**: sandık/kutu/ülke rozeti/turnuva kodu bunları kullanıyor. **Bilinen yan etki:** bu ödüller hâlâ eski bir ıstaka parçası gösterebilir (oyuncu kullanamaz, sonraki açılışta listeden düşer); ülke rozeti mesajı "… İstakası kazandın" der. Yeni ıstakalar gelince ödüller yeni ıstakalara bağlanacak.
- **surum-97: Efsanevi koleksiyonu** (`cat:'efs'`, `model:'legend'` → "Efsanevi" etiketi; İstakalar'da "Efsanevi" sekmesi + Koleksiyonlar kartı 🌸). `EFS_CUES` listesi `ALL_CUES` temizliğinin hemen arkasında (kayıt süzgecinden önce girmeli, yoksa `save.cues`'tan düşer). Resim `CUE_IMG_SRC/AR`, canlı efekt `sfx:'sakura'` → sona eklenen `EFS` betiğindeki `drawCue` sarmalayıcısı + `sakuraFx`. Test sürümünde açık (`own()`, yalnız `TEST_UNLOCK`); yayın sürümünde listede görünür ama kilitli ("🔒 Yakında") — nasıl kazanılacağına Furkan karar verecek.
- Yeni ıstaka eklemek: `ALL_CUES`'a girmesi yeter; `cueStdDraw` Ejder ölçüsüne (kabza solda, uç sağda) kendiliğinden oturtur.

### 10 Top — TEN10 (surum-88)
- Kod: dosya sonunda `/* ===== TEN10 */`. Oda: `window.TEN10_ROOM` (`id:'ten'`, `game:'10'`, giriş 2.500, ödül 5.000, rakip orta). Ana menü 10 Top kartı → `startRoom` (eşleşme ekranı, ücret, ödül, XP aynı sistem).
- Sarmalananlar: `newGame` (dizilim), `legalTargets` (en küçük numara), `cush` (temastan sonra bant: `railAfter`), `shoot` (çağrılan top + cep `ctx10`), `endShot` (WPA kuralları), `drawCall` (seçilen topa sarı halka), `aiTurn` (yapay zekâ en küçük numarayı çağırır), `timeUp` (seçim penceresi açıkken süre durur). Eski koddaki küçük değişiklikler: `callRule` 10 için de açık (cep seçme/oto cep/cep halkası 8 Top call_all ile ortak), HUD top dizisi ve nişan rengi 10'u 9 gibi sayar.
- Kurallar: 1-2-3-4 üçgen (1 ayak noktasında uçta, 10 üçüncü sıranın ortasında, gerisi karışık) · önce en küçük numaraya değ · açılışta seçim yok; açılışta top girerse devam · sonra her atışta **top + cep**: topa dokun (seçer, nişanı bozmaz, ikinci dokunuş kaldırır), cebe dokun; seçilmezse nişan hattındaki top, o da yoksa en küçük numara çağrılmış sayılır, cep otomatik önerilir · seçilen top seçilen cebe girerse devam (başka girenler de kalır) · girmezse sıra geçer; **şans eseri top girdiyse** sırası gelen "Devam et / Pas geç" seçer (`offerOption`; yapay zekâ iyi atışı varsa devam eder) · **faul:** beyaz girer, ilk temas yanlış, hiç temas yok, temastan sonra bant yok ve top da girmedi → rakibe top elde (her yere) · **10:** seçilip seçilen cebe kurallı girerse kazanır; açılışta, faulde, seçilmeden ya da yanlış cebe girerse ayak noktasına geri konur (`respot10`).
- Yapılmayan WPA kuralları (Furkan istemedi): açılış sonrası push-out, 3 ardışık faulde kayıp, açılışta 4 topun banda değmesi. Bilinen küçük: 10 geri konurken `freeSpot` beyaz topu hesaba katmıyor (9 Top'ta da öyle, nadir); elle seçilen topta cep otomatik önerisi nişan hattındaki topa göre yapılır.
- Masa: şimdilik oyuncunun seçili masası. Furkan'ın 10 Top masa görseli gelince 10 Top'a özel masa olacak.

### Fizik motoru (surum-81…84, bant/adım surum-89…90)
- **Güç:** `pw2v(p)=MAXV·(P0+(1−P0)·(p/100)^1.8)`, `P0`=0.016, `MAXV`=27; `v2pw` tersi (yapay zekâ da kullanır).
- **Dönüş modeli:** her topta `wx,wy` (R·ω, hız biriminde) ve `wz` (yan). `physStep`: kayma u=v−w varsa `MU_S`=0.035 ile v −= k·û, w += 2.5k·û (katı küre). Yuvarlanırken `friction()` → `decel` (ROLL_RES 0.0065×1.15, LIN_DAMP 0.0045×1.15, yavaşta yumuşak), STOP_V 0.035. Görsel dönüş w'ye göre.
- **Vuruş:** `strikeState(sp,aim,spinX,spinY,cueElev,spinK)`; `SPIN_K`=1.7. Ortadan vuruş w=0 (kayar), üst takip, alt geri çeker. `cueElev` (0–80°): yatay hız ×(1−0.72·sin e), ileri/geri dönüş ×(1+1.2·sin e), yan falso → w'ye yan bileşen (sin e^1.6·2) = kavis/massé; `wz` ×cos e.
- **Bant (surum-90):** çarpışma çizgisi = çizilen bandın iç kenarı (`CUSH`, `drawCushions` aynı diziyi çizer); `CUSHN` = her parçanın masaya (çenede cebe) bakan normali, işaretli uzaklık → banda giren top hep masaya doğru itilir. `segContact`/`cushResolve`: en derin temas önce, alt adımda en çok 3 çözüm (çift sekme yok); çene burunları yuvarlak. `cushBounce`: ayna (dik ve paralel aynı k) → geliş açısı = yansıma açısı; k = min(0.95, 1−0.22·cos) → dik gelişte 0.78 (`CUSH_E`), sıyırarak 0.95 (`CUSH_T`). Çene/burun: k = min(0.85, 1−0.4·cos) (`JAW_E` 0.60/`JAW_T` 0.85), yan falso yok. w de aynı katsayıyla döner. Ayrı 0.78/0.95 denendi: açıyı yatırıp açışta top sokmayı %57→%9'a düşürdü, ayna ile %43. Debug: `BANT_DEBUG=true` (kırmızı çarpışma çizgisi, sarı merkez sınırı, yeşil düşme çemberi) — kapalı.
- **Top-top (surum-90):** `BALL_E` 0.95, kütleler eşit; kayan beyaz tam vuruşta durur (stop), yuvarlanan beyaz doğal olarak biraz takip eder. **Adım:** `stepFrame()` = kare başına `NSUB`=20 eşit alt adım (1/1200 sn) + `friction()`; oyun döngüsü, `simTrace` ve testler bunu kullanır. En hızlı topta alt adım 1,35 birim (R=11,75) → tunneling yok. **Çuha:** `decel` = ROLL_RES + v·LIN_DAMP (yavaşta azalmaz), `STOP_V` 0.05 → sürünme yok. Kayma `MU_S` 0.035 > yuvarlanma 0.0075.
- **Nişan = motor (surum-89):** top başına adımlar ortak fonksiyon: `slipStep`, `railStep` (cep → bant/çene → cep çekimi → masa dışı), `fricBall`; `physStep`/`friction` bunları çağırır. `simTrace(x,y,st,o)` beyaz topu aynı alt adım sayısı ve aynı fonksiyonlarla yürütür (`_bbaSim`: ses yok, `cush` sarmalayıcısı çağrılmaz). `aimTrace` ana çizgi: gerçek güç (çekilmediyse %50), falso, ıstaka açısı → `strikeState` → `simTrace`; girdiler değişmezse önbellek (`_aimC`). Top gerçekte durursa çizgi nişan yardımı olarak yuvarlanan top gibi sürer (`aid`). Cebe giren yol cepte biter (cep ağzı bant değil). `rayWall` de gerçek bant parçaları + cep çemberleri. `tracePath`/`simPath` eski imzayla `simTrace`'i çağırır. `predictCue` temas anındaki gerçek hızı (`st0`) kullanır. `aimMax`: her ıstakada en az 1 yansıma.
- **Yansıma sayısı (`aimMax`, surum-89):** Başlangıç ıstakası dahil her ıstakada en az 1 bant yansıması çizilir; üst seviye (MAX) ıstakalarda 2. Yansımadan sonraki çizgi boyu ıstakanın Hedef özelliğine bağlı (`extra`).
- **Kızıl Taç (surum-103):** `lg_kizil`, EFS_CUES'in başında (ALL_CUES: basic, lg_kizil, lg_sakura), statü [11,10,11,10], test sürümünde açık / yayında "🔒 Yakında" (Sakura gibi, kazanılma yolu Furkan'ın kararı). Görseller `a/f465e7439359.webp` (1. form mor-altın taç) ve `a/e9910969384e.webp` (2. form kara-kızıl taç): 2048×256 RGBA, siyah zemin alfa ile çıkarıldı (gövde sütun sütun taranıp tam opak, duman/alev parlaklığa göre yarı saydam), kabza solda 8 px, uç tam sağ kenarda, şaft dikey ortada. **1. form Furkan'ın videosundaki 640 px kareden** büyütüldü (yumuşak) — büyük görsel gelirse aynı hizalama betiğiyle değiştirilecek. 2. form Furkan'ın 2048 px görselinden. Dönüşüm: dosya sonunda `/* ===== DONUSUM */` — 4,4 sn döngü (1 sn 1. form, 0,5 sn kabzadan uca enerji dalgası: iki form `clip` ile, dalga ışığı 512×64 tuvalde iki formun birleşik şekliyle maskeli + kıvılcım, uçta patlama; 2,5 sn 2. form kızıl nefes + uç ışığı; 0,4 sn gövde saydamlaşmadan geri). Kart `kzl` (kızıl-altın) sınıfı; Alınanlar'da Başlangıç en üstte, Kızıl Taç hemen altında (favoriler yine üstte). `window.DONUSUM={phase,draw,CYC}`.
- **Beyazın ilk çizgisi (surum-102, Furkan'ın düzeltmesi):** `CUE_LINE_MIN/MAX` ve `cueLineL` **kaldırıldı**. İlk çizgi `AIM_FULL={bounce:0,extra:4000,maxLen:4000}` ile ilk temasa kadar tam: yolda top varsa hayalet topa (halka), yoksa banda (halka bantta, `aimGhost`), sekme yok; çizgi `aimTrimEnd` ile halkanın kenarında biter (boşluk yok). Cebe giden çizgi cebe kadar, halkasız. Kavisli yol (`curveGuide`) de aynı, önbellekli (`_cgC`). Nişan'a göre kısalan sadece hedef çizgisi ve sapma çizgisi. Banda yapışık beyazda geri çizgi yok (`aimTrimEnd` → boş).
- **Ekranlar sabit (surum-102, Not 5/6):** `/* ===== EKRAN102 */` bloğu: html/body/.screen `overscroll-behavior:none`, `.v6Row` contain, `#tbl6` ve `.screen:has(> .v6)` `overflow:clip` (programla da kaymaz), kayma olunca 0'a döner, show'da sıfırlanır. Sebep: Masalar (`#tbl6`) bir `.screen` (overflow:auto) ve 1600×900'lük tasarım kutusu kaydırma alanı bırakıyordu; şerit sonunda kayma ekrana geçiyordu. **Ders:** `.screen *{overscroll-behavior:contain}` mağaza/giriş görünüşünü değiştirdi (görünüş testi yakaladı) → sadece şeride verildi.
- **Küme çözücü (surum-109, SADECE açılış atışında):** `brkOn` (shoot'ta `shots===0`, newGame'de false) açıkken `clusterSolve()` physStep'in başında: CL_EPS (0,05) içinde değen çiftler; bir top 2+ temastaysa o temaslar Gauss-Seidel birikimli dürtüyle (CL_IT 12, dürtü ≥0, hedef = −BALL_E·başlangıç yaklaşma hızı) çözülür, hızlar saklanır, eski hızlar geri konur; eski sıralı döngü çalışır; sonda küme toplarının hızı = CL_MIX·eşzamanlı + (1−CL_MIX)·sıralı (CL_MIX 0,6). İki topun tek çarpışmasında devreye girmez (nişan ön-simülasyonu aynı). Açılıştan sonraki atışlarda hiç çağrılmaz (Furkan: "açılıştan sonraki fiziğe dokunma"). Üçgen teğet kaldı (sabit, rastgele yok → çevrimiçi iki oyuncuda aynı).
- **Cebe giriş (surum-109):** `pot()` giriş hızını `startSink(b,vx,vy)`'ye verir; `sinkStep` (4 ms adım, kare hızından bağımsız): yavaş topta deliğin dışa eğimi (0,25→0,6 ·10⁻³ birim/ms²) + sönüm, iç duvar (p.r−0,55R) e=0,5 sekme (en çok 2 ses), 250 ms sonra dış taraf açılır; dış yarıda delik dairesiyle kırpılır; tamamen geçince ya da 1,4 sn'de hazneye. `SINK_FAST` (0,33 birim/ms) üstü sekmeden geçer. Numara `rollBall` ile döner.
- **Top dokusu (surum-109):** numara dairesi `DR=.893` (çapın ~%45'i). **Istaka:** vuruştan sonra FT 70 ms takip + solma. **Hayalet halka:** `aimGhost` 2,8 px beyaz + 4,6 px koyu kenar.
- **Kontroller (surum-106):** ince ayar tekerleği `FINE_K` = 0,02°/px (hassas modda ×0,35). Güç çubuğu (`drawPbar`) sarı→kırmızı; `pMax` ile çekip başa getirince iptal mesajı. Debug: `DBG106` betiği (dosya sonu, sadece `BBA_DEV`): `shotDist(güç,ıstaka)` motorun `strikeState`/`slipStep`/`fricBall`'ıyla bantsız mesafe (çap), `save.set.dbg` maç kutusu `#dbgDist` (`.tblwrap` içinde), `shoot`/`stepFrame` sarmalanır (son vuruş yolu).
- **Sapma çizgisi (surum-108, Furkan'ın kararı — referans video):** `aimTangentLine(gx,gy,nx,ny,ldx,ldy)`: hayalet toptan, temas normaline 90°, beyazın gideceği yana, `DEFLECT_LEN_D`=1,5 çap; bantta (`rayWall`) biter; ~1°'den ince teğette (tam vuruş) çizilmez. Falso/güç/Nişan değiştirmez. `drawAim` ve kalkık ıstakada `curveGuide` kullanır. Aşağıdaki surum-105 motor yolu **çizilmiyor** (`AIM_POST=false`); `aimPost()` hesaplar (testler `test_falso_cizgi`).
- **Sapma çizgisi = motor (surum-105):** `simTrace(…,{post:{L}})` topa değdiği alt adımda `postTrace`'i çağırır: çarpışma physStep'teki gibi (iç içe geçme payı + `bbImpulse`: BALL_E darbesi + throw), sonra beyaz **ve hedef topun kopyası** aynı alt adım/kare düzeniyle (`slipStep`, `railStep`, `fricBall`) yürür. Çizgi temas noktasından başlar, L (=`aimL`) yol gidince kesilir; banda değerse orada kırılır ve en az 0,8 çaplık parça daha çizilir, 2. bantta biter; top durursa (durdurma) orada, üçüncü topa değerse temas noktasında, cepte cepte biter. Noktalar her 1,5 birimde (eğri). `aimSim`: beyaz %50'de topa ulaşamıyorsa (uzak top) post %100 hızla alınır. Önbellek: `_aimC`/`_cgC` anahtarı açı+falso+ıstaka açısı+konumlar+`aimL`; her karede yeniden hesap yok. `drawAim` ve kalkık ıstakada `curveGuide` bunu çizer.
- **Çizgi boyları ve hız (surum-101, Furkan'ın görseli "NİŞAN 0 / NİŞAN 10"):** dosyanın başında (`SENSITIVITY`'nin üstü) `AIM_LEN_MIN 1.2`, `AIM_LEN_MAX 2.4`, `CUE_LINE_MIN 3.5`, `CUE_LINE_MAX 5.5`, `DEFLECT_SCALE 0.65`, `POWER_BONUS_MAX 0.15` (birim top çapı). Istakanın Nişan/Güç (0–10): `cueNisan(c)`/`cueGuc(c)` — tanımda `nisan`/`guc` varsa o, yoksa statü (Hedef Alma / Güç, seviye yükseltmeleri dahil) ×10/SMAX (13 → 10; Başlangıç 0/0, Sakura ≈7,7/7,7). `aimL` = L, `cueLineL` (beyazın kenarından görünen boy; merkezden +R), `deflectL(cosθ)`, `cuePowF` = 0,85+0,15·Güç/10. Hedef top çizgisi `L·cosθ` (bantta biter, en az boy yok); beyaz sapma `0,65·L·sinθ` (yönü falso fiziğiyle); ilk çizgi topa/banda değince durur, **bant yansıması çizilmez** (`aimMax` artık sadece 10 Top otomatik cebi için uzun izde, `_aimC2`). HASSAS sadece açı hassasiyeti. Atış: `sp = pw2v(power)·cuePowF` (eskiden `cueEff.pow`); yapay zekânın gücü çarpana göre telafi edilir, `findShots` en yüksek hızı `MAXV·cuePowF` alır. Sıfır boylu çizgi çizilmez (`lineIf`). Eski `AIM_TGT_MAX/MIN`, `AIM_CUE_LEN` kullanılmıyor.
- **Nişan güçten bağımsız (surum-100):** rehber çizgileri sabit referans güçle (`AIM_REF_PW`=50, eskiden güç çekilmeden gösterilen değer) hesaplanır: `calcAimGuide(angle,{x,y,el})` → `strikeState`. `aimTrace`, `curveGuide`, `predictCue` güç kullanmaz; önbellek anahtarında güç yok. Istakanın geri çekilme görüntüsü `cueBack()` (rehber değil). Atış hızı yine güç çubuğundan; fizik değişmedi. Not: çizgi %50 güçteki gerçek yolla birebir; çok düşük/yüksek güçte gerçek yol çizgiden ayrılabilir (bant sonrası, top duracaksa) — bilinçli (Furkan'ın isteği).
- **Nişan (surum-91, referans videodaki gibi):** `aimGhost` hayalet top (R, ~2 px, %70 beyaz, dolgusuz); ana çizgi `aimTrimEnd` ile hayalet topun kenarında biter. `aimTargetLine`: hedef top merkezinden temas normali yönünde, boy `AIM_TGT_MAX`(8R)×cos(kesme), en az `AIM_TGT_MIN`(1.6R); başka toplara bakmaz (eski `rayLine` bitişik topta boy 0 veriyordu → açılışta ince vuruşta çizgi yoktu), sadece bant/cepte biter. Beyaz sekme `AIM_CUE_LEN`=6R. Kavisli yol (`curveGuide`) da aynı. Beyaz top çevresindeki altın halkalar `globalAlpha .22`. Falso paneli küçük (`spinL` min(th·.4,200), başlık 15 px, sol panel 19vw, arka plan .3).
- **Nişan çizgisi (`drawAim`):** kalın düz beyaz, kesikli çizgi/halka yok. Düz vuruşta `tracePath` + hedef yönü (`rayLine`) + beyazın sonrası (`predictCue`); ıstaka kalkıkken `curveGuide`/`simPath` (kavisli yol). Devam çizgileri ekranda ~3 cm (`guideLen`), banda/topa değince biter. Güç çekilmeden %50 varsayılır.
- **Falso penceresi:** siyah nokta (sürüklenir, çapraz, merkez = normal), sol panelde İstaka açısı + hazır vuruşlar (Normal, Takip, Güçlü geri, ◀/▶ Kavis, ◀/▶ Massé) + ⟲ Sıfırla. Atıştan sonra falso ve açı sıfırlanır.

### Test modu
- `window.BBA_DEV=true;/*DEV*/` kaynakta açık. Bağlı olanlar: test parası (5B çip + 10B), `TEST_UNLOCK` (masa kilitleri, bütün ıstaka/masa), menü sayacına 5 dokunuş kısayolu. Hakkında'da ve raporda "TEST MODU" yazar.
- CI yayın APK'sında `sed` ile `false` yazar ve `grep` ile doğrular.

### Testler (`tests/`, pytest + Playwright, **156 test**)
| Dosya | Ne sınar |
|---|---|
| `conftest.py` | `Game` yardımcısı: sabit tohum (mulberry32), zaman hızlandırma (≥5000 ms süreler hızlandırılmaz), temiz `bba_err`; `no_errors` hata kaydını da kontrol eder |
| `test_acilis` | Açılış, siyah ekran, betik hataları |
| `test_kurallar` | 8 top kuralları, faul, maç sonu |
| `test_ekonomi` | Giriş ücreti, ödül, iade, oda maçı |
| `test_oduller` | Kutu, kart, çark, gelen kutusu |
| `test_kayit` | Çift yuva, bozuk kayıt, yedek, sıfırlama |
| `test_guvenlik` | İsim temizleme, yedek kodu alanları |
| `test_rapor` | Hata raporu, iz, cihaz bilgisi |
| `test_devmode` | Test modu açık/kapalı farkı |
| `test_gorunus` + `gorunus.py` | Ekranlar önceki commit'le piksel piksel karşılaştırılır (eşik 25 piksel). Bilerek görünüş değiştiren commit'e **`[görünüş]`** yazılır |
| `test_v6` | LOGIN8 (üye ol + e-posta doğrulama + giriş, misafir, dil, ses, 14 dilde yazı taşmaması, dil↔ses geri döngüsü), açılış yükleme ekranı, sadece Başlangıç ıstakası; menü, mağaza, masalar; pot çipi; amblem ve Android simgeleri (G-04) |
| `test_kurallar8` | 8 Top kuralları (surum-97 ile birebir): `endShot` her durum (açılış, açık masa, grup seçimi, yanlış top önce, ıskalama, beyaz cebe, 8 erken/faulle/yanlış cebe/kurallı, süre aşımı); bant faulü YOK ve masadan çıkan top cebe sayılır (eski davranış kilidi); cep elle seçilir + 1 kez değişir (surum-99) |
| `test_bayrak7` | 7 madde + ana ekranda bayrak (surum-99): ülke ✕/geri tuşu tahminle devam, dil başlığı + 110 px satır, ÜYE OL + doğrula, bayrak profil/maç/sıralama + profilden değiştirme (30 gün, Ses'ten dönüşte mod korunur) |
| `test_on_top` | 10 Top: dizilim, sıralı vuruş faulü, seçilen cep → devam, şans eseri girme → devam/pas, 10 ile kazanma + ödül, 10'un geri konması, bant faulü, dokunarak seçim nişanı bozmaz, ana menü kartı |
| `test_fizik2` | surum-90 fizik: bant 0.78/≤0.95 ve temas R, çene 0.60 doğru yöne, yan falso sadece bantta, top-top 0.95 + stop atış, kayma→yuvarlanma→durma, tunneling yok + banttan dışarı itme, debug kapalı |
| `test_nisan_boy` | surum-101: sabitler, Nişan/Güç 0–10, L·cosθ, 0,65·L·sinθ, ilk çizgi 3,5–5,5 çap (topa/banda değince durur, sekme yok), HASSAS boyu değiştirmez, hız ×0,85…1,00, sıfır boylu çizgi nokta bırakmaz, 10 Top otomatik cep uzak topta da |
| `test_ekran_sabit` | surum-102: Masalar ekranı kaymaz (kart şeridi kayar, sağda siyah yok), bütün ekranlarda lastik kayma yok |
| `test_kizil_tac` | surum-103: iki form şeffaf, 2048×256, aynı hizada (kabza/uç); kayıt/sıra (Başlangıç'ın altında); döngü zamanları; masada uç x1'de, karede <4 ms; seçiliyken atış hatasız |
| `test_falso_cizgi` | surum-105: sabitler 2/4; aynı nişanda Durdurma/Takip/Geri çekme sapma çizgisi belirgin değişir (takip ileri, geri çekme geri, tam vuruş durdurmada ~0); çizgi eğri, falso değişince anında; **gerçek atış çizgiden gider (<1 birim)**; bantta kırılır, sol/sağ falso bant sonrası yönü iki yana değiştirir; kalkık ıstakada da |
| `test_referans_kiyas` | surum-109: 12 açılışta yerinde kalan top ≤1 (önce 4,9), ~1 top girer, beyaz geri seker, aynı vuruş birebir; tekli çarpışma küme çözücüye girmez; yapışık iki top birlikte gider; cebe giriş (hızlı <0,3 sn, yavaş içeride kalır + numara döner, delik çevresinde, hazneye gider); ıstaka hemen kaybolur; çizgili topta renk >%40 |
| `test_sapma_kisa` | surum-108: sapma çizgisi 1,5 çap, 90° teğet, beyazın yanına, hayalet toptan; falso/güç/Nişan değiştirmez; tam vuruşta yok; bantta biter; kalkık ıstakada da |
| `test_vurus_hissi` | surum-106: aynı güç+açı+falso ile 10 vuruş birebir aynı; kayma→yuvarlanma, sabit yavaşlama (=ROLL_RES), eşikte tam durma; doku dönüşü = yol/R; tekerlek 100 px ≈ 2° (gerçek dokunuş); güç çubuğu renkleri, başa dönünce iptal, çekip bırakınca vuruş; debug mesafeleri ve maç kutusu |
| `test_cikis` | surum-105: Ayarlar → Hesap → Çıkış Yap (gerçek dokunuş, 2 dokunuşla onay, 3 sn'de söner) → giriş ekranı; yeniden açılışta giriş; tekrar girişte menü, bayrak silinir, ilerleme korunur |
| `test_nisan_guc` | surum-100: güç 0→100→0 çekilirken nişan çizimi (ana çizgi, hayalet top, hedef çizgisi, beyaz sapma, kavisli yol) koordinat koordinat aynı; açı/falso değiştirir; güç atış hızını belirler; rehber fonksiyonlarında `power` yok |
| `test_bant` | Bant: 4 bantta geliş = yansıma açısı, temas noktası R; nişan noktaları gerçek yolda (<0,001 birim; çoklu bant, falso, cep ağızları); cep açıklığı bant sayılmaz; ekran ölçüsünden bağımsız |
| `test_fizik` | Geri çekme/takip/yan falso açısı, düşük güç, açılış dağılımı, güç eğrisi; nişan çizgisinin gerçek yolla uyumu; kavis, massé, güçlü geri |
| `test_dokunus` | **Gerçek parmak dokunuşu** (`touchscreen.tap`): yeni ekranlardaki düğmelerin her biri (giriş ekranı + 12 giriş penceresi dahil); her dokunuştan önce ekran sıfırlanır. Efsane Sandıklar toplama akışı ve "eski mağaza hiçbir yoldan açılmaz" testi |
- Ayrıntı: `tests/OKU.md`. Yeni düzeltilen her hataya bir test eklenir.

### Derleme (CI) — `.github/workflows/build.yml`
1. **test işi:** pytest 9.1.1 + playwright 1.63.0 + pillow 12.3.0; `fetch-depth: 2`, `BBA_PREV_REF=HEAD~1` (görünüş karşılaştırması). Geçmezse APK derlenmez.
2. **build işi** (`needs: test`): `__SURUM__` → derleme numarası; Capacitor 8 + Gradle → **BilardoUstasi.apk** (test).
3. Aynı işte `BBA_DEV=false` yazılır → `cap copy` → **BlackballArena-yayin.apk**.
4. İki dosya `surum-N` etiketiyle Releases'e yüklenir.
- Sadece not/belge değişikliğinde commit mesajına `[skip ci]`.
- Maven 429 hatası olursa iş yeniden çalıştırılır (`gh api -X POST …/actions/runs/<id>/rerun`).
- APK ~17,5 MB (surum-85'ten beri; giriş görselleri + yazı tipi). Tavan 60–100 MB.
- **Ders (surum-86):** görünüşü bilerek değişen commit'e `[görünüş]` yazılmazsa test işi durur, APK çıkmaz ve sürüm numarası atlanır (86 çıkmadı, 87 oldu).

### Araçlar
- `docs/araclar/istaka_seffaf_hizala.py` — koyu zeminli ıstaka görselini şeffaf ve standart hizaya (2048×256) getirir (surum-103). numpy/cv2/scipy ister (Claude'un ortamında var, CI'da yok).

### Belgeler
- `docs/PROJE_NOTLARI.md` — bu defter (ne yaptık).
- `docs/YOL_HARITASI.md` — fazlar ve büyük plan (tek plan kaynağı).
- `docs/GOREV_HARITASI.md` — oturum oturum somut görevler, "Sıradaki görev — NEREDE KALDIK".
- `docs/CIHAZ_TEST_LISTESI.md` — telefonda 5 dakikalık kontrol (15 madde + A–D).
- `tests/OKU.md` — testlerin listesi.
- `docs/bekleyen_gorseller/` — Furkan'ın gönderdiği kaynak görseller (`giris8/` giriş ekranları, `uygulama_amblemi_g04.png`, `video1-3/`).

---

## BÖLÜM 3 — Şimdiye kadar ne yaptık (tarih sırasıyla)

### Başlangıç kararları
- Furkan önce Godot denedi, zor buldu. Kod tabanlı web oyunu yazılıp Android'e paketlenmesine karar verildi.
- Ücretli uygulama yapıcılar (Easyapp vb.) yerine GitHub + bulut derleme seçildi. Claude GitHub uygulaması depoya bağlandı.

### 19 Kasım — Temel oyun
- Oyun ve Android derleme kuruldu; APK'lar Releases sayfasına konuyor.
- **Oynanış:**
  - Yatay masa, ıstakayı çekerek güç, falso.
  - Zamana bağlı fizik, gerçekçi cepler (köşe ~2,3 top, orta ~1,7 top ağız, çene çarpışmaları).
  - 3B dönen toplar, numaralı parlak toplar, cebe süzülme, top haznesi (tepsi ve raylı).
- **Ekranlar ve sistemler:**
  - Giriş ekranı, profil/ID, seviye, ana menü.
  - 17 şehir masası, turnuva, günlük ödül.
  - İstakalar (Standart/Zafer/Sürpriz; Güç/Odak/Falso/Süre özellikleri, seviye atlatma).
  - Mağaza (kutular, ücretsiz ödüller, teklif), sandık yuvaları, lig.
  - Oyun modları: 9 top, kılavuzsuz, şanslı atış, egzersiz, atış süresi.
  - Görevler, şans çarkı, kazı kazan, başarımlar, gelen kutusu, ayarlar, avatar seçimi, maç içi emojiler.
- **Masalar:** Turnuva (kırmızı bantlı açık mavi), Saray Halısı, Mor Saray.
- **Ses:** Örnek tabanlı gerçekçi bilardo sesleri.
- **Ekran yerleşimi:** Tam ekran (çentik dahil). Oyun ekranı referans video düzeninde (üstte oyuncu-pot-rakip, solda güç, sağ üstte falso).
- Oyun içi menü (Devam / Pes Et / Kapat), test için 5 milyar altın.

### 20 Kasım — Fizik, ıstaka, tema
- **Masa ölçüleri:** Referans fotoğraflara göre (oyun alanı 2:1, banda gömülü cepler). Gerçek falso: durdurma, takip, geri çekme, sağ/sol.
- **Fizik 3 aşamada iyileştirildi:**
  1. Gecikmesiz nişan, ince ayar tekerleği
  2. Çok geçişli çarpışma, kesme sürtünmesi, bant enerji kaybı
  3. Gerçekçi top aydınlatması
- **Vuruş hissi:** Gerçek vuruş hareketi (ıstaka topa değince top çıkar), sıra gelince ıstakanın topa yaklaşması.
- **Eşleşme ve ilerleme:**
  - referans video tarzı sinematik eşleşme: rakip arama, VS ekranı, çiplerin pota akışı, İptal.
  - 1000 seviyelik XP/unvan sistemi.
  - Sohbet, hediye ve beğeni; kız/erkek, çok dilli rakipler.
- **Masalar:** Ligli ülke masaları (Underdog → Royal), her ülkeye özel çuha rengi ve deseni, "Tüm Toplar Cep Seç" kuralı.
- **İstakalar:**
  - 6 + 16 yeni gerçek anatomili ıstaka.
  - MAX ıstaka: bantlardan seken nişan izi, hassas nişan.
  - 3 MAX ejderha ıstakası (gökkuşağı enerji efekti).
  - İstakalar ekranı yeniden yapıldı (koleksiyon gücü, 6 sekme, arama ve sıralama).
- **Tema:** Önce neon tema, sonra mor-altın tema, Roboto yazı tipi, çuhaya BLACKBALL logosu. Ad "Blackball Arena" oldu.

### 21 Kasım (gece) — Furkan'ın görsellerinden ekranlar
- Giriş efekti (logo, 4,5 sn), uygulama simgesi.
- Görsel parçalanarak yapılan ekranlar:
  - Ana menü (siyah-altın), giriş ekranı, profil (tam ekran), ıstaka seçici
  - Liderlik Tablosu (10 lig: Novice, Pioneer, Nova, Rogue, Valor, Astra, Zenith, Dominion, Eclipse, Paragon)
  - Ayarlar (7 sekme, İptal/Kaydet, yedek kodu), Avatar Seç (14 resim, 9 renk)
  - Hediyeler: Efsane Sandıklar, Şans Çarkı, Gizemli Kartlar, Altın Atış, Günlük Hazine
  - Mağaza kutuları
- Ekranlar tam ekrana gerildi (`fullFit`).

### 21–22 Kasım — Sürümler 63–71
- **surum-63:**
  - Uygulama simgesi seçenek C (logo kırpılmadan).
  - Siyah ekran için ilk düzeltme.
  - 30 sn arka plan kuralı ve hile koruması (maçtan kaçan kaybeder, ücret iade edilmez).
  - Menüde Furkan'ın para çubuğu görseli, sağ üst ayar çarkı kaldırıldı.
  - Her yerde yeni çip ve banknot simgeleri, potta B çip yığını.
- **surum-64:**
  - İstaka standardı: 84 ıstakanın hepsi Ejder ölçüsünde, kabza solda, uç sağda, ortalı, tüm ekranlarda; yeni ıstakalar da otomatik uyar.
  - Kısa ıstaka isimleri (Ejder, Volkan, Fırtına, Galaksi, Zümrüt…).
  - Kalan eski simgeler değişti (ıstaka menüsü, çark).
- **surum-65:** 6 resimli masa (Pembe Saray, Zehir Neon, Buz Kristal, Kızıl Ateş, Zümrüt Saray, Gece Moru). Cepler fizik ceplerine hizalandı, Çince yazılar silindi.
- **surum-66:**
  - Siyah ekran koruması ve hata kaydı.
  - Çip toplama animasyonu baştan: çipler sayaca uçuyor, sayaç parlıyor.
  - Günün Teklifi'nde siyah-altın Destansı Kutu.
- **surum-67:** Grafik belleği düzeltmesi.
- **surum-68 (sağlamlık sürümü):**
  - Görseller dosyalara taşındı (HTML 5,4 MB → 0,5 MB, açılış 2 kat hızlı).
  - Istaka listesinde sadece görünenler çiziliyor, maçtan çıkınca bellek boşaltılıyor.
  - Giriş ücreti iadesi: maç açılamazsa, 16 sn takılırsa ya da oyun kapanırsa.
  - Oyun ekranı kendi ölçüsünü düzeltiyor.
- **surum-69:**
  - 9 yeni masa görseli: 5'i temiz sürümle yenilendi, 4 yeni (Elektrik Mavi, Kara Altın, Gümüş Saray, Lav Alevi). "AI tarafından oluşturulan içerik" yazısı silindi.
  - "8 USTA" yazılı masalar kaldırıldı.
  - Özel Teklif: Furkan'ın FIRSAT kartı (canlı fiyat ve butonlar).
- **surum-70:**
  - 21 günlük lig dönemi: net kazanç puanı, "Mevcut Ligim / Sonraki Lig", kalan süre, dönem sonu ödülü, geçmiş.
  - Geri düğmesi önceki sayfaya dönüyor. Android geri tuşu: önce pencereyi kapatır, ana menüde uygulamayı arka plana alır.
  - Sürpriz Kutuları açılış efekti Furkan'ın videosundan (sekme açılınca vitrin, satın alınca açılış).
- **surum-71:**
  - Demo masalar kaldırıldı (Royal Turnuva, Neon Gece, Klasik Yeşil, Okyanus, Bordo, Gece, Mor Lüks, Kraliyet).
  - Turnuva, Saray Halısı ve Mor Saray, "8 BLACKBALL ARENA" baskısıyla geri geldi.
  - Mağazadaki masa adı hatası düzeldi.


### 25 Kasım — surum-72
- **Kararlar:** 1'e 1'de ülke masası kalır (seçilen masa 1'e 1'e uygulanmaz). Özel Teklif %30 indirimli. Kalıcı paket adı `com.blackballarena.game`.
- **Özel Teklif fiyatı:** Destansı Kutu 1 tane **11**, 3 tane **31** nakit (`OFFER_PRICE`, `buyOffer`). Sürpriz Kutuları'ndaki normal fiyat 16/44 aynı kaldı. Şimdilik günlük sınır yok.
- **Paket adı değişti:** `capacitor.config.json`, `native/MainActivity.java`, `build.yml`. Yeni APK eski uygulamanın yanına ayrı uygulama olarak kurulur; eski "Blackball Arena" silinmeli.

### 25 Kasım — surum-73 (hata avı: 22 düzeltme)
Furkan: "kodu sıfırdan analiz et, bütün hataları bul, tek tek düzelt ve test et; bir alt ajan seni izlesin." Kod baştan tarandı. Denetçi alt ajan bağımsız tarama yaptı, her düzeltmeyi ayrıca test edip onayladı. Testler tarayıcıda (Playwright + Chrome); 2 kişilik kural simülasyonunda binlerce atış ve fizik fuzz testi.
- **Kritik**
  - Pes et/ayrıl sırasında yuvarlanan 8 → maç hem kayıp hem galibiyet sayılıyor, ödül veriliyordu. Çözüm: `goDone` bayrağı (gameOver maç başına bir kez) ve `endShot` başında `if(over)return`.
  - Resimli avatar seçen oyuncuda her açılışta `AV_ART` TDZ hatası; büyük betiğin kalanı çalışmıyordu (`fullFit`, lifecycle ve antiCheat devre dışı). Siyah/bozuk ekran şikâyetiyle ilgili olabilir. Çözüm: `window.AV_ART`, açılış çağrısı try/catch içinde.
  - Ayarlar → "İlerlemeyi sıfırla" ve "Yedekten geri yükle" hiç çalışmıyordu: sayfa kapanırken `persist()` eski kaydı geri yazıyordu. Çözüm: `window._bbaNoSave`.
- **Para / ödül**
  - Sürpriz Kutusu efekti sürerken ikinci basışta nakit iki kez düşüyordu → `_boxLock`.
  - Gizemli Kart kazınmadan kapatılırsa ya da çark dönerken oyun kapanırsa ödül gidiyordu → ödül `save.pendRw` olarak hemen kayda geçiyor; yarım kalırsa açılışta gelen kutusuna veriliyor.
  - Ücret zaman aşımıyla iade edildikten sonra eşleşme yine maç açabiliyordu (bedava maç) → `_feeVoid`.
  - 9 Top / Kılavuzsuz odalarında 20. galibiyet yanlışlıkla ülke ıstakası veriyordu → sadece ülke odaları rozet veriyor.
  - Gelen kutusu 20 mesajı aşınca alınmamış ödülleri siliyordu → ödüllüler korunuyor.
- **Güvenlik**
  - Oyuncu adındaki HTML kodu çalışıyordu → `cleanName` (< > & " ' ` \ temizlenir, en fazla 14 karakter).
  - Yedek kodundan gelen avatar, ID ve gelen kutusu alanları yüklemede temizleniyor.
- **Küçükler**
  - Turnuva eşleşme ekranı giriş ücretini 3.750 gösteriyordu (doğrusu 1.000); 2. ve 3. turda sadece ödül görünüyor.
  - Kutu ödül penceresi başka pencereyle ezilince çıkan hata giderildi.
  - "Kopyalandı" mesajı artık kopyalama başarısızsa çıkmıyor (`bbaCopy`).
  - Altın Atış sonucunda geri tuşu menüye götürüyor; cep bilgisi yoksa NaN koruması.
  - Yapay zekâ hedef bulamazsa çökmüyor.
  - Görev metni "Bursa" yerine "İtalya veya üstü".
  - Menüdeki sandık yuvaları sadece yazı değişince yeniden çiziliyor.
  - 780 px ekranda ıstaka etiketi kesilmiyor.
  - Kayıtta artık olmayan ıstaka/masa seçiliyse açılışta Başlangıç ıstakası / Turnuva masasına dönülüyor.
- **Bilerek bırakılanlar:** `openGifts` iki kez tanımlı (ölü kod, zararsız). Lig puanı sadece kazançla artıyor (tasarım kararı). Yedek kodu ile bakiye değiştirilebiliyor (sunucu ekonomisi, ADIM 3 ile çözülecek).

### 26 Kasım — Görev haritası (GOREV_HARITASI.md) başladı
Furkan: "görev haritasına disiplinli şekilde uy." Haritadaki eksik/hatalı görevler sırayla yapıldı. Biten: **H-01…H-05, H-08, H-09, 0-01…0-04, 1-01…1-03.**

### 26 Kasım — surum-74 (güvenlik ağı)
- **H-01/H-02 (0-01):** Çift yuvalı, doğrulamalı kayıt; bozuk kayıtta yedekten açılış + "Kayıt kurtarıldı"; hafıza dolu olunca temizleyip tekrar deneme, olmazsa uyarı; NaN gibi bozuk değerler onarılır. Yedek kodu da `validSave`'den geçer.
- **H-03:** Bütün listeler için tek üst sınır kuralı (`BBA_LIM`, `bbaTrim`).
- **H-08:** Liderlik efekti çizim alanı ekrandan çıkınca boşaltılıyor (~4 MB).
- **0-02 + H-04:** Ayarlar → Hakkında → 📋 Hata raporunu kopyala / 📤 Paylaş (sürüm, cihaz, bu ve önceki açılışın izi, 3./10. saniyede ekran durumu, son 50 hata).
- **0-03:** Ayarlar → Güvenlik → 💾 Dosyaya kaydet, 📂 Dosyadan yükle (aynı doğrulama ve çift onay), 📤 Paylaş.
- **0-04:** `docs/CIHAZ_TEST_LISTESI.md`.
- **1-01:** `tests/` klasörü, 32 otomatik test; GitHub'da APK'dan önce çalışır.
- Denetçinin 5 uyarısı (NaN'da kaydın durması, geçersiz yedek kodu, iz gürültüsü, telefonda sahte "kaydedildi" mesajı, Capacitor eklenti erişimi) düzeltildi.

### 26 Kasım — surum-75 (1-02, 1-03, H-05)
- **1-03 / H-05:** Test modu tek bayrak `BBA_DEV`. CI artık iki APK veriyor: **BilardoUstasi.apk** (test) ve **BlackballArena-yayin.apk** (1.000 çip, kilitli masalar, ayrı kayıt).
- **1-02:** Görünüş testi: 23 ekran önceki commit'le piksel piksel karşılaştırılıyor.
- Ayarlar → Güvenlik: "Dosyaya yedek" etiketi düğmeye değmiyor. `setTextZoom(100)`: telefonun yazı boyutu oyunu bozmuyor.

### 26 Kasım — "✅ yetmez" kararı ve bekleme
- Furkan: "Görev haritası iyi hoş, tik yetmiyor; oyunun eksiksiz ve profesyonel olması lazım."
- Karar: `GOREV_HARITASI.md`'ye **AŞAMA K (Kalite ve profesyonellik)** eklendi. İlk iş **K-00 Profesyonellik denetimi** (oyun referans video ile ekran ekran karşılaştırılacak, ekran görüntülü eksikler listesi çıkacak, her eksik bir K görevi olacak).
- Furkan "bekle, başlama" dedi → K-00 ⏸. Nerede kalındığı haritaya yazıldı.

### 26 Kasım — surum-76 (Furkan'ın 12 yeni görseli: giriş, menü, mağaza, masalar)
- İlk 11 görsel geldi, Furkan "iptal, yeni fotoğraflar gelecek" dedi; sonra 12 görsel geldi: "masa ekranında mevcut masalar ve isimleri olsun, eksiksiz ve kusursuz, gerekirse parçalayarak, hepsi 3B."
- Bütün ekranlar görsellerden parçalandı (yazılar silindi, değişen yazılar canlı). Eski ekranlar silinmedi; yeni katman üstte, eski düğmelerin işlevleri çağrılıyor. (Teknik ayrıntı: Bölüm 2 → V6 katmanı.)
- **Giriş:** Giriş Yap / Üye Ol / Misafir / Google-Facebook-Apple (sunucu gelince) / ses / dil.
  - Pencereler: Giriş Yap (hata hâli ayrı görsel), Şifremi Unuttum, Üye Ol, Dil Seçimi.
  - Hesaplar şimdilik telefonda (PBKDF2). **6 dil** (tr, en, es, de, fr, ar; Arapça sağdan sola): şimdilik sadece giriş ekranları çevrili; oyunun geri kalanı 1-04 ile çevrilecek.
- **Ana menü (mavi):**
  - Canlı: isim, seviye, XP çubuğu, para, avatar, posta ve ıstaka rozetleri, Sezon, Günlük Sandık ve Özel Teklif süreleri.
  - **OYNA:** giriş ücreti bakiyenin en fazla **%15**'i olan en yüksek açık ülke masası (birikim tek dokunuşta gitmesin; hiçbiri uymazsa en ucuzu).
  - Dünya Çapında Oyna → ülke listesi. Arkadaşla Oyna → Özel Oyun. Gelişim → Profil. Masalar → 3B Masalar ekranı.
- **Mağaza (4 sekme):** Özel Teklifler, Çip Paketleri, Dolar Paketleri, Sandıklar (fiyatlar görseldeki gibi; Bölüm 4).
  - TL paketleri: test APK'sında onayla bedava, yayında "ödeme Google Play sürümünde".
  - Günlük Hediye ve Günlük Sandık: günde bir; reklam (AdMob) gelene kadar reklamsız.
  - Eski Sürpriz Kutuları ve Destansı Özel Teklif (11/31) arayüzden kalktı (kod duruyor). Hediyeler → Efsane Sandıklar eski ücretsiz ödül listesini açıyor.
- **Masalar ekranı:** Büyük 3B önizleme + kart sırası; 13 masanın hepsi isimleriyle. Karta dokun → önizle; KULLAN → seç.
- **Denetçinin bulduğu ve düzeltilenler:** OYNA en pahalı masayı seçiyordu (→ %15 kuralı); ses düğmesi çalışmıyordu (`applySound` yoktu → `applyVol`); Beni Hatırla kullanıcı adını tutmuyordu (`bba_remU`); sandıkta NaN (`!(save.cash>=cost)`); eksik rozetler; Arapça hizalama; mor düğmeler; Masalar ekranı ilk açılışta boş (önce kurulmuyordu); sınıf adı çakışmaları; modallarda sürüm yazısı; "Hesabın yok mu? Üye Ol" boşluğu.
- Testler: `test_v6.py` eklendi, sandık testi yeniden yazıldı, görünüş testine yeni ekranlar eklendi.
- Ara not (test): Oda maçı testinde kayıp dalı seviye ödülünü hesaba katmıyordu, ara sıra yanlış kırmızı veriyordu → üst sınıra `lv*250 + titleReward` eklendi.

### 26 Kasım — surum-77 (acil: "çoğu buton çalışmıyor")
- Furkan: "Çoğu butonların çalışmıyor, denetleyici ajanı aktif et, oyunun tüm eksiklerini tespit etsin, sen düzelt."
- **Sebep:** Mağazada tam ekran görünmez bir katman (`SU.layer`) Geri, sekmeler ve "+" düğmelerinin üstündeydi; parmak dokunuşu ona gidiyordu. Önceki testler `.click()` ile yapıldığı için bunu yakalayamadı.
- **Düzeltme:** katman `pointer-events:none`, düğmeler `pointer-events:auto!important; touch-action:manipulation`; V6 CSS'inde `inset` yerine açık kenarlar.
- **Yeni kalıcı test `tests/test_dokunus.py`:** yeni ekranlardaki 108+ düğmenin her birine gerçek dokunuş. Eski sürümde kırmızı, yenide yeşil. CI: 41 test geçti.
- Denetçi bütün oyunu taradı; dokunuşu engelleyen başka bir şey bulmadı. "Çalışmıyor gibi görünenler" listesi Bölüm 7'de.

### 26 Kasım (gece) — Furkan'ın 3 görsel isteği, "bekle"
- Pot çipi görseli (G-01), yeni uygulama amblemi (G-02), ödül alırken çıkan eski mor mağaza ekranı (G-03). Hepsi not alındı, görseller `docs/bekleyen_gorseller/`'e kondu.

### 27 Kasım — surum-78 (G-03, G-01, G-02)
Furkan: "Devam et." Denetçi alt ajan yeniden başlatıldı, önce bağımsız hazırlık taraması yaptı, sonra her işi ayrı test edip onayladı.
- **G-03 — Efsane Sandıklar yeni ekranda:**
  - Hediyeler → Efsane Sandıklar artık yeni mavi tasarımda kendi ekranını açıyor: Masalar görselinden başlık silinip gövdesi bulanıklaştırılan arka plan; satır çerçevesi, yeşil düğme, çip ve sandık mağaza görselinden parçalar. 1K / 2,5K / 5K Çip / Bronz Sandık, TOPLA, 30 dk bekleme, kilit, "✓ TOPLANDI", sıfırlanma süresi.
  - **Hata:** eski mağazanın sekme çubuğu gizlenemiyordu (eski CSS kuralı daha güçlüydü). Oyuncu bu yoldan eski Özel Teklif'ten (11/31) ve eski Sürpriz Kutuları'ndan gerçek alım yapabiliyordu → kapandı. Denetçi 19 bağlamdaki bütün düğmeleri taradı: eski mağazaya hiçbir yol kalmadı.
  - **Denetçinin bulgusu:** sandık yuvaları yeni menüde yoktu. Maç galibiyeti ve Bronz Sandık adımından gelen sandıklar açılamıyordu → aynı ekrana **SANDIKLARIM** (4 yuva) eklendi. Hazır sandıklar Hediyeler rozetinde sayılıyor; galibiyet mesajı "Hediyeler → Efsane Sandıklar'dan aç." oldu.
  - Android geri tuşu: menüye döner ve Hediyeler penceresini açar.
- **G-01 — Pot çipi:** maç ekranında üst ortadaki çip yığını Furkan'ın yeni çip görseli (arka plan temizlendi, saydam). Miktar canlı ve odanın ödülüne göre: Portekiz 500 … İstanbul 500M. Turnuva, Şans, Egzersiz, 2 Kişi eskisi gibi (pot göstermiyorlardı).
- **G-02 — Amblem:**
  - Giriş efekti yeni kare amblemle (dönerek gelme, 8 topuna çarpma parlaması, ışık süpürmesi, parıltılar amblemin üstündeki noktalara göre). Süre ve dokununca geçme aynı.
  - Telefon simgesi: köşeleri saydam amblem; uyarlanabilir simgede amblem (54 dp) lacivert degrade zemin üstünde, daire/kare/squircle maskelerinin hiçbirinde çerçeve kesilmiyor.
  - Play Store için `docs/magaza/play_ikon_512.png`.
- Testler: 45 (yeni: Efsane Sandıklar toplama, eski mağaza kapalı, pot görseli/miktarı, simge boyutları).

### 27 Kasım (gece) — Simge yanlış çıktı (G-04, beklemede)
- Furkan surum-78'i telefona kurdu: simge, lacivert dairenin içinde küçük bir amblem olarak görünüyor (telefonu simgeyi daire olarak kesiyor). Ben çerçeve kesilmesin diye amblemi 54 dp'ye küçültüp lacivert zemine koymuştum → yanlış.
- Furkan: "Bu uygulama amblemi olacak, yanlış yapmışsın." Gönderdiği amblem öncekiyle piksel piksel aynı (görsel doğru, yerleştirme yanlış).
- İki seçenek hazırlanıp gösterildi: **A** amblemin tamamı daireyi doldurur (gümüş çerçeve kenarda ince görünür, köşeleri kesilir) · **B** biraz yakın çekim (çerçeve neredeyse yok, 8 topu ve yazı daha büyük). Furkan'ın seçimi bekleniyor.

### 30 Kasım — Token tasarrufu kuralı
- Furkan: haftalık kullanım hakkı çabuk bitiyor. Kalıcı kural (Bölüm 1, madde 12): tasarruf et ama işi asla kötü yapma. Claude'un hafızasına da yazıldı.
- K-00 büyük ve pahalı bir iş; Furkan'a haftalık hak yenilenince yapılması önerildi.

### 2 Aralık — surum-79 (G-05: yeni ana ekran)
- Furkan'ın kartsız salon görseli + 7 mod kartı (8 Top, 9 Top, 10 Top, Snooker, 3 Bant, Turnuva, Egzersiz). Önce önizleme sayfasında (claude.ai artifact) birlikte ayarlandı.
- Kod: dosya sonunda `/* ===== MENU7 */` bloğu (`window.MENU7`). Eski V6 menüsü silinmedi, `#menu.m7on>.v6{display:none}` ile gizli.
- **Ölçekleme:** tek oran (`min(genişlik/1600, yükseklik/900)`), görsel asla gerilmez. 20:9 telefonda yanlardaki boşluğa salon aynalanır (üst/alt çubuk hizası saydam geçişle gizli).
- **Kartlar:** şeffaf yatay kaydırma penceresi (sol 56, üst 283.5, 1488×279), 5 kart 279.744 + 4 boşluk 22.32 = %100. Parmakla kaydırma (scroll-snap, sadece 2 durak) + "Sağa Kaydırın / Sola Kaydır" düğmeleri (0,75 sn). Kayma sesi Web Audio, oyunun ses ayarına bağlı.
- Bağlantılar: 8 Top → ülke odaları · 9 Top → 9 Top maçı · Turnuva · Egzersiz · 10 Top/Snooker/3 Bant → "yakında". Üst: profil, çip (AC) → mağaza, elmas → bilgi, posta, ayarlar, Arena Pass → yakında. Alt: Arkadaşlar → Özel Oyun, Klan → yakında, İstakalar, Masalar, Ligler, Sıralama (→ lig), Ödüller (→ Hediyeler, rozetli), Mağaza.
- Görselden silinip canlı yazılanlar: isim, seviye, XP çubuğu, çip, elmas, posta rozeti; Furkan'ın fotoğrafı yerine oyuncunun avatarı (yoksa adının baş harfi).
- Testler 47: `test_menu7_kaydirma_ve_kartlar`, `test_menu7_kartlari_dokunusla_calisir`; dokunuş testi görünmez (pointer-events:none) düğmeleri saymıyor.

### 3 Aralık — surum-80 (ana ekran 2400×1080)
- surum-79'da 1600×900 görsel 20:9 telefonda yüksekliğe sığınca yanlarda 240 px kaldı; aynalı dolgu kötü göründü. Furkan **2400×1080** kartsız arka plan (değişen yazılar boş) + yeni Turnuvaya Katıl / Egzersiz kartları (408×374) gönderdi.
- MENU7 tasarım ölçüsü 2400×1080, tek oran, aynalama kaldırıldı. Kartlar 408×374, aralık 30, pencere sol 120 / üst 340 / 2160×374, kayma 876 px. Yeni kartların siyah köşeleri ışıltı korunarak saydam yapıldı.

### 3 Aralık — surum-81 (fizik yenilendi + G-06)
- **Güç:** `pw2v` = MAXV·(P0 + (1−P0)·oran^1.8), P0=0.016 (%5'te bile top yürür). MAXV 23→27 (açılış patlayıcı). `v2pw` tersi; yapay zekâ aynı eğriyi kullanır.
- **Falso (gerçek dönüş):** her topta `wx,wy` (R·ω, hız biriminde) ve `wz` (yan). Kayma v≠w çuha sürtünmesiyle (`MU_S`=0.035) kapanır: v −= k·û, w += 2.5k·û. Vuruşta w = yön·hız·`SPIN_K`(1.7)·(−spinY)·spinK, wz = hız·1.7·spinX·spinK. Ortadan vuruş w=0 (kayar). Alt falso geri çeker, üst falso takip eder, açılışta da aynı. Eski `spinContact`/`curve` devre dışı (kod duruyor).
- **Yan falso:** bantta `sideKick` bant boyunca itme (wz·0.5, en fazla hız·0.45); sekme açısı ±10° kadar değişir. wz çuhada yavaşça söner.
- **Bant:** geri tepme sabit 0.85 (`CUSH_E`); bantta w'nin normal bileşeni de döner. **Çuha:** `decel` yavaşladıkça yumuşar, STOP_V 0.035.
- **Çarpışma:** top-top 10 geçiş (eskiden 3), e=0.98. Alt adım hıza göre 10–40 (eskiden sabit 10). Dizilim teğet + 0.001.
- Yapay zekâ `speedAfter` kayma evresini hesaba katıyor. Görsel dönüş artık w'ye göre (geri falsolu top geriye döner görünür).
- **G-06:** kart penceresi ekran genişliğinde; kartlar 5'li alanın dışına çıkarken masa/ağacın üstünden geçip yumuşakça kayboluyor (durunca sadece 5 kart). Telefonda yarıda kalan kaydırma en yakın durağa oturuyor.
- Test: `tests/test_fizik.py` (geri çekme, takip, yan falso açısı, düşük güç, açılış dağılımı, eğri). Toplam 48.

### 3 Aralık — surum-82
- Çuha sürtünmesi %15 arttı: `ROLL_RES` ve `LIN_DAMP` ×1.15 (kayma/falso `MU_S`, nişan aynı). Yapay zekâ aynı `decel`i kullandığı için güç hesabı kendiliğinden uyumlu.
- G-07: kartlar kayarken tam renk (saydamlık kalktı); dururken (`rest7`) 5'li alanın tamamen dışındaki kartlar gizli.

### 3 Aralık — surum-83 (nişan çizgisi ve falso)
- `drawAim` yeni: kalın (3.2) düz beyaz çizgi, kesikli çizgi / hayalet top halkası / cep halkası / bant noktaları yok. İstaka çizgisi beyaz top kenarından temas anındaki konuma; hedef topun çizgisi kendi kenarından temas normali yönünde; beyaz topun çarpışma sonrası çizgisi `predictCue` ile motorun aynı kayma/yuvarlanma kuralıyla hesaplanır (alt falsoda geri, üstte ileri kıvrılır; güç çekilmemişken %50 varsayılır). Çizgiler banda/başka topa değince biter. Boy `guideLen()` ≈ ekranda 3 cm (189 dp).
- Falso noktası siyah (beyaz ince kenar), falso penceresinde "⟲ Sıfırla" düğmesi (`#sbReset`). Sürükleme, çapraz ve merkez zaten vardı; etkisi surum-81 dönüş fiziğinde.
- Test: `test_nisan_cizgisi_fizikle_uyumlu` (çizginin ucu ile gerçek yol farkı < 14 birim; alt/orta/üst falso).

### 3 Aralık — surum-84 (referans videolar: kavis, massé, güçlü geri)
- Furkan: "Önce mekanikleri tamamla, sonra özel falso arayüzünü tasarla." Mekanik + işlevsel seçim yapıldı; özel arayüz tasarımı sonra.
- **Istaka açısı** `cueElev` (0°…80°). `strikeState(sp,aim,spinX,spinY,elev,spinK)`: yatay hız sp·(1−0.72·sin e); ileri/geri dönüş ×(1+1.2·sin e); yan falso kalkık ıstakada w'ye yan bileşen verir (sp·1.7·spinK·spinX·sin(e)^1.6·2) → kayma sürerken çuha sürtünmesi topu büker. 25° ≈ kavis (±118 birim yana), 75° + alt-yan ≈ massé U dönüşü. wz (bant etkisi) ×cos e. Yapay zekâ 0°.
- **Nişan:** açı >0 iken `curveGuide` → `simPath` ile motorun aynı kurallarıyla kavisli yol, temas, hedef yönü ve beyazın sonrası; düz beyaz.
- **Seçim (falso penceresi, solda panel):** İstaka açısı kaydırıcısı + hazır vuruşlar: Normal, Takip, Güçlü geri, ◀ Kavis, Kavis ▶, ◀ Massé, Massé ▶, ⟲ Sıfırla. Atıştan sonra açı 0'a döner.
- Test: `test_kavis_masse_guclu_geri`. Toplam 50.
- Sıradaki: özel falso arayüzünün tasarımı (Furkan görsel gönderebilir).

### 3 Aralık — surum-85 (yeni giriş ekranları + G-04 simge)
- Furkan 14 görsel gönderdi (giriş, Giriş Yap, Şifremi Unuttum, Bağlantı Gönderildi, Üye Ol, Kullanım Koşulları, E-postanı Doğrula, Hesap Oluşturuldu, Misafir Girişi, Diğer Seçenekler, Dil, Dil Güncellendi, Ses Ayarları, Yükleniyor) + yeni amblem. "Detayına kadar incele, eksiksiz yap, gerekirse parçalı yap."
- Bütün yazılar ve değişen parçalar (onay işaretleri, kaydırıcılar, kod kutuları, sürüm etiketi, yükleme çubuğu) görsellerden silindi, canlı yapıldı. Yükleme görselinin üst/alt bulanık şeritleri ve "%75" temizlendi.
- 14 dil (Arapça çıktı). Diğer Seçenekler: Facebook / X / Discord (sunucu gelince). Kullanım Koşulları kutucuğu başta boş; metne dokununca koşullar açılır, "Okudum" kutuyu işaretler.
- G-04: simge amblemin kendisi (Bölüm 2).
- Testler: `test_uye_ol_dogrula_ve_giris`, `test_misafir_dil_ve_ses`, `test_login8_14_dilde_yazilar_tasmaz`; dokunuş testi 12 yeni pencerenin bütün düğmelerinde. Denetçi alt ajan bağımsız denetledi.
- Bekleyen: yükleme yazısı ileride "BLACKBALL ARENA yükleniyor" olacak (Furkan: "şimdi değil").

### 3 Aralık — surum-87 (açılış yükleme ekranı + ıstakalar silindi)
- Açılıştaki amblem efekti kalktı (kod duruyor, `?intro=long` ile görülür). Her açılışta LOGIN8 yükleme ekranı (~2,4 sn, `#intro` içinde, `LOGIN8.boot`), sonra giriş ekranı ya da ana menü. Girişten sonra da yükleme ekranı gelir.
- Istakalar: Furkan "hepsini sil, sadece Başlangıç kalsın". `ALL_CUES` içinden Başlangıç dışındakiler çıkarıldı, kayıtta da `save.cues=['basic']`. Tanımlar (CUES, CHEST_CUES, BOX_CUES, EVENT_CUES, ULKE_CUES) ödül/görev kodu bozulmasın diye duruyor; Furkan "görevlere dokunma" dedi. **Bilinen:** sandık/kutu/ülke rozeti hâlâ eski ıstaka parçası ödülü gösterebilir (oyuncu kullanamaz) → yeni ıstakalar gelince ödüller yeni ıstakalara bağlanacak.
- Istaka görselleri: Furkan kendi aracıyla şablonlu üretecek (oran ~20:1, yatay, kabza solda, sade beyaz uç, #1e1e1e zemin). İlk gelen (camgöbeği kristal) iptal edildi.

### 3 Aralık — surum-88 (10 Top modu, WPA 10-Ball)
- Ana menüde 10 Top kartı açıldı (giriş 2.500, ödül 5.000; `TEN10_ROOM`). Kod: dosya sonunda `/* ===== TEN10 */` (newGame, legalTargets, cush, shoot, endShot, drawCall, aiTurn, timeUp sarmalandı) + `callRule` 10 için de açık, HUD ve nişan rengi satırlarında 10 = 9 gibi.
- Kurallar: 1-2-3-4 üçgen (1 uçta, 10 üçüncü sıranın ortasında); önce en küçük numaraya değ; açılış dışında top + cep seçilir (topa dokun: seçer, nişanı bozmaz; ikinci dokunuş kaldırır; seçilmezse nişan hattındaki top, o da yoksa en küçük numara); seçilen top seçilen cebe girmezse sıra geçer, şans eseri top girdiyse rakip "Devam et / Pas geç" seçer (yapay zekâ iyi atışı varsa devam eder). Faul: beyaz girer, ilk temas yanlış, temastan sonra bant yok ve top girmedi → rakibe top elde. 10 seçilen cebe kurallı girerse kazanır; açılışta/faulde/seçilmeden girerse ayak noktasına geri konur.
- Masa görseli: Furkan'ın mesajında ek yoktu → şimdilik oyuncunun seçili masası. Görsel gelince 10 Top masası olarak eklenecek.
- Bilerek yapılmayanlar (Furkan istemedi): açılış sonrası "push-out", üç ardışık faul kaybı, açılışta 4 top banda kuralı.
- Testler: `tests/test_on_top.py` (10 test, gerçek fizikle). Denetçi alt ajan bağımsız denetledi.

### 3 Aralık — surum-89 (bant yansıma hatası)
- Furkan'ın videosu: köşe cebinin yanına giden çizgi cebin ağzında "banda" çarpıp geri dönüyordu; banttan sonraki çizgi gerçek yolla uyuşmuyordu. Sebep: nişan masayı düz dikdörtgen sayıyordu (çeneler ve cep ağızları yok, dx=−dx yansıması); motor ise normal 0,85 + bant sürtünmesi kullanıyordu (açı eşit değildi) ve banttan sonra dönüş farkı topu büküyordu.
- Önce fizik: ayna yansıması (`cushBounce`), sonra nişan aynı motorla benzetim (`simTrace`). Ayrıntı Bölüm 2 → Fizik motoru.
- Başlangıç ıstakasında da 1 bant yansıması görünür (eskiden hiç görünmüyordu).
- Testler: `tests/test_bant.py` (5 test). Görünüş testi geçti. Denetçi 2 tur: önbellekte eski oyunun top nesnesi ve bant şeridinde başlayan çizgi buldu, düzeltildi, ONAY.

### 3 Aralık — surum-90 (profesyonel top/masa fiziği)
- İstek: bant 0.78 + paralel 0.95 + açı eşit, yumuşak çene, yan falso sadece bantta, top-top 0.95 + stop atış, kayma→yuvarlanma, sürünme yok, sabit adım/tunneling yok, debug modu. Ayrıntı Bölüm 2 → Fizik motoru.
- Karar: "dik 0.78, paralel 0.95" ile "geliş = giden açı" aynı anda olamaz; ayna seçildi (katsayı açıyla 0.78→0.95). Ölçüm: 120 açışta top sokma eski %57, ayrı katsayılarla %9, ayna ile %43.
- Debug modu ekran görüntüsüyle kontrol edildi (kırmızı çizgi bandın iç kenarında), sonra kapatıldı. Denetçi ONAY (3000 rastgele atış: hız artışı, NaN, kaçan/takılan top 0); notu üzerine çenede de wz ×0.45.
- Testler: `tests/test_fizik2.py` (6). `test_fizik`/`test_bant` yeni adım ve katsayılara uyarlandı.


### 3 Aralık — surum-91 (referans video tarzı nişan)
- Furkan'ın 6 maddesi: hayalet top, hedef çizgisi her temasta (açılışta 3 numaraya ince vuruşta çıkmıyordu — sebep: çizgi hedefin kenarından başlayıp bitişik topta boy 0 kalıyordu), boy 4 çap × cos(kesme), beyaz sekme ≤3 çap, büyük gösterge şeffaf, falso paneli küçük. Fizik değişmedi.
- "Koyu gri daire" kodda bulunamadı; en olası beyaz top çevresindeki halkalar şeffaf yapıldı. Telefonda hâlâ görünürse: Android Geliştirici seçenekleri → "Dokunmaları göster" olabilir (oyun dışı) → Furkan ekran görüntüsü atacak.
- Test: `tests/test_nisan_referans.py` (2). Toplam 77. Küçük iş, denetçisiz (testler + ekran görüntüsü).

### 4 Aralık — referans video ölçümü (Furkan'ın 101 sn maç kaydı, 2400×1080)
- **Oranlar neredeyse aynı:** top çapı / oyun alanı boyu referans video %2,98 · bizde %3,09. Köşe cep deliği referans video 2,13D · bizde 2,10D; orta cep 1,67D · bizde 1,66D. Masa ekranın referans videoda %60,8×%67,6'sı · bizde (800×360) %60,7×%67,5. Top telefonda referans video 43,5 px · bizde 45 px. → Top boyutu değişmesin.
- **Yuvarlanma yavaşlaması:** referans video 1,43 çap/sn² (sabit) · eskiden bizde 3,2 → surum-92'de eşitlendi.
- **Nişan:** referans video basit ıstakada hedef çizgisi tam vuruşta ~2 çap (ıstakanın Aim özelliğiyle uzar), beyaz sekme ~1 çap; çizgi ve hayalet top beyaz + koyu kenarlı. Beyaz topun üstünde falso noktası (kırmızı nokta) görünüyor. Furkan nişanda 0,5–1,5°/0,1 sn ince, ~230°/sn hızlı dönüş yapıyor; tekerlek kullanmıyor.
- **Ses:** müzik/konuşma yok, olaylar arası tam sessizlik. Sesler: giriş parıltısı (~5,5 kHz), vuruş/top tıkı (~740 Hz), sıra değişimi zili (788 Hz, 0,3 sn, aynı ses), faul sesi (588 Hz), cebe düşüş/oluk yuvarlanması (110–260 Hz uğultu).
- **Arayüz:** düşen toplar sağdaki oluğa yuvarlanıyor; alt ortada bildirim şeridi ("Top elinde", "Sıra sende."); grup atanınca masada büyük yazı ("Düz renkli toplar senin!"); rakibin topu elindeyken beyaz yarı saydam.

### 4 Aralık — surum-92 (top fiziği referans video ölçümüne göre)
- Furkan: "8 pool gibi top ayarı, ne gerekiyorsa yap". Ölçüm (video, tam kare hızı, beyaz top izleme): yuvarlanma sabit **1,43 çap/sn²** (5 atış, ±0,05); tam güç **~80 çap/sn** (açış 81–85, iki tam güç atış 68–77; güç çubuğu dibe = %100); %67,5 çekiş → 33 çap/sn (%41) → **GEXP 2,2**; bant dik oranı hıza bağlı (1,7→0,42 · 5,5→0,44 · 7,4→0,45 · 22,7→0,64 · 26,2→0,70 · 50,4→0,72 · 65,5→0,78; ölçüm penceresi ±0,03–0,22 sn).
- Kod: `ROLL_RES=1.43·2R/3600`, `LIN_DAMP=0`; `MAXV=80·23,5/60`; `GEXP=2.2`; düz bant `cushBounce8`: dik e(v)=hi−(hi−lo)·exp(−v/v0), paralel=max(e,t), `CB8={hi:.92,lo:.40,v0:30,t:.86}` (aynı pencereyle 7 çarpmaya uyum, hata 0,007). Çene/burun eski yol (JAW). `bankShots` (yapay zekâ bant atışı) yeni banda göre: cep yansıması uzaklık/kr, bantta kalan hız `keep` (3 yineleme) → bant odası 8 isabeti %1→%21 (eski oyun %19). Sesler/efektler değişmedi.
- **Açış sonucu (önemli):** eski ayna bantta açışta top girme ~%80–90'dı ama neredeyse hepsi 2–3 bant zikzakla. referans video bandıyla ortalama ~%15, en iyi konumdan ~%36–57; süre ~6,8 sn (referans video ~5 sn). Furkan'a söylendi; isterse açış ayrıca güçlendirilecek (üçgen/dağılım) — bant referans videoda kalır.
- Sürtünme kayma (MU_S) ve top-top (0,95) videodan güvenilir ölçülemedi → değişmedi.
- Testler: `test_referans_fizik.py` (2) yeni; ayna/0.78/eski güç varsayan 4 test güncellendi (test_bant, test_fizik %40→%44, test_fizik2 bant, test_on_top %12→%15). Toplam 79. Denetçi alt ajan: tek gerçek bulgu bankShots → düzeltildi.

### 4 Aralık — surum-93 (giriş pencereleri: görselsiz kare yok + animasyon)
- Furkan'ın videosu (24 sn, giriş ekranı): her pencere açılışında 1–2 kare (40–80 ms) yazılar görselsiz menü düğmelerinin üstüne basılıyordu (görsel açılış anında yükleniyordu), dil bayrakları 3 kare geç; açılış/kapanış tek kare. "Çok kötü, daha profesyonel olmalıyız."
- LOGIN8'de: `pre/preAll` (bütün `A` görselleri build'den 30 ms sonra yüklenip decode), `mk` yeni katmanı `l8wait` (visibility:hidden) açar, `reveal` içindeki tüm img hazır olunca (en geç 900 ms) gösterir; `mk` mikro görevle de reveal eder (yükleme ekranı open() dışından açılıyor — yoksa görünmez kalıyordu).
- Panel katmanı `pz`: arka plan görselinde panel deliği (clip-path polygon evenodd), panel aynı görselden kırpılır (`PNL`: 12 pencerenin camgöbeği çerçevesi, görsellerden ölçüldü, +28 px pay). `mk` panel pencerelerinde **pz döndürür** (içerik pz'ye). Açılış `animIn`: panel .86→.89 (40 ms'de opak)→1.022→1, 340 ms; bitince delik kapanır ve animasyon iptal (son görünüş eskiyle piksel piksel aynı, ayrı GPU katmanı kalmaz). Pencere→pencere `swapIn`: yeni arka plan hemen, eski üstte 110 ms söner, yeni yazılar 16 px kayarak 240 ms. Kapanış `animOut`: panel %90'a 90 ms, katman 150 ms; `l8gone`+`inert` (dokunuş almaz). Dil değişimi: eski `.l8` (l8keep) yeni pencere hazır olana kadar üstte, sonra 120 ms söner.
- Basma: `.l8h:active` parlama. Toast: kayarak gelir/söner. `prefers-reduced-motion`: süreler ~%3.
- `fitT`: en küçük boyutta hâlâ taşıyorsa %75'e kadar (Rusça "ЗАРЕГИСТРИРОВАТЬСЯ ›" ok simgesi yüklenince taşıyordu — eskiden de vardı, testte simge yüklenmediği için görünmüyordu).
- Kontrol: Playwright video kaydı kare kare (açılış, geçiş, kapanış, dil). Test: `test_giris_anim.py` (2). Toplam 81. Denetçi 4 bulgu (bekleyen pencerede eski pencere dokunuşu, closeM bekleyeni kapatmıyordu, dil değişiminde menü flaşı, toast gizli) → düzeltildi.
- **Sıradaki öneri:** aynı animasyon sistemi oyunun diğer pencerelerine (mağaza, ayarlar, maç sonu, ödül) — Furkan onayı bekliyor.

### 4 Aralık gece — surum-94 (giriş ekranı: sabit arka plan + kodla çizim, yükleme ekranı, ülke seçimi)
- Furkan: "arka plan her zaman sabit kalsın, Giriş/Üye Ol'a basınca salon oynamasın"; sadece temiz salon görseli verdi, gerisi kodla. Eski 12 pencere görselinde salon birkaç piksel farklıydı (geçişte "kıpırdıyordu").
- **Yapı:** V'de tek salon `A.bg8`. `mainChrome` (3 eğik büyük düğme skewX(-13°): camgöbeği/altın/mor; ayırıcı; Google/Apple/Diğerleri hap düğmeler), `topChrome` (ses/dil; sessizde kırmızı çarpılı hoparlör, `spkSync`), `verChrome` (sürüm hapı). Pencereler: `mk` arka plan eklemez, `pz` içine `panel()` (neon çerçeve + altın köşe SVG + elmaslar) ve `CH[key]` (ibox: simge+ayraçlı kutu; btn: altın kenarlı parlak mavi hap; cbox; box; rozet `badge('ex'|'ok')` defneli, `envelope`). X her pencerede panelin sağ üst köşesinde (`mk`). `widen()` düğme/başlık yazılarını kabın genişliğine açar. `.l8modal`: ana menü söner + `.l8dim` karartma. Basma: `linkPress` (görünmez dokunma alanı ↔ çizim aynı dikdörtgen) → `.dn` (göçme + parlama).
- Ses penceresi: `.l8sl` kaydırıcı, `.l8pp` yüzde (Intl dil biçimi), `.l8tg8` anahtar. Dil/koşul/ülke: `sbar` kaydırma çubuğu, seçili satır CSS.
- **Yükleme ekranı** (girişten sonra + açılış `boot`): `A.yk8` + `.l8ybar/.l8yfill` (parıltılı dolum).
- **Ülke seçimi** `W.ulke`: `enter()` başında `!save.country` ise bir kez (kayıt sonrası uygulama kapansa da). `ccGuess` (navigator.languages bölgesi → saat dilimi → dil), `ccName` Intl.DisplayNames (14 dil, yoksa kod), `ccFlag` emoji, arama (aksansız), geri tuşu atlatmaz, X yok (bilinçli). `save.country`, `save.countryT`; `BBA_ULKE.canChange()` 30 gün. **Bayrak henüz hiçbir yerde gösterilmiyor** (profil/maç/sıralama — sıradaki iş).
- 22 eski görsel + 2 sıkıştırılmamış kaynak silindi (≈11 MB). `pre/preAll` artık az görsel yükler.
- Denetçiler (kod + görsel, 2 ajan): takılı karartma (hemen kapatılan pencere), ses iptalinde hoparlör simgesi, kayıt sonrası ülke atlanması, ülke oklarının dokunma alanı → düzeltildi; başlık/düğme yazısı darlığı, X yeri/boyu, simge-yazı çakışması, Google/Apple yazı boyu, yüzde biçimi, koşullar kesik madde, yükleme yazısı zemini → düzeltildi. **Bırakılanlar (Furkan'a söylendi):** dil/ülke satırları ~30 dp (dokunma biraz küçük), dil penceresi başlığı seçili dilin adı (eski tasarım), Doğrula ekranının küçük eksikleri, Montserrat'ta "Ol" "OI" gibi okunuyor, yükleme görseli snooker masası.
- Test: `test_giris_anim.py` 5 test; test_v6 akışları ülke adımıyla. Toplam 84.
---

### 4 Aralık — surum-96 (Antrenman → Oluşturucu Modu)
- Furkan referans video verdi (akış/yerleşim örnek alındı, logo/yazı/grafik kopyalanmadı; siyah-altın tema).
- **Giriş:** ana menüdeki "Egzersiz" kartı artık **ANTRENMAN** penceresini açar (`#antr`): *Serbest Egzersiz* (eski egzersiz, aynen) ve *Oluşturucu Modu* (YENİ). Kart görseli değişmedi (yeni kart görseli gelirse takılır).
- **Yapı:** sona eklenen `(function BLD(){` sarmalayıcısı; `gopt={kind:'practice',game:'practice',builder:true}` → egzersizin rakipsiz/süresiz/kuralsız/ücretsiz akışı aynen. `#game.bld` sınıfı HUD'un sol/orta kısmını ve tüpü gizler; falso topu, güç çubuğu, ince ayar, nişan çizgileri aynı.
- **Üst panel `#bldP`** (2400×1080 tasarım ölçüsü, `fit()` ile falso topunun soluna sığar): ipucu yazısı, 8 toplu palet (masadakiler soluk), 1-8 / 8-15, Üçgen diz (15, sabit yasal sıra), Elmas diz (9: 1 önde, 9 ortada), Masayı Temizle (beyaz kalır), Dizilimi geri yükle, X (menüye).
- **Düzenleme:** her top (beyaz dahil) sürüklenir; tutma alanı `max(1.7R, 24 css px)`; sürüklerken kesik halka + büyüteç (masa görüntüsü 1.8× büyütülür, parmağın üstünde). Bırakınca `near()` en yakın geçerli yere oturtur: bant içi, `segContact` ile çene/bant çakışması yok, cebe `p.r+0.6R`'den yakın değil, toplar üst üste değil. Palete dokunma → ayak noktasına en yakın boş yer; paletten sürükleme → bırakılan yer; masa dışına bırakılırsa palette kalır. Topa dokunup kaldırmak eskisi gibi nişan alır.
- **Atış:** normal atış sistemi. Atıştan önce dizilim saklanır (`snap`). Giren top palete döner (yeni oyun başlamaz); beyaz girerse atıştan önceki yerine döner. "Dizilimi geri yükle" aynı atışı tekrar kurar.
- Denetçi (1 ajan): ikinci parmak, tutma alanı (top 1.45R, beyaz 1.8R), büyüteç parmak altına düşmesin (yana kayar), takılı sürükleme (visibilitychange/blur), geri yükleme falso+nişanı da getirir, X iki dokunuşla çıkar → düzeltildi.
- Test: `test_olusturucu.py` 4 test (menü/panel, diz-temizle-ekle-sürükle-cep, atış-palete dönüş-geri yükle-beyaz, çıkış ve diğer modlar etkilenmiyor). Toplam 88.
- Not: CI run 95 başka sohbetin belge commit'ine gitti (surum-95 = surum-94 ile aynı oyun); bu iş **surum-96** olarak çıktı. Belge commit'lerine `[skip ci]` konmalı.
---
### 4 Aralık gece — surum-97 (Efsanevi koleksiyonu: Sakura Katana)
- Furkan: 3 sn'lik animasyon videosu (640×360, 10 fps) + yüksek çözünürlüklü görsel (2048×1143) verdi: tek ıstaka (pembe kiraz çiçekli katana). Video düşük çözünürlüklü olduğu için kare kare sprite yerine **yüksek çözünürlüklü görsel + Canvas animasyon** seçildi.
- **Görsel işleme** (`/tmp/s/sak.py` yöntemi): arka plan (vinyet) üst/alt bantların sütun medyanından kestirildi; ıstaka gövdesi ölçülmüş çokgen + tsuba renk maskesiyle tam opak; ışık şeritleri/yapraklar "arka planı çıkar" (en düşük alfa) ile yarı saydam. Kırpma: kabza sol kenar, **uç tam sağ kenar**, şaft dikey ortada → 1024×128 WebP (`a/f2bf60c62e8a.webp`, 57 KB) + yalnız ışık şeritleri katmanı (`a/54fece512265.webp`, 41 KB). `CUE_IMG_AR.sakura=.125`, `CUE_CY.sakura=.5`.
- **Animasyon** (`sakuraFx`, her karede, ek dosya yok): ışık şeritlerinde kayan parıltı + nefes; kristal ışığı; 3 sn'de bir tsuba'dan altın-pembe halka; uç ışığı + 8 kıvılcım; 9 süzülen kiraz yaprağı. Liste satırı (`fxCv`), önizleme penceresi ve masada canlı; ıstaka seç penceresinde sabit.
- **Masada:** resimli ıstaka yolu aynen: uç (x1,y1) = beyaz topun temas noktası, geri çekme/vuruş/takip animasyonu ve sönme (globalAlpha) mevcut sistemden. Fizik, nişan, vuruş koduna dokunulmadı; ıstakanın kendi statüleri (Güç 10 · Hedef Alma 10 · Falso 11 · Süre 10, en fazla 13) diğer ıstakalar gibi `cueEff` ile etkiler.
- Denetçi (1 ajan): ad kısalıyordu ("Sakura"), "Kullanılıyor" çerçevesi örtülüyordu, güç çubuğunda efekt donuyordu, hata durumunda tuval durumu sızabilirdi, seviye satırı parça istiyordu → düzeltildi. Ödül sandıklarına karışmadığı doğrulandı.
- Test: `test_efsanevi.py` 3 test (koleksiyon/sekme/etiket/statü/seçim/kayıt, görsel şeffaflık + uç hizası, çizim hızı < 4 ms). Toplam 91.
---
### 4 Aralık gece — surum-98 (bekleyen 7 madde + 8T-01/02)
- **Sıra karışıklığı:** yeni sohbette defter okununca 8T öne alındı; Furkan "biz 7 maddeyi yapacaktık" dedi. İkisi aynı sürümde çıktı.
- **7 madde:** (1) bayrak profilde (isim yanında emoji + "Ülke · değiştir / N gün sonra" düğmesi), maçta (iki ismin ortaya bakan yanında; rakibin ülkesi `makeOpp` kökeninden `OPP.cc`; 2 kişilik yerel oyunda yok), sıralamada (`#ldMe` "MEVCUT LİGİM" başında). Profilden değiştirme: `show('login')` → `LOGIN8.open('ulke','degis')` → ONAYLA/✕ → menü + profil; 30 günde bir (`countryT`). (2) yükleme görseli → **Furkan'ın 8 toplu görseli bekleniyor**. (3) dil/ülke satırları 110 px. (4) dil başlığı hep "DİL SEÇ" (14 dil, `dl_sec`). (5) ülke penceresinde ✕ + Android geri: tahmin edilen ülkeyle devam, `countryT=0` (profilden hemen düzeltilebilir). (6) TR "Üye Ol" → "ÜYE OL". (7) doğrula: sayaç sürerken "tekrar gönder" %45 soluk, sıradaki kutu parlak çerçeve (`.nx`), "6 haneli" bölünmez.
- **8T-01:** 8 Top'ta (açılış hariç) temastan sonra hiçbir top banda değmez ve top girmezse faul (`railHit8`, `cush()` içinde `firstHit!==null`). **8T-02:** `railStep` −2 → 8 Top'ta `offBall` (cebe/tepsiye sayılmaz) → faul; renkli top ayak noktasına (`spotFree`, beyaz dahil çakışmasız), beyaz: top elde; 8 masadan çıkarsa oyun bitmez, geri konur. 9/10 Top/egzersizde eski davranış. Açılışta giren 8 artık beyazın üstüne konmaz.
- Kod: dosya sonunda `/* ===== BAYRAK7 */` (CSS + `makeOpp`/`updateHud`/`renderLead`/`openProfile` sarmalayıcıları, `window.BAYRAK7.left`); LOGIN8 içinde küçük satır içi değişiklikler.
- Denetçi 2 ajan: 8T ONAY (+ açılışta 8'in beyaz üstüne konması, düzeltildi); 7 madde: profilden açılan ülke penceresinde Ses/Dil'e gidip dönünce "değiştir" modu kayboluyordu (`FS.ulChg`), ✕'te 30 gün kilidi → düzeltildi.
- Test: `test_kurallar8.py` 5, `test_bayrak7.py` 4; eski 2 test bilerek güncellendi (dil başlığı, ülke geri tuşu). Toplam 100.
---
### 5 Aralık gece — surum-99 (8 Top kuralı geri + cebi oyuncu seçer + ana ekranda bayrak)
- **Furkan:** "8 ball kuralını önceki sürümdeki kurala birebir aynı yap" → surum-98'deki 8T-01 (bant faulü), 8T-02 (masadan çıkan top) ve açılışta 8'in `spotFree` ile konması **kaldırıldı**; kural/fizik kodu surum-97 ile birebir aynı (`git diff 2d7cc14` ile doğrulandı, denetçi ONAY).
- **Arkadaşın notu (Furkan'ın videosu):** "Tüm Toplar Cep Seç" odalarında ıstaka hangi yöne bakarsa oyun o cebi kendisi seçiyordu. Artık **8 Top'ta insan oyuncu için otomatik cep yok**: cebe dokunarak seçer ("Cep seçildi. İstersen bir kez değiştirebilirsin."), **bir kez** değiştirebilir ("Cep değiştirildi. Değiştirme hakkın bitti."), sonra "Cebi sadece bir kez değiştirebilirsin." Seçmeden vurursa eski uyarı. Değiştirme için dokunuş cebin içine yakın olmalı (`q.r+6`; ilk seçim eski alan `q.r+16`) — cep yanına kazara dokunuş hakkı harcamasın. `callChg` (shoot/newGame'de sıfır). 10 Top ve yapay zekâ eskisi gibi (otomatik).
- **Ana ekranda bayrak:** MENU7 isim yanında (`.m7nm` `data-fl` + `::after`). Ülkesi kayıtlı olmayan eski oyuncuya (ör. surum-94 öncesi misafir) telefondan tahmin edilen ülke gösterilir (profil, maç, sıralama, ana ekran; `myCC`), kaydedilmez.
- Denetçi notları (yapılmadı, eski davranış): yapay zekânın atışında otomatik seçim yapay zekânın kendi seçtiği cebi eziyor (surum-97'den beri); çok uzun isimde ana ekranda bayrak kutudan taşabilir.
- Test: `test_kurallar8` 3 (durumlar, eski kural kilidi, cep seçimi), `test_bayrak7` 5. Toplam 99.
---
### 5 Aralık gece — surum-100 (nişan güçten bağımsız + Not 3 + Not 4)
- **Furkan:** "güç çubuğunu çektikçe nişan çizgileri yer değiştiriyor, istemiyorum; çizgiler sadece açı ve falsoya bağlı olsun, güç %0–100 arası piksel piksel aynı kalsın, boyları sabit, fiziğe dokunma, calcAimGuide gibi sabit güçlü yardımcı kullan". → `AIM_REF_PW=50`, `calcAimGuide`, `cueBack`; `aimTrace`/`curveGuide`/`predictCue`/`drawAim` içinde `power` yok. Test: güç 0,1,10,25,50,67,75,90,100,75,…,0 → çizimin bütün koordinatları aynı (düz ve kalkık ıstaka); falso/açı değişince değişir; güç atış hızını değiştirir. Eski iki "çizgi = gerçek yol" testi %50 güçle atacak şekilde güncellendi (`test_bant` eşiği 20→15: hepsi %50 olunca duran atış daha çok).
- **Not 3:** ana ekranda isim ayrı `<span class="m7nt">` (kısalır, "…"), bayrak `::after` hep kutunun içinde.
- **Not 4:** 8 Top "Tüm Toplar Cep Seç" odalarında yapay zekânın seçtiği cep nişan çizimiyle artık ezilmiyor (otomatik seçim 8 Top'ta hiç yok); yapay zekâ cep bulamazsa sol üst cebe (0) değil `aiPk(aim)` ile topun gideceği yöne en uygun cebe. 10 Top değişmedi.
- Denetçi (nişan): ONAY. Test: 103/103.
---
### 5 Aralık gece — surum-101 (çizgi boyları ve en yüksek hız ıstakanın Nişan/Güç değerine bağlı)
- Furkan "NİŞAN 0 / NİŞAN 10" örnek görseli + sabitlerle tarif verdi (ayrıntı Bölüm 2 "Çizgi boyları ve hız"). Önceki uzunluk kuralları (bant yansımaları, 8 çaplık hedef çizgisi, 3 çaplık sekme) kaldırıldı.
- Etkisi: Başlangıç ıstakası (Nişan 0, Güç 0) → hedef çizgisi en çok 1,2 çap, ilk çizgi 3,5 çap, **en yüksek hız %85** (eskiden %100). Uzaktaki topa nişanda hayalet top/hedef çizgisi görünmez (ilk çizgi topa ulaşmaz) — Furkan'ın tarifine göre.
- Denetçi 3 bulgu: 90°'ye yakın kesmede sıfır boylu çizgi nokta bırakıyordu (`lineIf`), 10 Top'ta kısa çizgi uzak topa değmeyince otomatik cep eski kalıyordu (ayrı uzun iz `_aimC2`), yapay zekâ çok uzun atışı aday sayıyordu (`MAXV·cuePowF`) → düzeltildi. Görünen ilk çizgi beyazın kenarından ölçülür (+R).
- Testler: `test_nisan_boy` 5; eski boy testleri (`test_nisan_referans`) yeni formüle; fizik/bant karşılaştırma testleri Güç 10 (×1,00) ile. Toplam 108.
---
### 5 Aralık sabah — surum-102 (ilk çizgi sınırsız + Not 5/6 ekranlar sabit)
- Furkan: "beyazın ilk çizgisi topa/banda varmadan kesiliyor; CUE_LINE sınırını tamamen kaldır; halka çizginin ucunda; Nişan'a göre kısalan sadece hedef ve sapma çizgisi" + "not 5, 6 da yap". Ayrıntı Bölüm 2.
- Denetçi: banda yapışık beyazda geri çizgi, cebe giden çizgide halka cebin içinde, kavisli yolda durma/önbellek, `:has` tek kural → düzeltildi.
- Test: `test_nisan_boy` (ilk çizgi sınırsız + halka ucunda, cep, yapışık), `test_ekran_sabit` 2. Toplam 111.
---
### 5 Aralık sabah — surum-103 (Kızıl Taç)
- Furkan: 1. form / 2. form / dönüşüm videosu referansıyla şekil ve renk değiştiren efsanevi ıstaka; GIF değil 60 FPS maske; İstakalarım'da Başlangıç'ın altında; masada uç beyaz topa hizalı; fizik/nişan/vuruş bozulmayacak. Ayrıntı Bölüm 2.
- Gelen: 2. formun büyük görseli + 3 sn'lik 640×360 video (1. form sadece videoda).
- Denetçi: Başlangıç favorideyken sıralama, geri dönüşte parıltı sıçraması, Efsanevi ipucu metni → düzeltildi. `test_v6` Istaka listesi beklentisi güncellendi.
---
### 6 Aralık akşam — surum-113 (yeni top görünümü, TOP113) — Furkan: "tüm topları ekteki görselin aynısı yap, tek seferde bitir, soru sorma"
- Furkan 16 cilalı top görseli gönderdi (beyaz top + 1–15). Doku olarak kesilmedi: toplar yine kodla piksel piksel çizilir, renk/şerit/numara/noktalar topun 3B yön matrisiyle (`b.M`) döner.
- Furkan'ın ölçüleri birebir: renkler (1/9 #F7B500, 2/10 #0B3FD0, 3/11 #E00A14, 4/12 #5E12B0, 5/13 #FF5A00, 6/14 #0C9A3A, 7/15 #8A0A14, 8 #0A0A0A), numara dairesi %45, siyah kalın serif rakam (Android'de Noto Serif Bold), 6 ve 9 altı çizgili, şerit %55 (üst-alt beyaz kutup), beyaz top #F8F8F8 + 6 siyah nokta (±X ±Y ±Z) çapın %10'u.
- Işık (ekrana sabit, `lightLUT113` her boyut için bir kez): sol üst ışık, kenarda koyulaşır en az %40 (kararmaz) · sol üstte 2×2 camlı kavisli pencere yansıması (yarı saydam) + içinde keskin parlak nokta · sol ve sağ kenarda ince kavisli parlak çizgiler · altta çuha rengini yansıtan hafif ışık · temas gölgesi (sağ alta, önbellekten basılır).
- Referansla karşılaştırma: 16 top aynı 4×4 düzende çizildi, yan yana bakıldı, 6 tur ayar; renk farkı ortalama 7/255. Yuvarlanma: 5 top × 12 yön × (yarım/tam tur) — rakam hiç ayna görünmüyor; şeritler doğru kıvrılıyor, noktalar dönüyor, arka yüz görünmüyor.
- Hız: 16 dönen topun dokusu eskisinden ~%45 hızlı (S=66: 3,0 → 1,6 ms; maçta açılış atışı çizimi 2,1 → 1,1 ms/kare).
- Fizik, kurallar, diğer ekranlar: dokunulmadı (index.html'de sadece sona eklenen blok; çizim yarıçapı = R testle doğrulandı).
- Eski görünüm: `topGorunum('eski')` (oyunda anında), kalıcı dönüş için TOP113 bloğunda `TOP113_VARSAYILAN='eski'`. Yedek: `docs/yedek/top_cizim_surum112.js`.
- **surum-114 (denetçi):** 1 görsel hata — `arc()` 360°'yi aşan aralıkta merkezi yanlış hesaplıyordu, sağ kenar çizgisi sol alta düşüyordu → düzeltildi (`c=a+h`) + test. 1 performans notu — hazne/cebe düşme geçici nesnelerinde önbellek (`_lv`, `_img113`) sahibinden alınıyor. Denetçi diğer noktalarda (önbellek, CUE_ICON, TDZ, NaN, WebView 80+) sorun bulmadı.
- Testler: yeni `tests/test_top113.py` (8 test: renk tablosu, %45 daire, %55 şerit, siyah rakam + 6/9 altı çizgi, ayna yok, boyut = R + ışık önbelleği, eski görünüme dönüş, hız); `test_beyaz_top` yeni ölçülere (beyaz #F8F8F8, %10 nokta) güncellendi.
---
### 6 Aralık sabah — surum-112 (referans video kıyası 3: kayma + akıcılık) — Furkan: "ne gerekiyorsa yapacağız, referans gibi olacak"
- **Kayma:** `MU_S` 0,035 → **0,145** (≈22 çap/sn²; referans 18–27). Ortadan vuruş 33 çap/sn'de 0,4 sn'de yuvarlanır, ~2/7 hız kaybeder (referans 33→22). Sonuç: uzaktan ortadan vuruş artık stop değil, doğal takip eder; falsolu beyaz ve bant sonrası kavis kısa, yollar düz.
- **Falso:** `SPIN_K` 1,7 → **1,0** (tam falsoda w/v = 1,0 × ıstaka spinK: Başlangıç 0,73 … en iyi 1,5; gerçek fizik tavanı ≈1,25; eski 2,55 gerçeğin 2 katıydı). Kalkık ıstakada (kavis/massé, referans video 1-3) eski güç korunur: `SPIN_KE` 1,7, 25°'ye kadar geçiş (`SPIN_KE_S`). Yan falso bant etkisi (wz) düz ıstakada da 1,0'a indi.
- **Akıcılık (AKICI112, dosya sonu):** 120 Hz telefonda çizimde son iki fizik adımı arasında `acc/STEP` ile ara konum (`stepFrame` her adımdan önce `_px/_py` saklar; `draw`/`drawCueLayer` sarmalı, çizimden sonra gerçek konum geri). Fizik/determinizm aynı. Kapatma: `window.AKICI_ON=false`.
- Testler güncellendi (yeni fiziğe göre meşru): `test_fizik` (yakından geri çekme, kalkık geri falso), `test_fizik2` (darbe anı hızı), `test_vurus_hissi` (yuvarlanma 1–25 kare), `test_falso_cizgi` (L sınırı), `test_sapma_kisa`, `test_referans_kiyas`. Yeni `test_akici` (120 Hz döngüde her karede ilerleme, çizim fiziği değiştirmez, sabitler). Görünüş: sadece Hakkında'daki debug mesafeleri değişti (`[görünüş]`).
- Denetçi: ONAY. Notları: Başlangıç ıstakasıyla uzaktan/yumuşak geri çekme zayıf (falso kaymayla söner) → Furkan telefonda denesin; nişan çizgisinde (çizilmeyen post yol) stop ile takip L sınırında aynı görünebilir.
- Masa şablonu: `docs/bekleyen_gorseller/masa_sablon_2400x1319.png` (fizik çizgileri: bant yüzü/çene kırmızı, delik siyah daire) Furkan'a gönderildi; yeni masa görseli bu şablona göre gelecek.
---
### 6 Aralık sabaha karşı — surum-111 (referans video kıyası 2)
- Furkan iki video gönderdi (referans oyun + bizim surum-109 Oluşturucu). Ölçüldü: top/masa oranı aynı, yuvarlanma yakın, nişan görünüşü farklı, bant sonrası ek kayıp bizde yok (ayrıntı Bölüm 7 → "Referans video kıyası 2").
- Furkan: "tüm ayarları ekle, başla" → **nişan** referanstaki gibi (ince kenarlı çizgi, ana çizgi hayalet topun merkezine kadar, içi boş ince halka; 110'daki yarı saydam top kalktı) · **bant sonrası kısa kayma** (`RAIL_SPIN`: sert dik çarpmada dönüş tam ters dönmez).
- `MU_S` 0,14 denendi (ilk tahmin ≈22 çap/sn²): stop/geri çekme atışları tamamen değişti, temiz referans atışlarında çarpışma sonrası kayma ≈4–6 çap/sn² çıktı → **geri alındı** (0,035). En yüksek hız da değiştirilmedi (referansta ıstaka/güç bilinmiyor).
- Testler 159/159 (yeni: `test_fizik_110::test_bant_sonrasi_kisa_kayma`, `test_beyaz_top::test_hayalet_halka_ici_bos`; nişan testleri merkeze göre). CI ilk denemede Gradle bağımlılığı indiremedi (ağ), yeniden çalıştırınca derlendi. Denetçisiz (küçük iş; testler + referansla yan yana görüntü).

### 6 Aralık gece — surum-110 (Furkan 01:40'ta "derle" dedi)
- **Yeni beyaz top** (Furkan'ın görseli): fildişi/krem, 6 siyah nokta (±x ±y ±z), nokta çapı top çapının %12'si; topun 3B yön matrisiyle döner (yuvarlanma + falso okunur), kenarda elips, arka yüz çizilmez; üst-orta ek parlama, kenarda hafif ek gölge, mevcut yumuşak gölge. Hayalet top aynı doku, yarı saydam (halka aynen). Diğer toplar birebir aynı. Test: `test_beyaz_top.py`.
- **109 denetçisi** (yeniden): 19/19 test, 4 bulgu → düzeltildi: Oluşturucu'da geri yükle `shots`'ı da geri getirir, "Üçgen diz" açılış sayılır; tekli çarpışma testi gerçekten temasla; cebe giriş testi sahte saatle; `clusterSolve` tamponlu.
- **Kararlar:** Başlangıç %85 kalır, açılış vuruşu en az %92 (24 açılışta %85: ~yarısında 1 top yerinde; %92: 23/24 tam dağılım). 10 Top tam WPA (Furkan'ın listesi, Bölüm 6). Efsanevi ıstakalar: sezon/turnuva/başarım + 5B 🪙 (AC = çip).
- **Fizik düzeltmeleri (Furkan, aynı gece):** tam güç 3,0 masa boyu/sn, köşe ağzı 1,75 çap, bant paralel 0,90. Çene: aynı temas iki kez işlenmiyor (836 atışta 0); "titreme" = dar ağızda bir çene burnundan karşı çeneye ikinci gerçek temas — ağız genişleyince köşeye 2+ çene sekmesiyle dönüp çıkan atış %12 → %9. Bant referans testi: eğik çarpmalarda eski video penceresi artık uymaz (paralel değişti), dik katsayı anlık sınanıyor. Kavis/massé/geri testleri referans videonun HIZIYLA (eski MAXV) yapılıyor. Yeni test `test_fizik_110.py`.
- **110 denetçisi:** ONAY + 4 küçük bulgu düzeltildi (Altın Atış açılış gücü dışında, masadan çıkan top "top sokma" sayılmaz, başarım ekranında "🌸 Efsanevi ıstaka" yazısı, 10 Top'ta süre dolması faul).
- Testler: yeni `test_beyaz_top.py`, `test_on_top_wpa.py`, `test_efsanevi_kazanma.py`; güncellenen `test_nisan_boy`, `test_referans_kiyas`, `test_olusturucu`, `test_vurus_hissi` (normal atış testleri `shots=1` ile).

### 5 Aralık gece — surum-109 (referans video ve Blackball videoları kıyaslandı)
- Furkan iki video gönderdi (referans video açılış + atışlar, Blackball açılış + atışlar), "8 ball'a hangisi uygunsa öyle yap". Kıyas (kare kare + ölçüm): **açılış** referans videoda üçgen tamamen dağılıyor, bizde ortadaki 8–9 top üçgen hâlinde kalıyordu (motor: 12 açılışta 4,9 top yerinde, 0 top giriyor). Sebep: sıralı çift çözüm üçgende Newton beşiği gibi davranıyor. Furkan "küçük boşluk (ortak seed ya da sabit)" önerdi; denendi: sabit boşluk 0,3–2 birim → 5,8–8,5 top yerinde, seed'li kaydırma → 6,3–7,8 (daha kötü). Çözüm `clusterSolve` (eşzamanlı, CL_MIX 0,6) **sadece açılış atışında** → 0,2 top yerinde, ~1 top giriyor, beyaz geri sekiyor; rastgelelik yok, çevrimiçinde iki tarafta aynı. Furkan'ın kararı: delik rengi lacivert kalır. **Cebe giriş** referans videoda top kararmadan içeride seker, kenarın altına kayıp kaybolur (yavaş ~0,5 sn, hızlı ~0,05 sn); bizde yerinde küçülüp kararıyordu → değişti. **Çizgili top** numara dairesi %61 → %45. **Istaka** vuruştan sonra ~0,43 sn → ~0,07 sn. **Hayalet halka** kalın. Delik rengi temada kaldı (laciverde dönük iç gradyan zaten var; referans videoda kırmızı ray rengi). Top dönüşü, yavaşlama, top/masa oranı, güç çubuğu zaten aynıydı.
---
### 5 Aralık akşam — surum-108 (referans video: sapma çizgisi)
- Furkan 71 sn'lik referans video oyun videosu gönderdi ("top dönüşü, yavaşlama, falso, nişan çizgisi buna göre"). Beyaz top kare kare izlendi (`ffmpeg` + piksel takibi, değişken kare hızı zaman damgalarıyla). **Ölçüm = bizim fizik:** yuvarlanma 1,3–1,45 çap/sn² (bizde 1,43), sonda doğrusal duruş; durdurma vuruşu (ortadan ~28 çap/sn, 7 çap) 0,6 sn'de 0,52 çap süzülme (bizde 0,68); bant 16 çap/sn 29°: dik 0,55 / paralel 0,82 / çıkış 39,5° (bizde 0,57 / 0,84 / 39,0°). Kayma sürtünmesi (MU_S) iki atışta çelişkili → değişmedi. Videoda falsolu atış yok.
- Fark sadece sapma çizgisindeydi. Furkan'ın kararı: **videodaki gibi** — düz, 90° teğet, ~1,5 çap, falso ve güçle değişmez, kalın kalır, **fiziğe dokunma**. `aimTangentLine` + `DEFLECT_LEN_D`; surum-105'in motor yolu (`postTrace`) çizilmiyor (`AIM_POST=false`), `aimPost()` ile test/debug için duruyor.
---
### 5 Aralık akşam — surum-106 → 107 (vuruş hissi görevi)
- surum-106 CI'da APK çıkmadı: Hakkında ekranına debug satırı eklendi, commit mesajında [görünüş] unutuldu → surum-107 (aynı kod).
- Furkan'ın görevi: top dönüşü/yavaşlama, güç çubuğu, ince ayar tekerleği, falso seçici, nişan çizgisi, ıstaka, test. İnceleme: dönen 3D doku (w/R), kayma→yuvarlanma, sabit yavaşlama, eşikte durma, falso seçici, ıstaka animasyonu, 90° teğetten başlayan sapma çizgisi **zaten vardı**.
- Furkan'ın kararları (soru kartı): **güç eğrisi 2,2 kalsın** (doğrusal değil), **ıstakanın Güç çarpanı kalsın**, **nişan çizgisi kalın kalsın**.
- Yapılan: tekerlek 0,02°/px (`FINE_K`), güç dolgusu sarı→kırmızı, çekip başa getirince "Vuruş iptal edildi.", `DBG106` (sadece test sürümü): `shotDist`, Ayarlar → Hakkında tablosu + "Debug (maçta göster)", maçta son vuruş mesafesi. Ölçüm (Başlangıç ıstakası): %25 ≈ 4,1 çap, %50 ≈ 54,8 çap (1,7 masa), %100 ≈ 1036 çap (bantsız).
---
### 5 Aralık öğle — surum-105 (falsoya göre sapma çizgisi + Çıkış Yap)
- Furkan: "falso nişan çizgisini hiç değiştirmiyor". Sebep: sapma çizgisi 0,65·L·sinθ kadar kısaydı (tam vuruşta 0) ve `predictCue` ayrı bir yaklaşık formüldü. Artık `postTrace` (motorun aynı alt adımı, `bbImpulse` ortak darbe kodu, hedef topun kopyası da yürür) → takip/geri çekme/durdurma/yan falso çizgide görünür, gerçek atışla <1 birim. L 1,2–2,4 → 2–4 çap.
- Ayarlar → Hesap'a **Çıkış Yap** (iki dokunuşla onay; `bba_out`).
- Not: çizgi %50 referans güçle (surum-100 kuralı); başka güçte eğrinin boyu/genişliği gerçekte farklı olur. Orta/ince kesmede motorun dönüşü yavaş büktüğü için takip/durdurma farkı 2–4 çap içinde küçüktür (fiziğin kendisi).
---
### 5 Aralık sabah — surum-104 (Kızıl Taç, derleme düzeltmesi) + defter düzeni
- surum-103'ün yeni testi numpy kullandığı için CI'da APK çıkmadı; test PIL'e çevrildi → surum-104 (oyun aynı).
- Furkan "şimdiye kadar yaptıklarımızı ve bundan sonrakileri detaylı yaz" dedi → **Bölüm 0** (tek bakışta) eklendi, Bölüm 4/6 güncellendi, **Bölüm 7 tek sıra** olarak baştan yazıldı; ıstaka hizalama betiği `docs/araclar/`'a kondu.
---

## BÖLÜM 4 — Oyunun içeriği (surum-109 itibarıyla)
- **Açılış:** her açılışta yükleme ekranı → giriş ekranı (giriş yoksa) ya da ana menü. Giriş ekranında salon arka planı hiç oynamaz; düğmeler/paneller kodla çizilir (surum-94). Kayıttan/misafirden sonra bir kez **ülke seçimi** (telefonun bölgesinden tahmin; `save.country`).
- **Giriş:** Giriş Yap, Üye Ol (+ Kullanım Koşulları), Misafir, Diğer Seçenekler (Facebook/X/Discord), Google, Apple; dil ve ses düğmeleri. Sunucu gerektirenler (sosyal giriş, e-posta doğrulama, şifre sıfırlama) yayında "sunucu kurulunca açılacak" der; test APK'sında e-posta akışı "TEST:" kodla gösterilir.
- **Ana ekran modları:** 8 Top, 9 Top (giriş 1.000 / ödül 2.000), **10 Top** (giriş 2.500 / ödül 5.000, WPA kuralları), Turnuva, **Antrenman** ("Egzersiz" kartı → pencere: Serbest Egzersiz + **Oluşturucu Modu**) çalışıyor; Snooker, 3 Bant "yakında".
- **Oluşturucu Modu (surum-96):** çevrim dışı masa düzenleyici — 8'li top paleti (1-8 / 8-15), Üçgen diz (15), Elmas diz (9), Masayı Temizle, Dizilimi geri yükle (atıştan önceki dizilim + nişan + falso), ✕ (iki dokunuşla çıkar). Her top sürüklenir (büyüteçli), geçersiz yere bırakılamaz; giren top palete döner, beyaz girerse son yerine.
- **Nişan (surum-91 → 102):** referans video tarzı. Beyazın ilk çizgisi **ilk topa ya da banda kadar tam** (uzunluk sınırı yok, sekme çizgisi yok); halka çizginin ucunda (topta hayalet top, bantta bant halkası; cebe gidiyorsa halka yok). **Hedef top çizgisi** = L·cos(kesme açısı), **beyaz sapma/falso çizgisi** = 0,65·L·sin(kesme açısı); L = 1,2 çap (Nişan 0) … 2,4 çap (Nişan 10). Çizgiler güç çubuğundan etkilenmez (sabit %50 referansla hesaplanır). HASSAS düğmesi sadece açıyı inceltir.
- **Cep seçimi (surum-99/100):** 8 Top "Tüm Toplar Cep Seç" kuralı olan odalarda oyuncu cebe dokunarak seçer, bir kez değiştirebilir (değiştirme için cebin tam üstüne dokunulur); seçmeden vuramaz. Yapay zekâ kendi seçtiği cebe vurur. 10 Top'ta cep nişan yönüne göre otomatik.
- **8 Top kuralları:** surum-97'deki hâli (bant faulü yok, masadan çıkan top cebe sayılır). Testleri: `test_kurallar8.py`.
- **Bayrak (surum-98/99):** ana ekranda isim yanında, profilde, maçta (rakibin de) ve sıralamada. Profilden ülke 30 günde bir değişir (kalan gün yazar). Ülkesi kayıtlı olmayan eski hesapta telefondan tahmin edilen ülke gösterilir.
- **Top fiziği (surum-92):** referans videodan ölçülmüş: yuvarlanma 1,43 çap/sn², tam güç ~80 çap/sn (Güç 10 ıstakada; surum-101'den beri ×0,85…1,00 ıstakanın Güç değerine göre), güç eğrisi 2,2, bant hıza bağlı (yavaş ölü, sert canlı).
- **Vuruş türleri:** normal, takip, geri çekme (güçlü geri), yan falso, kavis (ıstaka ~25°), massé (ıstaka ~75°). Yapay zekâ falsosuz/düz vurur.
- **Ülke masaları (1'e 1):** 17 oda. Ödül = 2 × giriş, net kazanç = giriş. 1'e 1'de ülkenin kendi masası kullanılır.
  - Portekiz 250 · İtalya 1K · Fransa 4K · Hollanda 5K · Brezilya 10K · Japonya 50K · Mısır 100K
  - İspanya 250K · Almanya 500K · İngiltere 1M · Rusya 2,5M · Kore 5M · Amerika 10M
  - Dubai 25M · Monako 50M · Las Vegas 100M · İstanbul 250M
- **OYNA (quickPlay):** ücret ≤ bakiyenin %15'i olan en yüksek açık masa. Yeni ana ekranda büyük OYNA yok; 8 Top ülke listesini açar.
- **Turnuva:** Giriş 1.000, ödül 7.500, 3 tur.
- **Masalar (13, hepsi şu an bedava / seçilebilir):**
  - Klasik 3: Turnuva (varsayılan), Saray Halısı, Mor Saray
  - Resimli 10: Pembe Saray, Zehir Neon, Buz Kristal, Kızıl Ateş, Zümrüt Saray, Gece Moru, Elektrik Mavi, Kara Altın, Gümüş Saray, Lav Alevi
- **İstakalar:** Başlangıç (Standart, Nişan 0 / Güç 0) + **Efsanevi koleksiyonu**:
  - **Kızıl Taç** (surum-103): şekil ve renk değiştiren — 1 sn mor-altın 1. form → 0,5 sn enerji dalgası → 2,5 sn kara-kızıl 2. form → yumuşak dönüş (4,4 sn döngü, 60 FPS). Güç 11 · Hedef Alma 10 · Falso 11 · Süre 10. Alınanlar'da Başlangıç'ın hemen altında.
  - **Sakura Katana** (surum-97): ışık şeritleri, tsuba halkası, uç kıvılcımı, kiraz yaprakları. Güç 10 · Hedef Alma 10 · Falso 11 · Süre 10 (en fazla 13).
  - İkisi de test APK'da açık; yayında kilitli ("🔒 Yakında") — nasıl kazanılacağı Furkan'ın kararı. İstakalar ekranı sekmeleri: Koleksiyonlar, Standart, Zafer, Sürpriz, Ülke, **Efsanevi**, Alınanlar.
- **Ekranlar sabit (surum-102):** hiçbir ekran parmakla kaymaz/esnemez; sadece kart şeritleri ve listeler kendi içinde kayar.
- **Mağaza (yeni, 4 sekme):** Özel Teklifler, Çip Paketleri, Dolar Paketleri (TL ile; yayında Google Play ödemesi gelene kadar kapalı), Sandıklar.
- **Günlük:** Günlük Hediye 10.000 çip · Günlük Sandık 1 Nadir parça + 5.000 çip (günde bir).
- **Sandıklar (Dolar ile):** Arena 20 (2 parça + çip) · Şampiyon 50 (5 parça + tebeşir) · Kralın Hazinesi 120 (10 Efsanevi parça + VIP 7 gün). Tebeşir ve VIP şimdilik sadece kayda yazılıyor, etkisi yok.
- **Eski kutular (kodda duruyor, arayüzden kalktı):** Nadir 5/14 · Destansı 16/44 · Efsanevi 33/89; Özel Teklif (Destansı) 11/31.
- **Lig eşikleri (21 günlük net kazanç):** Novice 0 · Pioneer 30K · Nova 150K · Rogue 300K · Valor 1M · Astra 3M · Zenith 10M · Dominion 30M · Eclipse 100M · Paragon 300M. Dönem sonu ödülü: eşiğin %10'u çip + 1 elmas. İlk dönem 17 Kasım 2026'da başladı.
- **Diller (giriş ekranları):** Sistem Dili + English, Deutsch, Español, Français, Indonesia, Italiano, Português, Português (Brasil), Русский, Türkçe, 日本語, 한국어, हिन्दी, Việt Nam. İlk açılışta telefonun dili. Oyunun geri kalanı Türkçe.

---

## BÖLÜM 5 — Yaşanan hatalar ve dersler
| Sorun | Sebep | Çözüm / ders |
|---|---|---|
| Kodla çizilen ekranlar beğenilmedi | Görsele birebir değildi | Görseli parçalama yöntemi |
| Ekranlar tam ekran değildi | Sabit oran | `fullFit` / `v6fit` ile germe |
| Para simgeleri taştı | Çizilen simgeler | Furkan'ın kendi para çubuğu görseli |
| İlk açılışta siyah ekran, bozuk/dev oyun ekranı | Büyük ihtimalle WebView grafik belleği doldu | Görseller dosyaya taşındı, bellek boşaltma, `ensureScreen`, `selfHeal`, hata kaydı |
| Çip kesildi, maç açılmadı | Ücret maç kurulmadan alınıyordu | `feeGuard` ile iade |
| Çipler sola uçuyordu | Gizli kapsayıcıyı hedef alıyordu | Görünen sayaca uçuş, sabit katman |
| Mağazada masa adı bozuk | Başka bir `.nm` CSS kuralı | Kural kapsamlandı; yeni ekranlarda `v6` öneki |
| surum-70 notunda "Dubai 25 bin" yazıldı | Yanlış bilgi | Doğrusu 25 milyon |
| Resimli avatarla açılışta betik yarıda kalıyordu | `const` değişkene tanımlanmadan erişim (TDZ) | `window.` üzerinden erişim, açılış çağrıları try/catch |
| Sıfırla / yedekten yükle işe yaramıyordu | Sayfa kapanırken eski kayıt geri yazılıyordu | `_bbaNoSave` |
| Satır içine `//` yorum kodun devamını yuttu | Tek satırlık kodda `//` | Satır ortasında sadece `/* */` |
| Testte maç bazen açılmadı | Zaman hızlandırma feeGuard bekçisini de hızlandırıyordu | ≥5000 ms süreler hızlandırılmıyor |
| Oda maçı testi ara sıra kırmızı | Kayıpta seviye ödülü hesaba katılmamıştı | Üst sınıra `lv*250 + titleReward` |
| Yeni düğmeler mor göründü | Genel `button` CSS'i | `.v6 .v6h` için `!important` sıfırlama |
| Masalar ekranı ilk açılışta boş | `show` kurulumdan önce çağrılıyordu | `openTables6` önce `buildTables` |
| **Mağaza düğmeleri parmakla çalışmıyordu (surum-77)** | Tam ekran görünmez katman dokunuşu yutuyordu; `.click()` testleri bunu göremez | `pointer-events:none`; **ders: düğme testleri gerçek dokunuşla yapılır** (`test_dokunus.py`) |
| Dokunuş testinde yalancı hatalar | Önceki dokunuşun açtığı pencere sonrakini kapatıyordu | Her dokunuştan önce ekranı sıfırla (`bbaBack` döngüsü) |

| Ana ekran telefonda yanlarda aynalı kenarlar (surum-79) | 1600×900 (16:9) görsel 20:9 telefona yükseklikten sığdırıldı | Görseller telefonun oranında (2400×1080) istenir; aynalama kaldırıldı |
| Kartlar pencere kenarında dümdüz kesildi, sonra soluklaştı | Dar kaydırma penceresi / saydamlık | Pencere ekran genişliğinde; kayarken tam renk, dururken dışarıdakiler gizli |
| Telefonda kaydırma yarıda kaldı | Android'de scroll-snap güvenilmez | `settle()`: bırakınca en yakın durağa JS ile oturt |
| Dokunuş testi görünmez düğmeye dokunuyordu | `opacity:0` düğme `offsetParent` ile görünür sayıldı | Testte `pointer-events:none` olanlar sayılmaz |
| Yeni giriş yazıları mor kutulu, köşeli çıktı (surum-85) | Oyunun eski genel `.tile` (ve `.nm`, `.in`…) CSS kuralları yeni sınıflara bulaştı | Yeni katmanlarda **bütün** sınıf adları önekli (`l8…`) |
| Giriş yazıları ilk açılışta sığmadı / taştı | Gizli ekranda ölçüm sıfır, yazı tipi sonradan yükleniyor | `fitAll()` ekran açılınca ve `document.fonts.ready` sonrası yeniden sığdırır |
| Dil ve Ses pencereleri üst üste açılınca geri tuşu döngüye girdi (denetçi buldu) | Her pencere bir öncekini "geri" olarak tutuyordu | Üst üste açılan pencere temel pencereyi hatırlar; test eklendi |
| Testler giriş ekranını İngilizce gördü | Varsayılan dil "Sistem Dili", test tarayıcısı İngilizce | Giriş testlerinde `bba_lang='tr'` ile başlanır |
| surum-86 APK'sı çıkmadı | Istakalar ekranı bilerek değişti ama commit'te `[görünüş]` yoktu | Boş `[görünüş]` commit'i → surum-87. Ders: görünüş değişiyorsa aynı commit'e yaz |
| 10 Top'ta topa dokunmak nişanı bozuyordu (denetçi buldu) | Eski dokunma kodu topa dokununca nişanı oraya çeviriyor | Seçme dokunuşunda nişan geri yüklenir; test eklendi |
| Bant katsayısı "dik 0.78, paralel 0.95" ayrı uygulanınca açışta top girmesi %57→%9 düştü (surum-90 denemesi) | İki bileşen farklı küçülünce top banttan yatık çıkıyor, açı bozuluyor | Ders: fizik ayarı **ölçerek** yapılır (120 açış, tek top cep testleri); ayna + açıya bağlı katsayı seçildi (%43) |
| Nişan çizgisi cep ağzında yanlış yöne sekiyordu (surum-89) | Nişan masayı dikdörtgen sayıyordu, motor çeneli bant parçaları kullanıyordu; yansıma formülleri de farklıydı | Ders: tahmin ayrı geometriyle değil, **motorun aynı fonksiyonlarıyla** benzetilir (`simTrace`) |
| Açışta top girmesi %80–90'dan ~%15'e düştü (surum-92) | referans videonun hıza bağlı bandı eski ayna bandından daha "ölü"; eski oran 2–3 bant zikzakla geliyordu | Gerçekçi olan bu (referans videoda de benzer); Furkan'a söylendi. Ders: fizik değişince açış istatistiği ayrıca ölçülür |
| Yapay zekâ bant vuruşunda %1 başarı (surum-92, denetçi buldu) | `bankShots` hâlâ ayna geometrisiyle hesap yapıyordu | Yeni bant modeliyle yinelemeli (kr/keep) hesap → %21. Ders: fizik değişince bot hesapları da aynı modele geçer |
| Giriş pencerelerinde 1–2 kare görselsiz düğme (surum-93) | Görsel açılış anında yükleniyordu | Ön yükleme + görseller hazır olana kadar pencere gizli |
| Giriş ✕ düğmesi dev çıktı (surum-94) | Yüzdeli `padding` 2400 px genişliğe göre hesaplandı | Sabit px padding |
| Oluşturucu paneli görünmedi (surum-96) | Sağ kenar `#hud .hr` kutusundan ölçüldü, kutu 0 genişlikte → ölçek eksiye düştü | Falso topu tuvalinin (`#spin`) kenarı kullanıldı |
| Düğme yazıları minik kaldı (surum-96) | `font:800 30px/1.05 inherit` geçersiz (aile yerine `inherit` olmaz) → tüm satır yok sayıldı | `font-weight/font-size/line-height` ayrı yazılır |
| Antrenman penceresi kartları ezildi | Oyunun genel `button{height:46px}` kuralı | Yeni düğmelerde `height:auto` |
| surum-95 "boş" sürüm oldu | Başka sohbetin belge commit'i CI'ı tetikledi, numarayı aldı | Belge commit'lerine **`[skip ci]`**; sürüm numarası CI çalıştırma sayısıdır, önceden kontrol edilir |
| Yeni ıstaka kayıttan düşebilirdi (surum-97) | Açılışta `save.cues` bilinmeyen kimlikleri siler; ıstaka listeye sonradan eklenirse seçimi kaybolur | Yeni ıstakalar `ALL_CUES` temizliğinin hemen arkasında eklenir (sona eklenen betikte değil) |
| `CUE_CY` tanımlanmadan erişim (TDZ) riski | `const` sonradan tanımlıydı | O satır sona eklenen betiğe taşındı |
| Istaka adı "Sakura" diye kısaldı (denetçi) | `shortenCues` uzun adları kısaltıyor | Efsanevi ıstakalarda tam ad geri yazılır |
| Yayın testinde "ıstakalar açık" hatası | Efsanevi ıstaka herkese bedava veriliyordu | Bedava yalnız test sürümünde (`TEST_UNLOCK`) |
| surum-106 CI'da derlenmedi | Hakkında ekranı değişti (debug satırı), commit'te `[görünüş]` yoktu; yerel görünüş testi geçti (HEAD'e göre karşılaştırma) | Görünen her ekran değişikliğinde `[görünüş]` yaz → surum-107 |
| surum-103 CI'da derlenmedi | Yeni test `numpy` kullandı; CI'da sadece pytest/playwright/pillow kurulu | Testlerde numpy yok, PIL kullan → surum-104 |
| Yeni sohbette yanlış işe başlandı (surum-98) | Defterde iki ayrı "sıra" vardı (başlıkta 7 madde, Bölüm 7'de 8T) | Tek "Sıradaki" satırı; emin değilsem Furkan'a sorarım |
| İlk geri falso etkisizdi (surum-81 ayarı) | Kayma sürtünmesi (MU_S) gerçek değerde çok güçlüydü, dönüş temastan önce bitiyordu | MU_S 0.16→0.035, SPIN_K 1.7; ölçüm testleri (`test_fizik`) |
| Ortadan vuruş her mesafede stop, falsolu beyaz uzun kavis (surum-111'e kadar) | `MU_S` 0,035 referansın 1/4'ü, `SPIN_K` 1,7 gerçeğin 2 katı | surum-112: `MU_S` 0,145 + `SPIN_K` 1,0 (kalkık 1,7). Geri çekme zayıf gelirse `SPIN_K` artır, `MU_S`'i tekrar düşürme |

> Siyah ekran, bozuk ekran ya da çalışmayan düğme olursa: **Ayarlar → Hakkında → 📋 Hata raporunu kopyala**, sohbete yapıştır (ya da ekran görüntüsü). Oyunu silmeden önce yapılmalı.

---

## BÖLÜM 6 — Konuşulan kararlar
- **Teknoloji:** Godot zor bulundu → web oyunu + Capacitor + GitHub bulut derleme (ücretli uygulama yapıcılar yerine).
- **Paket adı:** `com.blackballarena.game` (kalıcı; Play Store'a bununla çıkılacak).
- **1'e 1 masası:** ülke masası kalır; oyuncunun seçtiği masa şimdilik 1'e 1'de kullanılmaz (bilinçli karar).
- **Özel Teklif:** %30 indirim (11/31). Yeni mağazada kaldırıldı.
- **Maliyet konuşması (26 Kasım):** Furkan Play Store, sunucu, reklam, global çıkış ve Hetzner maliyetini sordu; günde 50 bin reklam izlenmesinin TL karşılığı konuşuldu. Play Store geliştirici hesabı tek seferlik 25 dolar. Ayrıntılı rakamlar sohbette verildi; kesin bütçe sunucu kararıyla birlikte netleşecek.
- **Sunucu:** **Hetzner** kullanılacak. Firebase'in (giriş vb.) yeri **sonra konuşulacak**. "Panelix" adlı bir proje yok, notlardan kaldırıldı.
- **Hesaplar:** Şimdilik telefonda; Hetzner gelince sunucuya taşınacak. Google/Facebook/Apple/X/Discord girişi sunucuyla gelecek.
- **Diller (3 Aralık):** Furkan'ın listesi 14 dil + Sistem Dili. **Arapça çıkarıldı** (sağdan sola kodu duruyor). Varsayılan: telefonun dili. Bayraklar: 5'i görselden, 9'u aynı kapsül biçiminde çizildi.
- **Sunucusuz e-posta:** Üye Ol yayında doğrulamasız hesap açar; test APK'sında doğrulama penceresi "TEST:" kodla gösterilir. Şifre sıfırlama yayında "sunucu kurulunca" der. Doğrulama kutularındaki gri 1–6 rakamları kaldırıldı (oyuncu kodu 123456 sanmasın). Kullanım Koşulları kutusu boş başlar; "Okudum, Anladım" işaretler. Beni Hatırla varsayılan açık.
- **Ses Ayarları:** Müzik kaydırıcısı kaydediliyor ama oyunda henüz müzik yok.
- **Açılış (3 Aralık):** amblem efekti kaldırıldı, her açılışta yükleme ekranı; girişten sonra da. Yükleme yazısı şimdilik "Sunucuya bağlanılıyor… %N"; ileride "BLACKBALL ARENA yükleniyor" (Furkan: "şimdi değil").
- **Istakalar (3 Aralık):** hepsi silindi, sadece Başlangıç kaldı (önce "MAX'ları bırak" dendi, sonra "sadece Başlangıç" seçildi). Görevlere/ödüllere dokunulmadı. Yeni ıstakaları Furkan kendi aracıyla şablonla üretecek: yatay, kabza solda, sade beyaz uç sağda, düz #1e1e1e zemin, **uzunluk/kalınlık ≈ 20:1** (720×64 değil), ıstaka genişliğin ~%88'i ve dikeyde ortada. İlk gelen camgöbeği kristal ıstaka iptal edildi.
- **10 Top (3 Aralık):** WPA kurallarıyla açıldı; giriş/ödül 2.500/5.000 Claude'un önerisi (Furkan değiştirebilir). Push-out, 3 faul, açılışta 4 top banda kuralları istenmedi.
- **Bant fiziği (3 Aralık, surum-89/90):** geliş açısı = yansıma açısı (ayna) korunur. Furkan "dik 0.78, paralel 0.95" istedi; bu ikisi açıyı bozduğu için ayna seçildi: katsayı dik gelişte 0.78, yatık gelişte 0.95'e kadar. Furkan ayrı katsayı isterse tek satır (`cushBounce`). Çene/cep ağzı ayrı ve yumuşak (0.60–0.85), çenede yan falso yok.
- **Nişan = gerçek hareket (surum-89):** tahmin çizgisi ayrı geometriyle değil, oyunun aynı fizik fonksiyonlarıyla benzetilir (`simTrace`). Top gerçekte duracaksa çizgi nişan yardımı olarak aynı yönde sürer. Başlangıç ıstakasında da 1 yansıma görünür (onay bekleniyor).
- **Top-top / stop atış (surum-90):** sekme 0.95, kütleler eşit. Kayan beyaz tam vuruşta durur; yavaş vuruşta beyaz yuvarlanmaya geçtiği için hedef topun arkasından biraz ilerler (gerçekçi, bilinçli). Kalkık ıstakayla massé ayrı özellik olarak kaldı (yan falso + ıstaka açısı), dokunulmadı.
- **Sabit adım (surum-90):** kare başına 20 alt adım (1/1200 sn); Furkan'ın önerdiği 1/240 sn'den ince, tunneling yok.
- **Nişan (surum-91):** referans video tarzı (hayalet top, hedef çizgisi her temasta, beyaz sekme ≤ 3 çap, falso paneli küçük). Fizik o sürümde değişmedi.
- **Top fiziği (surum-92, Furkan: "8 pool gibi yap"):** referans videodan ölçülen değerler alındı; bant artık hıza bağlı (ayna değil). Sonuç: açışta top girmesi azaldı (gerçekçi). Ayar yerleri: `ROLL_RES`, `MAXV`, `GEXP`, `CB8`.
- **Giriş ekranı (surum-94):** Furkan: "arka plan her zaman sabit kalsın; sadece arka plan veririm, yazıları ve düğmeleri sen yap". Salon görseli sabit, her şey kodla çizilir. **Ülke seçimi** kayıttan/misafirden hemen sonra bir kez (profilde göstermek bekleyen işte).
- **Öncelik (04.12, AŞAMA 8T — başka sohbette):** "Öncelik fizik ve gerçek bilardo hissi; 8 Top bitene kadar yeni masa/ıstaka/görsel eklenmez." İlk sürüm hedefi **8 Top + 3 Bant, online**; sonra 9/10 Top, en son Snooker. Kural/his kararlarını Furkan'ın bilardocu arkadaşı verir. (Oluşturucu Modu ve Sakura Katana bundan sonra Furkan'ın açık isteğiyle yapıldı.)
- **Antrenman / Oluşturucu Modu (surum-96):** ayrı kart görseli olmadığı için "Egzersiz" kartı ANTRENMAN penceresini açar. Referans videodan yalnız akış/yerleşim alındı; logo/yazı/grafik kopyalanmadı, siyah-altın tema. Furkan kart görseli gönderirse takılır.
- **Efsanevi ıstakalar (surum-97):** düşük çözünürlüklü videolardan kare kare sprite yerine yüksek çözünürlüklü görsel + Canvas animasyon (küçük dosya, 60 FPS). Ölçü: 1024×128 şeffaf WebP, kabza solda, uç tam sağ kenarda, şaft dikey ortada. Test APK'da bedava; **yayında nasıl kazanılacağı Furkan'ın kararı** (çip, sandık, turnuva?).
- **8 Top kuralları (05.12, Furkan):** "önceki sürümdeki kurala birebir aynı yap" → 8T-01 (bant faulü) ve 8T-02 (masadan çıkan top faul) iptal, kurallar surum-97 gibi. Yeni kural ancak Furkan/arkadaş açıkça isterse.
- **Cep seçimi (05.12, arkadaşın notu + Furkan'ın videosu):** 8 Top'ta oyuncu cebi kendisi seçer, 1 kez değiştirme hakkı; yapay zekânın cebi ezilmez. 10 Top'a dokunulmadı (otomatik).
- **Nişan çizgileri (05.12, Furkan'ın tarifleri):** güçten bağımsız (100); hedef çizgisi boyu Nişan'a bağlı, sabitler dosya başında `AIM_LEN_MIN 2`, `AIM_LEN_MAX 4` (105; önce 1.2/2.4), `POWER_BONUS_MAX 0.15` (101). Beyaz sapma çizgisi 105'te motorla falsoya göre yapıldı, **108'de Furkan referans videoyu görüp kısa düz çizgiyi seçti**: `DEFLECT_LEN_D 1.5`, `aimTangentLine`; motor yolu `AIM_POST=false` ile kapalı (`aimPost()` test/debug için duruyor, tek satırla geri açılır).
- **Vuruş hissi görevi (05.12, surum-106):** Furkan'ın kararları (soru kartı): **güç eğrisi 2,2 kalsın** (doğrusal değil; doğrusalda %10 güç bile masanın 2/3'üne gidiyordu), **ıstakanın Güç çarpanı kalsın**, **nişan çizgisi kalın kalsın**. Tekerlek 0,02°/px, güç çubuğu sarı→kırmızı + iptal mesajı, debug sadece test APK'da.
- **Referans video ölçümü (05.12, surum-108):** 71 sn'lik maç videosunda beyaz top kare kare izlendi; yuvarlanma, durdurma vuruşu, bant sekmesi bizimkiyle ölçüm hatası içinde aynı → **fizik değiştirilmedi** ("fiziğe dokunma"). Videoda falsolu atış yoktu; kayma sürtünmesi (`MU_S`) iki atışta çelişkili çıktı, değişmedi.
- **İki video kıyası (05.12, surum-109):** Furkan: "1, 2, 4, 5 yap; 3 (delik rengi) lacivert kalsın". Açılış için Furkan "küçük boşluk (ortak seed ya da sabit)" önerdi; ölçümde boşluk dağılmayı kötüleştirdi → **açılış atışına özel küme çözücü** seçildi (rastgelelik yok, çevrimiçi güvenli; "açılıştan sonraki fiziğe dokunma" → `brkOn` sadece `shots===0` atışında). Cebe giriş, çizgili top, ıstaka, halka referans videodaki gibi.
- **İsim kuralı (05.12, kalıcı):** başka oyunun adı kodda/yorumda/testte/notta geçmez, "referans video" denir. Eski notlar ve test dosya adları buna göre değiştirildi (`test_referans_fizik`, `test_nisan_referans`, `test_referans_kiyas`).
- **En yüksek hız (101):** ıstakanın Güç'üne bağlı (×0,85…1,00) → Başlangıç ıstakası eskisinden %15 yavaş. Furkan'ın onayı bekleniyor (fazla zayıf gelirse taban yükseltilir).
- **Dönüşen ıstaka (103):** GIF değil, iki şeffaf form + Canvas maske (wipe) ile 60 FPS. 1. formun büyük görseli gelmedi, videodan büyütüldü.
- **Uygulama simgesi (G-04):** amblemin tamamı (74 dp, arka plan amblemin mavisi #01246e); dairede 9 ve 10 kesilmez. Açılış efektindeki eski amblem kullanılmıyor artık.

---

### 6 Aralık kararları (Furkan, surum-110)
- **Efsanevi ıstakalar** şansa bağlı sandık/kutudan çıkmaz. Sezon ödülü, turnuva birinciliği, uzun başarım görevleriyle kazanılır; mağazadan **AC (= çip; Furkan: "AC yeni çipimiz, Elmas da var, doları kaldırdık")** ile sabit fiyata alınır. Uygulanan eşikler (Claude'un önerisi, Furkan değiştirebilir): sezonu Astra+ bitir · her 10 turnuva şampiyonluğu · 500 galibiyet · 5B 🪙.
- **Başlangıç ıstakası** en yüksek hız %85 kalır; açılışta üçgen tamamen dağılmalı → açılış vuruşu en az %92.
- **10 Top tam WPA:** diziliş (1 önde ayak noktasında, 10 üçüncü sıra ortada, diğerleri rastgele) · açılış geçerli: ≥1 top girer ya da ≥4 top banda; değilse faul → rakip top elde · açılışta 10 girerse geri konur, oyuncu devam · açılışta beyaz girer/masadan çıkarsa faul · **itme atışı** sadece açılıştan hemen sonraki atışta, düğmeyle ilan; en küçük topa/bant zorunluluğu yok, beyaz girerse faul, giren top sayılmaz, 10 geri konur, sonra rakip "Oyna / Pas geç (geri ver)" · normal atış: önce en küçük top, top + cep ilanı (cep elle, dokunarak), temastan sonra top girer ya da banda değer · ilansız/yanlış cep: faul değil, rakip "Oyna / Pas geç" · kural dışı 10 geri konur, diğerleri konmaz · masadan çıkan top faul (10 geri konur) · her faulde rakip top elde · üst üste 3 faul = el kaybı, 2. faulde "Dikkat! 1 faul daha yaparsan eli kaybedersin.", kurala uygun atışta sayaç sıfırlanır · süre dolması faul sayılır (denetçi, WPA) · kazanma: ilan edilen 10 kurala uygun girer (kombinasyon dahil).
- **Derleme:** Furkan önce "109'u deneyene kadar derleme" dedi, 01:40'ta "derle" dedi → surum-110.
- **Fizik düzeltmeleri (Furkan, 6 Aralık 01:11):** tam güç 3,0 masa boyu/sn (güç eğrisi aynı) · köşe ağzı 1,75 çap (orta 2,0 aynı) · bant paralel korunum 0,90 (dik katsayı aynı) · çene teması tek kez işlenmeli (kontrol edildi: zaten tek; "titreme" dar ağızda iki ayrı çeneye gerçek temas, ağız genişleyince azaldı). "Masa sürtünmesi, top boyu, orta cepler, dik bant doğru; dokunma."
- **Referans video 2 (6 Aralık 03:11, "tüm ayarları ekle, başla"):** nişan görünüşü referanstaki gibi; bant sonrası kısa kayma eklendi. Kayma sürtünmesi ve en yüksek hız için referans oyundan **%100 tek atış** ve **takip + geri çekme** videoları bekleniyor; ölçmeden değiştirilmez.
- **Hayalet top:** 110'da yarı saydam top istendi, 111'de "referanstaki gibi" kararıyla içi boş halkaya döndü.

## BÖLÜM 7 — Bundan sonra ne yapacağız

**Durum (6 Aralık 2026, 20:05):** son sürüm **surum-114** (= 113 + denetçi düzeltmesi) (yeni top görünümü TOP113; denemede: toplar referans görsele benziyor mu, numaralar okunuyor mu, ucuz telefonda kasma var mı; beğenilmezse `topGorunum('eski')`). Önceki durum (07:00): **surum-112** (kayma + falso + 120 Hz akıcılık; ayrıntı Bölüm 3). surum-112 denemesinde ek olarak: uzaktan ortadan vuruş takip ediyor mu, geri çekme yeterli mi (özellikle Başlangıç ıstakası), yollar düz mü, hareket akıcı mı?
**Önceki durum (05:00):** son sürüm **surum-111**. Testler 159/159. Bekleyen "not al" yok. Furkan 109, 110, 111'i telefonda henüz denemedi.

> Kural: bu liste **tek sıradır**. Furkan başka bir şey isterse o iş öne alınır; "bekle/not al" derse buraya not olarak eklenir, "başla" denmeden yapılmaz.

**0. Furkan surum-114'ü telefonda dener** (113: yeni toplar; 109–112 yenilikleri de içinde; 112 maddeleri yukarıdaki "Durum" satırında) — kontrol listesi:
- **Nişan (111):** çizgiler ince ve koyu kenarlı mı, ana çizgi hayalet topun ortasına kadar gidiyor mu, halka içi boş ve ince mi? Telefonda çok mu ince/silik? (ayar: `LW` 2,4, kenar `LW+2,8`, halka beyaz 1,8 / koyu 3,8 px)
- **Bant (110/111):** sert atışta top banttan sonra biraz daha yavaşlıyor mu (referanstaki gibi)? Bant boyunca kayan top daha az hız kaybediyor mu (paralel 0,90)?
- **Güç (110):** tam güç daha sert (3,0 masa boyu/sn); aynı yüzde eskisinden ~%21 hızlı. Çok mu sert, kontrol zor mu? Başlangıç ıstakasıyla açılışta üçgen tamamen dağılıyor mu?
- **Köşe cepler (110):** ağız 1,75 çap; toplar köşeye daha kolay giriyor mu, çenede "titreyip ölü çıkma" azaldı mı?
- **Beyaz top (110):** 6 nokta dönüşle birlikte dönüyor mu, falso ve yuvarlanma okunuyor mu, ucuz telefonda kasma var mı?
- **10 Top (110):** cebe dokunmadan vuruş yapılmıyor mu; açılıştan sonraki atışta sol altta "İtme atışı" düğmesi çıkıyor mu; 2. faulde "Dikkat!" uyarısı, 3. faulde kayıp; açılışta top girmez ve 4 top banda değmezse faul.
- **Efsanevi (110):** yayın APK'sında Efsanevi sekmesinde 5B 🪙 fiyat görünüyor mu; Başarımlar'da "Efsanevi yol: 500 galibiyet".
- **109'dan kalanlar:** açılış dağılması (`CL_MIX` 0,6), cebe giriş (1–2 sekme, kenarın altına kayma), çizgili top numaraları (%45), ıstakanın vuruştan hemen sonra kaybolması, sapma çizgisi (108), vuruş hissi ve tekerlek 0,02°/px (106), Çıkış Yap (105), Kızıl Taç ve Sakura akıcılığı, Oluşturucu paleti.

**1a. Yeni masalar (bekliyor)** — **NOT (6 Aralık 19:55) — YENİ MASALAR, Furkan "başlama, daha atacağım" dedi → "başla" denmeden yapılmaz.** Karar: **mevcut bütün masalar silinecek**, yerine Furkan'ın gönderdiği masalar eklenecek. Gelen 2 masa (ikisi de 2400×1319, şablon ölçüsünde): `docs/bekleyen_gorseller/masalar_06aralik/masa1_bordo_altin.webp` (bordo çuha, altın süslü ray, kırmızı taşlar) ve `masa2_mavi_gumus.webp` (mavi çuha, gümüş/mor ışıklı ray, mavi taşlar). Furkan daha fazla masa gönderecek; hepsi gelince "başla" ile: görseller `a/` içine, delik/bant fizik çizgilerine hizalanır (BANT_DEBUG ile kontrol), her biri ayrı tema, Masalar ekranında isimleriyle; silinen masaları kullanan yerler (oda/ülke masası, mağaza, sandık ödülleri, kayıttaki seçili masa) yeni masalara bağlanır.
  - **Delik ölçümü (19:58, Furkan: "delikler surum-113 gibi olacak"):** şablona göre (çuha alanı hizalanınca) iki masada da delikler BÜYÜK — bordo-altın ≈ %35–40 (köşe çapı ≈180 px, orta ≈138 px), mavi-gümüş ≈ %25–30 (köşe ≈164, orta ≈126). Olması gereken (2400×1319'da): köşe deliği çapı **132 px**, orta **102 px**; yerleri şablondaki gibi. Fizik değişmeyecek; Furkan'a söylendi, görselleri düzeltip gönderebilir.

**1. ✅ Referans videoyla fizik (surum-112'de yapıldı: `MU_S` 0,145, `SPIN_K` 1,0, 120 Hz akıcılık).** Sıradaki: **masa görseli** (şablon `docs/bekleyen_gorseller/masa_sablon_2400x1319.png`). Geri çekme zayıf gelirse `SPIN_K` artırılır, `MU_S`'e dokunulmaz. Aşağıdaki maddeler eski plan (kayıt):
- **Boş masada %100 güçle tek atış** (mümkünse ıstakanın Güç değeri görünsün) → en yüksek hız (`MAXV`, şu an 3,0 masa boyu/sn) ve kayma→yuvarlanma geçişi ölçülür.
- **Bir topa takip, bir topa geri çekme atışı** → kayma sürtünmesi (`MU_S` 0,035) ve falso gücü (`SPIN_K` 1,7) ölçülür.
- Ölçüm araçları: `/home/claude/vid/tools/track.py` (beyaz top izleme, çuha kutusu içinde), `ana.py`/`det.py` (hız profili). Yeni sohbette yoksa yeniden yazılır: OpenCV ile beyaz top (V>190, S<70, açma 7×7), 0,05 sn adımla hız; ölçek = köşe cep merkezleri arası mesafe (bizde 784 birim) ya da top çapı.
- Dikkat: tek atıştan sonuç çıkarma (111'de `MU_S` yanlış tahmini geri alındı). Değişince `test_fizik`, `test_fizik2`, `test_falso_cizgi`, `test_referans_fizik`, `test_referans_kiyas`, `test_vurus_hissi` gözden geçirilir.
- Referansta ölçülemeyen: ince ayar tekerleği hassasiyeti (dokunuş görünmüyor).

**2. Furkan'ın kararları (cevap gelince uygulanır)**
- Efsanevi eşikleri uygun mu? (sezon Astra+, 10 turnuva şampiyonluğu, 500 galibiyet, 5B 🪙) · Başka animasyonlu/dönüşen ıstaka var mı?
- **NOT (6 Aralık 05:05) — Dolar/Nakit tamamen kaldırılacak; Furkan "not al, başlama" dedi. "Başla" denmeden yapılmaz.** Furkan'ın kararları:
  - Dolarla alınanlar → **Elmas** (Sürpriz Kutuları `buyBox`/V6 `sandik` sekmesi, Özel Teklif `OFFER_PRICE`/`buyOffer`, Altın Atış `lsGo`, Kazı Kart `scGo`, Hediyeler `GIFTS` `c:{cash}`).
  - Dolar veren ödüller → **AC ve Elmas** (seviye atlama, unvan `titleReward`, günlük 7. gün, turnuva `TOUR.cash`, görevler `win4`/`pot25`, çark `WHEEL`, Gizemli Kart, başarımlar `tiers`). AC/Elmas oranı başlarken Furkan'a sorulur.
  - Mağazadaki **Dolar sekmesi** (`TL_DOL`, `sh_dolar` görseli): **Furkan yerine koyacağını kendisi ekleyecek** (görsel/karar o getirecek).
  - Başlarken bakılacak diğer yerler: üst çubuklarda nakit sayısı ve "Dolar al" düğmeleri (Mağaza `SU.cash`, Masalar `TU.cash`, Efsane Sandıklar `F.cash`, eski menü `#cash`, Istakalar `cash2`, eski mağaza `cash3`) — görsellerde gömülü banknot simgesi var, temizlenmesi gerekir; `save.cash` eski bakiyesi ne olacak (sorulacak); 💵 → resim çeviricisi (`CASH_IMG`); test parası `save.cash+=10e9`; testlerde `cash` geçenler.
- 8 Top için yeni kural isteği (8T-04 açılış kuralları: 4 top banda, açılışta beyaz/8 girerse — arkadaşın kararı)? Yoksa kurallar aynen kalır.
- Çene sekmesi: sert çene çarpmasında hız kaybı (`JAW_E` 0,6) azaltılsın mı? (110'da dokunulmadı; iki çeneye vurup çıkan atış %9.)
- 8 Top'un "Tüm Toplar Cep Seç" dışındaki odalarında da cep elle mi olsun? (şimdi sadece o odalar + 10 Top)

**3. Kızıl Taç — 1. formun büyük görseli** (Furkan gönderince)
- Şu an 1. form videodaki 640 px kareden büyütüldü. Büyük görsel gelince `docs/araclar/istaka_seffaf_hizala.py` ile aynı hizaya (kabza 8 px, uç sağ kenar, şaft ortada, 2048×256) getirilir, `a/f465e7439359.webp` yerine yeni dosya, `CUE_IMG_SRC.kizil1` güncellenir; `test_kizil_tac` hizayı kontrol eder.
- Yeni dönüşen ıstakalar aynı yolla: iki form + `EFS_CUES`'e `sfx:'donusum'`, `img`, `img2` (DONUSUM bloğu hepsine çalışır).

**4. Yükleme ekranı görseli** — yükleme ekranındaki snooker masası yerine 8 toplu görsel (Furkan gönderecek); gelince `a/` içine, `A.yk8` değişir.

**5. Istaka ekranı ve ödül bağlantıları**
- Sandık/kutu/ülke rozeti/turnuva ödülleri hâlâ silinmiş eski ıstakaları gösterebilir → yeni ıstakalara bağlanmalı.
- Boş sekmeler (Zafer, Sürpriz, Ülke) doldurulur ya da kaldırılır (Furkan'a sorulacak).
- Istakalara `nisan`/`guc` açıkça yazılabilir (şimdi statüden hesaplanıyor; ekranda "Hedef Alma/Güç" çubukları 13 üzerinden).

**6. 10 Top masa görseli** (Furkan gönderecek) — `a/` içine, cepler fizik ceplerine hizalanır, `TEN10_ROOM`'a bağlanır; Masalar ekranına da eklensin mi sorulacak.

**7. F-01 · Özel falso arayüzü** (Furkan görsel gönderebilir) — işlevler aynen (`spinX/spinY/cueElev`, hazır vuruşlar, Sıfırla); tasarım görselden.

**8. Ana ekrandan düşenlerin yeri** — Görevler, Başarılar, Günlük Sandık, Özel Teklif, Sezon süresi, büyük OYNA yeni menüde yok (kod duruyor). Ligler ve Sıralama aynı yeri açıyor → Sıralama'ya ayrı ekran.

**9. Pencere animasyonları diğer ekranlara** (surum-93 önerisi, onay bekliyor) — mağaza, ayarlar, maç sonu, ödül pencereleri.

**10. AŞAMA 8T devamı — sadece açık istekle** (ayrıntı `GOREV_HARITASI.md` → AŞAMA 8T)
- 8T-01/02 yapıldı ve geri alındı (⛔). 8T-03 durum testleri eski kurala göre duruyor.
- Kalanlar: 8T-04 açılış kuralları (arkadaş) · 8T-05 gerçek masada 10 referans vuruş → test · 8T-06 yan falsonun hedef topu itmesi (throw) · 8T-07 squirt (gerçekçilik mi kolaylık mı) · 8T-08 bant teması (3 Bant öncesi şart) · 8T-09 gerçek kayıt sesleri · 8T-10 botların falso kullanması.

**11. Fizik ve kod artıkları**
- **Ayar düğmeleri (surum-105…109, Furkan isterse):** açılış dağılması `CL_MIX` (0,6), `CL_EPS` (0,05), `CL_IT` (12); cebe giriş `SINK_FAST` (0,33 birim/ms), `SINK_MAX` (1400 ms), `sinkStep` eğim/sekme/250 ms açılma; sapma çizgisi `DEFLECT_LEN_D` (1,5 çap), falsoya göre motor yolu `AIM_POST` (false); tekerlek `FINE_K` (0,02°/px); top dokusu numara dairesi `DR` (.893).
- **Yeni artıklar:** `SINK_MS` (kullanılmıyor), `postTrace`/`aimSim`/`aimPost` (çizilmiyor, `test_falso_cizgi` motor doğruluğunu koruyor), `DBG106` debug betiği (sadece test APK).
- Ayar sayıları: `MU_S`, `SPIN_K`, `GEXP`/`P0`/`MAXV`, `CB8` (bant), `JAW_E`/`JAW_T`, `BALL_E`, `ROLL_RES`/`STOP_V`, kavis (`strikeState`), nişan sabitleri (`AIM_*`, `AIM_REF_PW`, `AIM_FULL`). Değişince `test_fizik`, `test_fizik2`, `test_bant`, `test_referans_fizik`, `test_nisan_*` gözden geçirilir. Kontrol aracı: `BANT_DEBUG=true`.
- Kullanılmayan eski sabitler: `AIM_TGT_MAX/MIN`, `AIM_CUE_LEN`, `DEFLECT_SCALE`/`deflectL` ve `predictCue` (surum-105'ten beri çizilmiyor; testlerde duruyor), `aimMax` (sadece 10 Top otomatik cep izinde) — temizlenebilir.
- `tests/conftest.py` RUN_SHOT hâlâ `physStep(.1)×10` → `stepFrame()`'e geçirilmeli. Testlerde numpy kullanılmaz (CI'da yok).

**12. Snooker ve 3 Bant** — ilk sürüm hedefinde **3 Bant** var (8T-08 bant teması önce). Snooker en sona.

**13. ✅ 10 Top resmi kurallar** — itme atışı, 3 faul, açılışta 4 top banda: surum-110'da yapıldı.

**14. Giriş tarafında kalanlar** — yükleme yazısı "BLACKBALL ARENA yükleniyor" ("şimdi değil"); gerçek Kullanım Koşulları/Gizlilik metni (Play Store öncesi); sunucu (Hetzner) gelince e-posta doğrulama, şifre sıfırlama, sosyal girişler.

**15. K-00 · Profesyonellik denetimi ve K görevleri** — referans video ile ekran ekran karşılaştırma; eski mor ekranlar (ödül penceresi, Günlük Hazine, Çark, Gizemli Kartlar, Görevler, Başarımlar, Gelen Kutusu, Altın Atış, Hediyeler, Profil) yeni tasarıma; VIP ve tebeşir gerçek etki; 780×360'ta Gizemli Kartlar düğmeleri.

**16. Teknik sıra (Aşama 1)** — 1-10 bütçe kontrolleri (bellek, APK boyutu, açılış süresi) · 1-04 bütün metinler 14 dile · 1-05 CSS ayrı dosya · eski ekranlarda `inset` temizliği (WebView < 87).

**17. Büyük aşamalar** (ayrıntı `YOL_HARITASI.md`) — 2. Giriş ve bulut kayıt (Hetzner) · 3. Ekonomi sunucuda · 4. Online 1'e 1 (fizik sonucu tek kaynaktan) · 5. Gelir (AdMob + Google Play ödeme) · 6. Play Store hazırlığı · 7. Kapalı test (12 kişi, 14 gün) · 8. Türkiye'de yumuşak çıkış · 9. Global (8/9/10 Top, Snooker, 3 Bant online — referans videodan farkımız).

### Referans video kıyası 2 (6 Aralık gece, Furkan'ın 2 videosu: referans oyun + bizim surum-109 Oluşturucu) — Furkan "başla" → surum-111
- Ölçek: top/masa oranı aynı (top ≈ köşe cepleri arası mesafenin %3'ü). Video zamanı doğru (bildirim 3,3 sn ölçüldü).
- Yuvarlanma yavaşlaması: referans ≈1,0–1,35 çap/sn², bizim 1,43 → yakın.
- **Kayma → yuvarlanma:** ilk tahmin (referansta ≈22 çap/sn²) tek atıştan ve gürültülüydü; denenince (MU_S 0,14) stop/geri çekme atışları tamamen değişti, temiz referans atışlarında çarpışma sonrası kayma ≈4–6 çap/sn² (bizim 5,4) çıktı → **MU_S değiştirilmedi**. Kesin ayar için falsolu atış videosu gerekli.
- **Bant sonrası:** referansta banttan sonra kısa kayma ile ek ~%15 hız kaybı (dönüş tam ters dönmüyor); bizde `cushBounce8` dönüşü de yansıtıyor → ek kayıp yok. Sert dik çarpmada referans ≈0,62, bizde anlık ≈0,85 (kesin değil, doğrulanmalı).
- Tam güç: referansta görülen en hızlı ≈105–115 çap/sn; bizde 110'da 97 çap/sn (Başlangıç ×0,85). Istaka bilinmediği için kesin değil.
- **Nişan görünüşü:** referansta çizgiler ince beyaz + iki yanında koyu kenar; ana çizgi hayalet topun MERKEZİNE kadar gider; hayalet halka ince, iki yanı koyu kenarlı, içi boş. Bizde çizgiler kenarsız ve kalın, ana çizgi halkanın kenarında biter, 110'da halkanın içinde yarı saydam top var.
- Görsel tasarım (ıstaka, güç çubuğu, tekerlek) bizim temamızda kalır (kural 13).
- Kesin ayar için istenen: boş masada %100 tek atış videosu ve falsolu (takip/geri çekme) atış videosu.

### Referans video kıyası 3 (6 Aralık 05:15, Furkan'ın 2 uzun videosu, ikisi de MAX ıstaka: referans oyun 3:21 / bizim surum-111 Oluşturucu 3:24) — SADECE İNCELEME, "başla" bekleniyor
- Furkan: "referansta toplar sade, net, tahmin edilebilir; dönüşü ve gerektiği yerde durmayı bilir; bizimki öyle değil."
- Ölçüm: OpenCV ile beyaz top izlendi (referans 22, biz 24 atış). Referans kaydı temiz 60 Hz; bizim kayıtta kareler düzensiz (bkz. son madde), bu yüzden bizim değerler koddan + videodaki temiz atışlardan. Araçlar: `docs/araclar/video/` (track → link → segs → twophase).
- **Aynı olanlar:** en yüksek hız (referans açılış ≈100 çap/sn, bizde 96) · yuvarlanma yavaşlaması (referans 1,1–1,5, biz 1,43 çap/sn²) → top yuvarlanmaya geçtikten sonra iki oyunda aynı yerde durur.
- **ASIL FARK — kayma sürtünmesi:** referansta vuruştan, top-top çarpışmasından ve banttan sonra top 0,15–0,4 sn çok sert yavaşlar (≈18–27 çap/sn², 16 parçanın 13'ünde aynı), sonra düz yuvarlanır. Örnek ortadan vuruş: 33 → 22 çap/sn 0,4 sn'de (kayıp ≈1/3 = gerçek fizikteki 2/7'ye yakın), sonra sabit. Bizde `MU_S` 0,035 ≈ 5,4 çap/sn² (videoda da 5,6–6,6 ölçüldü) → kayma 4–5 kat uzun: 33 çap/sn ortadan vuruş ~1,7 sn / ~50 çap (bütün masa) kayar.
- Sonuçları: (1) bizde ortadan vuruş masanın her yerinde "stop" olur (temasta beyaz ölür; videoda 48,8 sn ve 170,3 sn), referansta birkaç çaptan sonra top yuvarlanır ve doğal takip eder · (2) bizde falso (geri çekme/takip) çok uzun sürer, çarpışma ve banttan sonra beyaz **kavis çizer** (videoda 95, 159, 183 sn; 40–75°'lik kavisler), referansta yollar düz (kavis ≤ ~10°) · (3) bant sonrası `RAIL_SPIN` (111) + düşük `MU_S` bant çıkışında kavis yapıyor.
- Önerilen (başla denince): `MU_S` 0,035 → ≈0,15 (≈23 çap/sn², referans aralığının ortası); sonra referansla yan yana: stop/takip/geri çekme ve en yüksek falso gücü (`SPIN_K`) ayarı; `RAIL_SPIN` gözden geçirilir; nişan benzetimi aynı motoru kullandığı için çizgiler kendiliğinden uyar. 111'deki 0,14 denemesi "stop/geri çekme tamamen değişti" diye geri alınmıştı — bu videolar referansın tam da öyle davrandığını gösteriyor (ortadan vuruş uzaktan stop olmaz). Etkilenen testler: `test_fizik`, `test_fizik2`, `test_falso_cizgi`, `test_referans_fizik`, `test_referans_kiyas`, `test_vurus_hissi`, `test_nisan_*`.
- **Akıcılık (06:10 ek inceleme, sebep bulundu):** referansta top 16,7 ms'de bir düzenli ilerliyor (%97,5). Bizde kareler %66 16,7 ms, %20 8 ms, %10 25 ms aralıkla; top her güncellemede **aynı yolu** alıyor (8 ms'de de 25 ms'de de oran 1,00) → fizik düzgün, düzensiz olan **zamanlama**. Sebep: Furkan'ın telefonu 120 Hz (kayıt ~119 kare/sn), `loop` her rAF'ta `acc+=dt`, `acc≥STEP` (16,7 ms) olunca 1 adım → 8,3 ms'lik rAF titreşimiyle adım bazen 1, bazen 2, bazen 3 karede bir düşüyor = gözle hafif takılma. Çözüm önerisi (başla denince): fizik sabit adım kalsın (çevrimiçi aynılık için), **çizimde iki fizik durumu arasında ara konum** (`acc/STEP` ile interpolasyon) ya da 120 Hz'de yarım adım. Nişan/test etkilenmez.
- **Köşe cepler (06:10 ek inceleme):** bizim fizik geometrimiz (bant yüzü, 1,75 çap ağız, çene burunları, 45° çene, düşme çemberi r 24,7 / merkez (−12,−12)) referans görüntünün üstüne aynı ölçekte (top çapına göre) çizildi → **delik boyu, delik yeri, çene açısı ve burunlar referansla üst üste oturuyor** (fark ≲0,05 çap, video çözünürlüğü sınırında). Bizim masa resmi (Buz Kristal) de kendi fiziğimize oturuyor (BANT_DEBUG ile 2400×1080'de doğrulandı). Fark **görünüşte**: bizim delik etrafında parlak gümüş/mavi halka var ve çene uçları halkaya kıvrılıyor → ağız ve delik daha dar/küçük görünüyor; referansta delik koyu kırmızı-siyah derinlikli, çeneler düz 45° kesik, metal köşe kapağı deliğin dışında. Karşılaştırma görüntüsü Furkan'a gönderildi (`kose_karsilastirma.png`, Claude'un çalışma klasöründe).

### Tamamlanan görsel/video işleri (kayıt)
- **G-05** yeni ana ekran ✅ surum-79/80 · **G-06** kart kenarları ✅ surum-81 · **G-07** kayarken tam renk ✅ surum-82.
- **V-1/V-2/V-3** referans videolar (kavis, massé, güçlü geri) ✅ surum-84 — kareler `docs/bekleyen_gorseller/video1-3/`.
- **Giriş paketi** (giriş + 12 pencere + yükleme ekranı, 14 görsel) ✅ surum-85 · **G-04** uygulama simgesi ✅ surum-85 · **Açılış yükleme ekranı** ✅ surum-87.

### Furkan'dan beklenen cevaplar
- **surum-112 telefon denemesi** (Bölüm 7 → 0 kontrol listesi + 112 maddeleri; 105–111 dahil).
- **Masa görseli** (şablona göre: `docs/bekleyen_gorseller/masa_sablon_2400x1319.png`).
- **Referans oyundan 2 video:** boş masada %100 tek atış · takip + geri çekme atışı (Bölüm 7 → 1).
- **Dolar/Nakit kaldırma:** kararlar alındı (Bölüm 7 → 2), Furkan'ın "başla"sı ve Dolar sekmesinin yerine koyacağı şey bekleniyor.
- **Kızıl Taç 1. formun büyük görseli.**
- Efsanevi eşikleri uygun mu (Astra, 10 şampiyonluk, 500 galibiyet, 5B 🪙)? · Başka animasyonlu/dönüşen ıstaka var mı?
- 8 Top için yeni kural isteği (8T-04 vb., arkadaşla) · 8T-05 referans vuruş videoları · 8T-09 gerçek ses kayıtları.
- Yükleme ekranı için **8 toplu görsel** · Antrenman kart görseli (isteğe bağlı) · pencere animasyonları diğer ekranlara yayılsın mı?
- **10 Top masa görseli** · F-01 falso arayüzü görseli · Görevler/Başarılar/Günlük Sandık'ın yeri · masalar satılık mı · iki APK yan yana mı · eski mor ekranlar için görsel · Firebase kullanılacak mı · boş ıstaka sekmeleri ne olsun.

### Denetçinin eksikler listesi (surum-77 taraması)
- **Sadece "yakında" mesajı veren düğmeler:** VIP, Arkadaşlar, Google/Apple/Facebook/X/Discord girişi, e-posta gönderimi (yayında), Lig'deki Arkadaş/Ülke/Dünya sekmeleri, Hesap bağla, yayında TL paketleri. → Sunucu (Hetzner) ve ödeme gelince çalışacak.
- **Aynı yere giden düğmeler:** (yeni ana ekranda) Ligler ve Sıralama.
- **Adıyla tam uyuşmayan hedefler:** Arkadaşlar → eski "Özel Oyun" ekranı (2 kişilik, 9 Top, kılavuzsuz).
- **Eski mor tasarımda kalan ekranlar** (yeni mavi/3B görsellerle uyumsuz): ödül penceresi (showLoot), Günlük Hazine, Çark, Gizemli Kartlar, Görevler, Başarımlar, Gelen Kutusu, Altın Atış, Hediyeler paneli, Profil. Eski mağaza G-03 ile kapandı.
- **Etkisiz ödüller:** VIP ve tebeşir sadece kayda yazılıyor.
- **Dil:** sadece giriş ekranları 14 dile çevrili (1-04 ile çözülecek).
- **Hesaplar** ayrı kayıt değil (aynı telefonda iki hesap aynı ilerlemeyi görür).
- **Eski WebView riski:** eski ekranlarda (.screen dahil ~45 yer) hâlâ `inset` kullanılıyor; Android WebView < 87'de bozulabilir.
- **780×360 ekranda** Gizemli Kartlar düğmeleri kenara yapışık.

### Denetçi alt ajan
- surum-77 denetimini, 27 Kasım'da G-01/G-02/G-03 hazırlık taramasını ve onaylarını yaptı. O ajan önceki sohbette kaldı; yeni sohbette yeniden başlatılır.
- surum-79…84 (2–3 Aralık) token tasarrufu için denetçisiz yapıldı; kontrol gerçek dokunuş testleri, fizik ölçüm testleri (`test_fizik`) ve ekran görüntüleriyle.
- **surum-85** (giriş paketi): denetçi 2 tur — Dil↔Ses geri döngüsü ve Doğrula penceresinin sıfırlanması buldu, düzeltildi, ONAY. **surum-87** küçük iş, denetçisiz (testler + ekran görüntüsü). **surum-88** (10 Top): denetçi 2 tur — eski test, dokunarak seçimin nişanı bozması, mesaj hatası buldu, düzeltildi, ONAY. Her iş bitince denetçi kapatılır ve Furkan'a söylenir.
- **surum-89** (bant yansıma): denetçi 2 tur — nişan önbelleğinde eski oyunun top nesnesi ve bant şeridinde başlayan çizgi buldu, düzeltildi, ONAY. **surum-90** (profesyonel fizik): denetçi 3000 rastgele atışla denedi (hız artışı, NaN, kaçan/takılan top 0), ONAY; notu üzerine çenede yan dönüş de azaltıldı.
- **surum-91** küçük iş, denetçisiz. **surum-92**: denetçi — bot bant vuruşu ayna geometrisinde kalmış (%1 → %21 düzeltildi). **surum-93/94**: denetçi 2 ajan (kod + görsel) — takılı karartma, ses simgesi, kayıt sonrası ülke atlanması, ülke okları vb. düzeltildi. **surum-96**: 1 ajan, 6 bulgu (ikinci parmak, tutma alanı, büyüteç konumu, takılı sürükleme, geri yüklemede falso, ✕ onayı) düzeltildi. **surum-97**: 1 ajan, 4 bulgu (ad kısalması, Kullanılıyor çerçevesi, güç çubuğunda donan efekt, tuval durumu sızıntısı) düzeltildi.
- **surum-98…104** (5 Aralık): her sürümde 1 denetçi — 98: açılışta 8'in beyaz üstüne konması; profilden ülke penceresinde mod kaybı, ✕'te 30 gün kilidi · 99: cebe yanlışlıkla dokunma alanı · 100: ONAY · 101: sıfır boylu çizgi noktası, 10 Top otomatik cep, yapay zekâ hız sınırı · 102: banda yapışık beyazda geri çizgi, cebe giden çizgide halka, kavisli yol önbelleği, `:has` tek kural · 103: favori sıralaması, geri dönüşte parıltı sıçraması, ipucu metni. Hepsi düzeltildi.
- **surum-105…109** (5 Aralık akşam): 105 denetçi ONAY (kalkık ıstaka önbelleğine falso katsayısı eklendi) · 106 denetçi 2 hata (debug mesafesinde cep çekimi, debug anahtarı İptal'i atlıyordu) düzeltildi · 107/108 küçük iş, denetçisiz · 109 denetçi çalışırken durduruldu (rapor yok, Bölüm 7 → 1).
- **surum-110** (6 Aralık gece): 109 denetçisi yeniden çalıştı (19/19, 4 bulgu → düzeltildi) · 110 denetçisi ONAY + 4 küçük bulgu (Altın Atış açılış gücü, masadan çıkan top "top sokma" sayılmaz, başarım yazısı, 10 Top süre dolması faul) düzeltildi. **surum-111** küçük iş, denetçisiz (testler + referansla yan yana görüntü).
- K-00 ve büyük işlerde denetçi yeniden çalıştırılır. Token tasarrufu: denetçiden kısa rapor istenir (en fazla ~15 satır, sadece somut hata + satır + tek satır çözüm).

### Büyük plan (ayrıntı `docs/YOL_HARITASI.md`)
- **0.** Kararlar (çoğu verildi) · **G.** Görsel paketi · **K.** Kalite ve profesyonellik
- **1.** Temeli sağlamlaştırma (testler ✅, modüller, deterministik fizik)
- **2.** Giriş ve bulut kayıt (Hetzner; Firebase sonra konuşulacak)
- **3.** Sunucuda ekonomi · **4.** Online 1'e 1 · **5.** Gelir (AdMob, Google Play ödeme)
- **6.** Play Store hazırlığı · **7.** Kapalı test (12 kişi, 14 gün) · **8.** Türkiye'de yumuşak çıkış · **9.** Büyüme / global

### Her sürümde izlenen yol
1. `git pull`; istenen iş yapılır (başka ayar bozulmaz).
2. Testler: değişen kısmın testleri ve tam takım (156 test, ~13 dk) yerelde, sonra CI'da; düğmeler gerçek dokunuşla; görünüş değiştiyse tek ekran görüntüsüyle kontrol. Denetçi onayı.
3. Commit → push → CI → `surum-N` (N = CI çalıştırma sayısı; belge commit'lerinde `[skip ci]`, görünüş değiştiyse `[görünüş]`).
4. Furkan'a: indirme bağlantısı (test + yayın APK), kısa değişiklik listesi.
5. `PROJE_NOTLARI.md`, `YOL_HARITASI.md` ve `GOREV_HARITASI.md` güncellenir.
