# SQL Joiner

Script Python untuk menggabungkan beberapa file SQL dari folder `input` menjadi satu atau beberapa file hasil di folder `output`, berdasarkan urutan yang ditentukan di file konfigurasi JSON.

## Kebutuhan

- Python 3.8+ (sudah teruji di Python 3.14)

## Struktur Folder

```text
SQL-joiner/
|-- input/
|   |-- 01_base.sql
|   |-- 02_join_customer.sql
|   `-- 03_final.sql
|-- output/
|-- join_sql.py
|-- merge_jobs.json
`-- README.md
```

## Cara Pakai

Jalankan dari root project:

```powershell
python .\join_sql.py
```

Perintah di atas akan membaca konfigurasi default yang tertulis di script (`DEFAULT_CONFIG`), saat ini:

```python
DEFAULT_CONFIG = "merge_jobs.json"
```

## Format Konfigurasi

Contoh `merge_jobs.json`:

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

Penjelasan:

- `jobs`: daftar pekerjaan merge.
- `output`: nama file hasil di folder `output`.
- `inputs`: urutan file SQL yang digabung dari folder `input`.

## Opsi CLI

```powershell
python .\join_sql.py --config <path_config_json> --input-dir <folder_input> --output-dir <folder_output>
```

- `--config`: path file konfigurasi JSON.
- `--input-dir`: folder sumber file SQL.
- `--output-dir`: folder tujuan hasil gabungan.

## Output

Jika sukses, script menampilkan file yang dihasilkan, contoh:

```text
Generated: output\all_queries.sql
```

## Error Umum

- `File konfigurasi tidak ditemukan`: path config salah.
- `Konfigurasi harus punya 'jobs'`: format JSON tidak sesuai.
- `File SQL tidak ditemukan di folder input`: ada nama file pada `inputs` yang belum tersedia di folder input.
