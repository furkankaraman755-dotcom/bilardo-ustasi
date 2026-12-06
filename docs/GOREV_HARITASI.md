# Blackball Arena — Görev Haritası

Bu harita, oyunu geliştirmek için **Claude'un kendi görüşüyle** hazırladığı adım adım görev listesidir.
`YOL_HARITASI.md` büyük resmi (fazları) anlatır; bu defter ise **her oturumda yapılacak somut görevleri** tutar.

Hazırlanma: 25 Kasım 2026 · Başlangıç: **surum-72**

---

## Nasıl kullanılır
- **Sırayla gidilir.** Bir görev, "bağımlı" olduğu görevler bitmeden başlamaz.
- **Bir oturum = bir görev** (küçükse iki görev). Kota bitse bile yarım iş kalmaz.
- **Her görev şöyle biter:** test → sürüm (`surum-N`) → bu defterde ✅ → `PROJE_NOTLARI.md` güncellenir.
- **Yeni bir hata çıkarsa** "H" görevi olarak *Bilinen hatalar* listesine eklenir ve sıradaki görevden **önce** yapılır.
- **Boyut:** **K** = küçük (1 oturum) · **O** = orta (2–3 oturum) · **B** = büyük (4+ oturum)
- **Durum:** ⬜ başlamadı · 🟡 sürüyor · ✅ bitti · ⏸ beklemede

### Claude'un sıralama görüşü
Furkan 25 Kasım'da "önce yeni görseller" demişti. Benim görüşüm farklı: **önce hatalar ve temel**, sonra sunucu ve online, **görsel entegrasyonu en sonda (Aşama 9).**

Sebebi: görsel eklemek kolay ve her zaman yapılabilir. Ama temel sağlam olmadan eklenen her şey ileride yeniden elden geçmek zorunda kalır.

Önerim: Furkan görselleri şimdiden hazırlar (P-2); görseller hazır beklesin, Aşama 9'da tek seferde eklensin. Son karar Furkan'ın; isterse bu sırayı değiştiririz.

---

## Genel bakış

