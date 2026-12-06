# Claude için

Bu proje Blackball Arena mobil bilardo oyunudur. Yeni hesap/yeni sohbet ise önce **docs/DEVIR_TESLIM.md** (devir teslim özeti). İşe başlamadan önce **docs/PROJE_NOTLARI.md** dosyasını oku:
proje özeti, kullanıcının kuralları, kod yapısı, sürüm geçmişi ve yaşanan hatalar oradadır.
Sıradaki işler ve durum takibi için **docs/YOL_HARITASI.md** defterini oku; hangi fazda olduğumuz orada yazar.
Oturum oturum yapılacak somut görevler **docs/GOREV_HARITASI.md** içindedir; "Sıradaki görev" bölümünden devam et, biten görevi ✅ işaretle.

Kısa kurallar:
- Kullanıcıyla Türkçe konuş. Kullanıcı sadece telefondan çalışıyor.
- "Bekle / başlama / not al" → sadece not al. "Başla" → uygula.
- Başka hiçbir özelliğin ayarını bozma. Yeni özellikleri mümkünse sona eklenen betiklerle (sarmalayarak) ekle.
- Ekranlar kullanıcının görsellerinden parçalanarak, tam ekran yapılır.
- Görseller `a/` klasörüne dosya olarak konur (HTML'e base64 gömülmez).
- Her işten sonra: test et → commit → push → CI (`surum-N`) → indirme bağlantısını ver.
- Her sürümden sonra docs/PROJE_NOTLARI.md ve docs/YOL_HARITASI.md güncellenir.
- Başka bir sohbet de bu depoda çalışıyor olabilir: işe başlamadan önce `git pull` yap.
- **ZORUNLU (Furkan, 06.12.2026):** Yapılan **her** işlemden sonra (kod, not alma, karar, görsel, sürüm — küçük de olsa) **docs/DEVIR_TESLIM.md** güncellenir: §0 "Son durum" ve §9 "İşlem günlüğü"ne **ne yapıldı** ve **sırada ne var** yazılır, commit + push edilir (`[skip ci]`). Unutulmaz.
