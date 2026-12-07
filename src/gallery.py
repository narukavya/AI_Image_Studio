import os

def get_images():

    folder = "generated_images"

    if not os.path.exists(folder):
        return []

    images = []

    for file in os.listdir(folder):

        if file.endswith(".png"):
            images.append(
                os.path.join(
                    folder,
                    file
                )
            )

    images.sort(reverse=True)

    return images


def delete_image(image_path):

    if os.path.exists(image_path):
        os.remove(image_path)