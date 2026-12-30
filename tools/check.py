"""Offline Hermes pack audit. Compare with the running version, not a fixed total."""
import argparse
import json
from pathlib import Path
import sys
from string import Formatter

import yaml

ROOT = Path(__file__).resolve().parents[1]

# Hermes 1.1.2 exports key names but not UI parameter signatures. Keep
# these named fields in sync with overviewActions and en_local_models.ts.
DESKTOP_NAMED = {
    'redesign.overviewActions.disconnectedTitle': '{name}',
    'settings.localModels.browseDownloadAria': '{name}',
    'settings.localModels.browseDownloadStarted': '{name}',
    'settings.localModels.sideloadDone': '{name}',
}


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        pairs = super().construct_pairs(node, deep=deep)
        result = {}
        for key, value in pairs:
            if not isinstance(key, str) or not key.strip() or key in result:
                raise ValueError(f'duplicate or non-string key {key!r}')
            result[key] = value
        return result


def slots(value):
    return sorted((name, spec, conversion or '') for _, name, spec, conversion
                  in Formatter().parse(value) if name is not None)


def catalog(path):
    result = {}

    def walk(tree, prefix):
        if not isinstance(tree, dict) or not tree:
            raise ValueError(f'{path}: expected a nonempty mapping at {prefix}')
        for k, v in tree.items():
            key = prefix + str(k)
            if isinstance(v, dict):
                walk(v, key + '.')
            elif key in result or not isinstance(v, str) or (not v.strip() and key != 'display.verb_connector.default'):
                raise ValueError(f'{path}: duplicate, empty or non-text entry: {key}')
            else:
                result[key] = v

    try:
        data = yaml.load(path.read_text(encoding='utf-8-sig'), Loader=UniqueLoader)
    except (ValueError, yaml.YAMLError) as exc:
        raise ValueError(f'{path}: {exc}') from exc
    walk(data, '')
    return result


def keys(path):
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if isinstance(data, dict):
        data = data.get('keys')
    if not isinstance(data, list) or not data or not all(isinstance(k, str) and k for k in data):
        raise ValueError(f'{path}: expected a nonempty list of keys')
    return set(data)


def audit(ref, directory):
    english = catalog(ref / 'en.yaml')
    results = {}
    for name, suffix in [('core', ''), ('desktop', '.desktop'), ('tui', '.tui')]:
        expected = set(english) if name == 'core' else keys(ref / f'_keys{suffix}.json')
        actual = catalog(directory / f'th{suffix}.yaml')
        common = expected.intersection(actual)
        errors = []
        references = {'core': english, 'desktop': DESKTOP_NAMED}.get(name, {})
        for key in sorted(common.intersection(references)):
            try:
                if slots(references[key]) != slots(actual[key]):
                    errors.append(key)
            except ValueError:
                errors.append(key)
        results[name] = dict(format_errors=errors, matched=len(common), total=len(expected),
                             missing=sorted(expected - actual.keys()),
                             obsolete=sorted(actual.keys() - expected))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', required=True, type=Path, help='Hermes locales directory')
    parser.add_argument('--locales', type=Path, default=ROOT / 'locales')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--strict', action='store_true', help='Fail even for missing or retired keys')
    args = parser.parse_args()
    try:
        rows = audit(args.reference, args.locales)
    except (ValueError, OSError, yaml.YAMLError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        for name, row in rows.items():
            print(f"{name}: {row['matched']}/{row['total']}")
            for issue in ('missing', 'obsolete', 'format_errors'):
                for key in row[issue]:
                    print(f'  {issue}: {key}')
    if any(row['format_errors'] for row in rows.values()):
        return 1
    return int(args.strict and any(r['missing'] or r['obsolete'] for r in rows.values()))


if __name__ == '__main__':
    sys.exit(main())
