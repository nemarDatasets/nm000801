VERDICT: PASS

# QA review: mendeley_4p7952v4vc (lane 7, rv_02, 2026-11-05)

## Summary
OBELAB NIRSIT CSV exports (78 files `<a>-<b>.csv`) were converted to SNIRF: 27 subjects, 3 runs each (2 runs for subjects 8, 13 and 23), raw intensity
204 channels x 780/850 nm, fs 8.138 Hz from Time steps of 0.12288 s. Events come from the Marker column: codes 1-8, one sample per marker (no
consecutive repeats in 1-2.csv, so there is no inflation). The gates pass, and the round trip and event counts are independent of the output. No P0/P1. The
follow-ups concern README inventory wording and the synthetic source/detector numbering.

## Findings

### P2-1 README lists the 78 converted CSV files also as "not converted"
- Evidence: README "Contents of this copy" says "Recordings converted: 78 of 78 ... (table files)", and then "Other files in the release, not
  converted ...: {'csv': 78, 'mat': 2}". The release holds only the 78 `<a>-<b>.csv` files plus 2 processed .mat files.
- Fix: NEEDS_CODE (dataset_text inventory must subtract the files selected by the table reader). Until then, add a not_converted_note:
  "only nirsit_processed_0.01.mat and nirsit_processed_0.05.mat are not converted".

### P2-2 Sidecars state 204 sources and 204 detectors (synthetic S<k>_D<k> per channel)
- Evidence: sub-01_task-workingmemory_run-1_nirs.json has NIRSSourceOptodeCount 204 and NIRSDetectorOptodeCount 204, and channels are S1_D1 ... S204_D204.
  The README explains that the indices are channel numbers, not optodes. However, the count fields are presented as facts about the device, and they are wrong
  (NIRSIT has far fewer optodes than channels).
- Fix: NEEDS_CODE. When the reader uses channel-number pairing, omit or n/a the optode counts, or add a sidecar_extra note. A real
  pairing would need the NIRSIT channel map, which is not in the release.

### P3-1 trial_type is a bare numeric code (1-8), and the value column is a constant 1.0
- Evidence: events.tsv rows such as `101.9904 n/a 1 1.0`. The counts per code are about 2,285 for codes 1-7 and 1,238 for code 8. The meaning of the codes is not
  stated in the release (the delayed-match-to-sample phases are described only in the paper).
- Fix: add an events_note saying that the codes are the raw Marker values and that their meaning is not documented in the release.

### P3-2 Two runs without markers are not named
- Evidence: sub-01 run-1 (source 1-1.csv: Marker column all 0 over 5,357 rows) and sub-24 run-2 have no events.tsv (validator EVENTS_TSV_MISSING: 2).
- Fix: add a known_gaps line naming them.

## Checks performed
- Read packet, gate_report, config (snapshot c23d9f42a1), census record via packet.
- Source: 1-1.csv and 1-2.csv header layout (ID line, 5 blank lines, SNR, CH row, `Time,Marker,780,850,...`), Marker value counts
  (1-2.csv: codes 1-7 x 30, code 8 x 19, single-sample markers).
- BIDS: events.tsv trial_type and duration distribution over all runs, the list of runs without events, a sample of channels.tsv, optodes.tsv and coordsystem.
  One SNIRF metaDataTags: MeasurementDate unknown, SubjectID 01.
- Privacy: privacy.json 0 findings. The ID line in the source CSV (device file id) is not carried. Subject labels are plain numbers. No ISO dates
  in json, tsv or README.
- Subject count: 27 IDs in the files vs 24 (repository) vs 26 (paper). This is stated in known gaps and subjects_evidence; the file set itself supports 27.

## Not covered
- The meaning of run index b (1-3) and whether 8-1 and 13-1 hold two runs concatenated: not resolvable from the release, and stated as a gap.
- The processed .mat files were not opened (to look for a channel map).
