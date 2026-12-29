# Yeni mahalleler toplu taşımaya yürüyebiliyor mu? Batı Ankara, 2015–2025: kod

**Proje sayfası:** https://diyargt94.github.io/p/2026-12-ankara-urban-growth-walk-access/ · Diyar Öztürk'ün portfolyosu [GT94](https://diyargt94.github.io)'ün bir parçası

Tek komut, açık uydu ve sokak verisinden bitmiş çalışmayı üretir: Sincan, Etimesgut ve Yenimahalle nerede büyüdü, yeni alanlar durağa yürüyerek ne kadar uzak ve bu sonuç ne kadar kesin. İlk Landsat sahnesinden dört poster haritasına kadar hiçbir şey elle tıklanmaz ya da çizilmez.

## 1. Bir dakikada, internetsiz dene

```bash
pip install -r requirements.txt
python demo.py
```

Demo küçük bir kasaba uydurur ve onu 4, 6, 7 ve 8. konuların gerçek koduna verir. Haritalar `demo_output/outputs/maps` klasörüne yazılır.

## 2. Çalışmanın tamamı

İnternet gerekir (Planetary Computer, Overpass, Nominatim); hesap veya API anahtarı gerekmez. Toplam süre yaklaşık 1–2 saat.

```bash
python run_all.py             # bütün konular
python run_all.py --list      # konuları göster
python run_all.py --from 5    # 5. konudan devam et
python run_all.py --only 8    # yalnız haritaları yeniden çiz
python pack_results.py        # haritalar ve tablolar tek dosyada: results.zip
python -m pytest              # 13 test geçmeli
```

