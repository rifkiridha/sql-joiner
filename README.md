# SQL Joiner

Python script to merge multiple SQL files from the `input` folder into one or more output files in the `output` folder, based on the order defined in a JSON configuration file.

## Requirements

- Python 3.8+ (tested on Python 3.14)

## Folder Structure

```text
SQL-joiner/
|-- input/
|   |-- 01_base.sql
|   |-- 02_join_customer.sql
|   `-- 03_final.sql
|-- output/
|-- join_sql.py
|-- merge_jobs.json
|-- README.md
`-- README_EN.md
```

## Usage

Run from the project root:

```powershell
python .\join_sql.py
```

The command above reads the default configuration defined in the script (`DEFAULT_CONFIG`), currently:

```python
DEFAULT_CONFIG = "merge_jobs.json"
```

## Configuration Format

Example `merge_jobs.json`:

```json
{
  "jobs": [
    {
      "output": "all_queries.sql",
      "inputs": ["01_base.sql", "02_join_customer.sql", "03_final.sql"]
    }
  ]
}
```

Explanation:

- `jobs`: list of merge jobs.
- `output`: output filename created in the `output` folder.
- `inputs`: ordered list of SQL files read from the `input` folder.

## CLI Options

```powershell
python .\join_sql.py --config <path_to_config_json> --input-dir <input_folder> --output-dir <output_folder>
```

- `--config`: path to the JSON configuration file.
- `--input-dir`: source folder containing SQL files.
- `--output-dir`: destination folder for merged output.

## Output

If successful, the script prints generated files, for example:

```text
Generated: output\all_queries.sql
```

## Common Errors

- `File konfigurasi tidak ditemukan`: configuration file path is invalid.
- `Konfigurasi harus punya 'jobs'`: JSON format is invalid.
- `File SQL tidak ditemukan di folder input`: one or more files listed in `inputs` do not exist in the input folder.
