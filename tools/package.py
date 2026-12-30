"""Bundle only the installable data files and upstream license."""
from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILES = ('plugin.yaml', 'LICENSE', 'README.md', 'locales/th.yaml',
         'locales/th.desktop.yaml', 'locales/th.tui.yaml')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='New ZIP file, must not exist')
    args = parser.parse_args()
    payload = {name: (ROOT / name).read_bytes() for name in FILES}
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with ZipFile(args.output, 'x', compression=ZIP_DEFLATED) as archive:
        for name, data in payload.items():
            archive.writestr(name, data)
    print(args.output)


if __name__ == '__main__':
    main()
