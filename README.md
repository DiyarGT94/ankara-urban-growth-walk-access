# Urban growth and walking access to transit in western Ankara, 2015–2025

Code for my GEO 403E course team project at Istanbul Technical University (fall 2026). It rebuilds every map, table and GeoPackage of the final presentation and poster from open data.

**Author:** Diyar Öztürk. The code in this repository is my own work. It was written for a course team project (team 6); the other students' names are left out.

## Method

1. **Boundaries** of the study districts (`s01_boundaries.py`, Nominatim).
2. **Landsat 8/9 Collection 2 Level-2** scenes from Microsoft Planetary Computer (`s02_landsat.py`).
3. **Random Forest** land-cover classification trained on ESA WorldCover 2020 labels, with a probability rule and a minimum mapping unit (`s03_classify.py`).
4. **Change detection**, 2015 → 2025 (`s04_change.py`).
5. **OpenStreetMap** walking network and transit stops through Overpass (`s05_osm.py`).
6. **Walking time** to the nearest bus, metro or rail stop with multi-source Dijkstra in SciPy (`s06_walk_access.py`).
7. **Overlay statistics** and **maps** (`s07_overlay_stats.py`, `s08_maps.py`).

`run_all.py` runs the whole chain; `pack_results.py` zips the outputs. The project found 23.2 km² of new built-up land between 2015 and 2025 and tested its walking access to transit. Metadata follow ISO 19115-1; data quality is reported to ISO 19157.

## Run it

- **Google Colab:** open `run_in_colab.ipynb` and run the cells in order.
- **Your own computer:** `conda env create -f environment.yml`, `conda activate geo403e`, then `python run_all.py`.
- **Tests:** `pytest tests`

Internet access is needed (Planetary Computer, Overpass, Nominatim); no account or API key. A full run takes about one to two hours. Detailed instructions in Turkish: [README.tr.md](README.tr.md).

## Data and licences

Landsat (USGS, public domain) · ESA WorldCover 2020 (CC BY 4.0) · OpenStreetMap contributors (ODbL). Maps made from these data must keep the attributions.

More on the project: https://diyargt94.github.io/project.html?p=2026-12-ankara-urban-growth-walk-access
