from deepforest import main
import matplotlib.pyplot as plt
import cv2
import numpy as np
import os

class TreeCounter:
    def __init__(self):
        self.model = main.deepforest()
        self.model.use_release()

    def predict_image(self, image_path):
        """Predicts tree crowns in an image file."""
        boxes = self.model.predict_image(path=image_path, return_plot=False)
        return boxes

    def predict_tile(self, image_array):
        """Predicts tree crowns in a numpy array (e.g., from GeoTIFF)."""
        # DeepForest predict_image can take a numpy array if passed as patch
        # But usually it's easier to save temp or use internal methods
        # For now, let's assume we save a temp tile if needed or use predict_tile
        boxes = self.model.predict_tile(image=image_array, patch_size=400, patch_overlap=0.05)
        return boxes

    def plot_predictions(self, image_array, boxes, output_path):
        """Drows bounding boxes on the image and saves it."""
        for index, row in boxes.iterrows():
            cv2.rectangle(image_array, (int(row["xmin"]), int(row["ymin"])), 
                          (int(row["xmax"]), int(row["ymax"])), (0, 255, 0), 2)
        cv2.imwrite(output_path, cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR))

if __name__ == "__main__":
    # Example usage (commented out until data is available)
    # tc = TreeCounter()
    # image, transform, crs = load_geotiff("path/to/geotiff.tif")
    # boxes = tc.predict_tile(image)
    # print(f"Found {len(boxes)} trees.")
    pass
