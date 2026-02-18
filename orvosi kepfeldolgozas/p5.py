# --- PGM olvasó / író (ugyanaz, mint előzők) ---
def read_pgm(filename):
    with open(filename, 'r', encoding='ascii') as f:
        if f.readline().strip() != 'P2':
            raise ValueError("Nem P2 típusú PGM fájl!")
        line = f.readline()
        while line.startswith('#'):
            line = f.readline()
        width, height = map(int, line.split())
        max_value = int(f.readline())
        pixels = []
        for line in f:
            pixels.extend(map(int, line.split()))
        image = []
        for i in range(height):
            row = pixels[i * width:(i + 1) * width]
            image.append(row)
    return image, width, height, max_value

def write_pgm(filename, image, width, height, max_value=255):
    with open(filename, 'w', encoding='ascii') as f:
        f.write("P2\n")
        f.write(f"{width} {height}\n")
        f.write(f"{max_value}\n")
        for row in image:
            f.write(" ".join(str(min(max(int(p),0),max_value)) for p in row) + "\n")

# --- Küszöbölés ---
def threshold_image(image, width, height, threshold):
    new_image = [[0]*width for _ in range(height)]
    for i in range(height):
        for j in range(width):
            new_image[i][j] = 255 if image[i][j] >= threshold else 0
    return new_image

# --- Főprogram ---
input_file = "input.pgm"      # Bemeneti kép
output_file = "output_thresh.pgm"
threshold = 138                  # Küszöbszám manuálisan beállítható

image, width, height, max_value = read_pgm(input_file)
thresh_image = threshold_image(image, width, height, threshold)
write_pgm(output_file, thresh_image, width, height, max_value)

print(f"Küszöbölés elkészült! Threshold = {threshold}")
