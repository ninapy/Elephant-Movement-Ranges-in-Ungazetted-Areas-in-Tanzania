import geopandas as gpd
import matplotlib.pyplot as plt
import os

'''

This script processes a shapefile of terrestrial mammal species ranges from the IUCN Red List,
filters for those present in Tanzania, identifies endangered species, and exports relevant
lists and maps.

It was used to decide which species to study in the ISP project, among those classified as
endangered by the IUCN.

The results are saved as CSV files in the /mammals directory.

'''

# load shapefile
shp_path = "MAMMALS_TERRESTRIAL_ONLY.shp"
gdf = gpd.read_file(shp_path)

print("Number of records:", len(gdf))
print("Columns:", list(gdf.columns))
print("CRS:", gdf.crs)

# Tanzania boundary (from Natural Earth shapefile)
world = gpd.read_file("ne_110m_admin_0_countries.shp")

# get results for Tanzania, check for "NAME" and "ADMIN"
if "NAME" in world.columns:
    tanzania = world[world["NAME"] == "Tanzania"]
else:
    tanzania = world[world["ADMIN"] == "Tanzania"]

# reproject if needed
if gdf.crs != tanzania.crs:
    gdf = gdf.to_crs(tanzania.crs)

# filter & clip to Tanzania
tz_ranges = gdf[gdf.intersects(tanzania.unary_union)]
tz_clipped = gpd.clip(tz_ranges, tanzania)

print("Unique species in Tanzania:", tz_clipped["sci_name"].nunique())

# export full species list
tz_species = tz_clipped["sci_name"].drop_duplicates().sort_values()
tz_species.to_csv("tanzania_species_list.csv", index=False)
print("✅ Exported: tanzania_species_list.csv")

# filter endangered (EN,CR,VU,NT,LC)
tz_endangered = tz_clipped[tz_clipped["category"].isin(["VU", "NT", "LC", "EN", "CR"])] # Critically Endangered (CR), Endangered (EN), Vulnerable (VU), Near Threatened (NT)
endangered_species = tz_endangered["sci_name"].drop_duplicates().sort_values()
endangered_species.to_csv("tanzania_endangered_species_list.csv", index=False)
print("✅ Exported: tanzania_endangered_species_list.csv")

# export full details of endangered species (all columns)
# tz_endangered.drop(columns="geometry").to_csv("tanzania_endangered_species_full.csv", index=False)
tz_endangered.to_csv("tanzania_endangered_species_full.csv", index=False)
print("✅ Exported: tanzania_endangered_species_full.csv")

print("Endangered species count:", len(endangered_species))
print(endangered_species.head(20))  # show first 20

# export full details of all species in Tanzania (all columns)
# tz_clipped.drop(columns="geometry").to_csv("tanzania_all_species_full.csv", index=False)
tz_clipped.to_csv("tanzania_all_species_full.csv", index=False)
print("✅ Exported: tanzania_all_species_full.csv")

print("All species count:", len(tz_species))
print(tz_species.head(20))  # show first 20

# plot ranges for each endangered species
output_folder = "tanzania_endangered_maps"
os.makedirs(output_folder, exist_ok=True)

for species in endangered_species:
    species_gdf = tz_endangered[tz_endangered["sci_name"] == species]

    fig, ax = plt.subplots(figsize=(8, 8))
    tanzania.boundary.plot(ax=ax, color="black", linewidth=1)
    species_gdf.plot(ax=ax, color="red", alpha=0.5, edgecolor="darkred", linewidth=1.5)

    plt.title(f"{species} - Endangered in Tanzania", fontsize=14)

    # zoom to Tanzania
    ax.set_xlim(tanzania.total_bounds[0], tanzania.total_bounds[2])
    ax.set_ylim(tanzania.total_bounds[1], tanzania.total_bounds[3])
    ax.axis("off")

    # save figure using species name (replacing spaces with underscores)
    species_filename = species.replace(" ", "_").replace("/", "_") + ".png"
    plt.savefig(os.path.join(output_folder, species_filename), dpi=300, bbox_inches="tight")
    plt.close()

print(f"✅ Maps saved to folder: {output_folder}")
