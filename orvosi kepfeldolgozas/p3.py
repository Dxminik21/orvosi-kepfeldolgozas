# --- PGM olvasó / író ---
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

# --- Átlagoló (mean) szűrő ---
def mean_filter(image, width, height, kernel_size=3):
    offset = kernel_size // 2
    new_image = [[0]*width for _ in range(height)]
    for i in range(height):
        for j in range(width):
            s = 0
            count = 0
            for ki in range(-offset, offset+1):
                for kj in range(-offset, offset+1):
                    ni = min(max(i+ki, 0), height-1)  # edge replication
                    nj = min(max(j+kj, 0), width-1)
                    s += image[ni][nj]
                    count += 1
            new_image[i][j] = s / count
    return new_image

# --- Medián szűrő ---
def median_filter(image, width, height, kernel_size=3):
    offset = kernel_size // 2
    new_image = [[0]*width for _ in range(height)]
    for i in range(height):
        for j in range(width):
            pixels = []
            for ki in range(-offset, offset+1):
                for kj in range(-offset, offset+1):
                    ni = min(max(i+ki, 0), height-1)  # edge replication
                    nj = min(max(j+kj, 0), width-1)
                    pixels.append(image[ni][nj])
            pixels.sort()
            new_image[i][j] = pixels[len(pixels)//2]
    return new_image

# --- Főprogram ---
input_file = "input2.pgm"          # a bemeneti szürke kép
mean_output_file = "output_mean.pgm"
median_output_file = "output_median.pgm"

image, width, height, max_value = read_pgm(input_file)

# Átlagoló szűrő
filtered_mean = mean_filter(image, width, height, kernel_size=3)
write_pgm(mean_output_file, filtered_mean, width, height, max_value)
print("Átlagoló szűrő elkészült!")

# Medián szűrő
filtered_median = median_filter(image, width, height, kernel_size=3)
write_pgm(median_output_file, filtered_median, width, height, max_value)
print("Medián szűrő elkészült!")
