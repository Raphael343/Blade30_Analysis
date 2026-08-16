import json
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image


# Path to one Blade30 image
IMAGE_PATH = Path(
    "data/3_blade_1_15_with_labeldata/"
    "Blade_1/1_1/10_d78543cb-5fb1-4677-b92e-2ece550642c9.jpg"
)

# The JSON has the same filename as the image
ANNOTATION_PATH = IMAGE_PATH.with_suffix(".json")


def main() -> None:
    # Load the image
    image = Image.open(IMAGE_PATH)

    # Load the JSON annotation
    with ANNOTATION_PATH.open() as f:
        annotation = json.load(f)

    # Create a plot containing the image
    fig, ax = plt.subplots()
    ax.imshow(image)

    # Draw every annotated polygon
    for shape in annotation["shapes"]:
        points = shape["points"]
        label = shape["label"]

        # Split the x and y coordinates
        x = [point[0] for point in points]
        y = [point[1] for point in points]

        # Close the polygon by connecting the last point to the first
        x.append(x[0])
        y.append(y[0])

        ax.plot(x, y, linewidth=2, label=label)

    ax.legend()
    ax.set_axis_off()
    plt.show()


if __name__ == "__main__":
    main()