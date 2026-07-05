"""Part 2: Read the runtime Excel file and draw bar, line and box plots.

All data is read dynamically from the spreadsheet; no value is hard-coded. Adding
a new row or column to the file and re-running the script automatically updates
the plots and the computed statistics.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
XLSX_PATH = ROOT / "project3.xlsx"
FIGURES_DIR = ROOT / "figures"


def load_runtime_data(path):
    """Read the size labels, algorithm names and runtime matrix from the sheet."""
    worksheet = load_workbook(path, data_only=True).active
    rows = [row for row in worksheet.iter_rows(values_only=True)
            if any(cell is not None for cell in row)]

    header = rows[0]
    n_cols = max(i for i, cell in enumerate(header) if cell is not None) + 1
    algorithm_names = [str(cell) for cell in header[1:n_cols]]

    size_labels, runtimes = [], []
    for row in rows[1:]:
        if row[0] is None:
            continue
        size_labels.append(str(row[0]))
        runtimes.append([float(value) for value in row[1:n_cols]])

    return algorithm_names, size_labels, np.array(runtimes)


def parse_size_kb(label):
    """Extract the size in KB from a label such as "300KB"."""
    return int("".join(ch for ch in label if ch.isdigit()))


def plot_bar(algorithm_names, size_labels, runtimes):
    x = np.arange(len(size_labels))
    width = 0.8 / len(algorithm_names)

    plt.figure(figsize=(9, 5))
    for i, name in enumerate(algorithm_names):
        plt.bar(x + i * width, runtimes[:, i], width, label=name)
    plt.xticks(x + width * (len(algorithm_names) - 1) / 2, size_labels)
    plt.xlabel("Data size")
    plt.ylabel("Run time")
    plt.title("Run time per algorithm (bar chart)")
    plt.legend()
    plt.grid(True, axis="y", alpha=0.3)
    plt.tight_layout()
    return _save("runtime_bar.png")


def plot_line(algorithm_names, size_labels, runtimes):
    plt.figure(figsize=(9, 5))
    for i, name in enumerate(algorithm_names):
        plt.plot(size_labels, runtimes[:, i], marker="o", label=name)
    plt.xlabel("Data size")
    plt.ylabel("Run time")
    plt.title("Run time per algorithm (line chart)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    return _save("runtime_line.png")


def plot_box(algorithm_names, runtimes):
    plt.figure(figsize=(9, 5))
    plt.boxplot(runtimes, tick_labels=algorithm_names)
    plt.xlabel("Algorithm")
    plt.ylabel("Run time")
    plt.title("Run time distribution per algorithm (box plot)")
    plt.grid(True, axis="y", alpha=0.3)
    plt.tight_layout()
    return _save("runtime_box.png")


def average_runtime(algorithm_names, size_labels, runtimes,
                    algorithm, min_kb, max_kb):
    """Average runtime of an algorithm over a range of data sizes (in KB)."""
    column = runtimes[:, algorithm_names.index(algorithm)]
    sizes = np.array([parse_size_kb(label) for label in size_labels])
    mask = (sizes >= min_kb) & (sizes <= max_kb)
    return column[mask].mean()


def _save(filename):
    FIGURES_DIR.mkdir(exist_ok=True)
    output = FIGURES_DIR / filename
    plt.savefig(output, dpi=150)
    plt.close()
    return output


def main():
    algorithm_names, size_labels, runtimes = load_runtime_data(XLSX_PATH)

    print(f"Algorithms: {algorithm_names}")
    print(f"Data sizes: {size_labels}\n")
    print("Runtime matrix:")
    for label, row in zip(size_labels, runtimes):
        print(f"  {label}: {row.tolist()}")

    for output in (
        plot_bar(algorithm_names, size_labels, runtimes),
        plot_line(algorithm_names, size_labels, runtimes),
        plot_box(algorithm_names, runtimes),
    ):
        print(f"\nFigure saved to: {output}")

    mean_alg2 = average_runtime(algorithm_names, size_labels, runtimes,
                                "Alg.2", 100, 600)
    print(f"\nAverage run time of Alg.2 for 100-600 KB: {mean_alg2}")


if __name__ == "__main__":
    main()
