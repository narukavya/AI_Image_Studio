import os

def get_stats():

    folder = "generated_images"

    total_images = 0
    total_size = 0

    if os.path.exists(folder):

        for file in os.listdir(folder):

            if file.endswith(".png"):

                total_images += 1

                filepath = os.path.join(
                    folder,
                    file
                )

                total_size += os.path.getsize(
                    filepath
                )

    total_size_mb = round(
        total_size / (1024 * 1024),
        2
    )

    return {
        "total_images": total_images,
        "total_size_mb": total_size_mb
    }