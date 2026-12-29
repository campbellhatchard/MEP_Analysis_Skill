/* Trace which configuration elements the installed logic really uses. Read-only (GET), run in a signed-in App Studio page.
 *
 * await cfgTrace(['_App_Form_1', ...], 'Form' | 'ClientSubApp' | 'ClientApp')   repeat until every called item is loaded
 * cfgTraceMissing()      IDs matched by the call pattern that are not loaded yet (some are plain names, not items)
 * cfgUsage()             {ELEMENT: {usedIn: [...], declaredOnly: [...], how: {expression: count}}}
 * cfgMismatch(config)    literals an element is compared with that it can never store; config = config.json from read_packages.py
 *
 * declaredOnly = the value is loaded into a variable that nothing else reads: the setting has no effect there.
 * Variables whose initial value converts the setting, such as IfElse(GetConfigValue(...) = "0", "N", "Y"), are skipped by
 * cfgMismatch and listed in __cfgTrace[item].converted. An app can also convert it in a later Assignment: look for the
 * variable as an assignment Target before you report a fault.
 * Static reading only. Report the result as "from the logic", not as observed behaviour.
 */
(function (w) {
  const R = w.__cfgTrace = w.__cfgTrace || {};
  const parse = raw => {
    let j = JSON.parse(raw); if (typeof j === 'string') j = JSON.parse(j);
    const by = {};
    (function walk(o) {
      if (!o || typeof o !== 'object') return;
      if (Array.isArray(o)) { o.forEach(walk); return; }
      if (o.ScriptElement && o.ScriptElement.ID) by[o.ScriptElement.ID] = o.ScriptElement;
      for (const k in o) { const v = o[k];
        if (typeof v === 'string' && v.length > 500 && /^\s*[\[{]/.test(v)) { try { walk(JSON.parse(v)); } catch (e) { } } else walk(v); }
    })(j);
    const strs = (o, acc, path) => { if (o && typeof o === 'object') for (const k in o) { const v = o[k];
      if (k === 'ShapeInfo' || /image|svg|icon/i.test(k)) continue;
      if (typeof v === 'string') { if (v.length < 4000 && !v.startsWith('<svg')) acc.push([path + k, v]); } else strs(v, acc, path + k + '.'); } return acc; };
    const S = Object.values(by).map(e => ({ e, title: e.Title || e.Description || '', s: strs(e, [], '') }));
    const re = /GetConfigValue\(\s*"([^"]+)"/g, reads = [], vars = {}, converted = {}, uses = [];
    S.forEach(x => x.s.forEach(([p, v]) => { for (const m of v.matchAll(re)) {
      reads.push([m[1], x.title, p, v]);
      (x.e.Variables || []).forEach(q => { const iv = q.InitialValue || ''; if (!iv.includes('"' + m[1] + '"')) return; vars[q.ID] = m[1];
        if (!/^\s*(?:(?:Trim|ToUpper)\(\s*)*GetConfigValue\(\s*"[^"]*"\s*(?:,\s*"[^"]*"\s*)?\)[\s)]*$/.test(iv)) converted[q.ID] = iv; }); } }));
    const vr = Object.keys(vars).map(q => [q, new RegExp('\\b' + q.replace(/[^\w]/g, '\\$&') + '\\b')]);
    S.forEach(x => x.s.forEach(([p, v]) => { if (/ID$|Description$/.test(p) && !/formula/i.test(p) || /\.?title$|(^|\.)Target$/i.test(p) || v.includes('GetConfigValue')) return;
      vr.forEach(([q, r]) => { if (r.test(v)) uses.push([vars[q], x.title, p, v, q]); }); }));
    return { reads, vars, converted, uses };
  };
  w.cfgTrace = async (ids, type, callPattern = /"(_?[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]{3,})"/g) => {
    for (const id of ids) {
      const k = type + ':' + id; if (R[k] && !R[k].error) continue;
      const u = type === 'Form' ? `/Develop/Form/GetComponents/${id}?appType=Form` : `/Develop/AppEditor/GetComponents/${id}?appType=${type}`;
      try { const r = await fetch(u), t = await r.text();
        R[k] = !r.ok || t.length < 300 ? { error: r.status + ' ' + t.slice(0, 80) } : Object.assign(parse(t), { calls: [...new Set([...t.matchAll(callPattern)].map(m => m[1]))] });
      } catch (e) { R[k] = { error: String(e) }; }
    }
    return Object.fromEntries(ids.map(i => [i, R[type + ':' + i].error || 'ok']));
  };
  w.cfgTraceMissing = () => { const have = new Set(Object.keys(R).map(k => k.split(':')[1])), o = new Set();
    Object.values(R).forEach(v => (v.calls || []).forEach(c => { if (!have.has(c)) o.add(c); })); return [...o].sort(); };
  w.cfgUsage = () => { const E = {}, g = n => E[n] = E[n] || { usedIn: new Set(), declaredOnly: new Set(), how: {} };
    const add = (e, q) => { e.how[q] = (e.how[q] || 0) + 1; };
    for (const [k, v] of Object.entries(R)) { if (v.error) continue; const id = k.split(':')[1], held = new Set(Object.values(v.vars));
      v.reads.forEach(([n, t, p, x]) => { const e = g(n); if (held.has(n) && /InitialValue/i.test(p)) e.declaredOnly.add(id); else { e.usedIn.add(id); add(e, x.slice(0, 160)); } });
      v.uses.forEach(([n, t, p, x]) => { const e = g(n); e.usedIn.add(id); add(e, x.slice(0, 160)); }); }
    for (const n in E) { const e = E[n]; e.declaredOnly = [...e.declaredOnly].filter(i => !e.usedIn.has(i)); e.usedIn = [...e.usedIn]; } return E; };
  w.cfgMismatch = config => { const out = {};
    for (const [k, v] of Object.entries(R)) { if (v.error) continue; const id = k.split(':')[1];
      const chk = (n, x, name) => { const c = config[n]; if (!c || !(c.options || []).length) return; const ok = c.options.map(o => o[1]);
        const esc = name.replace(/[^\w]/g, '\\$&');
        for (const m of x.matchAll(new RegExp(esc + '(?:"[^=<>]*)?\\s*\\)*\\s*(?:=|<>)\\s*"([^"]*)"', 'g')))
          if (m[1] !== '' && !ok.includes(m[1])) ((out[n] = out[n] || { stores: ok, compared: {} }).compared[m[1]] = out[n].compared[m[1]] || new Set()).add(id); };
      v.reads.forEach(([n, t, p, x]) => chk(n, x, n)); v.uses.forEach(([n, t, p, x, q]) => { if (!v.converted[q]) chk(n, x, q); }); }
    for (const n in out) for (const l in out[n].compared) out[n].compared[l] = [...out[n].compared[l]]; return out; };
})(window);
