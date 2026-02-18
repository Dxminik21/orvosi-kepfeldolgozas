# átlagoló szűrő P2 PGM-re, edge replication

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
            f.write(" ".join(str(min(max(int(p), 0), max_value)) for p in row) + "\n")


def mean_filter(image, width, height, kernel_size=3):
    offset = kernel_size // 2
    new_image = [[0] * width for _ in range(height)]

    for i in range(height):
        for j in range(width):
            s = 0
            count = 0
            for ki in range(-offset, offset + 1):
                for kj in range(-offset, offset + 1):
                    ni = min(max(i + ki, 0), height - 1)  # edge replication
                    nj = min(max(j + kj, 0), width - 1)
                    s += image[ni][nj]
                    count += 1
            new_image[i][j] = s / count
    return new_image


# --- Főprogram ---
input_file = "input2.pgm"
output_file = "output_mean.pgm"

image, width, height, max_value = read_pgm(input_file)
filtered_image = mean_filter(image, width, height, kernel_size=3)
write_pgm(output_file, filtered_image, width, height, max_value)

print("Átlagoló szűrő elkészült!")
