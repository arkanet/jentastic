const GUIDE = JSON.parse(document.getElementById("guide-data").textContent);

const $ = (s) => document.querySelector(s);
const esc = (s) =>
  String(s ?? "").replace(
    /[&<>"']/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
        c
      ],
  );
const normalize = (s) =>
  String(s)
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
const groups = [
  "Gestione del nodo",
  "Traffico mesh",
  "Osservazione",
  "Radio e protocolli",
];
const categories = new Map(GUIDE.categories.map((c) => [c.id, c]));
const commands = new Map(GUIDE.commands.map((c) => [c.id, c]));
const ICONS = {
  map: '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="3" width="6" height="6" rx="1"/><rect x="3" y="15" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/>',
  route:
    '<circle cx="5" cy="5" r="2"/><circle cx="19" cy="19" r="2"/><path d="M7 5h7a4 4 0 0 1 0 8h-4a4 4 0 0 0 0 8h7"/>',
  list: '<path d="M9 6h12M9 12h12M9 18h12M3 6h1M3 12h1M3 18h1"/>',
  book: '<path d="M4 4h7a3 3 0 0 1 3 3v14a4 4 0 0 0-4-2H4zM14 7a3 3 0 0 1 3-3h4v15h-4a3 3 0 0 0-3 2"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7h.01"/>',
  shield: '<path d="m12 3 8 3v6c0 4-4 7-8 9-4-2-8-5-8-9V6zM8 12l3 3 5-6"/>',
  nodes:
    '<circle cx="12" cy="5" r="3"/><circle cx="5" cy="19" r="3"/><circle cx="19" cy="19" r="3"/><path d="m10 8-4 8m8-8 4 8M8 19h8"/>',
  sliders:
    '<path d="M4 6h16M4 12h16M4 18h16"/><circle cx="8" cy="6" r="2"/><circle cx="16" cy="12" r="2"/><circle cx="10" cy="18" r="2"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
  disk: '<path d="M5 3h12l4 4v14H3V3zM7 3v6h10V3M7 21v-8h10v8"/>',
  terminal:
    '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3m6 0h4"/>',
  filter: '<path d="M3 4h18l-7 8v7l-4 2v-9z"/>',
  message: '<path d="M4 4h16v13H9l-5 4zM8 8h8M8 12h5"/>',
  activity: '<path d="M2 12h5l3-8 4 16 3-8h5"/>',
  eye: '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  chip: '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4m6-4v4M9 18v4m6-4v4M2 9h4m-4 6h4m12-6h4m-4 6h4"/>',
  radio:
    '<path d="M8 16a6 6 0 0 1 0-8m8 8a6 6 0 0 0 0-8M5 19a10 10 0 0 1 0-14m14 14a10 10 0 0 0 0-14M12 14v8"/><circle cx="12" cy="12" r="2"/>',
  layers: '<path d="m12 3 10 5-10 5L2 8zm-10 9 10 5 10-5M2 16l10 5 10-5"/>',
  bridge: '<path d="M3 20V7m18 13V7M3 10c6 8 12 8 18 0M3 17h18M8 14v3m8-3v3"/>',
  network:
    '<rect x="9" y="2" width="6" height="5" rx="1"/><rect x="2" y="17" width="6" height="5" rx="1"/><rect x="16" y="17" width="6" height="5" rx="1"/><path d="M12 7v6M5 17v-4h14v4"/>',
  cloud: '<path d="M6 18a5 5 0 0 1-1-10 7 7 0 0 1 13-1 5 5 0 0 1 0 11z"/>',
  search: '<circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/>',
  close: '<path d="m6 6 12 12M6 18 18 6"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1"/>',
  moon: '<path d="M21 13A9 9 0 0 1 11 3a9 9 0 1 0 10 10z"/>',
  menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
  copy: '<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 8V3H3v13h5"/>',
  check: '<path d="m5 12 4 4L20 5"/>',
  chevron: '<path d="m9 5 7 7-7 7"/>',
};
const icon = (name) =>
  `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${ICONS[name] || ICONS.info}</svg>`;
const main = $("#main"),
  dialog = $("#command-dialog");
let draft = null,
  dialogState = null,
  lastFocus = null,
  searchTimer = null;
