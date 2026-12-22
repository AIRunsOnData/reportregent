# Architecture (planned)

ReportRegent starts once data is in the warehouse. The evidence store is the centre of the
design: testing, explaining and correcting all use it.

## Running parts

- **Web app:** approvals, history and explanations.
- **Worker:** runs jobs (learn, check, run, why, correct).
- **Postgres:** ReportRegent's own records and job queue.
- **File storage:** saved evidence as Parquet files, read with DuckDB.

## Evidence store

Warehouses keep old data only for a short time, so ReportRegent saves its own copy:

1. Split each dataset by day.
2. Fingerprint each day's contents.
3. Save a Parquet file only for days whose fingerprint changed.
4. Save a manifest of the files each run used.

Files are never edited. A corrected day becomes a new file, so any published number can be
recalculated exactly from its definition version and manifest.

## Explaining a change

Four runs: old and new definition, each on old and new data. The difference splits into the
effect of the definition, the effect of the data and, if needed, both together.

## Rules that always hold

- Every published number can be recalculated from its definition and manifest.
- Nothing is sent if a check fails.
- Every correction points to the report it replaces.
- When saved data is deleted for privacy or age, the published number stays but is marked as no
  longer explainable.
