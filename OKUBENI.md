# yenipil.com — site dosyaları

Pil, batarya ve elektrikli araçlar üzerine **statik** haber, rehber ve veri sitesi.
Tasarım insideevs.com tarzında, tek yazı tipi (Lexend). Bağımlılık yok: düz HTML + CSS + vanilla JS.

## Sayfalar
| Dosya | Ne |
|---|---|
| `index.html` | Ana sayfa: manşet haber, son haberler, menzil/verimlilik sıralaması, veritabanı bandı |
| `haberler.html`, `haber/*.html` | Haber listesi (kategori sekmeli) ve haber sayfaları (fotoğraflı, kaynaklı) |
| `elektrikli-araclar.html` | ev-database tarzı araç listesi: filtre, sıralama, fiyatsız (1.559 araç) |
| `arac/<id>-<ad>.html` | Her araç için ayrıntılı teknik sayfa |
| `rehberler.html`, `makale/*.html` | Rehber arşivi ve uzun yazılar |
| `sozluk.html`, `hakkinda.html` | Sözlük ve hakkında |

## Sayfalar elle değil, betikle üretilir
Bütün HTML'ler `_kaynak/` içindeki Python betiklerinden çıkar. Bir şeyi değiştirdikten sonra:
```bash
python3 _kaynak/build.py
```
| Dosya | Ne |
|---|---|
| `_kaynak/sablon.py` | Ortak üst menü, Gündem şeridi, alt bilgi |
| `_kaynak/haberler.py` | **Haber metinleri.** Yeni haber = listeye bir kayıt + `assets/img/haber/<ad>.jpg` |
| `_kaynak/sayfalar.py` | Ana sayfa, haberler, rehberler, makale, sözlük, hakkında |
| `_kaynak/ev.py` | Araç verisini Türkçeleştirir, `arac/` sayfalarını ve `assets/data/evs.js`'i üretir |
| `_kaynak/veri/` | ev-database'den çekilmiş ham veri (`list.json`, `detail.json`) ve eski içerikler |
| `_kaynak/parse_list.py`, `parse_detail.py` | ev-database HTML'ini JSON'a çeviren ayrıştırıcılar |

Tasarım: `assets/css/style.css` (renkler en üstte değişken olarak). JS: `assets/js/main.js` (menü, arama),
`assets/js/ev.js` (araç listesi).

## Yerelde açmak
```bash
python3 -m http.server 8099
```
Sonra tarayıcıda `http://localhost:8099`.

## Görseller ve kaynaklar
Araç teknik verileri ve fotoğrafları EV Database'den (ev-database.org), haber fotoğrafları
haberin kaynağından alındı; her haberin altında kaynak ve fotoğraf notu var. Site ticari
yayına geçerse bu görsellerin kullanım izinlerine yeniden bakılmalı.

## Alan adını bağlamak (yenipil.com)
Squarespace bu statik siteye uygun değil. Önerilen ücretsiz yol:
1. **Netlify** → "Add new site" → "Deploy manually" → `yenipil` klasörünü sürükle-bırak
   (`_kaynak` klasörünü yüklemeye gerek yok).
2. Netlify'da **Domains → Add custom domain → `yenipil.com`**.
3. **Natro** DNS: ya nameserver'ları Netlify'ınkilerle değiştir ya da `A` kaydı + `www` için `CNAME` ekle.
4. HTTPS sertifikası otomatik gelir.
