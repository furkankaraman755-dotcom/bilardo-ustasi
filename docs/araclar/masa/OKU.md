# Masa görselini fizik geometrisine oturtma (surum-113 ölçüleri)

Şablon: `docs/bekleyen_gorseller/masa_sablon_2400x1319.png` — bant iç kenarı x 119–2281 / y 119–1200, köşe deliği merkez (85,85) çap 132, orta delik merkez (1200,60)/(1200,1259) çap 102, köşe çenesi bant hizasında 201'de başlayıp 45°, orta ağız 1133–1265.

1. `masa_olc.py` — her görselde bant iç kenarını (renk ölçütü tabloya göre `CRIT`) ve delik çemberlerini ölçer → `olcum.json`.
   Halkası olan desenlerde (bordo, mavi) `masa_halka_olc.py` deliği halkanın iç kenarından ölçer.
2. `masa_duzelt.py` — (a) eksen başına ölçek+kaydırma ile bant hizası, (b) her cepte radyal bükme (delik doğru yer/boy, halka bitişik; sadece ray tarafı ve delik içi bükülür, çuha bükülmez), (c) cep ağzı (iki çene arası) DÜZ çuha ile doldurulur (Furkan: çukur/gölge yok), (d) çene yüzüne bant renginde ince çizgi.
   Orta cepte `RING_Q` (ör. 1.45) halka + deliği birlikte ölçekler.
