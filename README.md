# Elephant Movement Range and Land Use/Land Cover Change Analysis in Tanzania

## Project Overview

This project analyzes the spatial distribution of African elephant (*Loxodonta africana*) movement ranges in Tanzania, focusing on the proportion of elephant habitat inside and outside protected areas (PAs), and examines land use/land cover (LULC) changes from 2001 to 2020 using MODIS satellite data.

### Key Objectives

1. **Proportion Analysis**: Calculate the proportion of elephant movement range inside and outside protected areas in Tanzania.
2. **LULC Change Detection**: Analyze land use/land cover transitions from 2001 to 2020 using MODIS MCD12Q1 data.
3. **Agricultural Expansion Analysis**: Quantify cropland expansion and settlement growth in elephant habitats outside protected areas.

## Project Structure

```
.
├── README.md
├── requirements.txt
├── isp.ipynb                           # Main analysis notebook
├── preliminary_work.py                 # Initial preprocessing scripts, to determine which species to use for the study
├── isp_env/                            # Virtual environment directory
├── datasets/
│   ├── elephant_range/                 # Extracted elephant range shapefiles
│   ├── elephant_range_raw/             # Raw IUCN mammal movement data
│   ├── elephant_range_inside_pa/       # Elephant range within PAs
│   ├── elephant_range_outside_pa/      # Elephant range outside PAs
│   ├── elephant_range_reprojected_clipped/
│   ├── elephant_range.gpkg
│   ├── pa_boundary/                    # Protected areas shapefiles
│   ├── pa_boundary.gpkg
│   ├── pa_reprojected_clipped/
│   ├── tanzania_boundary/              # Tanzania boundary shapefiles
│   └── modis/                          # MODIS LULC raster data
├── mammals/                            # Species data CSVs
│   ├── tanzania_all_species_full.csv
│   ├── tanzania_endangered_species_full.csv
│   ├── tanzania_endangered_species_list.csv
│   └── tanzania_species_list.csv
├── analysis/                           # Analysis scripts and outputs
└── results/
    ├── land_change_modis/
    │   └── objective_2/
    │       ├── change_matrix_named.csv
    │       ├── clean_lulc_categories.csv
    │       ├── lulc_single_bar_with_km2_labels.png
    │       └── lulc_transition_heatmap_log.png
    │   └── objective_3/
    │       ├── cropland_settlement_proportions.png
    │       └── obj3_cropland_settlement_stats.csv
    └── proportion_analysis/
        ├── proportion_analysis_in_out.cpg
        ├── proportion_analysis_in_out.dbf
        ├── proportion_analysis_in_out.prj
        ├── proportion_analysis_in_out.shp
        ├── proportion_analysis_in_out.shx
        └── proportion_analysis_pie_chart.png
```


## Requirements

### System Requirements

- Python 3.10 or higher
- macOS, Linux, or Windows
- Enough free disk space for datasets (a few GB)

### Python Dependencies

**requirements.txt** with specific versions:

```txt
# Core numerical and data libraries
numpy>=1.24.0
pandas>=2.0.0

# Geospatial libraries
geopandas>=1.1.0
shapely>=2.0.0
pyproj>=3.5.0
fiona>=1.8.21

# Raster processing
rasterio>=1.3.9
rioxarray>=0.15.0
xarray>=2023.1.0
rasterstats>=0.19.0

# Visualization
matplotlib>=3.7.0
seaborn>=0.13.0

# Utilities
tqdm>=4.65.0

pyogrio>=0.7.0
```


## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Create Virtual Environment

