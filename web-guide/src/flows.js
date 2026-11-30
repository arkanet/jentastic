function renderFlows() {
  const root = document.getElementById("jentastic-map-flow");
  const NS = "http://www.w3.org/2000/svg";
  const XHTML = "http://www.w3.org/1999/xhtml";
  const colors = ["var(--g1)", "var(--g2)", "var(--g3)", "var(--g4)"];
  const make = (tag, attrs = {}) => {
    const e = document.createElementNS(NS, tag);
    Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v));
    return e;
  };
  function setup(id, width, height, title) {
    const svg = root.querySelector("#" + id);
    svg.replaceChildren();
    svg.setAttribute("viewBox", `0 0 ${width} ${height}`);
    svg.setAttribute("height", height);
    const caption = make("title");
    caption.textContent = title;
    svg.append(caption);
    const defs = make("defs");
    const marker = make("marker", {
      id: id + "-arrow",
      viewBox: "0 0 8 8",
      refX: 7,
      refY: 4,
      markerWidth: 7,
      markerHeight: 7,
      orient: "auto-start-reverse",
    });
    marker.append(
      make("path", {
        d: "M 1 1 L 7 4 L 1 7",
        fill: "none",
        stroke: "var(--muted-ink)",
        "stroke-width": 1.2,
      }),
    );
    defs.append(marker);
    svg.append(defs);
    const edges = make("g"),
      nodes = make("g");
    svg.append(edges, nodes);
    return { svg, edges, nodes, id };
  }
  function edge(c, points, { arrow = false, label = "", lx, ly } = {}) {
    const p = make("path", {
      d: points.map((pt, i) => (i ? "L" : "M") + pt.join(" ")).join(" "),
      class: "edge",
    });
    if (arrow) p.setAttribute("marker-end", `url(#${c.id}-arrow)`);
    c.edges.append(p);
    if (label) {
      const t = make("text", {
        x: lx,
        y: ly,
        class: "edge-label text-small",
        "text-anchor": "middle",
      });
      t.textContent = label;
      c.nodes.append(t);
    }
  }
  function node(c, x, y, w, h, title, sub = [], color = null, shape = "rect") {
    const group = make("g", { "data-node-label": title });
    const fill = color
      ? `color-mix(in srgb, ${color} 10%, var(--panel))`
      : "var(--soft)";
    if (shape === "diamond") {
      group.append(
        make("polygon", {
          points: `${x + w / 2},${y} ${x + w},${y + h / 2} ${x + w / 2},${y + h} ${x},${y + h / 2}`,
          fill,
          class: "node-box",
        }),
      );
    } else
      group.append(
        make("rect", {
          x,
          y,
          width: w,
          height: h,
          rx: 9,
          fill,
          class: "node-box",
        }),
      );
    const fo = make("foreignObject", { x, y, width: w, height: h });
    const content = document.createElementNS(XHTML, "div");
    content.setAttribute("class", "label");
    const heading = document.createElementNS(XHTML, "div");
    heading.setAttribute("class", "node-title");
    heading.textContent = title;
    content.append(heading);
    for (const line of sub) {
      const t = document.createElementNS(XHTML, "div");
      t.setAttribute("class", "node-sub text-small");
      t.textContent = line;
      content.append(t);
    }
    fo.append(content);
    group.append(fo);
    c.nodes.append(group);
    return { x, y, w, h, cx: x + w / 2, cy: y + h / 2, bottom: y + h };
  }
  function note(c, x, y, text) {
    const t = make("text", {
      x,
      y,
      "text-anchor": "middle",
      class: "edge-label text-small",
    });
    t.textContent = text;
    c.nodes.append(t);
  }
  function forest(W) {
    const cols = W >= 680 ? 4 : 2;
    const gap = 16,
      margin = 8,
      cw = (W - margin * 2 - gap * (cols - 1)) / cols;
    const gh = 68,
      lh = 104,
      lg = 10,
      groupH = gh + 26 + 4 * (lh + lg),
      top = 140;
    const rows = Math.ceil(4 / cols),
      H = top + rows * (groupH + 34) - 34;
    const c = setup(
      "jentastic-functions-svg",
      W,
      H,
      "Albero delle funzionalità Jentastic / Nexus",
    );
    const r = node(
      c,
      Math.max(12, (W - 320) / 2),
      12,
      Math.min(W - 24, 320),
      72,
      "Jentastic / Nexus",
      ["Base Meshtastic + controllo Nexus"],
    );
    const groups = [
      [
        "Gestione del nodo",
        0,
        [
          ["Accesso e sicurezza", "SECURITY · SKEY"],
          ["Nodi e canali", "NODEDB · OWNER · ADDCH"],
          ["Automazioni", "CRON · MACRO · VOLT"],
          ["Salvataggi", "SAVE · LOAD · VAULT"],
        ],
      ],
      [
        "Traffico mesh",
        1,
        [
          ["Filtri e limiti", "DROP · FSIG · RATELIMIT"],
          ["Routing e hop", "ZH · HOPMASK"],
          ["Messaggi e avvisi", "TEXT · DM · PPING"],
          ["Integrazione MQTT", "MQTT · OKTOMQTT"],
        ],
      ],
      [
        "Osservazione",
        2,
        [
          ["Segnali RF", "RSSI · NOISE · NETSCAN"],
          ["Statistiche", "PACKETSTATS · TRACE"],
          ["Nodi monitorati", "WATCH · fino a 8 nodi"],
          ["Sensori e sistema", "POWER · ENV · SYS"],
        ],
      ],
      [
        "Radio e protocolli",
        3,
        [
          ["Modem e potenza", "SETLORA · SETPOWER"],
          ["Preset e più SF", "SPLIT · TIER"],
          ["MeshCore / Reticulum", "JENCORE · JRNODE"],
          ["LoRaWAN Class A", "JW / JENWAN"],
        ],
      ],
    ];
    groups.forEach(([title, k, leaves], i) => {
      const col = i % cols,
        row = Math.floor(i / cols),
        x = margin + col * (cw + gap),
        y = top + row * (groupH + 34),
        cx = x + cw / 2;
      const junction = y - 22;
      edge(c, [
        [r.cx, r.bottom],
        [r.cx, junction],
        [cx, junction],
        [cx, y],
      ]);
      node(c, x, y, cw, gh, title, [], colors[k]);
      const spine = x + 6;
      const start = y + gh + 26;
      edge(c, [
        [cx, y + gh],
        [cx, y + gh + 12],
        [spine, y + gh + 12],
        [spine, start + 3 * (lh + lg) + lh / 2],
      ]);
      leaves.forEach(([label, cmd], j) => {
        const yy = start + j * (lh + lg);
        edge(c, [
          [spine, yy + lh / 2],
          [x + 18, yy + lh / 2],
        ]);
        node(c, x + 18, yy, cw - 18, lh, label, [cmd], colors[k]);
      });
    });
  }
  function commands(W) {
    const c = setup(
      "jentastic-commands-svg",
      W,
      640,
      "Flusso di esecuzione dei comandi",
    );
    const gap = 22,
      bw = (W - 30 - gap) / 2,
      left = 10,
      right = W - 10 - bw;
    const local = node(
      c,
      left,
      14,
      bw,
      66,
      "App / API locale",
      ["Comando interno"],
      colors[0],
    );
    const remote = node(
      c,
      right,
      14,
      bw,
      66,
      "Mesh distante",
      ["Canale Nexus o DM"],
      colors[0],
    );
    const auth = node(
      c,
      right,
      122,
      bw,
      90,
      "Accesso e replay",
      ["SECURITY · chiavi fidate"],
      colors[0],
    );
    const reject = node(
      c,
      left,
      122,
      bw,
      90,
      "Rifiuto",
      ["Log / eventuale risposta"],
      null,
    );
    const dw = Math.min(360, W - 36),
      dx = (W - dw) / 2;
    const dispatch = node(
      c,
      dx,
      274,
      dw,
      78,
      "Nexus: interpreta il comando",
      ["Destinatario: nodo, gruppo o tutti"],
      colors[0],
    );
    edge(
      c,
      [
        [remote.cx, remote.bottom],
        [remote.cx, auth.y],
      ],
      { arrow: true },
    );
    edge(
      c,
      [
        [auth.x, auth.cy],
        [reject.x + reject.w, reject.cy],
      ],
      { arrow: true, label: "No", lx: W / 2, ly: auth.cy - 8 },
    );
    edge(
      c,
      [
        [auth.cx, auth.bottom],
        [auth.cx, 244],
        [dispatch.cx, 244],
        [dispatch.cx, dispatch.y],
      ],
      { arrow: true, label: "Sì", lx: auth.cx + 12, ly: 233 },
    );
    edge(
      c,
      [
        [local.cx, local.bottom],
        [local.cx, 100],
        [3, 100],
        [3, dispatch.cy],
        [dispatch.x, dispatch.cy],
      ],
      { arrow: true },
    );
    const aw = (W - 40) / 3;
    const labels = [
      ["Legge", ["Stato · RF"]],
      ["Imposta", ["RAM / radio", "SAVE se previsto"]],
      ["Agisce", ["Testi · trace"]],
    ];
    const actions = labels.map(([title, subs], i) =>
      node(c, 10 + i * (aw + 10), 402, aw, 102, title, subs, colors[0]),
    );
    actions.forEach((a) =>
      edge(
        c,
        [
          [dispatch.cx, dispatch.bottom],
          [dispatch.cx, 376],
          [a.cx, 376],
          [a.cx, a.y],
        ],
        { arrow: true },
      ),
    );
    const reply = node(
      c,
      dx,
      558,
      dw,
      74,
      "Risposta",
      ["App · canale · DM / pagine e jitter"],
      colors[0],
    );
    actions.forEach((a) =>
      edge(
        c,
        [
          [a.cx, a.bottom],
          [a.cx, 532],
          [reply.cx, 532],
          [reply.cx, reply.y],
        ],
        { arrow: true },
      ),
    );
  }
  function packets(W) {
    const c = setup(
      "jentastic-packets-svg",
      W,
      690,
      "Percorso funzionale dei pacchetti Meshtastic",
    );
    const full = Math.min(390, W - 32),
      x = (W - full) / 2,
      bw = (W - 42) / 2,
      left = 10,
      right = W - 10 - bw;
    const input = node(
      c,
      x,
      12,
      full,
      64,
      "Pacchetto ricevuto",
      ["Percorso Meshtastic"],
      colors[1],
    );
    const filter = node(
      c,
      x,
      118,
      full,
      88,
      "Filtri in ingresso",
      ["DROP · INVALID · FSIG · RATELIMIT"],
      colors[1],
    );
    edge(
      c,
      [
        [input.cx, input.bottom],
        [filter.cx, filter.y],
      ],
      { arrow: true },
    );
    const no = node(c, left, 264, bw, 86, "Scarto", [
      "Niente consegna o relay",
    ]);
    const yes = node(
      c,
      right,
      264,
      bw,
      86,
      "Servizi e NodeDB",
      ["Pacchetto accettato"],
      colors[1],
    );
    edge(
      c,
      [
        [filter.cx, filter.bottom],
        [filter.cx, 236],
        [no.cx, 236],
        [no.cx, no.y],
      ],
      { arrow: true, label: "Bloccato", lx: no.cx, ly: 226 },
    );
    edge(
      c,
      [
        [filter.cx, filter.bottom],
        [filter.cx, 236],
        [yes.cx, 236],
        [yes.cx, yes.y],
      ],
      { arrow: true, label: "Passa", lx: yes.cx, ly: 226 },
    );
    const app = node(
      c,
      left,
      394,
      bw,
      80,
      "Uso locale",
      ["App · messaggi · moduli"],
      colors[2],
    );
    const routing = node(
      c,
      right,
      394,
      bw,
      80,
      "Routing",
      ["ZH · hop · rebroadcast"],
      colors[1],
    );
    edge(
      c,
      [
        [yes.cx, yes.bottom],
        [yes.cx, 366],
        [app.cx, 366],
        [app.cx, app.y],
      ],
      { arrow: true },
    );
    edge(
      c,
      [
        [yes.cx, yes.bottom],
        [yes.cx, routing.y],
      ],
      { arrow: true },
    );
    const out = node(
      c,
      right,
      520,
      bw,
      72,
      "Filtri in uscita",
      ["OUTDROP"],
      colors[1],
    );
    const tx = node(c, right, 632, bw, 54, "Trasmissione", [], colors[3]);
    edge(
      c,
      [
        [routing.cx, routing.bottom],
        [out.cx, out.y],
      ],
      { arrow: true },
    );
    edge(
      c,
      [
        [out.cx, out.bottom],
        [tx.cx, tx.y],
      ],
      { arrow: true },
    );
    node(
      c,
      left,
      520,
      bw,
      128,
      "Osservazione",
      ["RSSI · statistiche · WATCH", "Raccolta lungo il percorso"],
      colors[2],
    );
  }
  function radio(W) {
    const c = setup(
      "jentastic-radio-svg",
      W,
      830,
      "Radio condivisa e percorsi di protocollo",
    );
    const full = Math.min(400, W - 28),
      x = (W - full) / 2,
      bw = (W - 48) / 2,
      left = 12,
      right = W - 12 - bw;
    const hw = node(
      c,
      x,
      14,
      full,
      76,
      "Una radio condivisa",
      ["Percorsi disponibili secondo build e chip"],
      colors[3],
    );
    const configs = [
      [left, 152, "Meshtastic", ["Mesh e messaggi", "App Meshtastic"]],
      [
        right,
        152,
        "JenCore → MeshCore",
        ["Testi, contatti e relay", "Canali JC: nell’app"],
      ],
      [
        left,
        354,
        "JenRNode → Reticulum",
        ["KISS su TCP / BLE", "BRIDGE o STANDALONE"],
      ],
      [
        right,
        354,
        "JenWAN → LoRaWAN",
        ["Telemetria e posizione", "Finestre Class A dedicate"],
      ],
    ];
    configs.forEach(([xx, yy, title, sub]) => {
      const n = node(c, xx, yy, bw, 150, title, sub, colors[3]);
      edge(
        c,
        [
          [hw.cx, hw.bottom],
          [hw.cx, yy - 24],
          [n.cx, yy - 24],
          [n.cx, yy],
        ],
        { arrow: true },
      );
    });
    note(c, W / 2, 554, "Configurazione della radio");
    const split = node(
      c,
      left,
      588,
      bw,
      112,
      "SPLIT",
      ["Due preset", "ROOF · CLIENT · MSF"],
      colors[3],
    );
    const tier = node(
      c,
      right,
      588,
      bw,
      112,
      "TIER",
      ["Più SF, stessa frequenza", "Solo LR2021"],
      colors[3],
    );
    edge(c, [
      [split.cx, split.bottom],
      [split.cx, 738],
      [tier.cx, 738],
      [tier.cx, tier.bottom],
    ]);
    note(c, W / 2, 765, "SPLIT e TIER si escludono");
    note(c, W / 2, 798, "TIER: più detector, un demodulatore");
  }
  const drawAll = () => {
    const W = Math.max(290, Math.round(root.clientWidth));
    forest(W);
    commands(W);
    packets(W);
    radio(W);
  };
  drawAll();
}
