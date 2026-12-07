from datetime import datetime
import os

def save_image(image_bytes):

    os.makedirs(
        "generated_images",
        exist_ok=True
    )

    filename = datetime.now().strftime(
        "%Y%m%d_%H%M%S.png"
    )

    filepath = os.path.join(
        "generated_images",
        filename
    )

    with open(filepath, "wb") as f:
        f.write(image_bytes)

    return filepath