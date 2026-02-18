# --- Tesztképek generálása ---
def create_test_pgm(filename, width, height, offset):
    with open(filename, 'w', encoding='ascii') as f:
        f.write("P2\n")
        f.write(f"{width} {height}\n")
        f.write("255\n")
        for i in range(height):
            row = [(50 + offset + (i+j)*7) % 256 for j in range(width)]
            f.write(" ".join(map(str,row)) + "\n")

# Létrehozzuk a 10 tesztképet
for k in range(10):
    create_test_pgm(f"img{k+1}.pgm", 8, 8, k*10)

print("10 darab teszt PGM kép elkészült!")

# --- PGM olvasó és író ---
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

# --- Képek átlagolása ---
def mean_stack(images, width, height):
    n = len(images)
    output = [[0]*width for _ in range(height)]
    for i in range(height):
        for j in range(width):
            s = sum(img[i][j] for img in images)
            output[i][j] = s / n
    return output

# --- Képek mediánja ---
def median_stack(images, width, height):
    output = [[0]*width for _ in range(height)]
    for i in range(height):
        for j in range(width):
            vals = [img[i][j] for img in images]
            vals.sort()
            output[i][j] = vals[len(vals)//2]
    return output

# --- Főprogram ---
input_files = [f"img{k+1}.pgm" for k in range(10)]
images = []

for f in input_files:
    img, width, height, max_value = read_pgm(f)
    images.append(img)

# Átlag stack
mean_image = mean_stack(images, width, height)
write_pgm("output_mean_stack.pgm", mean_image, width, height, max_value)
print("Átlag stack elkészült!")

# Medián stack
median_image = median_stack(images, width, height)
write_pgm("output_median_stack.pgm", median_image, width, height, max_value)
print("Medián stack elkészült!")
