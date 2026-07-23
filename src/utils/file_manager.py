from pathlib import Path


def list_images(folder_path):
    """
    List all image files in a folder.
    """

    folder = Path(folder_path)

    image_extensions = {".jpg", ".jpeg", ".png"}

    image_files = []

    for file in folder.iterdir():
        if file.suffix.lower() in image_extensions:
            image_files.append(file)

    return image_files


def main():
    folder = "data/raw"

    images = list_images(folder)

    print(f"Total Images: {len(images)}")

    for image in images:
        print(image.name)


if __name__ == "__main__":
    main()