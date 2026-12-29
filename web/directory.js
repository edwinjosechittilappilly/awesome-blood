const byId = id => document.getElementById(id);
const search = byId('search');
const category = byId('category');
const listing = byId('source');
const results = byId('results');
const more = byId('more');
const project = byId('project');
const checkResult = byId('check-result');
const params = new URLSearchParams(location.search);
const batchSize = 30;
let entries;
let filtered;
let shown = 0;
const status = byId('status');
status.hidden = false;
status.textContent = 'Loading the directory…';

function make(tag, text, className) {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function projectLink(entry) {
  const link = make('a', entry.name);
  link.href = entry.url;
  return link;
}

function renderBatch() {
  const fragment = document.createDocumentFragment();
  for (const entry of filtered.slice(shown, shown + batchSize)) {
    const row = make('li', '', 'result');
    const identity = make('div');
    identity.append(projectLink(entry));
    if (entry.repo) identity.append(make('small', entry.repo));
    const meta = make('span', '', 'result-meta');
    meta.append(make('strong', entry.source), entry.category);
    row.append(identity, make('p', entry.description || 'No description provided by the repository.'), meta);
    fragment.append(row);
  }
  results.append(fragment);
  shown = results.childElementCount;
  status.textContent = filtered.length
    ? `Showing ${shown.toLocaleString()} of ${filtered.length.toLocaleString()} projects`
    : '0 projects';
  byId('empty').hidden = filtered.length > 0;
  more.hidden = shown === filtered.length;
}

function applyFilters() {
  const repo = repoName(search.value)?.toLowerCase();
  const terms = repo ? [] : search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const topic = category.value;
  const source = listing.value;
  filtered = entries.filter(entry => (!topic || entry.category === topic) &&
    (!source || entry.source === source) &&
    (repo ? entry.repoKey === repo : terms.every(term => entry.searchText.includes(term))));
  shown = 0;
  results.replaceChildren();
  renderBatch();
  for (const [key, value] of [['q', search.value.trim()], ['category', topic], ['listing', source]]) {
    if (value) params.set(key, value);
    else params.delete(key);
  }
  const query = params.toString();
  history.replaceState(null, '', `${location.pathname}${query ? `?${query}` : ''}${location.hash}`);
}

function setOptions(select, values, selected) {
  for (const name of [...new Set(values)].sort()) select.add(new Option(name, name));
  if ([...select.options].some(option => option.value === selected)) select.value = selected;
}

function repoName(value) {
  const trimmed = value.trim();
  const match = /^(?:https?:\/\/github\.com\/|github\.com\/)?([a-z\d][a-z\d-]*\/[a-z\d_.-]+)\/?(?:[?#].*)?$/i.exec(trimmed);
  if (!match) return null;
  const repo = match[1].replace(/\.git$/i, '');
  return ['', '.', '..'].includes(repo.split('/')[1]) ? null : repo;
}

function setUpSubmission(repository) {
  byId('check-form').hidden = false;
  const actions = byId('submit-actions');
  const issue = byId('open-issue');
  const local = byId('local-submission');
  if (repository) {
    byId('review-link').href = `https://github.com/${repository}#contribute`;
    byId('contribute-link').hidden = false;
  }
  project.addEventListener('input', () => {
    project.removeAttribute('aria-invalid');
    actions.hidden = true;
    checkResult.replaceChildren();
  });
  byId('check-form').addEventListener('submit', event => {
    event.preventDefault();
    actions.hidden = true;
    const repo = repoName(project.value);
    if (!repo) {
      project.setAttribute('aria-invalid', 'true');
      checkResult.textContent = 'Enter a public GitHub repository as owner/repo or a repository URL.';
      return;
    }
    project.removeAttribute('aria-invalid');
    const repoKey = repo.toLowerCase();
    const matches = entries.filter(entry => entry.repoKey === repoKey);
    if (matches.length) {
      if (matches.length === 1) checkResult.replaceChildren('Found in the directory: ', projectLink(matches[0]), '.');
      else {
        checkResult.replaceChildren(`${matches.length} listings link to this repository. `);
        const link = make('a', 'Show matching listings');
        link.href = '#browse';
        link.addEventListener('click', () => {
          search.value = repo;
          category.value = '';
          listing.value = '';
          applyFilters();
          search.focus();
        });
        checkResult.append(link);
      }
      if (matches.some(entry => ['Reviewed', 'Official'].includes(entry.source))) return;
    } else checkResult.textContent = 'No listing found in this snapshot.';
    const body = `Repository: https://github.com/${repo}\n\nWhat does it do?\n\nHow does it use or support Blood? Link to public source or docs.\n\nSuggested category (Web & APIs, MCP, Data & storage, UI & developer tools, or Apps):\n`;
    if (repository) {
      issue.href = `https://github.com/${repository}/issues/new?${new URLSearchParams({title: `Add ${repo}`, body})}`;
      issue.hidden = false;
    } else {
      byId('proposal').value = body;
      local.hidden = false;
    }
    actions.hidden = false;
  });
}

async function start() {
  const response = await fetch('directory.json');
  if (!response.ok) throw new Error(`Directory request failed: HTTP ${response.status}`);
  const data = await response.json();
  entries = data.entries;
  for (const entry of entries) {
    entry.repoKey = entry.repo.toLowerCase();
    entry.searchText = [entry.name, entry.repo, entry.description, entry.category, entry.source, entry.url].join(' ').toLowerCase();
  }
  search.value = params.get('q') || '';
  setOptions(category, entries.map(entry => entry.category), params.get('category'));
  setOptions(listing, entries.map(entry => entry.source), params.get('listing'));
  byId('snapshot').textContent = `Blood Watch snapshot: ${data.bloodWatchSnapshot.slice(0, 10)}.`;
  byId('filters').hidden = false;
  search.addEventListener('input', applyFilters);
  category.addEventListener('change', applyFilters);
  listing.addEventListener('change', applyFilters);
  more.addEventListener('click', () => {
    const previous = shown;
    renderBatch();
    results.children[previous].querySelector('a').focus();
  });
  byId('reset').addEventListener('click', () => {
    search.value = '';
    category.value = '';
    listing.value = '';
    applyFilters();
    search.focus();
  });
  setUpSubmission(data.repository);
  applyFilters();
}

start().catch(() => {
  status.textContent = 'Could not load the directory. Reload to try again.';
});
