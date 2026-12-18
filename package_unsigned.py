"""Build unsigned release packages from complete build outputs (no Azure signing)."""
import argparse
import os
from pathlib import Path

from scripts import release


def emit(name, value):
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
        f.write(f'{name}={value}\n')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--arch', choices=('x86_64', 'arm64'), default='x86_64')
    parser.add_argument('--build-outputs', type=Path,
                        default=Path('build/src/out/Default'))
    parser.add_argument('--seven-zip', type=Path,
                        default=Path('C:/Program Files/7-Zip/7z.exe'))
    args = parser.parse_args()
    args.build_outputs = args.build_outputs.resolve()
    if not args.seven_zip.is_absolute():
        args.seven_zip = args.seven_zip.resolve()

    work = release.stage_build(args.build_outputs, args.seven_zip, args.arch)
    nsis, mini, portable = release.build_packages(
        work, args.build_outputs, args.seven_zip)
    print(f'Unsigned packages: {nsis}, {mini}, {portable}')
    emit('artifacts', work / 'artifacts')


if __name__ == '__main__':
    main()
