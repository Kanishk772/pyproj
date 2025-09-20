'''import cv2

# Load the image
image = cv2.imread('example.JPG')

# Resize the window to a specific size without resizing the image
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)  # Create a resizable window
cv2.resizeWindow('Loaded Image', 800, 500)  # Set the window size to 800x500 (width x height)

# Display the image in the resized window
cv2.imshow('Loaded Image', image)
cv2.waitKey(0)  # Wait for a key press
cv2.destroyAllWindows()  # Close the window

# Print image properties
print(f"Image Dimensions: {image.shape}")  # Height, Width, Channels'''
import cv2
import os

# --- Step 1: Get absolute path of the image ---
# Copy the full path from File Explorer → Right-click the image → Copy as path
image_path = r"C:\Users\hp\Downloads\AIEPCM2L1A_Intro_to_Computer_Vision__OpenCV-a66d\example.JPG"

print(f"Looking for image at: {image_path}")

# --- Step 2: Load the image ---
image = cv2.imread(image_path)

# --- Step 3: Check if image was loaded successfully ---
if image is None:
    print("❌ Error: Could not load image. Please check the file path and extension!")
    print("Current Working Directory:", os.getcwd())
    print("Files in this folder:", os.listdir())
else:
    print("✅ Image loaded successfully!")
    print(f"Image Dimensions (H x W x C): {image.shape}")

    # --- Step 4: Create a resizable window and show image ---
    cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)  # Create a resizable window
    cv2.resizeWindow('Loaded Image', 800, 500)  # Set window size (Width x Height)
    cv2.imshow('Loaded Image', image)  # Show the image
    cv2.waitKey(0)  # Wait until a key is pressed
    cv2.destroyAllWindows()  # Close window