| Aşama | Konu | Görev sayısı | Durum |
|---|---|---|---|
| H | Bilinen hatalar | 9 | 🟡 (H-01–05, 08, 09 ✅; 07 Furkan'ın telefonda denemesini bekliyor, 06 sunucuyla) |
| 0 | Güvenlik ağı (kayıt, hata raporu) | 4 | ✅ |
| 1 | Kod ve test temeli | 10 | 🟡 (1-01, 1-02, 1-03 ✅) |
| 2 | Oyun kuralları ve fizik doğruluğu | 4 | ⬜ |
| 3 | Firebase: hesap ve bulut kayıt | 6 | ⬜ |
| 4 | Sunucuda ekonomi | 8 | ⬜ |
| 5 | Online 1'e 1 | 8 | ⬜ |
| 6 | Gelir | 4 | ⬜ |
| 7 | Yayın hazırlığı | 7 | ⬜ |
| 8 | Kapalı test ve çıkış | 6 | ⬜ |
| 9 | Büyüme ve içerik | 8 | ⬜ |
| K | Kalite ve profesyonellik (referans video çıtası) | denetimden sonra belli olacak | ⏸ Furkan "başla" diyecek |
| P | Furkan'ın paralel görevleri | 8 | ⬜ |

Kabaca toplam: **60–75 oturum.** Düzenli çalışmayla çıkışa 3–4 ay.

---

## AŞAMA H — Bilinen hatalar ve riskler (kod incelemesinden)

**H-01 · Kayıt bozulursa her şey silinir** · K · ✅
- Sorun: Kayıt okunamazsa oyun sessizce sıfırdan başlıyor ve eski kaydın üstüne yazıyor.
- Yapılacak: Kayıt iki ayrı yuvada tutulur. Doğrulanır, bozuksa yedekten dönülür.
- Bitti: Bozuk kayıt testi → oyun yedekten açılıyor, hiçbir şey kaybolmuyor.
- ✅ surum-74: iki yuva (ana + bir adım geride yedek), doğrulama, bozuk ham veri `_bozuk` altında saklanır, "Kayıt kurtarıldı" notu.

**H-02 · Telefon hafızası dolarsa kayıt sessizce başarısız oluyor** · K · ✅
- Sorun: Kaydetme hatası yutuluyor.
- Yapılacak: Kaydetme hatası yakalanır, eski/gereksiz veri temizlenir, gerekirse oyuncuya uyarı gösterilir.
- ✅ surum-74: kota hatasında gereksizler silinir, listeler kısaltılır, tekrar denenir; olmazsa oyuncuya bir kez uyarı. NaN gibi bozuk değerler onarılıp kayda devam edilir.

**H-03 · Listelerin üst sınırı tutarsız** · K · ✅
- Sorun: Gelen kutusu, lig geçmişi ve maç kimlikleri bazı yerlerde sınırsız büyüyor.
- Yapılacak: Hepsine tek bir üst sınır kuralı.
- ✅ surum-74: `BBA_LIM` tek yerde; `bbaTrim()` her kayıttan önce uygulanır (gelen kutusu 20 + alınmamış ödüller ≤100, lig geçmişi 24, maç kimlikleri 80, ödenen dönemler 40, hata kaydı 50, iz 60).

**H-04 · Siyah ekran / dev ekranın kesin sebebi bilinmiyor** · O · ✅
- Yapılacak:
  - Açılış adımlarının süresini ve sırasını kaydeden bir "açılış izi" eklenir.
  - Cihaz bilgisi (model, Android, WebView sürümü, bellek) kaydedilir.
  - Bir sonraki olayda sebep kesin görülür.
- Bağımlı: 0-02
- ✅ surum-74: açılış izi (bu ve önceki açılış), 3. ve 10. saniyede ekran durumu, cihaz bilgisi raporda. Sebep bir sonraki olayda rapordan görülecek.

**H-05 · Test modu açık** · K · ✅
- Sorun: `TEST_UNLOCK=true` ve 10B test parası açık.
- Yapılacak: Şimdilik dokunulmaz (test için gerekli). 1-03 ile tek bayrağa bağlanır ve yayında kapanır.
- ✅ surum-75: test modu tek bayrağa (`BBA_DEV`) bağlandı; yayın APK'sında test parası, kilit açmalar ve 5 dokunuş kısayolu yok.

**H-06 · Telefon saatiyle oynanabilen ödüller** · — · ⏸
- Sorun: 46 yerde telefon saati kullanılıyor; saat ileri alınarak günlük ödül, çark vb. alınabilir.
- Yapılacak: Kalıcı çözüm sunucu saati (Aşama 4).

**H-07 · Cihazda hiç denenmemiş özellikler** · K · ⬜
- Konu: Android geri tuşu, kutu açılış videoları (otomatik oynatma), yeni paket adıyla kurulum.
- Yapılacak: Furkan'ın telefonunda kontrol listesiyle denenir (P-1). Sorun çıkarsa düzeltilir.

**H-08 · Liderlik ekranı bellek tutuyor** · K · ✅
- Sorun: Liderlik ekranından çıkınca yaklaşık 4 MB çizim alanı boşaltılmıyor.
- Yapılacak: Ekrandan çıkınca bu alanlar boşaltılır.
- ✅ surum-74: liderlikten çıkınca efekt çizim alanı 1 px'e iniyor.

**H-09 · Hata avı (surum-73)** · O · ✅
- Furkan'ın isteğiyle kod baştan tarandı, 22 hata düzeltildi (liste: `PROJE_NOTLARI.md` → surum-73). Bir denetçi alt ajan her düzeltmeyi ayrıca test edip onayladı.
- H-03'e katkı: gelen kutusu artık alınmamış ödülleri silmiyor (son 20 mesaj + ödüllüler, en fazla 100).
- Test betikleri şimdilik oturum çalışma alanında. Depoya taşınması 1-01 (testler depoya) görevinde yapılacak.

---

## AŞAMA 0 — Güvenlik ağı
Amaç: Oyuncu verisini korumak; hataları uzaktan görebilmek.

**0-01 · Çift yuvalı, doğrulamalı kayıt** · K · ✅
- = H-01 + H-02.
- Bitti: Bozuk kayıt, dolu hafıza ve yarım yazma testleri geçiyor.
- ✅ = H-01 + H-02. Testler `tests/test_kayit.py`.

**0-02 · Hata raporu ekranı** · K · ✅
- Ayarlar → Hakkında → "Hata raporunu kopyala/paylaş".
- Rapor: son 50 hata, açılış izi, cihaz bilgisi, sürüm.
- Furkan bundan sonra fotoğraf yerine tek dokunuşla metin gönderir.
- ✅ surum-74: Ayarlar → Hakkında → 📋 kopyala / 📤 paylaş. Sürüm numarasını CI yazar (`BBA_SURUM`).

**0-03 · Kayıt yedeği** · K · ✅
- Mevcut yedek kodu özelliği kontrol edilir; tek dokunuşla dosyaya yedekleme ve geri yükleme eklenir.
- Bulut kayda kadar geçici güvence.
- ✅ surum-74: Ayarlar → Güvenlik → 💾 Kaydet (İndirilenler/BlackballArena), 📂 Dosyadan yükle, 📤 Paylaş. Telefon köprüsü `BbaNative` (MainActivity). Cihazda denenmesi gerekiyor (H-07).

**0-04 · Cihaz test kontrol listesi** · K · ✅
- `docs/CIHAZ_TEST_LISTESI.md`: her sürümde telefonda 5 dakikada denenecek 15 madde.
- Örnek maddeler: açılış, menü, maç, geri tuşu, mağaza, kutu, lig, ayarlar.
- ✅ `docs/CIHAZ_TEST_LISTESI.md` hazır.

---

## AŞAMA 1 — Kod ve test temeli
Amaç: Online sistemi taşıyacak, kırılmayan ve test edilebilir bir kod. **Görünüş değişmez.**

**1-01 · Testleri depoya taşı** · O · ✅
- Bendeki ~25 Playwright testi depoya `tests/` klasörüne girer.
- GitHub'da her derlemede çalışır. Test kırmızıysa APK yayınlanmaz.
- Bitti: GitHub'da test raporu yeşil.
- ✅ surum-74: `tests/` altında 32 test; GitHub'da `test` işi, kırmızıysa `build` çalışmaz.

**1-02 · Duman testi** · K · ✅
- Bütün ekranlar tek tek açılır, konsolda hata olmaması kontrol edilir.
- Ekran görüntüleri kaydedilip bir önceki sürümle karşılaştırılır (görünüş bozuldu mu?).
- Bağımlı: 1-01
- ✅ surum-75: `tests/test_gorunus.py` 23 ekranı açar (hata olmamalı) ve önceki commit ile aynı ortamda karşılaştırır. Gürültü 0 piksel, eşik 25 piksel (bir rakam değişikliği bile yakalanır). Bilerek görünüş değiştiren commit mesajına `[görünüş]` yazılır. Fark resimleri CI'da "test-sonuclari" içinde.

**1-03 · Tek test modu bayrağı (DEV_MODE)** · K · ✅
- Test parası, kilit açmalar ve kısayollar tek bayrağa bağlanır.
- Derleme iki çıktı verir: **test APK** (açık) ve **yayın AAB** (kapalı).
- Bağımlı: 1-01
- ✅ surum-75: `window.BBA_DEV`. CI iki APK verir: `BilardoUstasi.apk` (test modu açık) ve `BlackballArena-yayin.apk` (kapalı, ayrı kayıt). AAB ve kalıcı imza 7-01'de.

**1-04 · Metinleri tek yerde topla** · O · ⬜
- Bütün Türkçe yazılar tek bir dil dosyasına taşınır.
- İngilizce ve başka diller sonradan bu dosyayla kolayca eklenir.

**1-05 · Kodu bölme 1: CSS** · O · ⬜
- 7 stil bloğu `src/css/` altına ayrılır. Derlemede birleştirilir.
- Bitti: Görsel karşılaştırma testi farksız.
- Bağımlı: 1-02

**1-06 · Kodu bölme 2: JavaScript modülleri** · B · ⬜
- Modüller: `fizik`, `kurallar`, `cizim`, `ekranlar/*`, `ekonomi`, `lig`, `ses`, `kayit`.
- Fizik ve kurallar sayfaya dokunmayan **saf kod** olur; sunucuda da çalışabilir.
- Bağımlı: 1-05

**1-07 · Ekran olay sistemi** · O · ⬜
- `show()` fonksiyonunun 11 kat sarmalanmış zinciri yerine "ekran açıldı/kapandı" olayları kurulur.
- Bütün sarmalayıcılar bu olaylara taşınır.
- Bağımlı: 1-06

**1-08 · Fizik determinizmi** · O · ⬜
- Fizik zaten sabit adımlı (1/60 sn). Fizik içindeki rastgelelik (64 kullanımdan fiziğe ait olanlar) tohumlu rastgeleye çevrilir.
- Test: Aynı 100 vuruş, hem sayfada hem Node'da birebir aynı sonucu vermeli.
- Bağımlı: 1-06

**1-09 · Temizlik** · O · ⬜
- Silinecekler: ölü kod (eski menü sürümleri, kaldırılan masa stilleri, eski haftalık lig), kullanılmayan CSS, gereksiz `!important` (şu an 1.087 tane).
- Bitti: Dosya küçüldü, testler yeşil, görünüş aynı.
- Bağımlı: 1-07

**1-10 · Bütçe kontrolleri** · K · ⬜
- CI'da otomatik sınırlar:
  - APK < 60 MB
  - index < 1 MB
  - menü ve maç ekranında çizim belleği < 30 MB
  - `a/` klasöründe kullanılmayan dosya yok
- Bağımlı: 1-01

---

## AŞAMA 2 — Oyun kuralları ve fizik doğruluğu
Amaç: Online'da iki oyuncu "kural yanlış" demesin. Kurallar bir kere ve doğru yazılsın.

**2-01 · 8 top kural tablosu** · O · ⬜
- Bütün durumlar yazılı tabloya dökülür:
  - açılış
  - grup seçimi
  - faul tipleri (beyaz top cebe, yanlış top önce, banta değmeme, ıskalama)
  - top yerleştirme
  - 8'i erken sokma
  - süre aşımı
- Her satır için otomatik test yazılır.
- Bağımlı: 1-06

**2-02 · Oda kuralları testleri** · K · ⬜
- Klasik, "Tüm Toplar Cep Seç" ve "8 Bant" kuralları test edilir.

**2-03 · Fizik gerçeklik kontrolü** · K · ⬜
- Kontrol edilecekler: cep ağızları, bant sekmesi, falso sonuçları.
- Referans vuruşların sonuç kayıtları tutulur; fiziğe dokunulduğunda fark görülür.

**2-04 · Bot zekâsı** · O · ⬜
- Botlar online'da yedek rakip olacak.
- Zorluk seviyeleri, insan gibi düşünme süresi, kontrollü hata payı, adil oyun.

---

## AŞAMA 3 — Firebase: hesap ve bulut kayıt
Amaç: Her oyuncunun kalıcı hesabı olsun.

**3-01 · Firebase projeleri** · K · ⬜
- İki proje önerilir: **test** ve **canlı**. Testler canlı oyuncuları etkilemesin.
- Furkan açar (P-4), Claude bağlar.

**3-02 · Giriş: Google + misafir** · O · ⬜
- Misafir sonradan Google'a bağlanabilir.
- Mevcut giriş ekranı görseli korunur.

**3-03 · Kalıcı 6 haneli ID** · K · ⬜
- Sunucu verir, çakışmaz.

**3-04 · Bulut kayıt** · O · ⬜
- Telefondaki kayıt ilk girişte buluta taşınır.
- İki cihazda aynı hesap açıksa çakışma kuralı uygulanır.

**3-05 · Güvenlik kuralları ve emülatör testleri** · O · ⬜
- Kurallar CI'da otomatik test edilir.

**3-06 · Hesap silme** · K · ⬜
- Google Play şartı: oyun içinden ve web'den hesap silinebilmeli.

---

## AŞAMA 4 — Sunucuda ekonomi
Amaç: Para, ödül ve puanı sunucu belirlesin. Hile ve saat oyunu biter.

**4-01 · Ekonomi tasarım belgesi** · O · ⬜
- Kaynak/harcama tablosu, başlangıç parası, ödül miktarları, kutu olasılıkları, enflasyon kontrolü.
- Furkan onaylar.

**4-02 · Sunucu fonksiyonları iskeleti** · K · ⬜
- Cloud Functions ve CI ile otomatik dağıtım.

**4-03 · Maç ekonomisi** · O · ⬜
- `startMatch` / `finishMatch`: kimlikli ve tekrarlanmaz. Bugünkü `feeGuard` mantığı sunucuya taşınır.

**4-04 · Ödüller** · O · ⬜
- Kutu, sandık, günlük hazine, çark, kartlar, altın atış ve görevler sunucudan.
- Saat sunucu saati olur (H-06 kapanır).

**4-05 · Satın alma ve envanter** · K · ⬜
- Istaka, masa, ıstaka seviye yükseltme.

**4-06 · Lig sunucuda** · O · ⬜
- 21 günlük dönem, zamanlanmış kapanış ve ödül.

**4-07 · İstemci bağlantısı** · O · ⬜
- Oyun bütün para işlemlerini sunucuya sorar.
- İnternet yoksa: antrenman oynanır, ücretli maç oynanmaz.

**4-08 · Hile testleri** · K · ⬜
- Kayıt değiştirme, saat değiştirme ve aynı isteği iki kez gönderme başarısız olmalı.

---

## AŞAMA 5 — Online 1'e 1
Amaç: Gerçek rakiple adil, kopmayan maç. Önce sade çalışsın, sonra güzelleşsin.

**5-01 · Eşleşme sırası** · O · ⬜
- Aynı oda ve ücrette bekleyenler eşleşir.
- Mevcut sinematik eşleşme ekranına bağlanır.

**5-02 · Maç odası** · O · ⬜
- Realtime Database. Sıra ve süre sunucu saatine göre işler.

**5-03 · Vuruş senkronu** · B · ⬜
- Vuruş verisi gönderilir, rakipte oynatılır.
- Her vuruştan sonra son top konumları eşitlenir.
- Bağımlı: 1-08

**5-04 · Sunucu hakemliği** · B · ⬜
- Fizik ve kural modülleri sunucuda çalışır. Kazananı sunucu belirler, şüpheli vuruşu reddeder.
- Bağımlı: 2-01, 1-08

**5-05 · Kopma ve geri bağlanma** · O · ⬜
- 30 sn içinde dönülebilir; dönülmezse hükmen yenilgi.

**5-06 · Bot yedeği** · K · ⬜
- 15 sn'de rakip bulunamazsa bot gelir.
- Bağımlı: 2-04

**5-07 · Sosyal parçalar online** · O · ⬜
- Sohbet, emoji ve hediye gerçek rakibe gider; isim ve sohbet filtresi uygulanır.

**5-08 · Gerçek dünya testi** · O · ⬜
- Yavaş internet simülasyonu.
- İki telefonla 20 maç: sonuçlar iki tarafta aynı, ödül bir kez.

---

## AŞAMA 6 — Gelir

**6-01 · Google Play ödeme** · O · ⬜
- Nakit paketleri. Sunucu satın almayı Google'a sorarak doğrular, iadeleri işler.

**6-02 · Ödüllü reklam (AdMob)** · O · ⬜
- "İzle, çip kazan." Onay penceresi (KVKK/GDPR).

**6-03 · Kutu olasılıkları ekranı** · K · ⬜
- Google kuralı.

**6-04 · TL fiyat tablosu** · K · ⬜
- Remote Config ile APK çıkarmadan değiştirilebilir. Furkan karar verir.

---

## AŞAMA 7 — Yayın hazırlığı

**7-01 · AAB ve kalıcı imza** · K · ⬜
- Play App Signing. Anahtarın iki ayrı yedeği alınır.

**7-02 · Takip araçları** · O · ⬜
- Crashlytics (oyun içi JS hataları dahil), Analytics (maç, satın alma, ekran olayları), Remote Config.

**7-03 · Gizlilik politikası ve kullanım şartları** · K · ⬜
- GitHub Pages'te ücretsiz sayfa, KVKK uyumlu.

**7-04 · Play Console formları** · K · ⬜
- Veri Güvenliği, yaş derecelendirmesi, reklam beyanı, hedef kitle.

**7-05 · Mağaza sayfası** · O · ⬜
- Türkçe ve İngilizce metin, ekran görüntüleri, öne çıkan görsel, kısa video.

**7-06 · Ucuz telefon test turu** · K · ⬜
- En az 1 eski/düşük bellekli telefonda tam tur denenir.

**7-07 · Yayın sürümü kontrolü** · K · ⬜
- DEV_MODE kapalı. Test parası yok. Bütün testler yeşil.

---

## AŞAMA 8 — Kapalı test ve çıkış

**8-01 · Kapalı test başlangıcı** · K · ⬜
- 12–20 kişi (P-6), 14 gün kesintisiz.

**8-02 · Günlük hata takibi, haftalık sürüm** · O · ⬜

**8-03 · Ölçüm ve karar noktası** · K · ⬜
- Ölçülecekler: D1/D7 geri gelme oranı, oyuncu başına maç sayısı, bırakılan ekran.
- D1 kabaca %30'un altındaysa önce oyun döngüsü düzeltilir.

**8-04 · Üretim başvurusu ve kademeli yayın** · K · ⬜
- %5 → %20 → %50 → %100.

**8-05 · Yönetim paneli** · B · ⬜
- Oyuncu ara, bakiye gör ve düzelt, banla, etkinlik ve fiyat ayarla.

**8-06 · Destek akışı** · K · ⬜
- E-posta, oyun içinden şikâyet, sık sorulan sorular.

---

## AŞAMA 9 — Büyüme ve içerik

**9-01 · Eğitim maçı** · O · ⬜
- İlk 2 dakika yeni oyuncuya oyunu öğretir.

**9-02 · Görsel paketi** · O · ⬜
- 17 ülke masası, yeni ejderha ıstakaları, kutu açılış penceresi.
- Furkan'ın P-2'de hazırladığı görseller tek seferde eklenir.

**9-03 · Sesler ve müzik** · O · ⬜
- Boyut bütçesi 60–100 MB.

**9-04 · İngilizce** · K · ⬜
- 1-04 sayesinde kolay. Sonra Arapça ve Hintçe.

**9-05 · Arkadaş sistemi** · B · ⬜
- Arkadaş listesi, kodla özel oda, davet ödülü.

**9-06 · Bildirimler** · K · ⬜
- "Günlük ödülün hazır", "arkadaşın seni davet etti".

**9-07 · Online turnuva ve 9 top** · B · ⬜

**9-08 · Kulüpler ve sezonluk etkinlikler** · B · ⬜

---

## AŞAMA K — Kalite ve profesyonellik (Furkan'ın kararı, 26 Kasım)
Furkan'ın tespiti: ✅ işareti sadece "çalışıyor ve test edildi" demek, "profesyonel" demek değil. Oyunun eksiksiz ve profesyonel görünüp hissettirmesi ayrı bir çıta.
Karar: K aşaması eklenecek. Tahminle değil, ölçerek yapılacak. **K görevleri en sona bırakılmaz, teknik görevlerin arasına yerleştirilir.**

**K-00 · Profesyonellik denetimi** · O · ⏸ (Furkan "başla" deyince ilk iş bu)
- Oyun referans video ile ekran ekran ve özellik özellik karşılaştırılır. Kanıt olarak ekran görüntüleri kullanılır.
- Bakılacak başlıklar:
  - Oynanış hissi: nişan, güç, falso, ses, vuruş anı.
  - Ekranların tutarlılığı: hangileri Furkan'ın görsellerinden, hangileri hâlâ kodla çizilmiş eski ekran.
  - Canlılık: geçişler, düğme tepkisi, kutlama, müzik.
  - İlk 5 dakika: yeni oyuncu ne görüyor, eğitim var mı.
  - Ucuz telefonda akıcılık.
  - Ekonomi dengesi.
  - Mağaza vitrini: ikon, Play Store sayfası, tanıtım.
- Her madde puanlanır: 🔴 amatör · 🟡 idare eder · 🟢 profesyonel.
- Çıktı: ekran görüntülü eksikler listesi (`docs/KALITE_DENETIMI.md`). Eksikler önem sırasıyla K-01, K-02… görevleri olarak bu bölüme yazılır ve sıraya yerleştirilir.
- K görevlerinin bitme şartı: "referans videonun yanına koyunca utandırmıyor". **Son onay Furkan'ın.**
- Denetçi alt ajan bu denetimde de bağımsız göz olarak kullanılır.

---

## AŞAMA P — Furkan'ın paralel görevleri
Claude kod yazarken Furkan bunları hazırlayabilir. Böylece hiçbir aşama beklemez.

**P-1 · Cihaz kontrol listesi** · ⬜ · Her yeni sürümde 0-04'teki listeyle 5 dakikalık deneme. Sorun olursa 0-02'deki raporu gönder.

**P-2 · Görselleri şimdiden hazırla** · ⬜
- **17 ülke masası:**
  - 2D, tam üstten görünüm
  - 16:9 oranında
  - üzerinde yazı ve filigran olmasın
  - cepler önceki masalardaki gibi
- **Ejderha ıstakaları:**
  - yatay
  - kabza solda, uç sağda
  - düz siyah ya da şeffaf arka plan
  - üzerinde yazı olmasın
- Hazır olanlar bir klasörde birikebilir.

**P-3 · İsim kontrolü** · ⬜ · TÜRKPATENT ve WIPO'da "Blackball Arena" araması; 2–3 yedek isim.

**P-4 · Firebase** · ⬜
- İki proje: test ve canlı.
- Android uygulaması (`com.blackballarena.game`) ve `google-services.json`.
- Blaze planı ve bütçe uyarısı.
- Zamanı: Aşama 3 başında.

**P-5 · Google Play geliştirici hesabı** · ⬜
- 25 $.
- Kimlik doğrulaması günler sürebilir, **erken açılması iyi olur.**

**P-6 · Test kişileri listesi** · ⬜ · 12–20 kişi. Aşama 5 sırasında hazırlanmaya başlanır.

**P-7 · Destek e-postası** · ⬜ · Gizlilik politikasında ve mağazada kullanılacak.

**P-8 · Mağaza görselleri** · ⬜ · Öne çıkan görsel (1024×500) ve tanıtım görselleri. Aşama 7 öncesi.

---

**G-01 · Maç ekranı: pot çipi yeni görselle** · K · ✅ surum-78 (27.11.2026)
- Furkan'ın 2 fotoğrafı: `docs/bekleyen_gorseller/pot_cip_500M.png` (altın çerçeveli çip yığını, altta "500M", taç süsü) ve `docs/bekleyen_gorseller/oyun_ekrani_pot_yeri.jpg` (maç ekranı; üst ortada iki oyuncu arasındaki pot kutusu).
- İstenen: maç ekranında üst ortadaki eski çip yığınının yerine 1. fotoğraftaki çipler gelecek.
- Altındaki miktar sabit "500M" olmayacak: o maçın bahsine (potuna) göre değişecek. Örnek: İstanbul 250M giriş → 500M; Portekiz 250 → 500.
- Yapılışı: görsel parçalanır, "500M" yazısı silinip canlı yazı konur (Furkan'ın kuralı). Görsel `a/` klasörüne. Pot kutusunun yeri ve boyu bozulmaz; diğer hiçbir ayar değişmez. 9 Top, Turnuva ve ücretsiz modlarda ne görüneceği uygulamada kontrol edilir.
- Bitti: bütün odalarda doğru miktar, görünüş testi `[görünüş]`, telefonda 780×360 ve 2400×1080 kontrol.

**G-02 · Yeni uygulama amblemi + giriş efekti** · K · ✅ surum-78 (27.11.2026)
- Görsel: `docs/bekleyen_gorseller/uygulama_amblemi.jpg` (1254×1254; gümüş çerçeveli kare, mavi çuhada 8 topu, 1-3-4 topları, "BLACKBALL ARENA" yazısı, tebeşir ve ıstaka).
- **Amblem:** telefondaki uygulama simgesi bu olacak (`native/res` içindeki bütün boylar + yuvarlak/adaptif simge). Çerçevenin köşeleri Android maskesinde kesilmemeli; gerekirse adaptif simgede ön plan/arka plan ayrılır.
- **Giriş efekti:** oyun açılışındaki logo efekti (şu an ~4,5 sn) bu görselden yeniden yapılacak. Süre ve sonrasında açılan ekran değişmez; başka hiçbir ayar bozulmaz.
- Bitti: telefonda simge ve açılış kontrolü, görünüş testi `[görünüş]`.

**G-03 · Ödül alırken eski mor mağaza ekranı çıkıyor** · K · ✅ surum-78 (27.11.2026)
- Ekran görüntüsü: `docs/bekleyen_gorseller/eski_magaza_efsane_sandiklar.jpg` (eski mor "Mağaza", sekmeler Özel Teklif / Sürpriz Kutuları / Çip ve Nakit / Efsane Sandıklar / Masalar; 1K, 2,5K, 5K, Bronz Sandık… Topla listesi).
- **İnceleme (kod okundu, değişiklik yapılmadı):**
  1. Hediyeler → "Efsane Sandıklar" (ve eski menüdeki `tFree`) `openShop('free')` çağırıyor; surum-76'daki sarmalayıcı `'free'`'yi bilerek eski mağazaya gönderiyor (index.html ~5835). Ücretsiz ödül listesi bu yüzden eski mor ekranda açılıyor.
  2. **Hata:** Eski sekme çubuğu gizlenemiyor. surum-76'da eklenen `#shopTabs{display:none!important}` kuralı, eski CSS'teki `#shop #shopTabs{…display:block!important}` (~1176) kuralına yeniliyor (iki kimlik seçicisi daha güçlü). Sonuç: oyuncu bu ekrandan eski Sürpriz Kutuları'na, sahte TL fiyatlı eski "Çip ve Nakit"e ve eski Masalar'a geçebiliyor.
  3. Eski ekranın üst çubuğu (💎 / 💵 / çip ve "+") da eski tasarım.
- **Düzeltme planı:**
  - Ücretsiz ödül listesi (10 adım, 30 dk aralık, günlük sıfırlama, Bronz Sandık → sandık yuvası) yeni mavi tasarıma taşınır: yeni mağazanın içinde ya da kendi tam ekran penceresi olarak. İşlev (`save.free`, `FREE`) aynen korunur.
  - Furkan'ın kuralı gereği ekran görselden yapılır: **Furkan'dan bu ekranın görseli istenecek**; gelmezse yeni mağaza görsellerinin parçalarıyla (çerçeve, düğme, rozet) kurulur.
  - Eski `#shop` ekranına hiçbir yoldan düşülmeyecek; eski sekme çubuğu gerçekten gizlenecek (seçici gücü düzeltilir).
  - Bütün ödül yolları tek tek denetlenir (Hediyeler'in 5 kartı, gelen kutusu, sandık yuvaları, lig ödülü, görev ödülleri, günlük ödül) → eski ekrana çıkan başka yol varsa aynı işte düzeltilir.
- Bitti: `test_dokunus` ile Efsane Sandıklar → Topla → ödül; hiçbir dokunuş yolunun eski `#shop`'u göstermediğini sınayan test; görünüş testi `[görünüş]`.

**G-04 · Uygulama simgesi yanlış: amblem küçük, lacivert dairenin içinde kalmış** · K · ✅ surum-85 (3.12.2026: yeni amblem, simgenin tamamı amblem)
- Furkan'ın telefonu (surum-78): `docs/bekleyen_gorseller/telefonda_simge_surum78.jpg`. Telefon simgeyi daire olarak kesiyor; G-02'de güvenli bölge için amblemi 54 dp'ye küçültüp lacivert zemine koymuştum → amblem küçük ve çerçevesiyle "simge içinde simge" görünüyor.
- İstenen: simge **amblemin kendisi** olsun (`docs/bekleyen_gorseller/uygulama_amblemi_2.jpg` — G-02'deki görselle piksel piksel aynı).
- Yapılacak: amblem simgenin tamamını doldurur (lacivert zemin kalkar). Uyarlanabilir simgede amblem 108 dp tuvale görünür alanı (72 dp) tam kaplayacak şekilde büyütülür; arka plan katmanı da amblemin kendisi olur. Eski Android simgeleri (ic_launcher, ic_launcher_round) de tam amblem.
- Dikkat: Furkan'ın telefonu daire maskesi kullanıyor → tam doldurunca gümüş çerçevenin köşeleri dairede kesilir, "BLACKBALL ARENA" yazısının uçları kenara yaklaşır. Başlamadan Furkan'a sorulacak: dairede köşeler kesilsin mi (amblem büyük), yoksa gümüş çerçeve hiç kesilmesin mi (daha küçük)? Telefonundaki daireyle önizleme gösterilir.
- Bitti: telefonda simge (uygulama listesi, ana ekran, Uygulama bilgisi) Furkan'ın onayı.

## AŞAMA 8T — 8 Top'u tamamlama (04.12.2026 denetimi, Furkan "başla" dedi)
Furkan'ın kararı (04.12): **öncelik fizik ve gerçek bilardo hissi.** 8 Top bitene kadar yeni masa/ıstaka/görsel eklenmez.
İlk sürüm hedefi: 8 Top + 3 Bant, online. Sonra 9/10 Top, en son Snooker. Kural/his kararlarını Furkan'ın bilardocu arkadaşı verir.
Sıra: Kritik → Önemli → Küçük. Her sürümde 2–3 düzeltme, her sürümü arkadaş telefonda dener.

### Kritik (kural hataları)
**8T-01 · "Temastan sonra bant" faulü yok** · K · ⛔ surum-98'de yapıldı, surum-99'da Furkan'ın isteğiyle geri alındı
- Yasal ilk temastan sonra hiçbir top cebe girmez ve hiçbir top (beyaz dahil) banda değmezse faul olmalı (WPA ve referans videoda var). `endShot`'ta yok; `b.cush` sayacı zaten tutuluyor.
**8T-02 · Masadan çıkan top "cebe girdi" sayılıyor** · K · ⛔ surum-98'de yapıldı, surum-99'da Furkan'ın isteğiyle geri alındı
- `railStep` −2 dönünce `pot(b)` çağrılıyor → `shotPotted`'a giriyor. Doğrusu: renkli top masadan çıkarsa faul + top yerine konur; beyaz çıkarsa faul (beyaz top elde). Grup seçimi/8 numara bundan etkilenmemeli.
**8T-03 · Kural testleri** · O · ✅ surum-98 (`test_kurallar8.py`)
- Şu an `test_kurallar.py`'de sadece 3 genel test var. `endShot` için her durum ayrı test: açılış, açık masa, grup seçimi, yanlış top önce, ıskalama, beyaz cebe, 8'i erken/faulle/yanlış cebe sokma, bant kuralı, süre aşımı, 8T-01, 8T-02.
**8T-04 · Açılış kuralları (arkadaşla karar)** · K · ⬜
- Karar verilecek: açılışta en az 4 top banda değmezse faul mü? Açılışta beyaz girerse top elde masanın her yerinde mi, sadece baş çizgisinin gerisinde mi? Açılışta 8 + beyaz birlikte girerse ne olur? Şu an: 8 açılışta girerse sadece yerine konuyor.

### Önemli (fizik ve his)
**8T-05 · 10 vuruşluk referans testi** · O · ⬜ (2-03 ile birlikte)
- Arkadaş 10 klasik vuruşu seçer (stop, takip, çekme, kesme, yan falsoyla bant, çift bant, tam güç açış…), gerçek masada videoya alır. Oyunda aynı vuruşlar `tests/`e kayıt olarak eklenir; fiziğe her dokunuşta fark görülür. "Eksiksiz" ölçütü budur.
**8T-06 · Yan falsodan doğan itme (throw) yok** · O · ⬜
- Hedef topa itme sadece kesme hızından geliyor (`jt`); beyazdaki yan dönüş (`wz`) hedef topun gidişini değiştirmiyor. Gerçekte yan falso hedef topu 1–4° iter; ileri seviye oyuncu bunu kullanır.
**8T-07 · Yan falsoda beyazın sapması (squirt) yok** · K · ⬜ (arkadaşla karar)
- `strikeState`: beyaz her zaman tam nişan yönünde gider. referans videoda da yok; gerçekçilik için ıstakaya göre küçük sapma eklenip nişan çizgisi buna göre çizilebilir. Karar: gerçekçilik mi, kolaylık mı?
**8T-08 · Bant teması basit** · O · ⬜ (3 Bant öncesi şart)
- Banda çarpan topun ileri dönüşü anında tersine dönüyor (`cushBounce8`); gerçekte bant yüksekliği yüzünden top banttan kayarak çıkar, sonra yuvarlanır. Yan falsonun bant etkisi (`sideKick`) sabit bir yaklaşım. 3 Bant'ta açıları bu belirler → arkadaşın ölçüm videolarıyla ayarlanmalı.
**8T-09 · Sesler kodla üretiliyor** · K · ⬜
- `snd()` sesleri sentezliyor. Gerçek kayıt sesleri (ıstaka vuruşu, top-top, bant, cebe düşme; hıza göre ses şiddeti) his için büyük fark yaratır. Furkan/arkadaş gerçek masada kayıt alabilir.
**8T-10 · Botlar falso kullanmıyor** · O · ⬜ (2-04 ile birlikte)
- `shoot`/`strikeState` botta falso ve ıstaka açısını 0 yapıyor → bot pozisyon alamıyor, gerçek oyuncu gibi oynamıyor.

### Online için not (Aşama 5)
- Fizik `Math.exp`, `Math.hypot`, `Math.sin` kullanıyor; farklı telefonlarda son basamakta farklı sonuç verebilir ve iki ekranda toplar ayrışabilir. Online'da atış sonucu tek kaynaktan (sunucu ya da vuran oyuncu) gönderilmeli, diğer telefon onu oynatmalı.

### İyi durumda olanlar (denetimde sorun bulunmadı)
- Sabit zaman adımı (1/60 sn × 20 alt adım), top içinden geçme yok; nişan çizgisi oyunla aynı motoru kullanıyor.
- Kayma → yuvarlanma geçişi, stop/takip/çekme fiziksel olarak dönüşten doğuyor; massé/kavis var.
- Güç eğrisi doğrusal değil (düşük güçte hassas); bant geri tepmesi hıza bağlı (referans video ölçümü).
- 8'i erken/faulle/yanlış cebe sokma, grup seçimi, yanlış top önce, ıskalama, beyaz cebe, süre aşımı mevcut.

## ✅ YAPILDI (surum-97, 04.12.2026 gece): EFSANEVİ ISTAKA — Sakura Katana (animasyonlu)
- Ayrıntı: PROJE_NOTLARI "4 Aralık gece — surum-97". Kod: `EFS_CUES` (ALL_CUES temizliğinin arkası) + sona eklenen `EFS` betiği; test `test_efsanevi.py`.

## ✅ YAPILDI (surum-96, 04.12.2026): OLUŞTURUCU MODU — Antrenman → Oluşturucu Modu (masa düzenleyici)
- Ayrıntı: PROJE_NOTLARI "4 Aralık — surum-96". Kod: sona eklenen `BLD` sarmalayıcısı; test `test_olusturucu.py`.

## ✅ YAPILDI (surum-98) — surum-94 sonrası 7 madde (2. madde Furkan'ın 8 toplu görselini bekliyor)
1. **Bayrak göster:** save.country'yi profilde, maçta (rakip yanında) ve sıralamada göster; profilden ülke değiştirme (BBA_ULKE.canChange, 30 gün kuralı, kalan gün yazsın).
2. **Yükleme görseli snooker masası** (kırmızı toplar) → 8 top uyumsuz. Furkan'a 8 toplu yeni görsel sor ya da görselde ne yapılacağını sor (görsel değiştirme kararı Furkan'ın).
3. **Dil/ülke satırları büyüt** (78 → ~110 px, ≈44 dp); liste/kaydırma çubuğu hesapları buna göre.
4. **Dil penceresi başlığı** "DİL SEÇ" (14 dilde), seçili dil satırda görünür.
5. **Ülke penceresi:** X yok (bilinçli) — Furkan "hepsini düzelt" dedi → kapatma eklenirse ne olur kararı: X = varsayılan tahmini ülkeyle devam (zorunlu seçim bozulmasın).
6. **"Ol" → "OI" okunuyor** (Montserrat küçük L): bağlantı yazılarında (l8lnk) farklı yazı tipi ya da küçük harf l ayırt edici (ör. Noto Sans) veya "Üye Ol" büyük harf "ÜYE OL".
7. **Doğrula ekranı:** "Kodu tekrar gönder" sayaç sürerken soluk/pasif görünsün, bitince altın bağlantı; sıradaki kod kutusu parlak çerçeveyle belli olsun (odakta değilken de); açıklamada "6" satır sonunda tek kalmasın (bağlı boşluk).

## ✅ YAPILDI (surum-94, 04.12.2026 gece): GİRİŞ EKRANI YENİDEN — sabit arka plan + kodla çizim, yükleme ekranı, ülke seçimi
- Ayrıntı: PROJE_NOTLARI "4 Aralık — surum-94". Kaynak görseller sıkıştırıldı: salon `a/f40a38e544c9.webp`, yükleme `a/ad73da01daa0.webp`.
- **Açık kalanlar (Furkan'a söylendi):** ülke bayrağının profilde/maçta/sıralamada gösterilmesi + profilden 30 günde bir değiştirme (veri hazır: save.country, save.countryT, BBA_ULKE.canChange); aynı animasyon/çizim sistemi diğer pencerelere.

## ✅ YAPILDI surum-99 — NOTLAR (05.12.2026 00:23, Furkan 00:32'de "başla" dedi)
- **Not 1 · 8 Top kuralını eski hâline getir:** surum-98'deki 8T-01 (temastan sonra bant faulü) ve 8T-02 (masadan çıkan top faul + geri konur) iptal; 8 Top kuralları surum-97'deki gibi olacak. Geri alınacak yerler: `railHit8`/`shotOff` değişkenleri, `cush()` içindeki bayrak, `physStep`'te `offRule8()/offBall()` (eski: `else if(pk===-2)pot(b);`), `offRule8/offBall/spotFree/respotOff` fonksiyonları, `endShot`'taki `cueOff/objOff/railHit8` satırları ve `if(scratch||cueOff)`; `tests/test_kurallar8.py` kaldırılır ya da eski kurala göre düzeltilir (`endShot` durum testleri işe yarar, korunabilir). **Furkan (00:29): "daha önceki sürümde nasıl ise öyle olacak"** → açılışta 8'in geri konması (spotFree yerine eski `freeSpot`) dahil her şey surum-97'deki gibi.
  - **Arkadaşın notu (Not 1'e ek):** cep seçimi otomatik olmasın. Şu an ıstaka hangi yöne bakıyorsa oyun o cebi kendisi seçiyor (`callRule()` açıkken `!callManual` → nişan yönüne en yakın cep `callPk`'ya yazılıyor: index.html ~3716 ve ~3795; 8 Top "Tüm Toplar Cep Seç" odaları ve 10 Top). İstenen: oyuncu cebi **kendisi** seçsin (cebe dokunarak); seçmeden vurursa "Önce cebi seç" uyarısı (2716'daki mevcut kontrol). Yapay zekâ kendi seçimini yapmaya devam eder. Başlarken Furkan'a sorulacak: 8 numarada da (normal 8 Top odalarında) cep seçimi istenecek mi?
- **Not 2 · Ana ekranda bayrak:** ana menüde (MENU7) isim yanında bayrak; kayıtta ülke yoksa (eski oyuncu, ör. "Misafir9946") telefondan tahmin edilen ülke profil/maç/sıralamada da kullanılır. ✅ surum-99.

## ✅ YAPILDI surum-100 — NOTLAR 2 (Furkan 01:36 "yap")
- **Not 3 · Uzun isimde bayrak taşması:** ana ekranda isim kutusu sabit 280 px (`R.nm`, MENU7) ve `nowrap`; çok uzun isimde `::after` bayrak kutudan taşar (kalem düğmesine binebilir). Yapılacak: isim kısalsın (`…`), bayrak her zaman görünür ve kutunun içinde kalsın (isim ayrı esnek kısım, bayrak sabit). Maç üst çubuğu (`.b7fl`) ve sıralama satırı da uzun isimle kontrol edilecek. Test: 14 harflik isimle bayrak kutu içinde.
- **Not 4 · Rakibin cebi değişiyor:** "Tüm Toplar Cep Seç" odalarında yapay zekâ kendi seçtiği cebi (`aiTurn` → `callPk`, ~2987/2992) seçiyor ama nişan çizimi sırasında otomatik seçim (`callRule()&&shots>0&&!callManual&&(G()!=='8'||isAI(turn))`, iki yer ~3701/~3780) onu nişan yönüne göre eziyor; uygun cep bulunamazsa `shoot` callPk'yı 0'a (sol üst cep) çekiyor. Yapılacak: 8 Top'ta yapay zekânın seçtiği cep korunsun (koşul `G()!=='8'`), yapay zekâ cebini seçemediyse en uygun cep hesaplansın, 0'a düşmesin. 10 Top'a dokunulmaz. Test: yapay zekâ atışında `shotCtx.call` = yapay zekânın seçtiği cep.

## ✅ YAPILDI surum-102 — NOTLAR 3 (Furkan 08:55 "başla")
- **Not 5 · Masalar ekranı kayınca sağda siyah alan:** Masalar (TURNUVA · Seçili Masa, altta masa kartları "Kara Altın / Gümüş Saray / Lav Alevi · KULLAN") ekranında kartlar sağa kaydırılınca bütün ekran da kayıyor, ekranın sağında siyah boşluk açılıyor (Furkan'ın ekran görüntüsü: görsel ~2/3 genişlikte, sağ 1/3 siyah). İstenen: arka plan, logo, para çubuğu, seçili masa **sabit** kalsın; sadece alttaki kart şeridi kendi içinde kaysın, ekran dışına taşma/siyah alan olmasın.
- **Not 6 · Ekranlar aşağı-yukarı çekince oynuyor:** ekranlar parmakla aşağı/yukarı çekilince sayfa hareket ediyor (lastik gibi kayma / sayfa kaydırması). İstenen: **bütün ekranlar sabit**; sadece içinde liste olan bölmeler (kart şeritleri, listeler) kendi içinde kaysın. Muhtemel yer: `html/body` ve ekran kapsayıcılarında `overflow:hidden`, `overscroll-behavior:none`, `touch-action`; ekran genişliğini aşan öğe (sağda siyahın sebebi). Test: her ekranda `document.scrollingElement` scrollWidth/Height = pencere, sürükleyince `scrollX/scrollY` 0 kalır.

## Sıradaki görev — NEREDE KALDIK (06.12.2026)
- **Son sürüm: surum-114** (= 113 + denetçi düzeltmesi: sağ kenar çizgisi) — **yeni top görünümü (TOP113)**: Furkan'ın 16 toplu referans görseli (doygun renkler, %45 numara dairesi + serif siyah rakam, 6/9 altı çizgili, %55 şerit, beyaz top #F8F8F8 + %10 nokta, sabit önbellekli ışık/yansıma, temas gölgesi). Fizik değişmedi. Eski görünüm `topGorunum('eski')`. Testler 170/170. **Sıra:** Furkan 114'ü dener (toplar + 112 maddeleri) → masa görseli → Dolar kaldırma "başla".
- *(Eski kayıt:)* **Son sürüm: surum-112** (referans video 3: kayma `MU_S` 0,145, falso `SPIN_K` 1,0 / kalkık 1,7, 120 Hz akıcı çizim, masa şablonu). Testler 162/162. **Sıra:** PROJE_NOTLARI Bölüm 7 (0: Furkan 112'yi dener · 1: masa görseli · 2: Dolar kaldırma "başla" bekliyor + kararlar · 3+: görseller, ödül bağlantıları, büyük aşamalar). Başka hesaba devir: `docs/DEVIR_TESLIM.md`.
- *(Eski kayıt:)* - **Son sürüm: surum-111** (referans video 2: nişan ince kenarlı + merkeze kadar + içi boş halka, bant sonrası kısa kayma). 110: yeni beyaz top · 10 Top tam WPA ✅ · efsanevi kazanma yolları ✅ · fizik (3,0 masa boyu/sn, köşe 1,75 çap, bant paralel 0,90) · 109 denetçi bulguları ✅. Testler 159/159.
- **Sıra:** PROJE_NOTLARI Bölüm 7 (0: Furkan 111'i dener · 1: referans videoyla hız/kayma ölçümü · 2: Furkan'ın kararları · 3+: görseller, ödül bağlantıları, büyük aşamalar).
- **Son sürüm:** surum-109 ✅ (referans video kıyası: açılışta üçgen dağılır — sadece açılış atışında küme çözücü; cebe giriş içeride sekip kenarın altına kayar; çizgili topta numara dairesi %45; ıstaka vuruştan hemen sonra kaybolur; kalın hayalet halka). Önceki: 108 (sapma çizgisi düz 90° 1,5 çap), 107=106 (vuruş hissi), 105 (Çıkış Yap). Testler 136/136.
- **Sıra (TEK SIRA, PROJE_NOTLARI Bölüm 7 ile aynı):** 0) Furkan surum-109'u (105–108 dahil) telefonda dener · 1) surum-109 denetçisi (durdurulmuştu, istenirse) · 2) Furkan'ın kararları (efsanevi ıstakalar nasıl kazanılacak, Başlangıç hızı %85, 10 Top'ta cep elle mi, 8T-04, falso ölçüm videosu) · 3) Kızıl Taç 1. form görseli · 4) 8 toplu yükleme görseli · 5) ıstaka ekranı/ödül bağlantıları · 6) 10 Top masa görseli · 7) F-01 falso arayüzü · 8) ana ekrandan düşenler · 9) pencere animasyonları · 10) 8T devamı (açık istekle) · 11) fizik/kod artıkları · 12) 3 Bant, Snooker · … · 17) büyük aşamalar.
- **Furkan'dan beklenen:** telefon denemesi (kontrol listesi Bölüm 7 → 0), efsanevi ıstaka kazanma yolu, 8T kararları (arkadaş), yükleme ekranı için 8 toplu görsel, Kızıl Taç 1. form görseli, 10 Top masa görseli, F-01 görseli, isteğe bağlı falsolu atış videosu.
- **Kalıcı kararlar (05.12):** fiziğe Furkan istemeden dokunulmaz (açılış küme çözücüsü hariç, sadece açılışta) · güç eğrisi 2,2 · ıstaka Güç çarpanı · kalın nişan çizgisi · sapma çizgisi 1,5 çap düz · delik lacivert · başka oyun adı yazılmaz ("referans video").
- **Sunucu kararı (26.11.2026):** Hetzner. Firebase sonra konuşulacak.

## Değişiklik günlüğü
- 06.12.2026 — Defterler güncellendi (Bölüm 0 kuralları, Bölüm 6 kararları, Bölüm 7 yeni sıra).
- 05.12.2026 23:00 — surum-109: referans video ↔ Blackball video kıyası uygulandı ✅.
- 05.12.2026 18:30 — surum-108: referans video ölçümü (fizik aynı), sapma çizgisi düz 90° 1,5 çap ✅.
- 05.12.2026 17:30 — surum-106: vuruş hissi görevi ✅ (kararlar: güç eğrisi 2,2, ıstaka çarpanı, kalın çizgi kalır).
- 05.12.2026 11:30 — surum-105: beyazın sapma çizgisi falsoya göre (postTrace, gerçek atışla <1 birim), AIM_LEN 2/4, Çıkış Yap düğmesi.
- 05.12.2026 10:40 — Defter düzeni: PROJE_NOTLARI'na Bölüm 0 (tek bakışta), Bölüm 7 tek sıra; bu dosyadaki Sıra onunla eşitlendi.
- 05.12.2026 — surum-103: Kızıl Taç (iki form, 60 FPS dönüşüm dalgası, Başlangıç'ın altında).
- 05.12.2026 — surum-102: beyazın ilk çizgisi sınırsız (ilk topa/banda kadar, halka ucunda, sekme yok); Not 5/6 ekranlar sabit.
- 05.12.2026 — surum-101: çizgi boyları (L·cosθ, 0,65·L·sinθ, ilk çizgi 3,5–5,5 çap, yansıma yok) ve en yüksek hız (×0,85…1,00) ıstakanın Nişan/Güç değerine bağlı.
- 05.12.2026 — surum-100: nişan (rehber) çizgileri güçten bağımsız (AIM_REF_PW/calcAimGuide), uzun isimde bayrak taşmaz, yapay zekânın cebi ezilmez / sol üst cebe düşmez.
- 05.12.2026 — surum-99: 8 Top kuralları surum-97'ye birebir geri (8T-01/02 iptal), 8 Top'ta cebi oyuncu seçer (1 kez değiştirme), ana ekranda bayrak.
- 04.12.2026 23:59 — surum-98: bekleyen 7 madde (bayrak profil/maç/sıralama + 30 günde bir değiştirme, 110 px satırlar, DİL SEÇ, ülke ✕, ÜYE OL, doğrula) + 8T-01/02/03. 7 madde-2 görsel bekliyor.
- 04.12.2026 23:15 — Not defterleri baştan güncellendi (PROJE_NOTLARI Bölüm 4–7, "nerede kaldık").
- 04.12.2026 gece — surum-97: Efsanevi koleksiyonu + Sakura Katana (şeffaf WebP + Canvas animasyon; test APK'da açık, yayında kilitli).
- 04.12.2026 — surum-96: Antrenman penceresi + Oluşturucu Modu (masa düzenleyici). surum-95 boş sürüm (belge commit'i).
- 04.12.2026 — surum-94: giriş ekranı sabit arka plan + kodla çizim, yükleme ekranı, ülke seçimi; sonrası için 7 madde "BEKLEYEN".
- 04.12.2026 — surum-92: referans videodan ölçülen top fiziği; surum-93: giriş pencere animasyonları.
- 03.12.2026 gece — surum-91: referans video tarzı nişan.
- 04.12.2026 gece — AŞAMA 8T eklendi: 8 Top fizik/kural denetimi (10 eksik; kritik: 8T-01 bant faulü yok, 8T-02 masadan çıkan top cebe sayılıyor). Kod değişmedi.
- 03.12.2026 gece — surum-89: bant yansıma hatası (nişan çizgisi oyunun aynı fizik koduyla, çeneler/cep ağızları dahil). surum-90: profesyonel fizik (bant 0.78 ayna, yumuşak çene, top-top 0.95/stop, sabit 20 alt adım, sürünme yok, BANT_DEBUG). Not defteri güncellendi.
- 03.12.2026 akşam — surum-87: açılışta yükleme ekranı, ıstakalar silindi (sadece Başlangıç). surum-88: 10 Top (WPA). Not defteri baştan güncellendi.
- 03.12.2026 — surum-85: yeni giriş ekranları (LOGIN8, 14 dil) ve G-04 ✅.
- 02.12.2026 — Not defteri güncellendi; token tasarrufu kuralı (30.11) eklendi. Sıra: G-04 → K-00 → K görevleri → 1-10 → 1-04 → 1-05.
- 27.11.2026 21:26 — G-04 eklendi (simge amblemin kendisi olmalı; surum-78'deki küçük/lacivert daire yanlış). Beklemede.
- 27.11.2026 — surum-78: G-01 ✅ (pot çipi yeni görsel), G-02 ✅ (amblem + giriş efekti + Android simgeleri), G-03 ✅ (Efsane Sandıklar yeni ekran; eski mor mağazaya bütün yollar kapandı; sandık yuvaları yeni ekranda — yeni menüde hiç yoktu, denetçi buldu).
- 26.11.2026 21:13 — G-03 eklendi (ödül alırken eski mor mağaza; eski sekme çubuğu CSS hatası bulundu). Beklemede.
- 26.11.2026 21:12 — G-02 eklendi (uygulama amblemi + giriş efekti). Beklemede.
- 26.11.2026 21:10 — G-01 eklendi (maç ekranı pot çipi, miktar bahse göre). Beklemede.
- 26.11.2026 — surum-76: Furkan'ın 12 yeni görseli araya alındı (giriş + pencereler + 6 dil, mavi ana menü, 4 sekmeli mağaza, 3B Masalar ekranı). 9-02 Görsel paketinin bir kısmı öne çekildi. Teknik sıra değişmedi (sırada K-00 / 1-10).
- 26.11.2026 — AŞAMA K (Kalite ve profesyonellik) eklendi; K-00 Profesyonellik denetimi Furkan'ın "başla"sını bekliyor. Furkan "bekle" dedi; nerede kalındığı "Sıradaki görev"e yazıldı.
- 26.11.2026 — surum-75: 1-02, 1-03, H-05 ✅. Ayarlar → Güvenlik'te etiket taşması düzeltildi, telefonun yazı boyutu artık ekranları bozmuyor (setTextZoom 100).
- 26.11.2026 — surum-74: H-01, H-02, H-03, H-04, H-08, 0-01, 0-02, 0-03, 0-04, 1-01 ✅ (denetçi alt ajan her birini ayrıca test edip onayladı).
- 25.11.2026 — H-09 eklendi ve bitti: surum-73 hata avı (22 düzeltme).
- 25.11.2026 — Görev haritası oluşturuldu (Claude'un görüşü). Kod incelemesinden 8 bilinen hata eklendi.