const metaWarn = (s) =>
  /Sperimentale|Riavvio|Cambia ID|Elimina|Cambio RF|Controllo TX/.test(s);
const badges = (c) =>
  (c.badges || [])
    .map(
      (b) =>
        `<span class="badge ${metaWarn(b) ? "warn" : ""}">${esc(b)}</span>`,
    )
    .join("");
const rootCommand = (text) => {
  const token = text.trim().split(/\s+/)[0].toUpperCase();
  return (
    commands.get(token) ||
    GUIDE.commands.find((c) => c.aliases.includes(token)) ||
    null
  );
};
function go(params = {}) {
  closeMenu();
  const h = new URLSearchParams(params).toString();
  if (location.hash.slice(1) === h) render();
  else location.hash = h;
}
function params() {
  return new URLSearchParams(location.hash.slice(1));
}
function openCommand(id, text) {
  const c = commands.get(id);
  if (!c) return;
  draft = text || null;
  lastFocus = document.activeElement;
  const p = params();
  p.set("cmd", id);
  go(Object.fromEntries(p));
}
function closeCommand() {
  const p = params();
  p.delete("cmd");
  go(Object.fromEntries(p));
}
function foot() {
  return `<footer class="footer"><span>Jentastic / Nexus · Public build · Guida ${esc(GUIDE.version)} · ${GUIDE.commit.slice(0, 12)}</span><span><button type="button" data-action="source">Scarica reference originale</button> · <a href="https://github.com/arkanet/jentastic/tree/${GUIDE.commit}" target="_blank" rel="noreferrer">Sorgente GitHub</a></span></footer>`;
}
function pageHead(eyebrow, title, lead, extra = "") {
  return `<header class="page-head"><div class="eyebrow">${esc(eyebrow)}</div><h1>${esc(title)}</h1><p class="lead">${esc(lead)}</p>${extra}</header>`;
}
function breadcrumb(title, group = "") {
  return `<div class="breadcrumb"><button data-view="map">Mappa funzioni</button>${icon("chevron")}${group ? `<span>${esc(group)}</span>${icon("chevron")}` : ""}<span>${esc(title)}</span></div>`;
}
function commandCard(c) {
  return `<button class="command-card" type="button" data-command="${esc(c.id)}"><span class="cmd-name">${esc(c.name)}</span>${c.aliases.length ? `<span class="cmd-aliases">Alias: ${esc(c.aliases.join(" · "))}</span>` : ""}<span class="cmd-desc">${esc(c.description)}</span><span class="cmd-footer">${badges(c) || `<span class="badge">${c.variants.length} ${c.variants.length === 1 ? "variante" : "varianti"}</span>`}</span></button>`;
}
function renderMap() {
  const groupIcons = ["sliders", "route", "activity", "radio"];
  main.innerHTML =
    pageHead(
      "Guida ai comandi",
      "Guida ai comandi Nexus",
      "Scegli una funzione per consultare comandi, parametri ed esempi.",
      `<div class="meta-row"><span class="badge accent">${GUIDE.categories.length} aree funzionali</span><span>${GUIDE.commands.length} comandi</span><span>·</span><span>Consultabile offline</span></div>`,
    ) +
    `<div class="map-origin">${icon("radio")}<div><b>JENTASTIC / NEXUS</b><small>Firmware Meshtastic esteso</small></div></div><div class="forest" aria-label="Albero delle aree funzionali">${groups
      .map(
        (g, i) =>
          `<section class="branch" data-group="${i}"><div class="branch-head">${icon(groupIcons[i])}<span>${esc(g)}</span></div><div class="branch-nodes">${GUIDE.categories
            .filter((c) => c.group === g)
            .map(
              (c) =>
                `<button class="category-tile" type="button" data-category="${c.id}"><span class="tile-title">${esc(c.title)}</span><span class="tile-desc">${esc(c.short)}</span><span class="tile-count">${c.count} ${c.count === 1 ? "comando" : "comandi"}</span></button>`,
            )
            .join("")}</div></section>`,
      )
      .join(
        "",
      )}</div><div class="map-tip">${icon("info")}<span>Le schede riportano sintassi, salvataggio delle impostazioni e hardware richiesto.</span></div><div class="section-title"><h2>Comandi frequenti</h2><button type="button" data-view="catalog">Tutti i comandi</button></div><div class="quick-row">${["INFO", "LORA-STATUS", "RSSI", "FIREWALL", "WATCH", "VAULT"].map((id) => `<button type="button" class="mono" data-command="${id}">${id}</button>`).join("")}</div>${foot()}`;
}
function renderCategory(id) {
  const c = categories.get(id);
  if (!c) {
    go();
    return;
  }
  const list = GUIDE.commands
    .filter((x) => x.category === id)
    .sort((a, b) => a.name.localeCompare(b.name));
  main.innerHTML =
    breadcrumb(c.title, c.group) +
    pageHead(
      c.group,
      c.title,
      c.intro,
      `<div class="meta-row"><span class="badge accent">${list.length} comandi</span><button class="button small" type="button" data-view="recipes">Percorsi guidati</button></div>`,
    ) +
    `<div class="command-grid">${list.map(commandCard).join("")}</div><details class="reference-toggle"><summary>Reference della categoria</summary><div class="reference-note">Testo originale in inglese, con sintassi e risposte del firmware.</div><div class="reference">${(id === "basics" ? GUIDE.reference["1"] || "" : "") + (GUIDE.reference[c.section] || "")}</div></details>${foot()}`;
}
function renderCatalog(q = "") {
  const words = normalize(q).trim().split(/\s+/).filter(Boolean);
  const list = GUIDE.commands
    .filter((c) => words.every((w) => normalize(c.search).includes(w)))
    .sort((a, b) => {
      const na = normalize(a.name),
        nb = normalize(b.name),
        needle = normalize(q);
      const score = (n) => (n === needle ? 0 : n.startsWith(needle) ? 1 : 2);
      return q
        ? score(na) - score(nb) || a.name.localeCompare(b.name)
        : a.name.localeCompare(b.name);
    });
  main.innerHTML =
    pageHead(
      q ? "Ricerca nella guida" : "Catalogo completo",
      q ? `Risultati per “${q}”` : "Tutti i comandi",
      `${list.length} comandi ${q ? "trovate" : "disponibili"}. Cerca anche per alias, funzione o parola della sintassi.`,
    ) +
    (list.length
      ? `<div class="result-list">${list.map((c) => `<button class="result-row" type="button" data-command="${c.id}"><span><span class="cmd-name">${esc(c.name)}</span>${c.aliases.length ? `<span class="cmd-aliases" style="display:block;margin-top:5px">${esc(c.aliases.join(" · "))}</span>` : ""}</span><span class="cmd-desc">${esc(c.description)}</span><span class="result-category">${esc(categories.get(c.category).title)}</span></button>`).join("")}</div>`
      : `<div class="empty">${icon("search")}<p>Nessun comando corrisponde alla ricerca.</p><p class="text-small">Prova un nome come RSSI, un alias come FW o una funzione come telemetria.</p><button class="button" data-action="clear-search">Cancella ricerca</button></div>`) +
    foot();
}
function renderRecipes(id) {
  const recipe = GUIDE.recipes.find((r) => r.id === id);
  if (!recipe) {
    main.innerHTML =
      pageHead(
        "Sequenze",
        "Percorsi guidati",
        "Sequenze di comandi da eseguire sul nodo. Ogni passaggio apre la scheda corrispondente.",
      ) +
      `<div class="recipe-grid">${GUIDE.recipes.map((r) => `<button class="recipe-card" type="button" data-recipe="${r.id}">${icon(categories.get(r.category).icon)}<span><h3>${esc(r.title)}</h3><p>${esc(r.summary)}</p><small>${r.steps.length} passaggi · ${esc(categories.get(r.category).title)}</small></span></button>`).join("")}</div>${foot()}`;
    return;
  }
  main.innerHTML =
    `<div class="breadcrumb"><button data-view="recipes">Percorsi guidati</button>${icon("chevron")}<span>${esc(recipe.title)}</span></div>` +
    pageHead("Percorso guidato", recipe.title, recipe.summary) +
    `<div class="steps">${recipe.steps
      .map(([cmd, label], i) => {
        const c = rootCommand(cmd);
        return `<div class="step"><div class="step-number">${i + 1}</div><div class="step-box"><p class="step-label">${esc(label)}</p><div class="step-command"><code>${esc(cmd)}</code>${c ? `<button type="button" class="button small" data-command="${c.id}" data-draft="${esc(cmd)}">Apri comando</button>` : ""}</div></div></div>`;
      })
      .join(
        "",
      )}</div><div class="recipe-foot">Sostituisci gli argomenti tra &lt;…&gt; con i tuoi valori. La pagina prepara i comandi: eseguili dall’app collegata al nodo e attendi il risultato prima di passare al successivo.</div>${foot()}`;
}
function installFlows() {
  renderFlows();
  const flowRoot = $("#jentastic-map-flow");
  flowRoot.querySelectorAll('[role="tab"]').forEach((button) =>
    button.addEventListener("click", () => {
      flowRoot.querySelectorAll('[role="tab"]').forEach((b) => {
        const active = b === button;
        b.classList.toggle("active", active);
        b.setAttribute("aria-selected", String(active));
        document.getElementById(b.getAttribute("aria-controls")).hidden =
          !active;
      });
    }),
  );
  const links = {
    "Accesso e sicurezza": "security",
    "Nodi e canali": "nodes",
    Automazioni: "automation",
    Salvataggi: "storage",
    "Filtri e limiti": "firewall",
    "Routing e hop": "routing",
    "Messaggi e avvisi": "messaging",
    "Integrazione MQTT": "messaging",
    "Segnali RF": "observation",
    Statistiche: "observation",
    "Nodi monitorati": "watch",
    "Sensori e sistema": "sensors",
    "Modem e potenza": "radio",
    "Preset e più SF": "split",
    "MeshCore / Reticulum": "jencore",
    "LoRaWAN Class A": "jenwan",
    "Accesso e replay": "security",
    Legge: "observation",
    Imposta: "channels",
    Agisce: "messaging",
    "Filtri in ingresso": "firewall",
    "Servizi e NodeDB": "nodes",
    Routing: "routing",
    "Filtri in uscita": "firewall",
    Osservazione: "observation",
    Trasmissione: "radio",
    Meshtastic: "messaging",
    "JenCore → MeshCore": "jencore",
    "JenRNode → Reticulum": "rnode",
    "JenWAN → LoRaWAN": "jenwan",
    SPLIT: "split",
    TIER: "split",
  };
  flowRoot.querySelectorAll("[data-node-label]").forEach((node) => {
    const dest = links[node.getAttribute("data-node-label")];
    if (!dest) return;
    node.setAttribute("data-nav", dest);
    node.setAttribute("role", "button");
    node.setAttribute("tabindex", "0");
    node.setAttribute("aria-label", `Apri ${categories.get(dest).title}`);
    node.addEventListener("click", () => go({ cat: dest }));
    node.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter" || ev.key === " ") {
        ev.preventDefault();
        go({ cat: dest });
      }
    });
  });
}
function renderFlowView() {
  main.innerHTML =
    pageHead(
      "Flussi",
      "Flussi di funzionamento",
      "Cambia vista per leggere struttura, comandi, pacchetti o protocolli. Seleziona un riquadro per aprire i comandi collegati.",
    ) + `<div class="flow-surface">${GUIDE.flowHtml}</div>${foot()}`;
  installFlows();
  const button = $("#jentastic-commands-tab");
  if (button) button.click();
}
function setActive(p) {
  const view = p.get("view") || "map",
    cat = p.get("cat");
  document.querySelectorAll("#nav-main [data-view]").forEach((b) => {
    b.classList.toggle(
      "active",
      !cat && !p.get("q") && b.dataset.view === view,
    );
    b.setAttribute(
      "aria-current",
      b.classList.contains("active") ? "page" : "false",
    );
  });
  document.querySelectorAll("#sidebar-nav [data-category]").forEach((b) => {
    b.classList.toggle("active", b.dataset.category === cat);
    b.setAttribute(
      "aria-current",
      b.classList.contains("active") ? "page" : "false",
    );
  });
}
function render() {
  const p = params(),
    view = p.get("view") || "map",
    q = p.get("q") || "",
    cat = p.get("cat");
  if ($("#search").value !== q) $("#search").value = q;
  setActive(p);
  if (q) renderCatalog(q);
  else if (cat) renderCategory(cat);
  else if (view === "catalog") renderCatalog();
  else if (view === "recipes") renderRecipes(p.get("recipe"));
  else if (view === "flows") renderFlowView();
  else renderMap();
  const command = p.get("cmd");
  if (command && commands.has(command)) showCommand(commands.get(command));
  else {
    if (dialog.open) dialog.close();
    dialogState = null;
    if (lastFocus?.isConnected) lastFocus.focus();
  }
  document.title =
    command && commands.has(command)
      ? `${command} · Guida Nexus`
      : cat && categories.has(cat)
        ? `${categories.get(cat).title} · Guida Nexus`
        : "Jentastic / Nexus - Guida ai comandi";
}
function allForms(c) {
  const forms = [...new Set(c.variants.flatMap((v) => v.forms || []))];
  const preferred = forms.indexOf(c.name);
  if (preferred > 0) forms.unshift(forms.splice(preferred, 1)[0]);
  return forms.length ? forms : [c.name];
}
function showCommand(c) {
  const forms = allForms(c),
    initial = draft || forms[0] || c.name;
  draft = null;
  dialogState = { command: c, scope: "local", target: "", form: initial };
  $("#dialog-content").innerHTML =
    `<header class="dialog-head"><div><div class="category-label">${esc(categories.get(c.category).title)}</div><h2 id="dialog-title">${esc(c.name)}</h2>${c.aliases.length ? `<div class="alias-line">Alias: ${esc(c.aliases.join(" · "))}</div>` : ""}</div><button class="icon-button" type="button" data-action="close-command" aria-label="Chiudi comando">${icon("close")}</button></header><div class="dialog-body"><p class="command-explanation">${esc(c.description)}</p><div class="dialog-badges">${badges(c)}</div><section class="builder" aria-label="Preparazione del comando"><h3>Comando da inviare</h3><div class="field"><label for="variant-select">Sintassi / sottocomando</label><select id="variant-select">${forms.map((f, i) => `<option value="${i}">${esc(f)}</option>`).join("")}</select></div><div class="builder-controls"><label>Destinazione<select id="scope-select"><option value="local">Nodo locale</option><option value="node">Un nodo per ID</option><option value="group">Un gruppo</option><option value="broadcast">Broadcast</option></select></label><label id="target-wrap" hidden>Destinatario<input id="target-input" autocomplete="off" spellcheck="false" placeholder="!1234abcd"></label></div><label for="command-edit" class="text-small text-muted">Comando e parametri</label><textarea id="command-edit" class="command-edit" spellcheck="false" rows="3">${esc(initial)}</textarea><div class="command-ready" id="command-ready"></div><div class="builder-bottom"><button type="button" class="button primary" id="copy-command">${icon("copy")}Copia comando</button><span class="copy-status" id="copy-status" aria-live="polite"></span></div><p class="builder-note">Incolla il comando nell’app Meshtastic collegata al nodo. Completa i valori tra &lt;…&gt; e scegli le opzioni. Il prefisso locale indica dove eseguire il comando; le azioni radio possono comunque trasmettere.</p></section>${c.tips.length ? `<h3 class="dialog-section-title">Da sapere</h3><ul class="tips">${c.tips.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>` : ""}${c.examples.length ? `<h3 class="dialog-section-title">Esempi e sequenze</h3><div class="example-list">${c.examples.map((e) => `<div class="example-row"><code>${esc(e)}</code><button type="button" class="button small" data-example="${esc(e)}">Prepara</button></div>`).join("")}</div>` : ""}<h3 class="dialog-section-title">Sintassi e varianti della reference</h3><div class="variant-list">${c.variants.map((v, i) => `<section class="variant"><div class="variant-top"><code>${esc(v.syntax)}</code><button type="button" class="button small" data-variant="${i}">Usa modello</button></div><details><summary>Dettagli dalla reference</summary><p>${esc(v.description)}</p>${v.output ? `<pre>${esc(v.output)}</pre>` : ""}</details></section>`).join("")}</div>${
      c.related.filter((id) => commands.has(id)).length
        ? `<h3 class="dialog-section-title">Comandi collegati</h3><div class="related">${c.related
            .filter((id) => commands.has(id))
            .map(
              (id) =>
                `<button class="button small mono" data-command="${esc(id)}">${esc(id)}</button>`,
            )
            .join("")}</div>`
        : ""
    }<footer class="dialog-footer"><span>Reference inclusa · public build · ${GUIDE.commit.slice(0, 12)}</span><a href="${esc(c.sourceUrl)}" target="_blank" rel="noreferrer">Apri la fonte su GitHub</a></footer></div>`;
  const matching = forms.indexOf(initial);
  $("#variant-select").value = String(matching >= 0 ? matching : 0);
  $("#variant-select").addEventListener("change", (e) => {
    $("#command-edit").value = forms[+e.target.value];
    updateBuilder();
  });
  $("#scope-select").addEventListener("change", updateBuilder);
  $("#target-input").addEventListener("input", updateBuilder);
  $("#command-edit").addEventListener("input", updateBuilder);
  $("#copy-command").addEventListener("click", () => copyReady());
  $("#dialog-content")
    .querySelectorAll("[data-example]")
    .forEach((b) =>
      b.addEventListener("click", () => {
        setDraft(b.dataset.example);
        $("#command-edit").focus();
      }),
    );
  $("#dialog-content")
    .querySelectorAll("[data-variant]")
    .forEach((b) =>
      b.addEventListener("click", () => {
        setDraft(c.variants[+b.dataset.variant].forms[0]);
        $("#command-edit").focus();
      }),
    );
  updateBuilder();
  if (!dialog.open) dialog.showModal();
  dialog.scrollTop = 0;
}
function setDraft(text) {
  $("#command-edit").value = text;
  const i = allForms(dialogState.command).indexOf(text);
  if (i >= 0) $("#variant-select").value = String(i);
  updateBuilder();
}
function updateBuilder() {
  if (!dialogState) return;
  const scope = $("#scope-select").value;
  const target = $("#target-input").value.trim();
  const raw = $("#command-edit").value.trim();
  const result = prepareCommand(raw, scope, target);
  $("#target-wrap").hidden = !["node", "group"].includes(scope);
  $("#target-input").placeholder =
    scope === "group" ? "Nome del gruppo" : "!1234abcd";
  $("#command-ready").textContent = result.text;
  $("#copy-command").disabled = Boolean(result.error);
  $("#copy-status").textContent =
    result.error ||
    (result.template
      ? "Completa gli argomenti e scegli le opzioni."
      : "Pronto.");
  dialogState.ready = result.text;
  dialogState.error = result.error;
}

async function copyText(text) {
  try {
    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(text);
      return true;
    }
  } catch {}
  const helper = document.createElement("textarea");
  helper.value = text;
  helper.style.cssText = "position:fixed;left:-10000px;top:0";
  (dialog.open ? dialog : document.body).append(helper);
  helper.select();
  let ok = false;
  try {
    ok = document.execCommand("copy");
  } catch {}
  helper.remove();
  return ok;
}
async function copyReady() {
  if (!dialogState || dialogState.error) return;
  const ok = await copyText(dialogState.ready);
  $("#copy-status").textContent = ok
    ? "Copiato. Incollalo nell’app collegata al nodo."
    : "Copia manualmente il comando mostrato sopra.";
  if (!ok) {
    const range = document.createRange();
    range.selectNodeContents($("#command-ready"));
    const sel = getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
  }
}
function downloadSource() {
  const blob = new Blob([GUIDE.source], {
      type: "text/markdown;charset=utf-8",
    }),
    url = URL.createObjectURL(blob),
    a = document.createElement("a");
  a.href = url;
  a.download = "nexus-commands.original.md";
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function closeMenu() {
  document.body.classList.remove("nav-open");
  $("#menu-toggle").setAttribute("aria-expanded", "false");
  syncSidebar();
}
function syncSidebar() {
  const narrow = matchMedia("(max-width:900px)").matches;
  $("#sidebar").inert = narrow && !document.body.classList.contains("nav-open");
}
function initializeNavigation() {
  const views = [
    ["map", "map", "Mappa funzioni"],
    ["flows", "route", "Flussi operativi"],
    ["catalog", "list", "Tutti i comandi"],
    ["recipes", "book", "Percorsi guidati"],
  ];
  $("#nav-main").innerHTML = views
    .map(
      ([v, i, l]) =>
        `<button type="button" data-view="${v}">${icon(i)}<span>${l}</span></button>`,
    )
    .join("");
  $("#sidebar-nav").innerHTML = groups
    .map(
      (g) =>
        `<h3>${esc(g)}</h3>${GUIDE.categories
          .filter((c) => c.group === g)
          .map(
            (c) =>
              `<button type="button" data-category="${c.id}">${icon(c.icon)}<span>${esc(c.title)}</span><span class="count">${c.count}</span></button>`,
          )
          .join("")}`,
    )
    .join("");
  $("#menu-toggle").innerHTML = icon("menu");
  $("#search-icon").outerHTML = icon("search");
  $("#offline-label").innerHTML = icon("check") + "Disponibile offline";
  $("#menu-toggle").addEventListener("click", () => {
    const open = document.body.classList.toggle("nav-open");
    $("#menu-toggle").setAttribute("aria-expanded", String(open));
    syncSidebar();
    if (open) $("#sidebar [data-view]").focus();
  });
  $("#nav-overlay").addEventListener("click", closeMenu);
  syncSidebar();
}
function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  $("#theme-toggle").innerHTML = icon(theme === "dark" ? "sun" : "moon");
  $("#theme-toggle").setAttribute(
    "aria-label",
    theme === "dark" ? "Usa tema chiaro" : "Usa tema scuro",
  );
  try {
    localStorage.setItem("nexus-guide-theme", theme);
  } catch {}
}
document.addEventListener("click", (e) => {
  const cat = e.target.closest("[data-category]");
  if (cat) {
    go({ cat: cat.dataset.category });
    window.scrollTo(0, 0);
    return;
  }
  const command = e.target.closest("[data-command]");
  if (command) {
    openCommand(command.dataset.command, command.dataset.draft);
    return;
  }
  const view = e.target.closest("[data-view]");
  if (view) {
    go(view.dataset.view === "map" ? {} : { view: view.dataset.view });
    window.scrollTo(0, 0);
    return;
  }
  const recipe = e.target.closest("[data-recipe]");
  if (recipe) {
    go({ view: "recipes", recipe: recipe.dataset.recipe });
    window.scrollTo(0, 0);
    return;
  }
  const action = e.target.closest("[data-action]")?.dataset.action;
  if (action === "close-command") closeCommand();
  else if (action === "source") downloadSource();
  else if (action === "clear-search") {
    $("#search").value = "";
    go({ view: "catalog" });
    $("#search").focus();
  }
});
dialog.addEventListener("cancel", (e) => {
  e.preventDefault();
  closeCommand();
});
dialog.addEventListener("click", (e) => {
  if (e.target === dialog) {
    const r = dialog.getBoundingClientRect();
    if (
      e.clientX < r.left ||
      e.clientX > r.right ||
      e.clientY < r.top ||
      e.clientY > r.bottom
    )
      closeCommand();
  }
});
$("#search").addEventListener("input", (e) => {
  clearTimeout(searchTimer);
  const q = e.target.value;
  searchTimer = setTimeout(() => go(q ? { q } : { view: "catalog" }), 160);
});
$("#theme-toggle").addEventListener("click", () =>
  setTheme(
    document.documentElement.dataset.theme === "dark" ? "light" : "dark",
  ),
);
document.addEventListener("keydown", (e) => {
  const editing = /^(INPUT|TEXTAREA|SELECT)$/.test(
    document.activeElement?.tagName,
  );
  if (
    (e.key === "/" && !editing) ||
    (e.key.toLowerCase() === "k" && (e.ctrlKey || e.metaKey))
  ) {
    if (!dialog.open) {
      e.preventDefault();
      $("#search").focus();
    }
  }
  if (e.key === "Escape" && !dialog.open) closeMenu();
});
window.addEventListener("hashchange", render);
let resizeTimer;
window.addEventListener("resize", () => {
  syncSidebar();
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(() => {
    if (params().get("view") === "flows" && !dialog.open) {
      const active = $('#jentastic-map-flow [aria-selected="true"]')?.id;
      installFlows();
      if (active) document.getElementById(active)?.click();
    }
  }, 140);
});
initializeNavigation();
let theme;
try {
  theme = localStorage.getItem("nexus-guide-theme");
} catch {}
setTheme(
  theme ||
    (matchMedia("(prefers-color-scheme:dark)").matches ? "dark" : "light"),
);
render();
