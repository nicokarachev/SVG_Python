import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

# Set up the figure and projection
fig = plt.figure(figsize=(12, 12))
ax = fig.add_subplot(111, projection=ccrs.AzimuthalEquidistant(
    central_latitude=0,      # Center on equator (change to 90 for North Pole)
    central_longitude=0     # Center on Prime Meridian (change for other locations)
))

# Add map features
ax.coastlines(linewidth=0.5, color='black')
ax.add_feature(cfeature.BORDERS, linestyle=':', linewidth=0.5)
ax.gridlines(color='gray', linestyle='--', linewidth=0.3)

# Save as vector file (SVG or PDF)
plt.savefig(
    "azimuthal_equidistant_projection.svg",  # Change to .pdf for PDF output
    format='svg',                           # Replace with 'pdf' if needed
    dpi=300,                               # High resolution
    bbox_inches='tight'                    # Prevent clipping
)

print("Azimuthal Equidistant map saved as SVG!")