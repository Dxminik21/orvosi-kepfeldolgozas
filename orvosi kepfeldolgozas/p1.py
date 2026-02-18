# -------- PGM beolvasás --------
def read_pgm(filename):
    with open(filename, 'r') as f:
        # Formátum ellenőrzés
        if f.readline().strip() != 'P2':
            raise ValueError("Nem P2 típusú PGM fájl!")

        # Kommentek átugrása
        line = f.readline()
        while line.startswith('#'):
            line = f.readline()

        # Méret
        width, height = map(int, line.split())

        # Maximum szürkeérték (általában 255)
        max_value = int(f.readline())

        # Pixelértékek beolvasása
        pixels = []
        for line in f:
            pixels.extend(map(int, line.split()))

        # 2D lista létrehozása
        image = []
        for i in range(height):
            row = pixels[i * width:(i + 1) * width]
            image.append(row)

    return image, width, height, max_value


# -------- Hisztogram-kiegyenlítés --------
def histogram_equalization(image):
    height = len(image)
    width = len(image[0])
    total_pixels = width * height

    # Hisztogram
    hist = [0] * 256
    for row in image:
        for pixel in row:
            hist[pixel] += 1

    # PDF (normalizált hisztogram)
    pdf = [h / total_pixels for h in hist]

    # CDF (kumulatív eloszlás)
    cdf = [0] * 256
    cdf[0] = pdf[0]
    for i in range(1, 256):
        cdf[i] = cdf[i - 1] + pdf[i]

    # Transzformációs függvény
    transform = [int(255 * cdf[i]) for i in range(256)]

    # Új kép létrehozása
    new_image = []
    for row in image:
        new_row = []
        for pixel in row:
            new_row.append(transform[pixel])
        new_image.append(new_row)

    return new_image


# -------- PGM kiírás --------
def write_pgm(filename, image, width, height, max_value=255):
    with open(filename, 'w') as f:
        f.write("P2\n")
        f.write(f"{width} {height}\n")
        f.write(f"{max_value}\n")

        for row in image:
            for pixel in row:
                f.write(str(pixel) + " ")
            f.write("\n")


# -------- Főprogram --------
input_file = "input.pgm"
output_file = "output.pgm"

image, width, height, max_value = read_pgm(input_file)

equalized_image = histogram_equalization(image)

write_pgm(output_file, equalized_image, width, height)

print("Hisztogram-kiegyenlítés kész.")
