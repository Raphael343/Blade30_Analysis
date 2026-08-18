from torch.utils.data import Dataset
from pathlib import Path
from PIL import Image
import json

class CustomBladeDataset(Dataset):
    def __init__(self, data_directory):
        self.data_dir = data_directory
        self.samples = []

        jpg_files = list(self.data_dir.rglob("*.jpg"))

        for image_path in jpg_files:
            mask_image_path = image_path.parent.joinpath("mask", image_path.stem + ".png")
            annotation_path = image_path.with_suffix(".json")
            self.samples.append({
                "image_path": image_path,
                "mask_image_path": mask_image_path,
                "annotation_path": annotation_path if annotation_path.exists() else None
            })

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        img = Image.open(self.samples[idx]["image_path"]).convert("RGB")
        mask_img = Image.open(self.samples[idx]["mask_image_path"]).convert("L")

        annotation_path = self.samples[idx]["annotation_path"]
        if annotation_path is not None:
            with annotation_path.open() as f:
                annotation = json.load(f)
        else:
            annotation = None

        return img, mask_img, annotation
