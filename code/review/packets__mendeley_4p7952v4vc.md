# Review packet: mendeley_4p7952v4vc

- cid: mendeley:4p7952v4vc | family: table | census format: generic:csv | device: OBELAB NIRSIT | licence: CC-BY-4.0 | census hours 13.31 | census participants 24
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/mendeley_4p7952v4vc/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/c23d9f42a1/scripts/fnirs_bids (commit c23d9f42a1)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/c23d9f42a1/scripts/fnirs_bids/configs/mendeley_4p7952v4vc.json

## Gate report
```json
{
 "id": "mendeley_4p7952v4vc",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 1883,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 1636,
   "warning:JSON_KEY_RECOMMENDED": 244,
   "warning:EVENTS_TSV_MISSING": 2,
   "warning:TOO_FEW_AUTHORS": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 78,
  "ok": 78,
  "data_exact": 78,
  "n_times_ok": 78,
  "time_equal": 78,
  "mne_ok": 78
 },
 "events": {
  "expected": 17232,
  "tsv": 17232,
  "src_stim_rows": 17232,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 370,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 370,
 "bytes": 1357625752,
 "subjects": 27,
 "hours": 13.264,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 78, 'duplicates_by_fingerprint': 0}; selected 78; ok 78; fail 0; subjects 27 (census measured unknown); hours 13.264; subject rules {'regex': 78}
- errors: 0
- first and last recordings (of 78):
  - {"bids": "sub-01/nirs/sub-01_task-workingmemory_run-1_nirs.snirf", "n_times_src": 5357, "n_times_out": 5357, "n_ch_src": 408, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 8.13802, "duration_s": 658.268, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers"], "types": {"NIRSCWAMPLITUDE": 408}}
  - {"bids": "sub-01/nirs/sub-01_task-workingmemory_run-2_nirs.snirf", "n_times_src": 5642, "n_times_out": 5642, "n_ch_src": 408, "data_exact": true, "time_equal": true, "events_src": 229, "events_tsv": 229, "events_from": "reader_stim", "fs": 8.13802, "duration_s": 693.289, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers"], "types": {"NIRSCWAMPLITUDE": 408}}
  - {"bids": "sub-01/nirs/sub-01_task-workingmemory_run-3_nirs.snirf", "n_times_src": 4897, "n_times_out": 4897, "n_ch_src": 408, "data_exact": true, "time_equal": true, "events_src": 229, "events_tsv": 229, "events_from": "reader_stim", "fs": 8.13802, "duration_s": 601.743, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers"], "types": {"NIRSCWAMPLITUDE": 408}}
  - {"bids": "sub-09/nirs/sub-09_task-workingmemory_run-2_nirs.snirf", "n_times_src": 4845, "n_times_out": 4845, "n_ch_src": 408, "data_exact": true, "time_equal": true, "events_src": 225, "events_tsv": 225, "events_from": "reader_stim", "fs": 8.13802, "duration_s": 595.354, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers"], "types": {"NIRSCWAMPLITUDE": 408}}
  - {"bids": "sub-09/nirs/sub-09_task-workingmemory_run-3_nirs.snirf", "n_times_src": 4839, "n_times_out": 4839, "n_ch_src": 408, "data_exact": true, "time_equal": true, "events_src": 225, "events_tsv": 225, "events_from": "reader_stim", "fs": 8.13802, "duration_s": 594.616, "pos_dim": 0, "mne_ok": true, "notes": ["signal table without a probe layout: source/detector indices are the table channel numbers"], "types": {"NIRSCWAMPLITUDE": 408}}
- aggregates over recordings: {'data_exact': 78, 'time_equal': 78, 'mne_ok': 78, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 78, 'events_from_reader_stim': 78}

## Tree (top level + first subject; tree total 370 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- sub-17
- sub-18
- sub-19
- sub-20

## dataset_description.json
```
{
  "Name": "Temporal dynamics of fNIRS-based neural activity across prefrontal subregions during working memory",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Junghan Shin"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17632/4p7952v4vc",
    "https://data.mendeley.com/datasets/4p7952v4vc",
    "https://doi.org/10.1002/hbm.26619"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "c23d9f42a1",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17632/4p7952v4vc",
      "URL": "https://data.mendeley.com/datasets/4p7952v4vc"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1002/hbm.26619)."
}

