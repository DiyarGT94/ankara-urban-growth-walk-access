# GEO403E Grup 6 – Ankara kentsel büyüme ve yürüme erişimi: kod

Sunum ve posterdeki 4 haritayı, tabloları ve GeoPackage'ı baştan üreten Python kodu.
Yöntem slaytlardakiyle aynı: Landsat 8/9 C2 L2 (Planetary Computer) → Random Forest
(WorldCover 2020 etiketleri) → olasılık kuralı + MMU → OSM yürüme ağı → çok kaynaklı
Dijkstra (SciPy) → overlay.

## 1. Çalıştırma: iki seçenek

İnternet gerekir (Planetary Computer, Overpass, Nominatim); hesap veya API anahtarı gerekmez.
Toplam süre yaklaşık 1–2 saat.

### Seçenek A – Google Colab (önerilen, kurulum yok)

1. Google Drive'a `run_in_colab.ipynb` dosyasını yükleyin, çift tıklayıp Colab'da açın.
2. Hücreleri sırayla çalıştırın: Drive bağlama → zip yükleme → paket kurulumu → `run_all.py` → `pack_results.py`.
3. Son hücre `results_for_claude.zip` dosyasını indirir.

### Seçenek B – Kendi bilgisayarınız (conda)

[Miniforge](https://github.com/conda-forge/miniforge) kurun, "Miniforge Prompt"u açın:

```bash
cd geo403e_g6_kod
conda env create -f environment.yml
conda activate geo403e
python -m pytest tests        # 9 test geçmeli
python run_all.py             # tüm adımlar
python pack_results.py        # results_for_claude.zip
```

Bir adım hata verirse ekranda devam komutu yazar, örneğin `python run_all.py 5`.
Ekrana yazılan her şey `outputs/run_log.txt` dosyasına da kaydedilir.

## 2. Adımlar

| Adım | Dosya | Ne yapar | Yaklaşık süre |
|---|---|---|---|
| 1 | `s01_boundaries.py` | İlçe sınırları (Nominatim), 30 m ortak grid | < 1 dk |
| 2 | `s02_landsat.py` | 3 epok × 2 mevsim medyan kompozit, bulut maskesi | ~40 dk |
| 3 | `s03_classify.py` | WorldCover saf hücreleri, RF (300 ağaç), doğruluk, P(built) haritaları | 10–30 dk |
| 4 | `s04_change.py` | Yeni yapılaşma kuralı, MMU, ilçe büyüme tablosu | < 2 dk |
| 5 | `s05_osm.py` | OSM yürüme ağı, duraklar ve otobüs hatları (250 km² parçalar, mirror değişimi) | 20–40 dk |
| 6 | `s06_walk_access.py` | Durak snap ≤150 m, Dijkstra, 30 m yürüme süresi | 2–5 dk |
| 7 | `s07_overlay_stats.py` | Overlay, kapsama yüzdeleri, hız duyarlılığı, sağlamlık | < 2 dk |
| 8 | `s08_maps.py` | Poster haritaları (a)–(d) ve senaryo grafiği (e), 300 dpi PNG | < 1 dk |

Tüm parametreler `config.py` içinde (epok yılları, mevsim tarihleri, eşikler, hızlar).

## 3. Çıktılar ve sunumdaki karşılıkları

| Çıktı | Sunum / poster |
|---|---|
| `outputs/maps/a_urban_growth.png` | Poster (a), slayt 11 |
| `outputs/maps/b_walking_time.png` | Poster (b), slayt 12 |
| `outputs/maps/c_spatial_mismatch.png` | Poster (c), slayt 13 |
| `outputs/maps/d_robustness.png` | Poster (d), slayt 14 |
| `outputs/maps/e_stop_scenarios.png` | Slayt 14 ve poster: üç senaryolu çubuk grafik |
| `outputs/tables/accuracy.json` | Slayt 10: OA, kappa, sınıf bazında P/R/F1, built/non-built, iterasyonlar (C2) |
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

## 4. Önemli notlar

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

## 5. Kaynaklar

Breiman 2001 (RF) · Dijkstra 1959 · Tucker 1979 (NDVI) · Zha vd. 2003 (NDBI) ·
Zanaga vd. 2021 (WorldCover) · Boeing 2017 (OSMnx) · Veri: USGS Landsat C2 L2,
ESA WorldCover 2020, © OpenStreetMap katkıcıları (ODbL).
