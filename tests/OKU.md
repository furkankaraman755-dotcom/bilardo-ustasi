# Otomatik testler (GOREV_HARITASI 1-01)

- Her `git push`'ta GitHub'da önce bu testler çalışır. **Biri bile kırmızıysa APK derlenmez ve yayınlanmaz.**
- Testler oyunu gerçek bir tarayıcıda (Chromium) açar, ekranlara dokunur, maç oynatır ve sonuçları kontrol eder.
- Yerelde çalıştırmak için: `pip install pytest playwright && python -m playwright install chromium && python -m pytest -q tests`
  (Chrome yolu vermek için: `BBA_CHROME=/usr/bin/google-chrome`).

| Dosya | Neyi korur |
|---|---|
| `test_acilis.py` | Açılış hatasız mı, bütün ekranlar açılıyor mu, farklı kayıt durumlarında açılış |
| `test_kurallar.py` | 8/9 top simülasyonu (fizik ve kurallar), pes etmede tek sonuç, yapay zekâ |
| `test_ekonomi.py` | Maç ücreti/ödülü, turnuva, kutu çift basış, Özel Teklif fiyatı, iade, rozet |
| `test_oduller.py` | Çark, kart, kutu penceresi, gelen kutusu sınırları |
| `test_kayit.py` | Çift yuvalı kayıt, bozuk kayıt, hafıza dolu, sıfırla, yedek kodu, dosya yedeği |
| `test_guvenlik.py` | İsim ve yedek kodu ile kod çalıştırılamaması |
| `test_rapor.py` | Hata raporu, açılış izi, kopyalama, liderlik belleği |
| `test_devmode.py` | Test modu (BBA_DEV) açık/kapalı farkı, yayın hâli |
| `test_gorunus.py` | Ekranları önceki sürümle piksel piksel karşılaştırır; bilerek değişiklikte commit'e `[görünüş]` |
| `test_v6.py` | Yeni giriş (LOGIN8: üye ol + e-posta doğrulama + giriş, misafir, dil, ses, 14 dilde yazı taşmaması)/menü/mağaza/masalar; pot çipi (G-01); amblem ve Android simgeleri (G-02, G-04) |
| `test_dokunus.py` | Yeni ekranlardaki (giriş + 12 giriş penceresi dahil) bütün düğmelere **gerçek parmak dokunuşu**; Efsane Sandıklar toplama; eski mağaza hiçbir yoldan açılmaz (G-03) |
| `test_fizik2.py` | surum-90 fizik: bant katsayıları ve temas R, yumuşak çene, yan falso sadece bantta, top-top 0.95 + stop atış, kayma→yuvarlanma→durma, tunneling yok, banttan dışarı itme, debug kapalı |
| `test_bant.py` | Bant yansıması: 4 bantta geliş açısı = yansıma açısı ve temas noktası; nişan çizgisinin her noktası gerçek motor yolunun üstünde (çoklu bant, falso, cep ağızları); cep açıklığı bant sayılmaz; ekran ölçüsünden bağımsız |
| `test_on_top.py` | 10 Top: dizilim, sıralı vuruş faulü, seçilen cep, şans eseri girme + devam/pas, 10 ile kazanma ve ödül, 10 geri konma, bant faulü, dokunarak seçim |
| `test_falso_cizgi.py` | surum-105 motor yolu (surum-108den beri çizilmez, aimPost): falsoya göre (takip/geri çekme/durdurma, eğri, bantta kırılma, sol/sağ falso), gerçek atış çizgiden gider, AIM_LEN 2–4 çap |
| `test_cikis.py` | surum-105: Ayarlar → Hesap → Çıkış Yap (gerçek dokunuş, iki dokunuşla onay) → giriş; açılışta giriş; tekrar girişte ilerleme korunur |
| `test_vurus_hissi.py` | surum-106: 10 aynı vuruş birebir aynı; kayma→yuvarlanma, sabit yavaşlama, tam durma; doku dönüşü yol/R; tekerlek 0,02°/px; güç çubuğu renk + iptal; debug mesafeleri |
| `test_referans_kiyas.py` | surum-109: açılış dağılımı (küme çözücü), tekli çarpışma aynı, yapışık toplar, referans videodaki gibi cebe giriş, ıstaka hemen kaybolur, çizgili top rengi |
| `test_sapma_kisa.py` | surum-108: sapma çizgisi düz, 90° teğet, 1,5 çap; falso/güç/Nişan değiştirmez; tam vuruşta yok; bantta biter; kalkık ıstakada da |
| `test_beyaz_top.py` | surum-110: yeni beyaz top — fildişi, 6 nokta (%12), 3B dönüşle yuvarlanma/falso, perspektif elips, arka yüz yok, hayalet top yarı saydam |
| `test_on_top_wpa.py` | surum-110: 10 Top tam WPA — cep elle, açılış kuralı (1 top / 4 bant), itme atışı, 3 faul = kayıp + uyarı, sayaç sıfırlama, masadan çıkan top, süre dolması faul |
| `test_efsanevi_kazanma.py` | surum-110: efsanevi ıstakalar kutu/sandıktan çıkmaz; sezon, turnuva, başarım, 5B çip ile mağaza (yayın hâli) |
| `test_fizik_110.py` | surum-110 fizik: köşe ağzı 1,75 çap, orta ağız 2,0, tam güç 3,0 masa boyu/sn, paralel 0,90; çene teması tek kez işlenir; surum-111 bant sonrası kısa kayma |

Yeni bir hata düzeltildiğinde, o hatanın geri gelmesini önleyen bir test buraya eklenir.
