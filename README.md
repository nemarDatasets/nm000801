# Temporal dynamics of fNIRS-based neural activity across prefrontal subregions during working memory

This BIDS-NIRS conversion contains raw prefrontal fNIRS intensities during a delayed match-to-sample working memory task. The 78 SNIRF recordings cover all 27 raw participants. The published neural analysis included 24. The headset had 24 physical sources and 32 detectors. The 204 numbered pairs in each export preserve column order and cannot locate those optodes.

## Source

Junghan Shin, [Mendeley Data, version 1](https://data.mendeley.com/datasets/4p7952v4vc/1), DOI [10.17632/4p7952v4vc.1](https://doi.org/10.17632/4p7952v4vc.1). The release is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please cite the data release and [Shin et al., Human Brain Mapping (2024)](https://doi.org/10.1002/hbm.26619).

## Raw recordings and analysis cohorts

The Mendeley record describes 27 participants and three exclusions for signal quality, leaving 24. The article reports 26 participants and two exclusions from neural analysis, also leaving 24. The sources differ on the starting count and do not explain the discrepancy. The participant table covers all 27 raw participant codes. It does not assign individuals to the article’s analysis cohort.

All 78 raw CSV files were converted. The first number in a filename identifies the participant and the second supplies the run label. Twenty-four participants have three files each and three have two each. Runs follow the source numbering, including gaps. The task label `workingmemory` denotes delayed match-to-sample.

## Instrument and channel encoding

The article describes an OBELAB NIRSIT headset with **24 light sources and 32 detectors** over the forehead. These are the physical counts in each NIRS JSON sidecar. The authors describe 48 main channels and another 68 for supplementary analyses.

Each CSV contains **204 numbered export channels**. Each has one 780 nm and one 850 nm measurement, giving 408 continuous-wave amplitude time series per recording. The conversion retains the full optical export. The CSV headers give channel numbers without a physical source–detector pairing table.

For export channel k, the converter uses k for both SNIRF indices and labels them `S<k>` and `D<k>` in the channel and optode tables. For example, S1_D1 780 identifies the first channel at 780 nm. The 204 entries of each type in the probe and optode tables are placeholders for column order. They do not identify physical optodes. Positions are NaN in SNIRF and n/a in the tables. **Do not use these indices to infer distances, anatomical locations or the paper’s channel subsets.** Distance-dependent processing requires an independently verified layout.

To check this encoding, run `python code/qc/check_export.py` from the dataset root with NumPy, h5py and all SNIRF files available. The script checks the physical counts in the sidecars and compares each row of the channel tables with the corresponding SNIRF measurement and wavelength. It also checks the placeholder labels and missing coordinates in the optode tables, the NaN probe coordinates in SNIRF and the channel quality flags described below.

## Conversion and limitations

The paper reports approximately 8 Hz. The exported interval of 0.12288 seconds corresponds to 8.13802 Hz (8.14 Hz rounded to two decimals). The conversion retained the intensity samples without resampling, filtering or scaling. Intensity units are unspecified. All runs include zero or negative values, for which log-based optical density is undefined. See Channel QC below for how to interpret the status column.

The original CSV files, header SNR values, battery and motion columns, and both preprocessed MATLAB files remain upstream. The conversion scripts and historical QC notes are under `code/`. The current QC report is in `derivatives/neuralreport/report.html`.

## Events

The 76 runs with nonzero markers have 17,232 events in total. Two runs have no nonzero markers. To obtain the event onset in seconds, the converter subtracts the first SNIRF sample time from the stimulus timestamp. Duration is unknown. The `trial_type` column preserves the raw marker code and `value` is the converter’s unit amplitude.

Mendeley lists 1 for middle fixation, 2 for sample onset, 3 for delay start, 4 for test onset, 5 for decision onset and 6 for decision offset. Codes 7 and 8 occur in the raw files without a definition in the record. The record lists 9 for initial fixation start, but that code does not occur in the raw markers.

## Ethics

The article’s Methods section states “Participants gave written informed consent and received monetary compensation for participation in the study.” It also states “All experimental procedures were approved by the Institutional Review Board (IRB) at KAIST, Daejeon, Republic of Korea (IRB# KH‐2018‐25).”

## Channel QC

The original converter flagged only channels containing entirely NaN samples. A subsequent check divided each amplitude time series into consecutive eight-sample windows (about one second at 8.13802 Hz), ignoring any incomplete final window. A window was flat if its maximum and minimum were equal.

In the current `*_channels.tsv` tables, 70 amplitude time series across 22 runs have `status` set to `bad` because more than 20% of their windows were flat. Three additional series in two other runs spend at least half their samples at their observed minimum or maximum, suggesting possible saturation. This brings the total to 73 bad series across 24 runs. Each flagged row gives the reason in `status_description`. The samples remain in the SNIRF files. A `good` label does not guarantee positive intensities or indicate that the authors used the channel in their analysis.
