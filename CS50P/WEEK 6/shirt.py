import sys
import os
from PIL import Image, ImageOps

def main():
    # Check for exactly two command-line arguments
    if len(sys.argv) != 3:
        sys.exit("Usage: python shirt.py input.(jpg|jpeg|png) output.(jpg|jpeg|png)")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Valid extensions
    valid_exts = [".jpg", ".jpeg", ".png"]

    # Check extensions (case-insensitive)
    input_ext = os.path.splitext(input_file)[1].lower()
    output_ext = os.path.splitext(output_file)[1].lower()

    if input_ext not in valid_exts or output_ext not in valid_exts:
        sys.exit("Invalid file extension")

    # Check if input and output extensions match
    if input_ext != output_ext:
        sys.exit("Input and output must have the same extension")

    # Check if input file exists
    if not os.path.isfile(input_file):
        sys.exit("Input file does not exist")

    try:
        # Open input image
        input_img = Image.open(input_file)

        # Open shirt image
        shirt = Image.open("shirt.png")

        # Resize and crop input to shirt size
        input_resized = ImageOps.fit(input_img, shirt.size)

        # Overlay shirt (using transparency mask)
        input_resized.paste(shirt, (0, 0), shirt)

        # Save output
        input_resized.save(output_file)

    except Exception as e:
        sys.exit(f"Error processing image: {e}")

if __name__ == "__main__":
    main()