```bash
python3 -m venv isp_env
source isp_env/bin/activate  # On Windows: isp_env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Alternative:**
```bash
conda create -n isp_env python=3.10
conda activate isp_env
conda install -c conda-forge geopandas rasterio rioxarray matplotlib seaborn tqdm rasterstats
```

### 4. Install Jupyter Kernel (for notebook)

```bash
python -m ipykernel install --user --name=isp_env --display-name="Python (isp_env)"
```


## Data Sources

### Required Datasets

You must download the following datasets and place them in the specified directories:

1. **Natural Earth Countries** (Tanzania boundary)
   - Source: [Natural Earth](https://www.naturalearthdata.com/)
   - File: `ne_110m_admin_0_countries.shp`
   - Place in: `datasets/tanzania_boundary_raw/`

2. **WDPA Protected Areas** (Tanzania)
   - Source: [Protected Planet](https://www.protectedplanet.net/)
   - Files: 
     - `WDPA_WDOECM_Oct2025_Public_TZA_shp-polygons.shp`
     - `WDPA_WDOECM_Oct2025_Public_TZA_shp-polygons2.shp`
     - `WDPA_WDOECM_Oct2025_Public_TZA_shp-polygons3.shp`
   - Place in: `datasets/pa_boundary_raw/`

3. **IUCN Mammal Movement Ranges**
   - Source: [IUCN Red List](https://www.iucnredlist.org/resources/spatial-data-download)
   - File: `MAMMALS_TERRESTRIAL_ONLY.shp`
   - Place in: `datasets/elephant_range_raw/`

4. **MODIS Land Cover (MCD12Q1)**
   - Source: Google Earth Engine (see GEE Scripts section)
   - Files:
     - `LULC_2001_MODIS.tif`
     - `LULC_2020_MODIS.tif`
   - Place in: `datasets/modis/`


## Google Earth Engine Scripts

Two GEE scripts are provided in the project documentation:

### Script 1: LULC Change Analysis (Objective 2)

This script:
- Loads MODIS MCD12Q1 land cover data for 2001 and 2020
- Creates grouped change categories (forest loss, cropland gain, urban expansion, etc.)
- Generates visualizations and exports change matrices

**Usage:**
1. Log in to [Google Earth Engine Code Editor](https://code.earthengine.google.com/)
2. Copy the code from the first GEE script document
3. Paste into the code editor and run
4. Export the generated rasters to Assets and download

### Script 2: Cropland and Settlement Analysis (Objective 3)

This script:
- Extracts cropland and settlement layers from MODIS data
- Identifies historic, new, abandoned, and remained croplands
- Converts rasters to vector shapefiles for further analysis

**Usage:**
1. Copy the code from the second GEE script document
2. Paste into GEE Code Editor and run
3. Export results to Google Drive folder `isp_obj3`


## Methodology

### Phase 1: Data Preprocessing

1. **Extract Tanzania boundary** from Natural Earth dataset
2. **Merge protected area shapefiles** (3 parts)
3. **Extract elephant movement range** from IUCN mammal dataset
4. **Reproject all datasets** to consistent coordinate systems:
   - Africa Albers Equal Area (for area calculations)
   - UTM Zone 36/37 South (for Tanzania)

### Phase 2: Spatial Overlay Analysis

**A: ArcGIS Online** (requires ArcGIS Online access)

1. Upload `elephant_range.shp` and `pa_boundary.shp`
2. Use **Overlay Layers** tool:
   - **Intersect** → `elephant_range_inside_pa.shp`
   - **Erase** → `elephant_range_outside_pa.shp`
3. Export results

**B: Python (in notebook)**

```python
# Intersection
elephant_inside_pa = gpd.overlay(elephant_range, protected_areas, how='intersection')

# Difference (erase)
elephant_outside_pa = gpd.overlay(elephant_range, protected_areas, how='difference')
```

### Phase 3: Proportion Analysis

Calculate elephant range area distribution:

```python
total_area = elephant_range.area.sum()
area_inside = elephant_inside_pa.area.sum()
area_outside = elephant_outside_pa.area.sum()

