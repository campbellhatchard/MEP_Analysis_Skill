// MEP App Studio flow extractor, renderer and diff.
// Paste into the browser console on <tenant>/Develop/Library while signed in.
// Read-only: GET requests only. Results stay in window.__mep; read them back with mepChunk().
//
//   await mepLoad('APP_ID', 'Form')                  // or 'ClientApp' / 'ClientSubApp'
//   mepSummary('APP_ID')                             // counts, subroutines, calls, services, tables, literals
//   mepRender('APP_ID')                              // text outline of every subroutine, following edges
//   await mepDiff('CUST_APP', '_APP', 'Form')        // + added, ~ changed, > edges only, - missing
//   mepStash(anyValue); mepChunk(0, 30000)           // read large output in pieces
(function () {
  const M = (window.__mep = window.__mep || { apps: {}, out: '' });

  const url = (id, t) =>
    t === 'Form' ? `/Develop/Form/GetComponents/${encodeURIComponent(id)}?appType=Form`
    : t === 'ServiceDefinition' ? `/Develop/ServiceDefinitionEditor/GetComponents?id=${encodeURIComponent(id)}&appType=ServiceDefinition`
    : `/Develop/AppEditor/GetComponents/${encodeURIComponent(id)}?appType=${t}`;

  const NOISE = new Set(['LicenseRestriction','Title','HasAnchors','ParentOwnerInfo','NextConnector','TrueConnector','FalseConnector',
    'NoDataConnector','UnsupportedConnector','ReturnCodeConnectingLines','AppItemType','FullType','Notes','ID','Name','Disabled','Kept',
    'Left','Top','Width','Height','Depth','SectionNumber','NewConnections','ConnectingID','LineName','Side','ParentFlowChartId','Owner',
    'StorageLocationRequired','IsOverride','IsFromFormComponent','FormComponentId','FormComponentPanelId','NextItem','TrueItem','FalseItem',
    'NoDataItem','DefaultItem','UnsupportedItem','IncludeSubroutineID','Table','LogPlatformMetrics','condition','subAppVersion','SubAppVersion']);

  const se = e => e.ScriptElement || {};
  const props = e => JSON.stringify(Object.entries(se(e)).filter(([k, v]) => !NOISE.has(k) && v !== null && v !== '' && v !== false));
  const edges = e => (e.ConnectingLines || []).map(c => (c.Text || c.Name || '') + '>' + c.EndingElementID).join(' ');
  const desc = e => se(e).Description || se(e).Name || '';

  window.mepLoad = async (id, type) => {
    const r = await fetch(url(id, type), { method: 'GET', credentials: 'same-origin' });
    if (!r.ok) throw new Error(`${id}: HTTP ${r.status}`);
    const j = await r.json();
    const els = (j.FlowChartItems && j.FlowChartItems.elements) || [];
    M.apps[id] = { type, raw: j, els, byId: new Map(els.map(e => [e.ID, e])) };
    return `${id}: ${els.length} elements`;
  };

  window.mepSummary = id => {
    const a = M.apps[id]; if (!a) throw new Error('mepLoad first');
    const count = {}, subs = new Set(), calls = new Set(), svc = new Set(), tables = new Set(), lits = new Set(), texts = new Set();
    for (const e of a.els) {
      count[e.Type] = (count[e.Type] || 0) + 1;
      const s = se(e), js = JSON.stringify(s);
      if (e.Type === 'Subroutine') subs.add(desc(e) || e.ID);
      if (/Call(SubApp|Form|Wire)/.test(e.Type)) calls.add(`${e.Type}:${s.SubAppId || s.FormId || s.AppId || s.Target || desc(e)}`);
      if (e.Type === 'FunctionCall') svc.add(s.FunctionName || desc(e));
      for (const m of js.matchAll(/"(?:TableName|TableId|Table_Name)":"([^"]+)"/g)) tables.add(m[1]);
      for (const m of js.matchAll(/\b(5\d{4}|[6-9]\d{4})\b/g)) texts.add(m[1]);
      for (const m of js.matchAll(/'([^'\\]{2,60})'/g)) lits.add(m[1]);
    }
    return { id, type: a.type, elements: a.els.length, byType: count, subroutines: [...subs], calls: [...calls],
      services: [...svc], tables: [...tables], candidateTextIds: [...texts], stringLiterals: [...lits] };
  };

  // Walk each subroutine from its Subroutine node; print one line per element, indented by branch depth.
  window.mepRender = (id, maxLines = 5000) => {
    const a = M.apps[id]; if (!a) throw new Error('mepLoad first');
    const lines = [];
    const starts = a.els.filter(e => e.Type === 'Subroutine');
    const unreached = new Set(a.els.map(e => e.ID));
    for (const s of starts) {
      lines.push(`\n## ${desc(s) || s.ID}`);
      const seen = new Set();
      const walk = (eid, depth, label) => {
        if (lines.length > maxLines) return;
        const e = a.byId.get(eid); if (!e) return;
        const pad = '  '.repeat(depth) + (label ? `[${label}] ` : '');
        if (seen.has(eid)) { lines.push(`${pad}-> goto ${e.Type} "${desc(e)}" (${eid})`); return; }
        seen.add(eid); unreached.delete(eid);
        const s2 = se(e);
        const extra = e.Type === 'FunctionCall' ? ` fn=${s2.FunctionName}` : '';
        lines.push(`${pad}${e.Type} "${desc(e)}"${extra} (${eid})`);
        const out = e.ConnectingLines || [];
        if (out.length === 1 && !(out[0].Text || '').trim()) walk(out[0].EndingElementID, depth, '');
        else for (const c of out) walk(c.EndingElementID, depth + 1, c.Text || c.Name || '');
      };
      for (const c of s.ConnectingLines || []) walk(c.EndingElementID, 1, '');
      unreached.delete(s.ID);
    }
    const orphans = [...unreached].map(i => a.byId.get(i)).filter(e => e && e.Type !== 'Variable');
    if (orphans.length) {
      lines.push('\n## Not reached from any Subroutine start (possible dead code, or reached via non-edge calls)');
      for (const e of orphans) lines.push(`  ${e.Type} "${desc(e)}" in ${se(e).ParentFlowChartId} (${e.ID})`);
    }
    return mepStash(lines.join('\n'));
  };

  window.mepDiff = async (custId, pristineId, type) => {
    if (!M.apps[custId]) await mepLoad(custId, type);
    if (!M.apps[pristineId]) await mepLoad(pristineId, type);
    const C = M.apps[custId].els, P = M.apps[pristineId].els;
    const pm = new Map(P.map(e => [e.ID, e])), cm = new Map(C.map(e => [e.ID, e]));
    const rows = [];
    for (const e of C) {
      const p = pm.get(e.ID), chart = se(e).ParentFlowChartId;
      if (!p) rows.push(['+', chart, e.Type, desc(e), props(e)]);
      else if (props(e) !== props(p)) rows.push(['~', chart, e.Type, desc(e), props(e) + '  WAS ' + props(p)]);
      else if (edges(e) !== edges(p)) rows.push(['>', chart, e.Type, desc(e), edges(e) + '  WAS ' + edges(p)]);
    }
    for (const e of P) if (!cm.has(e.ID)) rows.push(['-', se(e).ParentFlowChartId, e.Type, desc(e), props(e)]);
    const tally = rows.reduce((t, r) => (t[r[0]] = (t[r[0]] || 0) + 1, t), {});
    mepStash(rows.map(r => r.join('\t')).join('\n'));
    return { custom: C.length, pristine: P.length, shared: C.filter(e => pm.has(e.ID)).length, tally, chars: M.out.length };
  };

  window.mepStash = v => { M.out = typeof v === 'string' ? v : JSON.stringify(v, null, 1); return `stashed ${M.out.length} chars`; };
  window.mepChunk = (start = 0, n = 30000) => M.out.slice(start, start + n);
})();
