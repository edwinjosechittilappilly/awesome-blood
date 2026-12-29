"""Build the GitHub Pages directory from the README, Blood Watch, and a GitHub topic."""

import argparse
import json
import os
import re
from datetime import datetime
from html import escape
from pathlib import Path
from shutil import copyfile
from subprocess import run
from urllib.parse import urlencode, urlsplit

ROOT = Path(__file__).resolve().parent.parent
WATCH = 'https://blood-watch.kit-langton.workers.dev/data/latest.json'
TOPIC = 'awesome-blood-list'
REPO = re.compile(r'[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+')
ENTRY = re.compile(r'- \[([^]]+)]\((https://[^)\s]+)\)( \(official\))?: (.+)')
CATEGORIES = {
    'Web and APIs': 'Web & APIs',
    'Model Context Protocol (MCP)': 'MCP',
    'Data and storage': 'Data & storage',
    'UI and developer tools': 'UI & developer tools',
    'Community apps and tools': 'Apps',
    'Official command-line apps': 'Apps',
}


def fetch(url, token=None):
    headers = 'Accept: application/json\n'
    if token:
        headers += f'Authorization: Bearer {token}\n'
    response = run(
        ['curl', '-fsS', '--max-time', '15', '--user-agent', 'Awesome-Blood-catalog', '--header', '@-', url],
        input=headers, capture_output=True, text=True,
    )
    if response.returncode:
        raise ValueError(f'{urlsplit(url).hostname}: {response.stderr.strip()}')
    return json.loads(response.stdout)


def tagged_repos():
    query = {'q': f'topic:{TOPIC} is:public archived:false fork:false', 'per_page': 100}
    token = os.getenv('GH_TOKEN')
    for page in range(1, 11):
        payload = fetch(f'https://api.github.com/search/repositories?{urlencode(query | {"page": page})}', token)
        if payload['incomplete_results']:
            raise ValueError('GitHub returned incomplete topic search results')
        yield from payload['items']
        if page * 100 >= payload['total_count']:
            break


def reviewed_entries(lines):
    category = None
    for line in lines:
        if line.startswith('##'):
            category = CATEGORIES.get(line.lstrip('# '))
        elif category and line.startswith('- ['):
            match = ENTRY.fullmatch(line)
            if match is None:
                raise ValueError(f'Invalid catalog entry under {category}: {line}')
            name, url, official, description = match.groups()
            parts = urlsplit(url)
            repo = '/'.join(parts.path.strip('/').split('/')[:2]) if parts.hostname == 'github.com' else ''
            source = 'Official' if official or (category == 'Apps' and repo == 'anomalyco/blood') else 'Reviewed'
            yield dict(name=name, url=url, repo=repo, description=description, category=category, source=source)


def discovered_entry(row, source, key):
    repo = row[key]
    if not REPO.fullmatch(repo) or repo.split('/')[1] in {'.', '..'}:
        raise ValueError(f'Invalid GitHub repository: {repo}')
    return dict(name=repo.split('/')[1], url=f'https://github.com/{repo}', repo=repo,
                description=row.get('description') or '', category='Unclassified', source=source)


def build(output, watch, tagged, repository, site_url):
    captured_at = watch['capturedAt']
    if not isinstance(captured_at, str) or datetime.fromisoformat(captured_at.replace('Z', '+00:00')).tzinfo is None:
        raise ValueError('Blood Watch snapshot must have a timezone-aware capturedAt timestamp')
    entries = {}
    for row in watch['repos']:
        if not row['archived']:
            entry = discovered_entry(row, 'Indexed', 'name')
            entries[entry['url'].casefold()] = entry
    for row in tagged:
        entry = discovered_entry(row, 'Tagged', 'full_name')
        entries[entry['url'].casefold()] = entry
    for entry in reviewed_entries((ROOT / 'README.md').read_text().splitlines()):
        parts = urlsplit(entry['url'])
        repo = entry['repo']
        is_github_root = repo and parts.path.strip('/').casefold() == repo.casefold()
        key = f'https://github.com/{repo}' if is_github_root else entry['url'].rstrip('/')
        entries[key.casefold()] = entry
    priority = {'Reviewed': 0, 'Official': 1, 'Tagged': 2, 'Indexed': 3}
    ordered = sorted(entries.values(), key=lambda row: (priority[row['source']], row['name'].casefold(), row['url']))

    output.mkdir(parents=True, exist_ok=True)
    html = (ROOT / 'web' / 'index.html').read_text()
    if site_url:
        html = html.replace('content="social-preview.png"', f'content="{escape(site_url)}/social-preview.png"')
    (output / 'index.html').write_text(html)
    for filename in ('directory.css', 'directory.js'):
        copyfile(ROOT / 'web' / filename, output / filename)
    for filename in ('logo.svg', 'social-preview.png'):
        copyfile(ROOT / 'assets' / filename, output / filename)
    copyfile(ROOT / 'web' / 'blood-watch-MIT.txt', output / 'blood-watch-MIT.txt')
    copyfile(ROOT / 'LICENSE', output / 'LICENSE.txt')
    (output / 'directory.json').write_text(json.dumps({
        'entries': ordered, 'bloodWatchSnapshot': captured_at, 'repository': repository,
    }, ensure_ascii=False, separators=(',', ':')))
    print(f'Built {len(ordered)} listings in {output}.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'dist')
    parser.add_argument('--watch', type=Path, help='Read Blood Watch from a local JSON snapshot')
    parser.add_argument('--tagged', type=Path, help='Read tagged GitHub repositories from a local JSON array')
    parser.add_argument('--repository', default=os.getenv('GITHUB_REPOSITORY', ''), help='GitHub owner/repo for submissions')
    parser.add_argument('--site-url', default=os.getenv('SITE_URL', ''), help='Absolute Pages URL for link previews')
    args = parser.parse_args()
    if args.repository and not REPO.fullmatch(args.repository):
        parser.error('--repository must be in owner/repo format')
    try:
        watch = json.loads(args.watch.read_text()) if args.watch else fetch(WATCH)
        tagged = json.loads(args.tagged.read_text()) if args.tagged else tagged_repos()
        build(args.output, watch, tagged, args.repository, args.site_url.rstrip('/'))
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f'Could not build the directory: {error}\n')


if __name__ == '__main__':
    main()
