import matplotlib.pyplot as plt
import cartopy.crs as ccrs

# Set up figure with Pierce Quincuncial projection
fig = plt.figure(figsize=(12, 12))
ax = fig.add_subplot(111, projection=ccrs.PierceQuincuncial())

# Customize the map (coastlines, gridlines, etc.)
ax.coastlines(linewidth=0.5, color='black')
ax.gridlines(color='gray', linestyle='--', linewidth=0.3)

# Save as vector file (SVG or PDF)
plt.savefig("pierce_quincuncial.svg", format='svg', dpi=300, bbox_inches='tight')
# plt.savefig("pierce_quincuncial.pdf", format='pdf', dpi=300, bbox_inches='tight')