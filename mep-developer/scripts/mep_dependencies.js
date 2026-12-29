/* List the ERP tables and functions each app needs registered. Read-only (GET), run in a signed-in App Studio page.
 *
 * await depLoad([...ids], 'Form' | 'ClientSubApp' | 'ClientApp', parallel)   returns the IDs that failed
 *     Load the app's form AND every installed subapp: subapps hold most of the calls. Large estates take minutes,
 *     so start it without awaiting and poll Object.keys(__mepDeps).length.
 * depFor('_App_ID')   -> {tables, sqlTables, functions, items, missing}   follows CallSubApp / CallForm targets
 *     tables = registered tables the app downloads from; sqlTables = tables named in SQL elements, which use a
 *     connection string and schema; missing = called items that are not loaded, so load them and run again
 * __mepDeps[id].functions   -> {FunctionName: [input field names]} for checking a registration's parameters
 *
 * Local device tables are left out. An unused reference to an item still counts, so the list can be slightly long.
 * functions also lists service definitions (REST or SOAP): these are installed items, not connector functions.
 * Pass the right type for each ID: the endpoint can answer with a near-empty result for a wrong type.
 */
(function (w) {
  const D = w.__mepDeps = w.__mepDeps || {};
  w.depLoad = async (ids, type, parallel = 3) => {
    const q = ids.filter(i => !D[i] || D[i].error);
    const one = async () => { for (let id; (id = q.shift());) {
      const u = type === 'Form' ? `/Develop/Form/GetComponents/${id}?appType=Form` : `/Develop/AppEditor/GetComponents/${id}?appType=${type}`;
      try { const r = await fetch(u), t = await r.text(); if (!r.ok || t.length < 300) throw new Error(r.status + ' ' + t.slice(0, 80));
        const tables = new Set(), sql = new Set(), functions = {}, calls = new Set();
        const walk = o => { if (!o || typeof o !== 'object') return; if (Array.isArray(o)) { o.forEach(walk); return; }
          if (typeof o.RegisteredTableName === 'string' && o.RegisteredTableName && !o.UseLocalTable) tables.add(o.RegisteredTableName.replace(/^"|"$/g, ''));
          if (/\.Call(SubApp|Form|Wire)$/.test(o.AppItemType || '') && typeof o.Target === 'string') calls.add(o.Target.replace(/^"|"$/g, ''));
          if (/\.SQL$/.test(o.AppItemType || '')) for (const m of String(o.Statement || '').matchAll(/\b(?:FROM|JOIN|INTO|UPDATE)\s+(?:\{\d+\}\.|\w+\.)*([A-Za-z_]\w+)/gi)) sql.add(m[1].toUpperCase());
          if (typeof o.FunctionName === 'string' && o.FunctionName) functions[o.FunctionName] = [...new Set([...(functions[o.FunctionName] || []), ...(o.InputValues || []).map(x => x.FieldName)])];
          for (const k in o) { const v = o[k]; if (typeof v === 'string') { if (v.length > 500 && /^\s*[\[{]/.test(v)) { try { walk(JSON.parse(v)); } catch (e) { } } } else walk(v); } };
        walk(JSON.parse(t)); if (/^\s*"/.test(t)) walk(JSON.parse(JSON.parse(t)));
        D[id] = { type, tables: [...tables], sql: [...sql], functions, calls: [...calls] };
      } catch (e) { D[id] = { type, error: String(e) }; } } };
    await Promise.all(Array.from({ length: parallel }, one));
    return Object.fromEntries(ids.filter(i => D[i].error).map(i => [i, D[i].error]));
  };
  w.depFor = root => { const seen = new Set(), t = new Set(), s = new Set(), f = new Set(), missing = new Set(), todo = [root];
    while (todo.length) { const i = todo.pop(); if (seen.has(i)) continue; if (!D[i] || D[i].error) { missing.add(i); continue; } seen.add(i);
      D[i].tables.forEach(x => t.add(x)); Object.keys(D[i].functions).forEach(x => f.add(x)); D[i].sql.forEach(x => s.add(x)); todo.push(...D[i].calls); }
    return { tables: [...t].sort(), sqlTables: [...s].sort(), functions: [...f].sort(), items: seen.size, missing: [...missing] }; };
})(window);
