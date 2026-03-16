import matplotlib.pyplot as plt
import os


def load_signal_from_txt(path):
    values = []
    with open(path, "r") as file:
        for line in file:
            line = line.strip()
            if line:  # přeskočí prázdné řádky
                values.append(float(line))
    return values


def signal_min(values):
    return min(values)


def signal_max(values):
    return max(values)


def signal_avg(values):
    return sum(values) / len(values) if values else 0


def plot_signal(values):
    plt.plot(values)
    plt.xlabel("Vzorek")
    plt.ylabel("Hodnota")
    plt.title("Signál")
    plt.show()


if __name__ == "__main__":
    # cesta k souboru ve stejné složce jako skript
    base_path = os.path.dirname(__file__)
    file_path = os.path.join(base_path, "ekg_signal.txt")

    data = load_signal_from_txt(file_path)

    print("Data:", data)
    print("Min:", signal_min(data))
    print("Max:", signal_max(data))
    print("Avg:", signal_avg(data))

    plot_signal(data)
    