"""Haber içerikleri. Yeni haber eklemek için HABERLER listesinin başına bir sözlük ekle,
fotoğrafı assets/img/haber/<img>.jpg olarak koy ve build.py'yi çalıştır."""

KAT = {
    "turkiye": "Türkiye",
    "kimya": "Batarya kimyası",
    "pazar": "Pazar",
    "depolama": "Enerji depolama",
}

HABERLER = [
    {
        "slug": "byd-sodyum-iyon-depolama-yangin-testi",
        "kat": "depolama", "tarih": "2026-12-04", "tarih_tr": "4 Aralık 2026", "dk": 4,
        "baslik": "BYD'nin sodyum-iyon depolama kabini 22 saat süren yangın testinde yangını komşu kabine geçirmedi",
        "ozet": "Kabin bilerek tutuşturuldu, söndürme sistemi kapatıldı, içerisi 1.300 °C'yi aştı. Yan yana dizilen diğer kabinlerde hücreler gaz tahliye sıcaklığına bile ulaşmadı.",
        "img": "byd", "img_not": "Sertifika töreni. Fotoğraf: BYD / CnEVPost",
        "kaynak": ("CnEVPost", "https://cnevpost.com/2026/12/04/byd-sodium-ion-energy-storage-fire-test"),
        "govde": """
<p>BYD'nin enerji depolama birimi, sodyum-iyon hücreli depolama kabininin <b>UL 9540A</b> standardının 2026 sürümündeki büyük ölçekli yangın testini geçtiğini açıkladı. Şirkete göre bu belgeyi alan ilk sodyum-iyon depolama ürünü bu oldu. Standardın yeni sürümü, büyük ölçekli yangın testini ilk kez zorunlu hâle getiriyor.</p>
<h2>Test nasıl yapıldı?</h2>
<p>Test 26 Kasım'da BYD'nin kendi yangın araştırma laboratuvarında, CSA Group ve Çin Genel Sertifikasyon Merkezi (CGC) gözetiminde yapıldı. Kabinler gerçek sahadaki gibi dizildi: sağ, sol ve arka tarafta hiç boşluk yok, karşılıklı kabinler arasında 2,5 metre mesafe var.</p>
<p>Test kabini <b>%100 doluluğa</b> kadar şarj edildi. Aktif söndürme sistemi kapatıldı, ön kapaklar ve havalandırma panelleri açık bırakıldı. Hücreler ısıtılıp dışarıdan ateş verilerek sürekli bir yangın başlatıldı. Kabinin içi 1.300 °C'nin üzerine çıktı ve alevler <b>22 saat</b> boyunca sürdü.</p>
<p>BYD'nin açıklamasına göre yangın ilk kabinin içinde kaldı. Bitişikteki kabinlerde hücre sıcaklıkları, hücrelerin gaz tahliye etmeye başladığı eşiğe ulaşmadı.</p>
<div class="callout"><b>Neden önemli?</b> Depolama sahalarında asıl korku tek bir kabinin yanması değil, yangının zincirleme olarak bütün sahaya yayılmasıdır. Kabinler arasına boşluk koymadan bu sonucun alınması, aynı alana daha fazla kapasite sığdırmak anlamına geliyor.</div>
<h2>Sodyum-iyon nerede duruyor?</h2>
<p>Sistemde polianyonik sodyum-iyon hücreler kullanılıyor. Sodyum-iyon kimyası lityum gerektirmiyor, soğukta daha iyi çalışıyor ve termal olarak daha sakin kabul ediliyor. Karşılığında enerji yoğunluğu LFP'nin gerisinde. Bu yüzden ilk büyük kullanım alanı, ağırlığın pek önemli olmadığı sabit depolama sahaları oluyor.</p>
""",
    },
    {
        "slug": "turkiye-kasim-2026-elektrikli-otomobil-satislari",
        "kat": "turkiye", "tarih": "2026-12-02", "tarih_tr": "2 Aralık 2026", "dk": 3,
        "baslik": "Kasımda elektrikli satışları %8,7 düştü, pazar payı ise %22,1'e çıktı",
        "ozet": "Toplam otomobil pazarı %29,5 daralınca saf elektriklilerin payı bir yılda 5 puan arttı. Pay arttı ama satılan araç sayısı azaldı.",
        "img": "tr", "img_not": "Grafik: Yeşil Haber, ODMD verisi",
        "kaynak": ("Yeşil Haber", "https://yesilhaber.net/saf-elektrikli-otomobil-kasim-2026-satislari/"),
        "govde": """
<p>Otomotiv Distribütörleri ve Mobilite Derneği'nin (ODMD) 2 Aralık'ta paylaştığı verilere göre Türkiye'de kasımda <b>16.332</b> saf elektrikli otomobil satıldı. Bir yıl önce aynı ayda bu sayı 17.892'ydi. Düşüş %8,7.</p>
<p>Buna rağmen elektriklilerin yeni otomobil satışları içindeki payı <b>%17,1'den %22,1'e</b> çıktı. Bunun sebebi elektrikli satışlarının artması değil, genel pazarın çok daha sert küçülmesi. Toplam otomobil satışları 104.795'ten 73.905'e, yani %29,5 geriledi.</p>
<table>
<thead><tr><th>Kasım</th><th>2025</th><th>2026</th><th>Değişim</th></tr></thead>
<tbody>
<tr><td>Saf elektrikli otomobil</td><td>17.892</td><td>16.332</td><td>−%8,7</td></tr>
<tr><td>Toplam otomobil</td><td>104.795</td><td>73.905</td><td>−%29,5</td></tr>
<tr><td>Elektriklinin payı</td><td>%17,1</td><td>%22,1</td><td>+5 puan</td></tr>
</tbody></table>
<h2>16.332 mi, 16.381 mi?</h2>
<p>Bazı haberlerde 16.381 rakamı geçiyor. ODMD'nin “elektrik” başlığı, saf elektriklilerin yanında menzil uzatıcılı araçları da kapsıyor. Kasımda bu gruptan 49 araç satıldı. Yalnızca bataryalı elektrikli araçlardan söz ediyorsanız doğru sayı 16.332.</p>
<h2>Hibritlerde tablo karışık</h2>
<p>Toplam hibrit satışları %20,5 azalarak 27.268'e indi. Mild hibritler %5,2 artarken şarj edilebilir hibritler (PHEV) 5.556 adetten <b>217</b> adede düştü. Yani “hibrit” rakamının neredeyse tamamı prize takılmayan araçlardan oluşuyor.</p>
<p class="small">Bu oranlar yalnızca o ay satılan yeni araçları gösterir; trafikteki araç parkının dağılımı ayrı bir göstergedir.</p>
""",
    },
    {
        "slug": "kasim-2026-en-cok-satan-elektrikli-otomobiller",
        "kat": "turkiye", "tarih": "2026-12-02", "tarih_tr": "2 Aralık 2026", "dk": 3,
        "baslik": "Kasımın en çok satan elektriklileri: Togg ilk iki sırada, Model Y üçüncü",
        "ozet": "T10X 4.265, T10F 2.537 adet sattı. İki Togg modeli kasımdaki elektrikli satışlarının yaklaşık %42'sini aldı. Yılın sürprizi KGM Torres EVX.",
        "img": "tr2", "img_not": "Togg T10X. Fotoğraf: Volt Haber",
        "kaynak": ("Volt Haber", "https://volthaber.com/kasim-2026-en-cok-satan-elektrikli-otomobiller"),
        "govde": """
<p>EBS Danışmanlık'ın ODMD verilerinden derlediği model listesine göre kasım ayında Türkiye'de en çok satılan elektrikli otomobil yine <b>Togg T10X</b> oldu. Markanın fastback modeli T10F ikinci sıraya yerleşti.</p>
<table>
<thead><tr><th>#</th><th>Model</th><th>Kasım 2026</th></tr></thead>
<tbody>
<tr><td>1</td><td>Togg T10X</td><td>4.265</td></tr>
<tr><td>2</td><td>Togg T10F</td><td>2.537</td></tr>
<tr><td>3</td><td>Tesla Model Y</td><td>1.825</td></tr>
<tr><td>4</td><td>KGM Torres EVX</td><td>1.594</td></tr>
<tr><td>5</td><td>Hyundai Ioniq 3</td><td>1.261</td></tr>
<tr><td>6</td><td>Volvo EX30</td><td>966</td></tr>
</tbody></table>
<p>İki Togg modeli birlikte kasımda <b>6.802</b> adet sattı; bu, ayın elektrikli satışlarının yaklaşık %42'si demek.</p>
<h2>Yılın ilk 11 ayı</h2>
<p>Ocak–kasım döneminde de sıralamanın başı değişmiyor. T10X 30.344 adetle elektrikli satışlarının yaklaşık beşte birini tek başına aldı, T10F 20.645 adetle ikinci. Listenin en dikkat çeken ismi 13.753 adetle üçüncü sıradaki <b>KGM Torres EVX</b>. Mini Countryman 8.239 adetle dördüncü, Tesla Model Y 7.943 adetle beşinci.</p>
<p>Toplamda Togg, yılın ilk 11 ayında satılan elektrikli otomobillerin yaklaşık üçte birini sattı.</p>
<div class="callout"><b>Karşılaştır:</b> Listedeki araçların gerçek menzil, şarj ve ısı pompası bilgilerine <a href="../elektrikli-araclar.html">elektrikli araç veritabanımızdan</a> bakabilirsin.</div>
""",
    },
    {
        "slug": "factorial-altinci-otomobil-ortagi-kati-hal",
        "kat": "kimya", "tarih": "2026-12-01", "tarih_tr": "1 Aralık 2026", "dk": 5,
        "baslik": "Katı hâl yarışında Factorial altıncı otomobil üreticisiyle anlaştı",
        "ozet": "Adı açıklanmayan, dünyanın en büyük 10 üreticisinden biri Solstice hücrelerini test edecek. Hedef hücre seviyesinde 450 Wh/kg.",
        "img": "factorial", "img_not": "Factorial hücresi. Fotoğraf: Factorial Energy / NewMobility News",
        "kaynak": ("NewMobility News", "https://newmobility.news/en/2026/12/03/solid-state-battery-race-heats-up-as-us-factorial-secures-sixth-automaker/"),
        "govde": """
<p>ABD'li batarya geliştiricisi <b>Factorial Energy</b>, dünyanın en büyük 10 otomobil üreticisinden biriyle ortak geliştirme anlaşması imzaladığını 1 Aralık'ta duyurdu. Üreticinin adı açıklanmadı. Factorial'ın ortakları arasında zaten Mercedes-Benz, Stellantis, Hyundai, Kia ve Volkswagen'in batarya şirketi PowerCo bulunuyor.</p>
<p>Anlaşmaya göre Factorial, tamamen katı elektrolitli yeni nesil <b>Solstice</b> hücrelerini değerlendirme için bu üreticiye gönderecek. Şirket, Solstice için hücre seviyesinde 450 Wh/kg enerji yoğunluğu hedefliyor.</p>
<h2>Şu ana kadar ne gösterildi?</h2>
<p>Yolda test edilen araçlarda kullanılan FEST hücreleri aslında <b>yarı katı</b>: içlerinde hâlâ sıvı elektrolit bileşeni var. Bu hücrelerle donatılan modifiye bir Mercedes EQS, 2025'te Stuttgart'tan İsveç'in Malmö kentine tek şarjla 1.205 km gitti. Stellantis ise 375 Wh/kg yoğunluklu hücrelerde %15'ten %90'a 18 dakikalık şarj süresi doğruladı.</p>
<h2>Sürücüye ne kazandırır?</h2>
<p>Asıl kazanç rekor menzilden çok ağırlıkta. 80 kWh'lik bir paket 250 Wh/kg hücrelerle yaklaşık 320 kg hücre gerektirirken, 450 Wh/kg hücrelerle bu sayı 178 kg'a iner. Yani paket kasası ve soğutma hariç, sadece hücrelerde yaklaşık 140 kg tasarruf.</p>
<div class="callout"><b>Temkinli ol:</b> Katı hâl hücrelerin çalıştığını göstermek artık zor değil. Zor olan, milyonlarca hücreyi uygun maliyetle ve yüksek verimle üretmek. İlk uygulamaların pahalı, az sayıda üretilen modellerde görülmesi bekleniyor.</div>
""",
    },
    {
        "slug": "sne-research-ekim-2026-batarya-pazar-payi",
        "kat": "pazar", "tarih": "2026-12-02", "tarih_tr": "2 Aralık 2026", "dk": 4,
        "baslik": "CATL'in payı %38,4'e çıktı; LFP artık dünyadaki elektrikli araç bataryalarının %58,8'i",
        "ozet": "SNE Research'e göre ocak–ekim döneminde araçlara 1.142 GWh batarya takıldı. Araç başına ortalama batarya 40,2 kWh'e yükseldi.",
        "img": "sne", "img_not": "CATL fuar standı. Fotoğraf: China EV Home",
        "kaynak": ("China EV Home", "https://chinaevhome.com/2026/12/02/catl-extends-lead-as-global-ev-battery-usages-rise-21-4-in-first-10-months/"),
        "govde": """
<p>Güney Koreli araştırma şirketi SNE Research'ün verilerine göre 2026'nın ilk on ayında elektrikli, şarj edilebilir hibrit ve hibrit araçlara toplam <b>1.142,4 GWh</b> batarya takıldı. Bu, geçen yılın aynı dönemine göre %21,4 artış demek. Yalnızca ekimde 140,3 GWh ile büyüme %28,1'e çıktı.</p>
<h2>Bölgeler</h2>
<ul>
<li><b>Çin:</b> 654,1 GWh (+%16,7), dünya toplamının %57'si</li>
<li><b>Avrupa:</b> 249,1 GWh (+%34,6)</li>
<li><b>Çin dışındaki Asya:</b> 104,0 GWh (+%78,2)</li>
<li><b>Kuzey Amerika:</b> 96,2 GWh (−%20,6), ana pazarlar içinde tek düşen bölge</li>
</ul>
<h2>Üreticiler</h2>
<p><b>CATL</b> 438,7 GWh ile birinciliğini korudu ve payını %38,4'e çıkardı. <b>BYD</b> 178,2 GWh ve %15,6 payla ikinci. İkisinin toplam payı %54. İlk on üretici içinde yedi Çinli şirket var ve toplam payları %73,5. Listedeki Koreli ve Japon üç üreticinin payı ise %14'e geriledi.</p>
<h2>LFP'nin yükselişi</h2>
<p>Lityum demir fosfat (LFP) hücrelerin payı bir yılda %53,2'den <b>%58,8'e</b> çıktı. Aynı dönemde araç başına ortalama batarya kapasitesi 35,9 kWh'ten 40,2 kWh'e büyüdü. Takılan batarya miktarının araç satışlarından hızlı artmasının bir nedeni de bu.</p>
<p class="small">LFP ile NMC arasındaki farkları <a href="../sozluk.html#L">sözlükte</a> kısaca anlattık.</p>
""",
    },
    {
        "slug": "kati-hal-batarya-yarisi-2027-2028",
        "kat": "kimya", "tarih": "2026-12-01", "tarih_tr": "1 Aralık 2026", "dk": 5,
        "baslik": "Katı hâl batarya takvimi: kim, ne zaman, hangi araçta?",
        "ozet": "Toyota 2028 sonunu, BYD ve Chery 2027'yi işaret ediyor. Greater Bay Technology üretime başladı. CATL ise acele etmemekten yana.",
        "img": "goauto", "img_not": "Batarya modülleri. Fotoğraf: GoAuto",
        "kaynak": ("GoAuto", "https://www.goauto.com.au/news/general-news/solid-state-battery-race-gathers-pace/2026-12-01/101229.html"),
        "govde": """
<p>Katı hâl bataryalar laboratuvardan çıkıp araç testlerine ve pilot üretime geçiyor. Son açıklamalarda 2027 ve 2028 yılları öne çıkıyor. Kim nerede duruyor, kısaca toparladık.</p>
<table>
<thead><tr><th>Şirket</th><th>Durum</th><th>Hedef</th></tr></thead>
<tbody>
<tr><td>Toyota</td><td>Idemitsu ile katı elektrolit, Sumitomo Metal Mining ile katot tedariki</td><td>2028 sonuna kadar bir modelde</td></tr>
<tr><td>BYD</td><td>Katı hâl bataryalı araç sözü</td><td>2027 (geniş kullanım daha sonra)</td></tr>
<tr><td>Chery</td><td>“Rhino S” hücre, 400 Wh/kg</td><td>2027'de araç doğrulaması</td></tr>
<tr><td>Greater Bay Technology</td><td>Guangzhou'da hücre üretimi başladı, yılda 1 GWh</td><td>4 GWh'e genişleme</td></tr>
<tr><td>VW / PowerCo</td><td>QuantumScape lisansı, yılda 85 GWh'e kadar</td><td>Pilot hat çalışıyor</td></tr>
<tr><td>Mercedes-Benz</td><td>Factorial ve ProLogium hücreleri test ediliyor</td><td>—</td></tr>
<tr><td>BMW</td><td>Solid Power hücreli i7 test aracı, Samsung SDI ortaklığı</td><td>—</td></tr>
<tr><td>Nissan</td><td>Yokohama pilot hattı 2025'ten beri çalışıyor</td><td>2028 mali yılı</td></tr>
</tbody></table>
<h2>Frenleyen ses</h2>
<p>Dünyanın en büyük batarya üreticisi CATL'in başkanı Robin Zeng, haziranda büyük ölçekli ticarileşmenin hâlâ birkaç yıl uzakta olduğunu söylemişti. Üstelik LFP gibi bugünkü kimyalar da ucuzlayıp gelişmeye devam ediyor. Katı hâl hücreler hareket eden bir hedefi kovalıyor.</p>
<div class="callout"><b>Yarı katı ile tam katı aynı şey değil.</b> Bugün yolda test edilen hücrelerin önemli bir kısmı hâlâ az miktarda sıvı elektrolit içeriyor. Haberlerde “katı hâl” ifadesini görünce hangisinin kastedildiğine bakmak gerek.</div>
""",
    },
    {
        "slug": "sodyum-iyon-70-gwh-tedarik-anlasmasi",
        "kat": "kimya", "tarih": "2026-11-13", "tarih_tr": "13 Kasım 2026", "dk": 4,
        "baslik": "Sodyum-iyon ticari üretime geçiyor: 70 GWh'i aşan tedarik anlaşması var",
        "ozet": "Wood Mackenzie'ye göre lider üreticiler 2026 sonunda hücre maliyetinde LFP'yi yakalayacak. Modül ve sistem seviyesinde eşitlik ise 2030 sonrasında bekleniyor.",
        "img": "na", "img_not": "CATL sodyum-iyon hücreleri. Fotoğraf: CATL / The Driven",
        "kaynak": ("The Driven", "https://thedriven.io/2026/11/13/sodium-ion-batteries-gain-ground-with-more-than-70-gwh-in-supply-deals/"),
        "govde": """
<p>Enerji analiz şirketi Wood Mackenzie'nin yeni raporuna göre sodyum-iyon bataryalar için imzalanmış tedarik anlaşmaları <b>70 GWh</b>'i geçti. Şirket, sektörün önde gelen üreticilerinin 2026 sonunda <b>hücre maliyetinde LFP ile eşitlenmesini</b> bekliyor. Modül ve tam sistem maliyetinde eşitlik için ise 2030 sonrası öngörülüyor.</p>
<h2>Sodyumun avantajı ne?</h2>
<p>Sodyum-iyon hücreler lityum yerine bol ve ucuz bulunan sodyum kullanıyor. Rapor üç güçlü yanı öne çıkarıyor: tedarik zinciri güvenliği, uzun çevrim ömrü ve geniş çalışma sıcaklığı aralığı. Özellikle soğuk havada LFP'den daha iyi performans göstermesi dikkat çekiyor.</p>
<h2>Kapasite kimde?</h2>
<p>Rapora göre BYD'nin Çin'de 30 GWh planlanmış sodyum-iyon üretim kapasitesi var. CATL de en az 1 GWh hedefliyor. Wood Mackenzie'nin depolama analizine göre sodyum-iyon sistemlerin ilk yatırım maliyeti daha yüksek, ancak 20 yıllık sahip olma ve işletme maliyeti yaklaşık <b>%21 daha düşük</b>.</p>
<div class="callout"><b>Otomobilde durum:</b> Enerji yoğunluğu hâlâ LFP'nin gerisinde olduğu için sodyum-iyon ilk olarak sabit depolamada ve küçük, uygun fiyatlı şehir araçlarında yaygınlaşıyor.</div>
""",
    },
    {
        "slug": "maxell-kati-hal-batarya-endustriyel-plc",
        "kat": "kimya", "tarih": "2026-12-03", "tarih_tr": "3 Aralık 2026", "dk": 3,
        "baslik": "Katı hâl batarya fabrikaya girdi: Maxell hücresi Yokogawa'nın yeni kontrol sisteminde",
        "ozet": "−20 °C ile 70 °C arasında çalışan şarj edilebilir hücre, endüstriyel kontrolörlerde tek kullanımlık pillerin yerini alıyor.",
        "img": "maxell", "img_not": "Temsilî görsel. Kaynak: Interesting Engineering",
        "kaynak": ("Interesting Engineering", "https://interestingengineering.com/energy/japan-industrial-computer-adopts-solid-state-battery"),
        "govde": """
<p>Katı hâl bataryaların ilk ticari adresi otomobil olmayabilir. Japon elektronik şirketi <b>Maxell</b>, seri üretimdeki tamamen katı hâl şarj edilebilir bataryasının Yokogawa Electric'in yeni programlanabilir mantık denetleyicisinde (PLC) kullanılacağını açıkladı. Bu teknolojinin bu sektördeki ilk kullanımı.</p>
<h2>Ne işe yarayacak?</h2>
<p>PLC'ler fabrikalarda makineleri ve süreçleri yöneten endüstriyel bilgisayarlar. Elektrik kesildiğinde saat ve zaman bilgisini korumak için içlerinde küçük bir yedek pil bulunur. Bu piller şimdiye kadar çoğunlukla şarj edilemeyen tiplerdi ve cihazın ömrü boyunca birkaç kez değiştirilmeleri gerekiyordu.</p>
<p>Maxell'in hücresi yaklaşık <b>−20 °C ile 70 °C</b> arasında kararlı çalışıyor. Bu sayede soğuk bölgelerde, sıcak tesislerde ve deniz ortamında daha az bakım gerektiren bir çözüm sunuyor. Şirket, pil değişimi işçiliğinin, nakliyesinin ve atığın azalmasıyla toplam sahip olma maliyetinin düşeceğini söylüyor.</p>
<div class="callout"><b>Neden ilginç?</b> Küçük, yüksek değerli ve uzun ömür isteyen uygulamalar, katı hâl hücreler için ideal bir başlangıç noktası. Otomobil ölçeğindeki üretim sorunları çözülürken teknoloji bu tür nişlerde olgunlaşıyor.</div>
""",
    },
]
