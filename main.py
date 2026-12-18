"""Перечислить файлы внутри ZIP без распаковки."""

import argparse
from pathlib import Path
from zipfile import BadZipFile, ZipFile


def main() -> None:
    parser = argparse.ArgumentParser(description="Содержимое ZIP-архива")
    parser.add_argument("archive", type=Path, metavar="ZIP")
    parser.add_argument("--sort", choices=("name", "size"), default="name")
    args = parser.parse_args()

    try:
        with ZipFile(args.archive) as archive:
            files = [item for item in archive.infolist() if not item.is_dir()]
    except (OSError, BadZipFile) as exc:
        parser.exit(1, f"Не удалось прочитать архив: {exc}\n")

    if args.sort == "size":
        files.sort(key=lambda item: (-item.file_size, item.filename.casefold()))
    else:
        files.sort(key=lambda item: item.filename.casefold())

    for item in files:
        print(f"{item.file_size:>10} байт  {item.filename!r}")
    print(f"Файлов: {len(files)}")
    print(f"Размер без сжатия: {sum(item.file_size for item in files)} байт")


if __name__ == "__main__":
    main()
