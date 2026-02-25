import cv2

# --- Morfológiai dilatáció (szürkeárnyalatos kép) ---
def dilation(image, width, height, kernel_size=3):
    offset = kernel_size // 2
    new_image = [[0]*width for _ in range(height)]

    for i in range(height):
        for j in range(width):
            max_val = 0
            for ki in range(-offset, offset+1):
                for kj in range(-offset, offset+1):
                    # edge replication
                    ni = min(max(i+ki, 0), height-1)
                    nj = min(max(j+kj, 0), width-1)
                    if image[ni][nj] > max_val:
                        max_val = image[ni][nj]

            new_image[i][j] = max_val

    return new_image


# --- Főprogram ---
input_file = "input.png"        # lehet pgm vagy png is
output_file = "output_dilation.png"

# OpenCV beolvasás szürkeárnyalatosként
img = cv2.imread(input_file, cv2.IMREAD_GRAYSCALE)

height, width = img.shape

# numpy -> lista (hogy ugyanúgy működjön mint a korábbi feladatok)
image = img.tolist()

# Dilatáció
dilated = dilation(image, width, height, kernel_size=3)

# lista -> numpy
import numpy as np
output_img = np.array(dilated, dtype=np.uint8)

# Mentés
cv2.imwrite(output_file, output_img)

print("Dilatáció elkészült!")