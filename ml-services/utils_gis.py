import rasterio
from rasterio.plot import reshape_as_image
import numpy as np

def load_geotiff(path):
    """Loads a GeoTIFF and returns it as an RGB image array."""
    with rasterio.open(path) as src:
        # Assuming RGB bands are 1, 2, 3
        img = src.read([1, 2, 3])
        img = reshape_as_image(img)
        # Normalize if necessary (DeepForest expects 0-255 or 0-1)
        if img.max() > 255:
            img = (img / img.max() * 255).astype(np.uint8)
        return img, src.transform, src.crs

def get_pixel_coords(lat, lon, transform):
    """Converts lat/lon to pixel coordinates."""
    # Note: This is a placeholder for actual coordinate transformation logic
    # using pyproj if needed
    pass
