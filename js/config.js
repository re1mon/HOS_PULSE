const DEFAULT_REPOS = [
  'HOS_HARVEST_STANDALONE',
  'HOS_HOUDINI_PRIVACY_CLEANER',
  'HOS_ARTWORK_EXTRACTOR',
  'HOS_Material_Library_Manager',
  'HOS_Perfect_Dark',
  'HOS_ATLAS'
];
const cleanText = (value, fallback, max = 120) => { const text = String(value ?? '').trim().replace(/[<>]/g, ''); return text.slice(0, max) || fallback; };
export function parseConfig(search = window.location.search) {
  const params = new URLSearchParams(search);
  const view = ['compact','card','dashboard'].includes(params.get('view')) ? params.get('view') : 'dashboard';
  const theme = ['dark','light','auto'].includes(params.get('theme')) ? params.get('theme') : 'dark';
  const repos = (params.get('repos') || DEFAULT_REPOS.join(',')).split(',').map(r => r.trim().replace(/[^\w.-]/g, '')).filter(Boolean).slice(0, 20);
  const commits = Math.min(10, Math.max(0, Number.parseInt(params.get('commits') || '3', 10) || 0));
  const refresh = Math.max(300, Number.parseInt(params.get('refresh') || '900', 10) || 900);
  const accent = /^#[0-9a-f]{6}$/i.test(params.get('accent') || '') ? params.get('accent') : '#58A6FF';
  const hide = new Set((params.get('hide') || '').split(',').map(v => v.trim()).filter(Boolean));
  return { owner: cleanText(params.get('owner'), 're1mon', 39).replace(/[^\w-]/g, ''), repos, view, theme, accent, title: cleanText(params.get('title'), view === 'compact' ? 'GIT UPDATES' : 'HOS PULSE', 80), commits, refresh, hide };
}
export function configToQuery(config) { const p = new URLSearchParams({ owner:config.owner, repos:config.repos.join(','), view:config.view, theme:config.theme, accent:config.accent, title:config.title, commits:String(config.commits), refresh:String(config.refresh) }); if (config.hide?.size) p.set('hide', [...config.hide].join(',')); return p; }
