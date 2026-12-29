"""Bind the browser corpus to the committed renderer and its legal evidence."""
import base64
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TOOL = ROOT / 'shared/bijux-docs/tooling/diagrams'
VENDOR = ROOT / 'shared/bijux-docs/assets/javascripts/vendor'


def require(condition: bool) -> None:
    if not condition:
        raise ValueError('Qualified diagram evidence differs from the committed asset')


def verify(root: Path = ROOT) -> None:
    output = root / 'artifacts/website-security/dependencies'
    renderer = output / 'renderer'
    tool = root / 'shared/bijux-docs/tooling/diagrams'
    vendor = root / 'shared/bijux-docs/assets/javascripts/vendor'
    name = 'mermaid-11.17.2.min.js'
    bundle = (renderer / name).read_bytes()
    receipt = json.loads((output / 'browser-corpus.json').read_text())
    cases = receipt['cases']
    require(receipt['passed'] is True and len(cases) == 30)
    require(all(c['passed'] is True for c in cases))
    require({e: sum(c['engine'] == e for c in cases) for e in ('chromium', 'firefox', 'webkit')} == {'chromium': 10, 'firefox': 10, 'webkit': 10})
    names = {'flow', 'sequence', 'class', 'state', 'gantt', 'pie', 'math', 'html-label', 'executable-link', 'directive'}
    require(all({c['name'] for c in cases if c['engine'] == e} == names for e in ('chromium', 'firefox', 'webkit')))
    require({s['engine'] for s in receipt['startup']} == {'chromium', 'firefox', 'webkit'} and len(receipt['startup']) == 3)
    digest = hashlib.sha256(bundle).hexdigest()
    require(receipt['bundle_sha256'] == digest)
    for filename in (name, name + '.LEGAL.txt', 'THIRD-PARTY-LICENSES.txt'):
        require((renderer / filename).read_bytes() == (vendor / filename).read_bytes())
    for filename in ('provenance.json', 'THIRD-PARTY-LICENSES.txt'):
        require((renderer / filename).read_bytes() == (tool / filename).read_bytes())
    provenance = json.loads((tool / 'provenance.json').read_text())
    asset = next(x for x in provenance['output'] if x['name'] == name)
    integrity = 'sha384-' + base64.b64encode(hashlib.sha384(bundle).digest()).decode()
    require(asset['sha256'] == digest and asset['integrity'] == integrity)
    baseline = json.loads((root / 'shared/bijux-docs/config/mkdocs-baseline.json').read_text())
    require(baseline['diagram']['sha256'] == digest)
    require(f'const integrity = "{integrity}";' in (root / 'shared/bijux-docs/scripts/mermaid-init.js').read_text())


if __name__ == '__main__':
    verify()