- **GitHub'ın sunucusunda:** Actions › Full run › Run workflow. Haritalar ve tablolar çalıştırmanın sayfasına eklenir. 27 Aralık 2026'da bütün çalışma [bu yolla sıfırdan tekrarlandı](https://github.com/DiyarGT94/ankara-urban-growth-walk-access/actions/runs/52119214464): 1 saat 49 dakika, 23,2 yerine 23,3 km² yeni yapılaşma, tablodaki bütün yüzdeler aynı.
- **Google Colab'da:** `run_in_colab.ipynb` dosyasını Colab'da açıp hücreleri sırayla çalıştırın.
- **conda ile:** `conda env create -f environment.yml`, `conda activate geo403e`.

Bir konu hata verirse ekranda devam komutu yazar. Ekrana yazılan her şey `outputs/run_log.txt` dosyasına da kaydedilir.

## 3. Konular ve otomasyon

| | Konu | Kendiliğinden yaptığı iş | Dosya | Süre |
|---|---|---|---|---|
| 1 | Çalışma alanı | İlçe sınırlarını bulur (Nominatim), üzerine ortak 30 m grid kurar | `s01_boundaries.py` | < 1 dk |
| 2 | Uydu görüntüleri | Kullanılabilir bütün Landsat 8/9 sahnelerini bulur, bulutu maskeler, 3 dönem × 2 mevsim medyan kompozit üretir | `s02_landsat.py` | ~40 dk |
| 3 | Arazi örtüsü | Eğitim hücrelerini WorldCover'dan kendisi seçer, Random Forest'ı (300 ağaç) eğitir, doğruluğunu ölçer, üç yılın haritasını çıkarır | `s03_classify.py` | 10–30 dk |
| 4 | Kentsel büyüme | Değişim kuralını uygular, 0,45 ha altındaki parçaları atar, ilçe tablosunu yazar | `s04_change.py` | < 2 dk |
| 5 | Sokaklar ve duraklar | Yürüme ağını, durakları ve otobüs hatlarını parçalar hâlinde indirir; bir sunucu yanıt vermezse diğerine geçer | `s05_osm.py` | 20–40 dk |
| 6 | Yürüme süresi | Her sokak düğümünden durağa en kısa yürüyüşü bulur: üç durak senaryosu, üç hız | `s06_walk_access.py` | 2–5 dk |
| 7 | Erişim ve kesinlik | Büyüme ile yürüme süresini çakıştırır: ilçe payları, hız testi, her senaryoda kalan boşluklar | `s07_overlay_stats.py` | < 2 dk |
| 8 | Haritalar | Dört poster haritasını ve senaryo grafiğini çizer | `s08_maps.py` | < 1 dk |

Tüm parametreler `config.py` içinde (epok yılları, mevsim tarihleri, eşikler, hızlar).

## 4. Çıktılar ve sunumdaki karşılıkları

| Çıktı | Sunum / poster |
|---|---|
| `outputs/maps/a_urban_growth.png` | Poster (a), slayt 11 |
| `outputs/maps/b_walking_time.png` | Poster (b), slayt 12 |
| `outputs/maps/c_spatial_mismatch.png` | Poster (c), slayt 13 |
| `outputs/maps/d_robustness.png` | Poster (d), slayt 14 |
| `outputs/maps/e_stop_scenarios.png` | Slayt 14 ve poster: üç senaryolu çubuk grafik |
| `outputs/tables/accuracy.json` | Slayt 10: OA, kappa, sınıf bazında P/R/F1, built/non-built, iterasyonlar |
| `outputs/tables/feature_importance.csv` | "Neden NDVI?" cevabı (ΔNDVI sırası) |
| `outputs/tables/change_noise.json` | Gürültü oranı (sahte kayıp / kazanç) |
| `outputs/tables/urban_growth.csv` | Slayt 11 tablosu |
| `outputs/tables/walk_access.csv` | Slayt 12–14: durak sayıları, ≤5/10/15 dk, üst sınır, sağlam alanlar |
| `outputs/tables/speed_sensitivity.csv` | 1,0 / 1,2 / 1,4 m/s duyarlılığı |
| `outputs/tables/landsat_scenes.csv` | Kullanılan tüm Landsat sahneleri (tarih, uydu, bulut %) |
| `outputs/geo403e_g6.gpkg` | Slayt 7: district, new_builtup_patch, transit_stop, walk_edge, catchment, coverage_stat |
| `data/*.tif` | landcover_*, p_builtup_*, urban_change, walk_class_*, mismatch, robustness rasterları |

Konsol çıktısı da şunları yazar: eğitim/test hücre sayısı, OSM yol sayısı ve km, düğüm/kenar
sayısı, ham OSM durak nesnesi sayısı ve birleştirilmiş durak sayısı, snap edilen durak sayısı.

## 5. Önemli notlar

- **Sayılar sunumdakilerle birebir aynı çıkmayabilir.** OSM her gün güncellenir; Landsat sahne
  seçimi ve RF rastgeleliği sonucu biraz değiştirir. Sunum ve posterdeki tüm sayıları bu kodun
  ürettiği tablolardan güncelleyin.
- **Dijkstra bir kez çalışır.** Yürüme hızı sabit olduğu için mesafe (metre) bir kez hesaplanır,
  her hız için süre = mesafe / v. Matematiksel olarak "her hız için ayrı çalıştırma" ile aynıdır.
- **Çok kaynaklı Dijkstra:** tüm duraklara bağlı sanal bir "süper kaynak" düğümü eklenir; kenar
  ağırlığı durağın snap mesafesidir. Tek çalıştırmada her düğümün en yakın durağa mesafesi bulunur.
- **Üç durak senaryosu (slayt 14):** (1) yalnız OSM durakları; (2) + OSM otobüs hattı
  (route=bus) üzerindeki her düğümde durak; (3) üst sınır: + trunk/primary/secondary/tertiary
  yollardaki her düğümde durak. Harita (d) 1 ile 3'ü karşılaştırır.
- **Durak sayısı:** `transit_stop` katmanı, aynı türden 30 m'den yakın OSM nesnelerinin (direk +
  peron + stop_position) birleştirilmiş hâlidir. Ham sayı konsolda ayrıca yazılır.
- Haritalar matplotlib ile çizilir. Poster düzeni için GeoTIFF ve GeoPackage QGIS 3'te de açılabilir.

## 6. Kaynaklar

Breiman 2001 (RF) · Dijkstra 1959 · Tucker 1979 (NDVI) · Zha vd. 2003 (NDBI) ·
Zanaga vd. 2021 (WorldCover) · Boeing 2017 (OSMnx) · Veri: USGS Landsat C2 L2,
ESA WorldCover 2020, © OpenStreetMap katkıcıları (ODbL).

GEO 403E dersi ekip projesi için yazıldı; diğer öğrencilerin adları çıkarıldı. Kod, Anthropic'in yapay zekâ modeli Claude'un yardımıyla geliştirildi. Lisans: MIT.
