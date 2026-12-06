# Video ölçüm araçları (referans kıyası 3, 6 Aralık 2026)
numpy + opencv + scipy ister (CI'da yok, sadece Claude'un ortamında). Klasör: video yanında `ref/`, `biz/`.
1. `track.py video.mp4 x0 y0 x1 y1 cikti.json` — köşe cep merkezleri (px) arası çuhada beyaz lekeler + hareket miktarı
2. `link.py ref|biz` — lekeleri izlere bağlar → `tracks.pkl`
3. `segs.py ref|biz` — hareket parçaları (süre, yol, en yüksek hız; birim top çapı = cep arası/33,4)
4. `twophase.py` — olaylar (bant/çarpışma) arası parçada kayma + yuvarlanma evresi uydurma
5. `strobe.py ref|biz '[[t0,süre],...]' cikti.jpg` — atış başına stroboskop görüntü (0,1 sn, mavi→kırmızı)
Not: 60 Hz oyun adımı varsayılır (aynı konum tekrarlayan kareler atılır). Bizim kayıtta kare atlaması olabilir → bizim değerler koddan doğrulanır.