pct_inside = (area_inside / total_area) * 100
pct_outside = (area_outside / total_area) * 100
```

### Phase 4: LULC Change Analysis

1. **Clip MODIS rasters** to elephant range outside PAs
2. **Create change matrix** (2001 → 2020 transitions)
3. **Classify changes** into categories:
   - Forest loss/gain
   - Cropland expansion
   - Urban expansion
   - Water changes
   - No change

### Phase 5: Cropland & Settlement Analysis

Quantify agricultural expansion:
- Historic cropland (2001)
- New cropland (2001→2020)
- Abandoned cropland (2001→2020)
- Remained cropland (2001→2020)
- Settlement growth (2020)


## MODIS Land Cover Classification

The MODIS MCD12Q1 product uses the IGBP classification scheme (17 classes):

| Code | Class Name | Grouped Category |
|------|------------|------------------|
| 1 | Evergreen Needleleaf Forest | Forest |
| 2 | Evergreen Broadleaf Forest | Forest |
| 3 | Deciduous Needleleaf Forest | Forest |
| 4 | Deciduous Broadleaf Forest | Forest |
| 5 | Mixed Forest | Forest |
| 6 | Closed Shrublands | Shrubland |
| 7 | Open Shrublands | Shrubland |
| 8 | Woody Savannas | Savanna |
| 9 | Savannas | Savanna |
| 10 | Grasslands | Grassland |
| 11 | Permanent Wetlands | Wetland |
| 12 | Croplands | **Cropland** |
| 13 | Urban and Built-Up | **Settlement** |
| 14 | Cropland/Natural Vegetation Mosaic | **Cropland** |
| 15 | Snow and Ice | Other |
| 16 | Barren or Sparsely Vegetated | Other |
| 17 | Water | **Water** |


## Usage

### Running the Analysis

1. **Ensure all data files are in place** (see Data Sources section)

2. **Update file paths** in `isp.ipynb`:
   ```python
   # Replace absolute paths with relative paths
   base_dir = "."  # Current directory
   
   naturalearth = gpd.read_file(f"{base_dir}/datasets/tanzania_boundary_raw/ne_110m_admin_0_countries.shp")
   
   pa_files = [
       f"{base_dir}/datasets/pa_boundary_raw/WDPA_WDOECM_Oct2025_Public_TZA_shp-polygons.shp",
       # ...
   ]
   ```

3. **Open Jupyter Notebook**:
   ```bash
   jupyter notebook isp.ipynb
   ```

4. **Run cells sequentially** from top to bottom

### Expected Outputs

#### Visualizations
- `proportion_analysis_pie_chart.png` - Elephant range distribution pie chart
- `lulc_single_bar_with_km2_labels.png` - LULC change categories bar chart
- `lulc_transition_heatmap_log.png` - LULC transition matrix heatmap
- `cropland_settlement_proportions.png` - Agricultural expansion visualization

#### Data Files
- `change_matrix_named.csv` - Full LULC transition matrix with class names
- `clean_lulc_categories.csv` - Grouped LULC change summary
- `obj3_cropland_settlement_stats.csv` - Cropland and settlement statistics
- Various shapefiles in `datasets/` subdirectories


## Key Results

### Proportion of Elephant Range in Protected Areas

The analysis calculates:
- Total elephant movement range area in Tanzania (km²)
- Area and percentage inside protected areas
- Area and percentage outside protected areas

*Results are visualized in a pie chart showing the protection status.*

### LULC Change Categories (2001-2020)

Main change types detected in elephant habitats:
- **Forest loss**: Forest converted to other land uses
- **Forest gain**: Other land uses converted to forest
- **Cropland expansion**: Non-agricultural land converted to cropland
- **Urban expansion**: New urban development
- **Grassland to cropland**: Specific conversion from grassland
- **Water changes**: Water body fluctuations
- **No change**: Stable land cover

### Agricultural Expansion Metrics

Quantifies cropland dynamics in elephant range outside PAs:
- Historic cropland baseline (2001)
- Net new cropland (2001→2020)
- Abandoned cropland area
- Total cropland extent (2020)
- Urban/settlement footprint (2020)


## Troubleshooting

### Common Issues

**1. Missing Data Files**
```
FileNotFoundError: Missing file: datasets/...
```
**Solution:** Download required datasets and place in correct directories (see Data Sources)

**2. CRS Mismatch Warnings**
```
UserWarning: CRS mismatch between datasets
```
**Solution:** Run the reprojection cells in the notebook to standardize all datasets to the same CRS

**3. Jupyter Kernel Not Found**
```
Kernel 'isp_env' not found
```
**Solution:**
```bash
python -m ipykernel install --user --name=isp_env
```

### Path Configuration

Update all absolute paths to relative paths in `isp.ipynb`:

```python
# Before (absolute path)
input_dir = "/Users/ninapy/Downloads/ISP/code/datasets"

# After (relative path)
input_dir = "datasets"
```

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## License

This project is intended for academic and research purposes. Please cite the original data sources:

- **IUCN Red List** for mammal movement data
- **Protected Planet (WDPA)** for protected area boundaries
- **NASA MODIS** for land cover data
- **Natural Earth** for administrative boundaries


## Citation

If you use this analysis in your research, please cite:

```
Py Brozovich, N. (2025). Analysis of elephant movement ranges in ungazetted areas and their implications on the survival of the species in Tanzania [Independent study project]. SIT Study Abroad. https://github.com/ninapy/[repository-name]
```


## Contact

For questions, issues, or collaboration:
- Open an issue on GitHub
- Contact: nina_py_brozovich@brown.edu


## Acknowledgments

- **IUCN Red List** for providing comprehensive mammal movement range data
- **Protected Planet** for global protected area datasets
- **NASA** for MODIS land cover products
- **Natural Earth** for public domain boundary data
- **Google Earth Engine** for cloud-based geospatial processing platform


## References

1. IUCN (International Union for Conservation of Nature) SSC African Elephant Specialist Group 2021. *Loxodonta africana. The IUCN Red List of Threatened Species. Version 2025-2.* https://www.iucnredlist.org. Downloaded on 14 November 2025.

2. UNEP-WCMC and IUCN (2025), Protected Planet: The World Database on Protected Areas (WDPA) and World Database on Other Effective Area-based Conservation Measures (WD-OECM) [Online], October 2025, Cambridge, UK: UNEP-WCMC and IUCN. Available at: www.protectedplanet.net.

3. Friedl, M., & Sulla-Menashe, D. (2019). MCD12Q1 MODIS/Terra+Aqua Land Cover Type Yearly L3 Global 500m SIN Grid V006 [Data set]. NASA EOSDIS Land Processes DAAC. https://doi.org/10.5067/MODIS/MCD12Q1.006

4. Natural Earth. (n.d.). Free vector and raster map data [Data set]. Retrieved November 14, 2025, from https://www.naturalearthdata.com/

## Appendix: MODIS Pixel Size

- **Spatial Resolution**: 500m × 500m
- **Pixel Area**: 0.25 km² per pixel
- **Projection**: Sinusoidal (native) → reprojected to Albers/UTM for analysis


**Last Updated:** December 2025
