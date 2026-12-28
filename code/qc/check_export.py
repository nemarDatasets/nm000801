"""Check the NIRSIT export conventions against the deposited BIDS and SNIRF files."""
import csv
import json
from pathlib import Path

import h5py
import numpy as np


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def dark_without_heartbeat(samples, rate):
    """Dark series without a peak at the pulse frequency: below 1% of the run's typical light for half of the time
    where the heartbeat test works, below 0.1% elsewhere."""
    width = round(rate)
    level = np.median(samples, axis=0)
    typical = np.median(level)
    windows = samples[:len(samples) // width * width].reshape(-1, width, samples.shape[1])
    mean = windows.mean(axis=1)
    dark = (mean < 0.01 * typical).mean(axis=0) >= 0.5
    black = (mean < 0.001 * typical).mean(axis=0) >= 0.5
    ceiling = ((windows.std(axis=1) < 1e-4 * np.abs(mean)) & (mean > typical)).mean(axis=0)
    constant = (np.ptp(windows, axis=1) == 0).mean(axis=0)
    size = round(25.17 * rate)
    taper = np.hanning(size)[:, None]
    segments = (samples[i:i + size] for i in range(0, len(samples) - size, size // 2))
    power = np.median([np.abs(np.fft.rfft((s - s.mean(axis=0)) * taper, axis=0)) ** 2 for s in segments], axis=0)
    frequency = np.fft.rfftfreq(size, 1 / rate)
    band = np.flatnonzero((frequency >= 0.8) & (frequency <= 2.0))
    with np.errstate(divide="ignore", invalid="ignore"):
        peaks = np.nan_to_num([power[k - 1:k + 2].max(axis=0) / np.sqrt(
            np.median(power[k - 9:k - 4], axis=0) * np.median(power[k + 5:k + 10], axis=0)) for k in band],
            nan=0.0, posinf=0.0)
    peak = peaks[np.median(peaks, axis=1).argmax()]
    normal = (level > 0.05 * typical) & (ceiling < 0.1) & (constant < 0.5)
    if (peak[normal] > 2).mean() < 0.8:
        return black & (peak <= 2)
    return dark & (peak <= 2)


def check_run(path):
    metadata = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
    # Physical counts from Shin et al., Methods, DOI 10.1002/hbm.26619.
    if (metadata["NIRSSourceOptodeCount"], metadata["NIRSDetectorOptodeCount"]) != (24, 32):
        raise ValueError(f"Unexpected physical counts in {path.stem}")
    channels = table(path.with_name(path.name.replace("_nirs.snirf", "_channels.tsv")))
    optodes = table(path.parent / f"{path.parent.parent.name}_optodes.tsv")
    expected = {(kind, f"{prefix}{k}") for kind, prefix in
                (("source", "S"), ("detector", "D")) for k in range(1, 205)}
    if len(optodes) != 408 or {(r["type"], r["name"]) for r in optodes} != expected:
        raise ValueError(f"Unexpected placeholder labels in {path.name}")
    for row in optodes:
        if any(row[key] != "n/a" for key in ("x", "y", "z", "template_x", "template_y", "template_z")):
            raise ValueError(f"Unexpected optode coordinates in {path.name}")
    with h5py.File(path, "r") as recording:
        probe = recording["nirs/probe"]
        data = recording["nirs/data1"]
        if not (len(channels) == metadata["NIRSChannelCount"] == data["dataTimeSeries"].shape[1] == 408):
            raise ValueError(f"Incorrect number of amplitude series in {path.name}")
        samples = data["dataTimeSeries"][:]
        width = round(metadata["SamplingFrequency"])
        windows = samples[:len(samples) // width * width].reshape(-1, width, len(channels))
        flat = (np.ptp(windows, axis=1) == 0).mean(axis=0) > 0.20
        low, high = np.nanmin(samples, axis=0), np.nanmax(samples, axis=0)
        extreme = (high > low) & (((samples == high).mean(axis=0) >= 0.5) |
                                  ((samples == low).mean(axis=0) >= 0.5))
        # Columns alternate 780 and 850 nm; flag both when at least 99% of their samples are identical.
        same = np.repeat((samples[:, 0::2] == samples[:, 1::2]).mean(axis=0) >= 0.99, 2)
        no_light = (samples <= 0).mean(axis=0) >= 0.5
        rate = 1 / np.median(np.diff(data["time"][:].ravel()))
        dark = dark_without_heartbeat(samples.astype(float), rate)
        for row, flagged in zip(channels, flat | extreme | same | no_light | dark):
            if row["status"] != ("bad" if flagged else "good"):
                raise ValueError(f"Unexpected channel status in {path.name}")
            if flagged and row.get("status_description", "") in ("", "n/a"):
                raise ValueError(f"Missing reason for bad channel in {path.name}")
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
