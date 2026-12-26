"""Check the NIRSIT export conventions against the deposited BIDS and SNIRF files."""
import csv
import json
from pathlib import Path

import h5py
import numpy as np


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def check_run(path):
    metadata = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
    # Physical counts from Shin et al., Methods, DOI 10.1002/hbm.26619.
    if (metadata["NIRSSourceOptodeCount"], metadata["NIRSDetectorOptodeCount"]) != (24, 32):
        raise ValueError(f"Unexpected physical counts in {path.stem}")
    channels = table(path.with_name(path.name.replace("_nirs.snirf", "_channels.tsv")))
    with h5py.File(path, "r") as recording:
        probe = recording["nirs/probe"]
        data = recording["nirs/data1"]
        if not (len(channels) == metadata["NIRSChannelCount"] == data["dataTimeSeries"].shape[1] == 408):
            raise ValueError(f"Incorrect number of amplitude series in {path.name}")
        for kind in ("source", "detector"):
            positions = probe[kind + "Pos3D"][:]
            if positions.shape != (204, 3) or not np.isnan(positions).all():
                raise ValueError(f"Unexpected {kind} positions in {path.name}")
        wavelengths = probe["wavelengths"][:]
        for i, row in enumerate(channels):
            k, w = divmod(i, 2)
            k += 1
            measurement = data[f"measurementList{i + 1}"]
            indices = tuple(measurement[key][()] for key in
                            ("sourceIndex", "detectorIndex", "wavelengthIndex"))
            labels = (row["source"], row["detector"], float(row["wavelength_nominal"]))
            if (indices != (k, k, w + 1) or wavelengths[w] != (780, 850)[w]
                    or labels != (f"S{k}", f"D{k}", wavelengths[w])):
                raise ValueError(f"Export mismatch at column {i + 1} of {path.name}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    runs = sorted(root.glob("sub-*/nirs/*_nirs.snirf"))
    if len(runs) != 78:
        raise ValueError(f"Expected 78 runs, found {len(runs)}")
    for run in runs:
        check_run(run)
    print(f"Verified the channel encoding in {len(runs)} runs.")
