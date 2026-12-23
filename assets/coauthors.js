(() => {
  // Research pages link directly to individual publication categories.
  function openCategory() {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.matches('details.publication-stream')) target.open = true;
  }
  openCategory();
  window.addEventListener('hashchange', openCategory);

  const section = document.querySelector('#coauthors');
  const papers = JSON.parse(section.dataset.papers);
  const byName = new Map();
  for (const paper of papers) {
    for (const name of paper.authors) {
      if (!byName.has(name)) byName.set(name, []);
      byName.get(name).push(paper);
    }
  }
  if (!byName.size) return;

  const choice = section.querySelector('select');
  const results = section.querySelector('.network-results');
  for (const name of [...byName.keys()].sort((a,b) => a.localeCompare(b))) {
    choice.add(new Option(name + ' (' + byName.get(name).length + ')', name));
  }
  section.querySelector('.network-count').textContent =
    byName.size + ' co-authors across ' + papers.length + ' selected publications';

  const repeat = section.querySelector('#repeat-authors');
  function renderNetwork() {
    // Keep one-off large teams in the full index so their cliques don't obscure the graph.
    const names = [...byName.keys()].filter(name => {
      const works = byName.get(name);
      return works.length > 1 || (!repeat.checked && works[0].authors.length < 10);
    });
    section.querySelector('.network-limit').textContent = repeat.checked
      ? 'Showing ' + names.length + ' co-authors with at least two shared publications. The list below includes everyone.'
      : 'The graph shows ' + names.length + ' co-authors. Those who appear only once, on a team of 11 or more, are available in the full list below.';

    const svg = section.querySelector('svg');
    svg.replaceChildren();
    function draw(parent, tag, attrs) {
      const el = document.createElementNS(svg.namespaceURI, tag);
      for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
      parent.append(el);
      return el;
    }

    // Evenly space labels down each side, keeping authors from the same paper together.
    const rows = Math.ceil(names.length / 2);
    const height = Math.max(400, rows * 42);
    svg.setAttribute('viewBox', '0 0 840 ' + height);
    const center = {name: 'Naomi Baes', x: 420, y: height / 2, works: papers};
    const nodes = names.map((name, i) => {
      const side = i < rows ? -1 : 1;
      const size = side < 0 ? rows : names.length - rows;
      const t = 2 * ((i % rows + .5) / size) - 1;
      return {name, side, works: byName.get(name), y: height * (1 + t) / 2,
        x: 420 + side * 177 * Math.sqrt(1 - t * t)};
    });
    const edges = [];
    for (const [i, a] of nodes.entries()) {
      for (const b of [center, ...nodes.slice(0, i)]) {
        const count = a.works.filter(p => b.works.includes(p)).length;
        if (!count) continue;
        const line = draw(svg, 'line', {x1:a.x, y1:a.y, x2:b.x, y2:b.y,
          'stroke-width': Math.sqrt(count)});
        edges.push({a, b, line});
      }
    }

    function select(name) {
      choice.value = name;
      results.replaceChildren();
      for (const node of nodes) node.group.setAttribute('aria-pressed', node.name === name);
      for (const {a,b,line} of edges) {
        line.classList.toggle('connected', a.name === name || b.name === name);
      }
      if (!name) return;
      const heading = document.createElement('h3');
      heading.textContent = 'Shared work with ' + name;
      const list = document.createElement('ul');
      for (const paper of byName.get(name)) {
        const link = document.createElement('a');
        link.href = paper.url;
        link.textContent = paper.title;
        list.appendChild(document.createElement('li')).append(link);
      }
      results.append(heading, list);
    }

    for (const node of nodes) {
      const {name, x, y, side, works} = node;
      const count = works.length;
      const label = name + ' · ' + count + (count === 1 ? ' publication' : ' publications');
      const g = node.group = draw(svg, 'g', {role:'button', tabindex:0,
        'aria-label':label, 'aria-pressed':false});
      draw(g, 'title', {}).textContent = label;
      const r = 3 + 3 * Math.sqrt(count);
      draw(g, 'circle', {cx:x, cy:y, r});
      draw(g, 'text', {x:x + side * (r + 6), y:y + 5,
        'text-anchor':side < 0 ? 'end' : 'start'}).textContent = repeat.checked ? name + ' (' + count + ')' : name;
      g.addEventListener('click', () => select(name));
      g.addEventListener('keydown', event => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          select(name);
        }
      });
    }
    const hub = draw(svg, 'g', {class:'network-center'});
    draw(hub, 'circle', {cx:center.x, cy:center.y, r:17});
    draw(hub, 'text', {x:center.x, y:center.y - 26, 'text-anchor':'middle'}).textContent = center.name;
    select(choice.value);
    choice.onchange = () => select(choice.value);
  }
  repeat.addEventListener('change', renderNetwork);
  section.hidden = false;
  renderNetwork();
})();
