#!/usr/bin/env python3
"""Gabungkan file SQL dari folder input ke output berdasarkan konfigurasi."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


DEFAULT_CONFIG = "merge_jobs.json"


class ConfigError(Exception):
    """Error untuk validasi konfigurasi."""


def resolve_path(base_dir: Path, value: str) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return (base_dir / path).resolve()


def read_jobs(config_path: Path) -> list[dict[str, Any]]:
    if not config_path.exists():
        raise ConfigError(f"File konfigurasi tidak ditemukan: {config_path}")

    try:
        payload = json.loads(config_path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        raise ConfigError(f"Format JSON tidak valid di {config_path}: {exc}") from exc

    jobs = payload.get("jobs")
    if not isinstance(jobs, list) or not jobs:
        raise ConfigError("Konfigurasi harus punya 'jobs' berupa list yang tidak kosong.")

    normalized_jobs: list[dict[str, Any]] = []
    for idx, job in enumerate(jobs, start=1):
        if not isinstance(job, dict):
            raise ConfigError(f"jobs[{idx}] harus object.")

        output_name = job.get("output")
        inputs = job.get("inputs")

        if not isinstance(output_name, str) or not output_name.strip():
            raise ConfigError(f"jobs[{idx}].output harus string dan tidak boleh kosong.")

        if not isinstance(inputs, list) or not inputs:
            raise ConfigError(f"jobs[{idx}].inputs harus list dan tidak boleh kosong.")

        clean_inputs: list[str] = []
        for file_name in inputs:
            if not isinstance(file_name, str) or not file_name.strip():
                raise ConfigError(
                    f"jobs[{idx}].inputs hanya boleh berisi nama file string non-empty."
                )
            clean_inputs.append(file_name.strip())

        normalized_jobs.append(
            {
                "output": output_name.strip(),
                "inputs": clean_inputs,
            }
        )

    return normalized_jobs


def merge_sql_files(job: dict[str, Any], input_dir: Path, output_dir: Path) -> Path:
    missing_files: list[str] = []
    chunks: list[str] = []

    for file_name in job["inputs"]:
        sql_path = input_dir / file_name
        if not sql_path.exists():
            missing_files.append(file_name)
            continue
        chunks.append(sql_path.read_text(encoding="utf-8-sig").rstrip())

    if missing_files:
        raise FileNotFoundError(
            f"File SQL tidak ditemukan di folder input: {', '.join(missing_files)}"
        )

    merged = "\n\n".join(part for part in chunks if part.strip()).rstrip()
    if merged:
        merged += "\n"

    output_path = output_dir / job["output"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(merged, encoding="utf-8")
    return output_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Gabungkan file SQL dari folder input ke folder output."
    )
    parser.add_argument(
        "--config",
        default=DEFAULT_CONFIG,
        help=f"Path file konfigurasi JSON (default: {DEFAULT_CONFIG})",
    )
    parser.add_argument(
        "--input-dir",
        default="input",
        help="Folder input berisi file SQL (default: input)",
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Folder output hasil gabungan (default: output)",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    base_dir = Path(__file__).resolve().parent
    config_path = resolve_path(base_dir, args.config)
    input_dir = resolve_path(base_dir, args.input_dir)
    output_dir = resolve_path(base_dir, args.output_dir)

    if not input_dir.exists():
        raise ConfigError(f"Folder input tidak ditemukan: {input_dir}")

    jobs = read_jobs(config_path)

    generated_files: list[Path] = []
    for job in jobs:
        generated_files.append(merge_sql_files(job, input_dir, output_dir))

    for path in generated_files:
        try:
            display_path = path.relative_to(base_dir)
        except ValueError:
            display_path = path
        print(f"Generated: {display_path}")

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ConfigError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