```
## participants.tsv
```
participant_id
sub-01
sub-02
sub-03
sub-04
sub-05
sub-06
sub-07
sub-08
sub-09
sub-10
sub-11
sub-12
sub-13
sub-14
sub-15
sub-16
sub-17
sub-18
sub-19
sub-20
sub-21
sub-22
sub-23
sub-24
sub-25
sub-26
sub-27

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# Temporal dynamics of fNIRS-based neural activity across prefrontal subregions during working memory

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

RESEARCH DETAILS We used a high-density frontal lobe fNIRS system (NIRSIT) to measure spatiotemporal dissociation of neural activation across the PFC during a delayed-match-to-sample task. After the appearance of the sample stimulus, we observed an immediate increase in activity in the ventral [...]

## Source

- Repository: mendeley (mendeley:4p7952v4vc)
- Dataset DOI: https://doi.org/10.17632/4p7952v4vc
- URL: https://data.mendeley.com/datasets/4p7952v4vc
- Creators (repository metadata): Junghan Shin
- Publication year: 2022
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1002/hbm.26619 (Wearable functional near‐infrared spectroscopy for measuring dissociable activation dynamics of prefrontal cortex subregions during working memory) [paper link (confirmed, reverse;title)]

## Contents of this copy

- Recordings converted: 78 of 78 selected (table files in the release); subjects: 27; total duration: 13.264 h.
- fNIRS recording files found by the census, by format: {'table': 78}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 78, 'mat': 2}. They stay available from the source repository.
- Tasks (BIDS task labels): workingmemory.
- Device (census): OBELAB NIRSIT.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 31824}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 27 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.
- Paper text on participants (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "Participants were 26 healthy adults (mean ± std: 21.69 ± 2.19 years of age, 12 female), right‐handed, with normal or corrected‐to‐normal vision, with no known n"
- Paper text on mean age (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "Participants were 26 healthy adults (mean ± std: 21.69 ± 2.19 years of age, 12 female), right‐handed, with normal or corrected‐to‐normal vision, with no known n"
- Paper text on sex split (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "Participants were 26 healthy adults (mean ± std: 21.69 ± 2.19 years of age, 12 female), right‐handed, with normal or corrected‐to‐normal vision, with no known n"

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- OBELAB NIRSIT CSV export: an ID line, 5 blank lines, an SNR row (missing in 24-2, 25-2, 27-3), a CH<k> row, then the header 'Time,Marker,780,850,...' and one raw-intensity column per channel x wavelength (780/850 nm), Time in s (0.12288 s steps, census fs 8.138 Hz).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 78 of 78 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: signal table without a probe layout: source/detector indices are the table channel numbers.

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 17232 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.

## Known gaps

- signal unit not stated -> n/a; SNR row and channel row are not converted.
- file name <a>-<b>: a taken as participant, b as run (b = 1..3 per participant; its meaning is not stated, no README in the census record); 8-1 and 13-1 are about double length and have no -2 file; 23 has no -2 file.
- 3 files (24-2, 25-2, 27-3) have no SNR row, so the header is one line earlier.
- first sample row is all zeros in some files (as exported).
- participant count: 27 IDs in the files vs 24 (repository metadata) vs 26 (paper).
- nirsit_processed_0.01.mat and nirsit_processed_0.05.mat (processed data) are not converted.
- no probe layout: source/detector indices are the channel numbers in column order (204 channels x 780/850 nm in the tested file 1-1.csv).


```
## sample sub-01/nirs/sub-01_task-workingmemory_run-1_nirs.json
```
{
  "TaskName": "workingmemory",
  "SamplingFrequency": 8.13802,
  "NIRSChannelCount": 408,
  "NIRSSourceOptodeCount": 204,
  "NIRSDetectorOptodeCount": 204,
  "RecordingDuration": 658.268,
  "RecordingType": "continuous"
}

```
## sample sub-01/nirs/sub-01_task-workingmemory_run-1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 780	NIRSCWAMPLITUDE	S1	D1	780.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good
S2_D2 780	NIRSCWAMPLITUDE	S2	D2	780.0	n/a	good
S2_D2 850	NIRSCWAMPLITUDE	S2	D2	850.0	n/a	good
S3_D3 780	NIRSCWAMPLITUDE	S3	D3	780.0	n/a	good
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	n/a	good
S4_D4 780	NIRSCWAMPLITUDE	S4	D4	780.0	n/a	good
S4_D4 850	NIRSCWAMPLITUDE	S4	D4	850.0	n/a	good
S5_D5 780	NIRSCWAMPLITUDE	S5	D5	780.0	n/a	good
S5_D5 850	NIRSCWAMPLITUDE	S5	D5	850.0	n/a	good
S6_D6 780	NIRSCWAMPLITUDE	S6	D6	780.0	n/a	good
S6_D6 850	NIRSCWAMPLITUDE	S6	D6	850.0	n/a	good
S7_D7 780	NIRSCWAMPLITUDE	S7	D7	780.0	n/a	good
S7_D7 850	NIRSCWAMPLITUDE	S7	D7	850.0	n/a	good
S8_D8 780	NIRSCWAMPLITUDE	S8	D8	780.0	n/a	good
S8_D8 850	NIRSCWAMPLITUDE	S8	D8	850.0	n/a	good
S9_D9 780	NIRSCWAMPLITUDE	S9	D9	780.0	n/a	good
S9_D9 850	NIRSCWAMPLITUDE	S9	D9	850.0	n/a	good
S10_D10 780	NIRSCWAMPLITUDE	S10	D10	780.0	n/a	good
S10_D10 850	NIRSCWAMPLITUDE	S10	D10	850.0	n/a	good
S11_D11 780	NIRSCWAMPLITUDE	S11	D11	780.0	n/a	good
S11_D11 850	NIRSCWAMPLITUDE	S11	D11	850.0	n/a	good
S12_D12 780	NIRSCWAMPLITUDE	S12	D12	780.0	n/a	good
S12_D12 850	NIRSCWAMPLITUDE	S12	D12	850.0	n/a	good
S13_D13 780	NIRSCWAMPLITUDE	S13	D13	780.0	n/a	good
S13_D13 850	NIRSCWAMPLITUDE	S13	D13	850.0	n/a	good
S14_D14 780	NIRSCWAMPLITUDE	S14	D14	780.0	n/a	good
S14_D14 850	NIRSCWAMPLITUDE	S14	D14	850.0	n/a	good
S15_D15 780	NIRSCWAMPLITUDE	S15	D15	780.0	n/a	good
S15_D15 850	NIRSCWAMPLITUDE	S15	D15
```
## sample sub-01/nirs/sub-01_task-workingmemory_run-1_events.tsv
```

```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
S23	source	n/a	n/a	n/a	n/a	n/a	n/a
S24	source	n/a	n/a	n/a	n/a	n/a	n/a
S25	source	n/a	n/a	n/a	n/a	n/a	n/a
S26	source	n/a	n/a	n/a	n/a	n/a	n/a
S27	source	n/a	n/a	n/a	n/a	n/a	n/a
S28	source	n/a	n/a	n/a	n/a	n/a	n/a
S29	source	n/a	n/a	n/a	n/a	n/a	n/a
S30	source	n/a	n/a	n/a	n/a	n/a	n/a
S31	source	n/a	n/a	n/a	n/a	n/a	n/a
S32	source	n/a	n/a	n/a	n/a	n/a	n/a
S33	source	n/a	n/a	n/a	n/a	n/a	n/a
S34	source	n/a	n/a	n/a	n/a	n/a	n/a
S35	source	n/a	n/a	n/a	n/a	n/a	n/a
S36	source	n/a	n/a	n/a	n/a	n/a	n/a
S37	source	n/a	n/a	n/a	n/a	n/a	n/a
S38	source	n/a	n/a	n/a	n/a	n/a	n/a
S39	source	n/a	n/a	n/a	n/a	n/a	n/a
S40	source	n/a	n/a	n/a	n/a	n/a	n/a
S41	source	n/a	n/a	n/a	n/a	n/a	n/a
S42	source	n/a	n/a	n/a	n/
```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
