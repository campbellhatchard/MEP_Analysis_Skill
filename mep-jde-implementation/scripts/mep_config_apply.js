/* Read and WRITE configuration values from a signed-in App Studio page (open Develop > Library first).
 * cfgSave changes the tenant. Use it only where the user has authorised configuration changes.
 *
 * cfgRead(app, [tabs])               -> {ELEMENT: {tab, kind, env: {Dev|AllEnv|...: [value, initial, hasOverride]}}}
 * cfgSave(app, tab, {ELEMENT: formula}, envId) -> {set, miss, alerts, errors}
 *
 * app    "*Globals" or an application ID.     tab  category tab number; find it with cfgRead over tabs 0..N.
 * envId  column prefix of the environment, e.g. "Dev". Elements that are not environment-specific use "AllEnv",
 *        so saving one of those changes EVERY environment.
 * Values are formulas, so text needs its own quotes: '"Y"', 'Text(26353)', 'RepositoryFile("HELP_x")'.
 * Success = alerts contains "Config values saved". Always read back with cfgRead afterwards.
 * Keep each call short: browser tools often stop a script at about 45 s. The page script finishes on its own, so
 * re-read before you retry. Never use this for passwords or keys; an administrator types those.
 */
(function (w0) {
  const url = (app, tab) => '/Develop/AddOrEditConfigurationValue?appid=' + encodeURIComponent(app) + '&readonly=false&tabid=' + tab;
  const frame = u => new Promise((ok, no) => {
    document.getElementById('cfgFrame')?.remove();
    const f = document.createElement('iframe');
    f.id = 'cfgFrame'; f.style.cssText = 'position:fixed;left:-3000px;width:1400px;height:900px';
    f.onload = () => ok(f.contentWindow); setTimeout(() => no(new Error('page load timed out')), 35000);
    f.src = u; document.body.append(f);
  });
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  w0.cfgRead = async (app, tabs) => {
    const o = {};
    for (const t of tabs) {
      const d = new DOMParser().parseFromString(await (await fetch(url(app, t))).text(), 'text/html');
      d.querySelectorAll('.categoryPanelHolder [id*="."]').forEach(e => {
        if (!e.hasAttribute('data-initialvalue')) return;
        const i = e.id.indexOf('.'), env = e.id.slice(0, i), n = e.id.slice(i + 1);
        const v = e.classList.contains('InputFormulaField') ? e.getAttribute('data-formula')
          : e.tagName === 'SELECT' ? e.getAttribute('data-value') : e.getAttribute('data-value') || e.getAttribute('value');
        (o[n] = o[n] || { tab: t, kind: e.tagName + (e.type ? ':' + e.type : ''), env: {} }).env[env] =
          [v, e.getAttribute('data-initialvalue'), e.getAttribute('data-hasoverride')];
      });
    }
    return o;
  };
  w0.cfgSave = async (app, tab, vals, envId) => {
    if (!envId) throw new Error('envId is required, e.g. "Dev"');
    const w = await frame(url(app, tab)), d = w.document, alerts = [], set = [], miss = [];
    w.alert = m => alerts.push(m); w.confirm = m => { alerts.push('CONFIRM ' + m); return false; };
    await sleep(600);
    for (const [k, v] of Object.entries(vals)) {
      const e = d.getElementById(envId + '.' + k) || d.getElementById('AllEnv.' + k);
      if (!e) { miss.push(k); continue; }
      if (e.tagName === 'SELECT') { e.setAttribute('data-value', v); [...e.options].forEach(x => { if (x.value === v) e.value = v; }); }
      else if (e.classList.contains('InputFormulaField')) { e.setAttribute('data-formula', v); e.value = v; e.setAttribute('value', v); }
      else { e.setAttribute('value', v); if (e.type === 'checkbox') e.checked = v === e.getAttribute('data-onvalue'); }
      set.push(e.id);
    }
    if (set.length) {
      if (w.setDirtyFlag) w.setDirtyFlag();
      d.getElementById('SaveButton').click();
      for (let i = 0; i < 50 && !alerts.length; i++) await sleep(300);
    }
    return { set, miss, alerts, errors: [...d.querySelectorAll('.save-validation-errors')].map(x => x.textContent) };
  };
})(window);
