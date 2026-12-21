(function () {
  "use strict";
  var resizers = [];
  function onResize(fn) { resizers.push(fn); }

  // ------------------------------------------------------------------ anchors
  // Open any collapsed panel that contains (or is) the anchor in the URL, then scroll to it.
  function openForHash() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    var changed = false;
    for (var n = el; n; n = n.parentElement) {
      if (n.tagName === "DETAILS" && !n.open) { n.open = true; changed = true; }
    }
    if (changed) el.scrollIntoView();
  }
  window.addEventListener("hashchange", openForHash);
  openForHash();

  // ------------------------------------------------------------------ search
  var q = document.getElementById("q");
  var links = [].slice.call(document.querySelectorAll(".tocgroup a[data-k]"));
  var none = document.getElementById("q-none");
  function filter() {
    var words = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    var shown = 0;
    links.forEach(function (a) {
      var ok = words.every(function (w) { return a.getAttribute("data-k").indexOf(w) >= 0; });
      a.parentElement.hidden = !ok;
      if (ok) shown++;
    });
    none.hidden = shown > 0;
    return links.filter(function (a) { return !a.parentElement.hidden; });
  }
  q.addEventListener("input", filter);
  q.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
      var hits = filter();
      if (hits.length) location.hash = hits[0].getAttribute("href");
    }
  });

  // ------------------------------------------------------------------ formatting
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function neg(v, f) { return v < 0 ? "\u2212" + f(-v) : f(v); }
  function num(v, dp) { return v.toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp }); }
  var FMT = {
    pct1: function (v) { return neg(v, function (x) { return x.toFixed(1) + "%"; }); },
    pct2: function (v) { return neg(v, function (x) { return x.toFixed(2) + "%"; }); },
    usd_tril: function (v) { return "$" + num(v / 1000, 2) + " trillion"; },
    index1: function (v) { return num(v, 1); },
    index3: function (v) { return num(v, 3); }
  };
  function g(v) { return String(+v.toPrecision(6)); }
  function axisFmt(fmt, v) {
    if (v < 0) return "\u2212" + axisFmt(fmt, -v);
    if (fmt.indexOf("pct") === 0) return g(v) + "%";
    if (fmt === "usd_tril") return "$" + g(v / 1000) + "T";
    return g(v);
  }
  function fmtDate(iso, f) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7), dd = +iso.slice(8, 10);
    if (f === "q") return "Q" + (Math.floor((m - 1) / 3) + 1) + " " + y;
    if (f === "m") return MONTHS[m - 1] + " " + y;
    if (f === "a") return String(y);
    if (f === "fy") return "FY " + y;
    return MONTHS[m - 1] + " " + dd + ", " + y;
  }
  function t(iso) { return Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10)); }
  function niceTicks(lo, hi, n) {
    if (hi === lo) { hi += 1; lo -= 1; }
    var raw = (hi - lo) / (n - 1), mag = Math.pow(10, Math.floor(Math.log10(raw)));
    var step = [1, 2, 2.5, 5, 10].map(function (m) { return m * mag; }).filter(function (s) { return s >= raw; })[0];
    var out = [], v = Math.floor(lo / step) * step;
    while (v <= hi + step * 0.5) { out.push(+v.toFixed(10)); v += step; }
    if (out[out.length - 1] < hi) out.push(+v.toFixed(10));
    return out;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  // ------------------------------------------------------------------ full history (lazy)
  var fullPromise = null;
  function loadFull() {
    if (!fullPromise) {
      fullPromise = fetch("series.json", { cache: "no-cache" }).then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      });
    }
    return fullPromise;
  }

  // ------------------------------------------------------------------ drawing
  // panels: [{fmt, unit, zero, series:[{n, f, p, cls, dash}]}]
  function draw(plot, panels, rec, start, end, opts) {
    var Wd = Math.max(300, Math.round(plot.clientWidth || 640));
    var narrow = Wd < 520;
    var multi = panels.some(function (p) { return p.series.length > 1; }) || panels.length > 1;
    var ML = narrow ? 44 : 54, MR = multi ? (narrow ? 92 : 128) : (narrow ? 62 : 76);
    var PH = narrow ? 170 : 210, GAP = 34, MT = 10, MB = 26, HEAD = panels.length > 1 ? 18 : 0;
    var H = MT + panels.length * (PH + HEAD) + (panels.length - 1) * GAP + MB;
    var t0 = t(start), t1 = t(end);
    function X(iso) { return ML + (t(iso) - t0) / (t1 - t0) * (Wd - ML - MR); }
    var parts = [], hov = [], desc = [];
    var top = MT;
    panels.forEach(function (pan, pi) {
      var y0top = top + HEAD;
      var vals = [];
      pan.series.forEach(function (s) {
        s.w = s.p.filter(function (o) { return o[0] >= start && o[0] <= end; });
        s.w.forEach(function (o) { vals.push(o[1]); });
      });
      if (!vals.length) { top += PH + HEAD + GAP; return; }
      var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals);
      if (pan.zero) lo = Math.min(lo, 0);
      var ticks = niceTicks(lo, hi, narrow ? 4 : 5), ya = ticks[0], yb = ticks[ticks.length - 1];
      function Y(v) { return y0top + (1 - (v - ya) / (yb - ya)) * PH; }
      if (HEAD) parts.push('<text class="phead" x="' + ML + '" y="' + (top + 12) + '">' + esc(pan.unitLabel) + "</text>");
      rec.forEach(function (sp) {
        if (sp[1] < start || sp[0] > end) return;
        var xa = Math.max(X(sp[0] < start ? start : sp[0]), ML), xb = X(sp[1] > end ? end : sp[1]);
        parts.push('<rect class="rec" x="' + xa.toFixed(1) + '" y="' + y0top + '" width="' + Math.max(xb - xa, 1.5).toFixed(1) + '" height="' + PH + '"/>');
      });
      ticks.forEach(function (tk) {
        var y = Y(tk).toFixed(1);
        parts.push('<line class="' + (tk === 0 ? "zero" : "grid") + '" x1="' + ML + '" x2="' + (Wd - MR) + '" y1="' + y + '" y2="' + y + '"/>');
        parts.push('<text class="ax" x="' + (ML - 6) + '" y="' + (+y + 4) + '" text-anchor="end">' + esc(axisFmt(pan.fmt, tk)) + "</text>");
      });
      // lines + end labels (pushed apart)
      var ends = [];
      pan.series.forEach(function (s) {
        if (!s.w.length) return;
        var d = "", prev = null;
        s.w.forEach(function (o) {
          // break the line across gaps (e.g., a missing month)
          var gap = prev && (t(o[0]) - t(prev[0])) > { d: 10, m: 40, q: 100, a: 400, fy: 460 }[s.f] * 864e5;
          d += (d && !gap ? "L" : "M") + X(o[0]).toFixed(1) + "," + Y(o[1]).toFixed(1);
          prev = o;
        });
        parts.push('<path class="ln ' + s.cls + '" d="' + d + '"' + (s.dash ? ' stroke-dasharray="' + s.dash + '"' : "") + "/>");
        var last = s.w[s.w.length - 1];
        parts.push('<circle class="dot ' + s.cls + '" cx="' + X(last[0]).toFixed(1) + '" cy="' + Y(last[1]).toFixed(1) + '" r="3.5"/>');
        ends.push({ y: Y(last[1]), v: endFmt(s.fmt || pan.fmt, last[1], narrow || multi), n: multi ? s.short || s.n : "" });
        hov.push({ s: s, fmt: s.fmt || pan.fmt, X: X, Y: Y });
        desc.push(s.n + ": latest " + FMT[s.fmt || pan.fmt](last[1]) + " (" + fmtDate(last[0], s.f) + ")");
      });
      var block = multi ? 28 : 15, prevY = null;
      ends.sort(function (a, b) { return a.y - b.y; }).forEach(function (e) {
        var y = e.y - (block - 15) / 2;
        if (prevY !== null && y < prevY + block) y = prevY + block;
        prevY = y;
        var lab = '<text class="endlab" x="' + (Wd - MR + 8) + '" y="' + (y + 4).toFixed(1) + '">' + esc(e.v);
        if (e.n) lab += '<tspan class="endname" x="' + (Wd - MR + 8) + '" dy="13">' + esc(trim(e.n, narrow ? 11 : 18)) + "</tspan>";
        parts.push(lab + "</text>");
      });
      top += PH + HEAD + GAP;
    });
    // x axis years
    var y0 = +start.slice(0, 4), y1 = +end.slice(0, 4), span = y1 - y0;
    var step = span <= 6 ? 1 : span <= 14 ? 2 : span <= 30 ? 5 : span <= 60 ? 10 : 20;
    if (narrow && span / step > 6) step *= 2;
    for (var yr = Math.ceil((y0 + 0.01) / step) * step; yr <= y1; yr += step) {
      var iso = yr + "-01-01";
      if (iso < start) continue;
      parts.push('<text class="ax" x="' + X(iso).toFixed(1) + '" y="' + (H - 8) + '" text-anchor="middle">' + yr + "</text>");
    }
    var label = (opts.title || "Chart") + ", " + fmtDate(start, "m") + " to " + fmtDate(end, "m") + ". " + desc.join("; ") + ". Shaded bands mark recessions.";
    plot.innerHTML = '<svg viewBox="0 0 ' + Wd + " " + H + '" width="' + Wd + '" height="' + H + '" role="img" aria-label="' + esc(label) + '">' +
      parts.join("") + '<line class="xhair" x1="0" x2="0" y1="' + MT + '" y2="' + (H - MB) + '" visibility="hidden"/>' +
      '<rect class="hit" x="' + ML + '" y="' + MT + '" width="' + (Wd - ML - MR) + '" height="' + (H - MT - MB) + '"/></svg><div class="tip" hidden></div>';
    hover(plot, hov);
  }
  // End labels: compact dollars ("$33.06T") where space is tight; tooltip and table keep the full form.
  function endFmt(fmt, v, tight) { return tight && fmt === "usd_tril" ? "$" + num(v / 1000, 2) + "T" : FMT[fmt](v); }
  function trim(s, n) { return s.length > n ? s.slice(0, n - 1) + "\u2026" : s; }

  function hover(plot, hov) {
    var svg = plot.querySelector("svg"), tip = plot.querySelector(".tip");
    var hair = svg.querySelector(".xhair"), hit = svg.querySelector(".hit");
    var NS = "http://www.w3.org/2000/svg";
    var dots = hov.map(function (h) {
      var c = document.createElementNS(NS, "circle");
      c.setAttribute("r", "4.5"); c.setAttribute("class", "hov dot " + h.s.cls);
      c.setAttribute("visibility", "hidden"); svg.appendChild(c); return c;
    });
    function show(evt) {
      var r = svg.getBoundingClientRect(), x = evt.clientX - r.left, lines = [], hx = null;
      hov.forEach(function (h, i) {
        var best = null, bd = Infinity;
        h.s.w.forEach(function (o) { var dd = Math.abs(h.X(o[0]) - x); if (dd < bd) { bd = dd; best = o; } });
        if (!best) return;
        if (hx === null) { hx = h.X(best[0]); lines.push("<strong>" + fmtDate(best[0], h.s.f) + "</strong>"); }
        dots[i].setAttribute("cx", h.X(best[0])); dots[i].setAttribute("cy", h.Y(best[1]));
        dots[i].setAttribute("visibility", "visible");
        lines.push((hov.length > 1 ? esc(h.s.short || h.s.n) + ": " : "") + FMT[h.fmt](best[1]));
      });
      if (hx === null) return;
      hair.setAttribute("x1", hx); hair.setAttribute("x2", hx); hair.setAttribute("visibility", "visible");
      tip.innerHTML = lines.join("<br>"); tip.hidden = false;
      tip.style.left = Math.min(Math.max(hx - tip.offsetWidth / 2, 0), r.width - tip.offsetWidth) + "px";
    }
    function hide() {
      tip.hidden = true; hair.setAttribute("visibility", "hidden");
      dots.forEach(function (d) { d.setAttribute("visibility", "hidden"); });
    }
    hit.addEventListener("pointermove", show);
    hit.addEventListener("pointerdown", show);
    hit.addEventListener("pointerleave", hide);
  }

  // ------------------------------------------------------------------ range controls
  // state: {mode: "5"|"10"|"20"|"max"|"custom", from: year, to: year}
  function setupRange(fig, minYear, maxYear, state, onChange) {
    var box = fig.querySelector(".range"), from = box.querySelector(".from"), to = box.querySelector(".to");
    function fill(sel) {
      sel.innerHTML = "";
      for (var y = maxYear; y >= minYear; y--) sel.appendChild(new Option(String(y), String(y)));
    }
    fill(from); fill(to);
    function sync() {
      [].forEach.call(box.querySelectorAll("button"), function (b) {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-y") === state.mode));
      });
      from.value = String(state.from); to.value = String(state.to);
    }
    box.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-y]");
      if (!b) return;
      state.mode = b.getAttribute("data-y");
      state.to = maxYear;
      state.from = state.mode === "max" ? minYear : Math.max(minYear, maxYear - (+state.mode));
      sync(); onChange();
    });
    function custom() {
      var a = +from.value, b = +to.value;
      if (a > b) { var tmp = a; a = b; b = tmp; }
      state.mode = "custom"; state.from = a; state.to = b;
      sync(); onChange();
    }
    from.addEventListener("change", custom);
    to.addEventListener("change", custom);
    sync();
    return { sync: sync, setYears: function (mn, mx) { minYear = mn; maxYear = mx; fill(from); fill(to); sync(); } };
  }
  function windowFor(state, endIso) {
    // returns [startIso, endIso]
    if (state.mode === "custom") {
      var e = state.to >= +endIso.slice(0, 4) ? endIso : state.to + "-12-31";
      return [state.from + "-01-01", e];
    }
    if (state.mode === "max") return [state.from + "-01-01", endIso];
    var y = +endIso.slice(0, 4) - (+state.mode);
    return [y + endIso.slice(4), endIso];
  }

  // ------------------------------------------------------------------ indicator charts
  [].forEach.call(document.querySelectorAll("figure.chart[data-sec]"), function (fig) {
    var cd = JSON.parse(fig.querySelector(".cdata").textContent);
    var plot = fig.querySelector(".plot"), cap = fig.querySelector(".rangecap");
    var title = fig.querySelector("figcaption").firstChild.textContent.trim();
    var series = cd.series.map(function (s, i) { return { k: s.k, n: s.n, f: s.f, p: s.p, cls: "s" + i, dash: i === 1 ? "6 3" : null }; });
    var rec = cd.rec, full = false;
    var maxY = +cd.end.slice(0, 4), minY = +cd.min.slice(0, 4);
    var state = { mode: "10", from: maxY - 10, to: maxY };
    var inlineStart = series.reduce(function (m, s) { return s.p.length && s.p[0][0] < m ? s.p[0][0] : m; }, "9999");
    function render() {
      var w = windowFor(state, cd.end);
      if (!full && w[0] < inlineStart) {
        cap.textContent = "(loading\u2026)";
        loadFull().then(function (all) {
          full = true; rec = all.rec;
          series.forEach(function (s) { if (all.metrics[s.k]) s.p = all.metrics[s.k].p; });
          render();
        }).catch(function () { cap.textContent = "(could not load older data)"; });
        return;
      }
      draw(plot, [{ fmt: cd.fmt, zero: cd.zero, series: series }], rec, w[0], w[1], { title: title });
      cap.textContent = "(" + (state.mode === "custom" ? state.from + "\u2013" + state.to : state.mode === "max" ? "all available years" : "last " + state.mode + " years") + ")";
      table(fig, series, cd.fmt, w);
    }
    setupRange(fig, minY, maxY, state, render);
    render();
    onResize(render);
  });

  function table(fig, series, fmt, w) {
    var tb = fig.querySelector(".datatable table");
    var dates = {}, maps = series.map(function (s) {
      var m = {};
      s.p.forEach(function (o) { if (o[0] >= w[0] && o[0] <= w[1]) { m[o[0]] = o[1]; dates[o[0]] = s.f; } });
      return m;
    });
    var ds = Object.keys(dates).sort().reverse();
    var head = "<thead><tr><th scope='col'>Period</th>" + series.map(function (s) { return "<th scope='col'>" + esc(s.n) + "</th>"; }).join("") + "</tr></thead>";
    var body = ds.map(function (d) {
      return "<tr><td>" + fmtDate(d, dates[d]) + "</td>" + maps.map(function (m) {
        return "<td>" + (d in m ? FMT[fmt](m[d]) : "\u2014") + "</td>";
      }).join("") + "</tr>";
    }).join("");
    tb.innerHTML = head + "<tbody>" + body + "</tbody>";
  }

  var lastW = window.innerWidth, rt = null;
  window.addEventListener("resize", function () {
    if (window.innerWidth === lastW) return;
    lastW = window.innerWidth;
    clearTimeout(rt);
    rt = setTimeout(function () { resizers.forEach(function (f) { f(); }); }, 150);
  });

  // ------------------------------------------------------------------ compare tool
  var cmp = document.querySelector("#compare .cmp");
  if (cmp) setupCompare(cmp);

  function setupCompare(root) {
    var MAX = 6, DASH = [null, "7 3", "2 3", "10 3 2 3", null, "7 3"];
    var fig = root.querySelector("figure"), plot = fig.querySelector(".plot"), legend = fig.querySelector(".legend");
    var msg = root.querySelector(".cmp-msg"), cap = fig.querySelector(".rangecap"), titleEl = fig.querySelector(".cmp-title");
    var boxes = [].slice.call(root.querySelectorAll("input[name=cmp]"));
    var params = new URLSearchParams(location.search);
    var picked = (params.get("cmp") || "unemployment-rate,cpi-inflation").split(",").filter(function (k) {
      return boxes.some(function (b) { return b.value === k; });
    }).slice(0, MAX);
    var slots = {};  // metric -> color slot; a series keeps its color while it stays selected
    picked.forEach(function (k, i) { slots[k] = i; });
    boxes.forEach(function (b) { b.checked = picked.indexOf(b.value) >= 0; });
    var data = null, range = null;
    var thisYear = new Date().getFullYear();
    var state = { mode: "max", from: 1947, to: thisYear };
    if (params.get("from")) { state.mode = "custom"; state.from = +params.get("from"); state.to = +(params.get("to") || thisYear); }
    else if (params.get("range")) { state.mode = params.get("range"); }

    function freeSlot() {
      var used = picked.map(function (k) { return slots[k]; });
      for (var i = 0; i < MAX; i++) if (used.indexOf(i) < 0) return i;
      return 0;
    }
    root.querySelector(".cmp-pick").addEventListener("change", function (e) {
      var b = e.target;
      if (b.name !== "cmp") return;
      if (b.checked) {
        if (picked.length >= MAX) { b.checked = false; msg.textContent = "You can compare up to " + MAX + " measures at once. Untick one first."; return; }
        slots[b.value] = freeSlot(); picked.push(b.value);
      } else {
        picked = picked.filter(function (k) { return k !== b.value; });
      }
      msg.textContent = "";
      render();
    });

    function updateUrl() {
      var p = new URLSearchParams(location.search);
      p.set("cmp", picked.join(","));
      p.delete("from"); p.delete("to"); p.delete("range");
      if (state.mode === "custom") { p.set("from", state.from); p.set("to", state.to); }
      else if (state.mode !== "max") p.set("range", state.mode);
      history.replaceState(null, "", location.pathname + "?" + p.toString() + "#compare");
    }

    function render() {
      if (!data) return;
      updateUrl();
      if (!picked.length) {
        plot.innerHTML = ""; legend.innerHTML = ""; cap.textContent = "";
        titleEl.textContent = "Tick at least one measure above.";
        fig.querySelector(".datatable table").innerHTML = "";
        return;
      }
      var ms = picked.map(function (k) { return data.metrics[k]; });
      var end = ms.reduce(function (m, x) { var e = x.p[x.p.length - 1][0]; return e > m ? e : m; }, "0000");
      var w = windowFor(state, end);
      // group by unit, keeping the order in which units were first picked
      var panels = [], byUnit = {};
      picked.forEach(function (k) {
        var m = data.metrics[k];
        if (!byUnit[m.unit]) { byUnit[m.unit] = { fmt: m.fmt, unitLabel: data.units[m.unit], zero: m.unit === "percent", series: [] }; panels.push(byUnit[m.unit]); }
        if (m.fmt === "pct2") byUnit[m.unit].fmt = "pct2";
        byUnit[m.unit].series.push({ n: m.label, short: m.short, f: m.freq, fmt: m.fmt, p: m.p, cls: "c" + slots[k], dash: DASH[slots[k]] });
      });
      titleEl.textContent = picked.map(function (k) { return data.metrics[k].short; }).join(" vs. ");
      cap.textContent = "(" + fmtDate(w[0], "m") + " to " + fmtDate(w[1], "m") + ")";
      legend.innerHTML = picked.map(function (k) {
        return '<li><span class="key c' + slots[k] + (DASH[slots[k]] ? " dashed" : "") + '" aria-hidden="true"></span>' + esc(data.metrics[k].label) + "</li>";
      }).join("");
      draw(plot, panels, data.rec, w[0], w[1], { title: titleEl.textContent });
      var note = panels.length > 1 ? "Different units are shown in separate panels on the same dates, so each keeps its own scale." : "";
      msg.textContent = note;
      cmpTable(picked.map(function (k) { return data.metrics[k]; }), w);
    }

    function cmpTable(ms, w) {
      var dates = {};
      var maps = ms.map(function (m) {
        var o = {};
        m.p.forEach(function (x) { if (x[0] >= w[0] && x[0] <= w[1]) { o[x[0]] = x[1]; if (!dates[x[0]] || m.freq === "m") dates[x[0]] = m.freq; } });
        return o;
      });
      var ds = Object.keys(dates).sort().reverse();
      fig.querySelector(".datatable table").innerHTML =
        "<thead><tr><th scope='col'>Period</th>" + ms.map(function (m) { return "<th scope='col'>" + esc(m.label) + "</th>"; }).join("") + "</tr></thead><tbody>" +
        ds.map(function (d) {
          return "<tr><td>" + fmtDate(d, dates[d]) + "</td>" + maps.map(function (o, i) { return "<td>" + (d in o ? FMT[ms[i].fmt](o[d]) : "\u2014") + "</td>"; }).join("") + "</tr>";
        }).join("") + "</tbody>";
    }

    root.querySelector(".copylink").addEventListener("click", function () {
      var done = root.querySelector(".copied");
      (navigator.clipboard ? navigator.clipboard.writeText(location.href) : Promise.reject())
        .then(function () { done.textContent = "Link copied."; })
        .catch(function () { done.textContent = "Copy this address: " + location.href; });
    });

    function start() {
      titleEl.textContent = "Loading data\u2026";
      loadFull().then(function (all) {
        data = all;
        var minY = 9999, maxY = 0;
        Object.keys(all.metrics).forEach(function (k) {
          var p = all.metrics[k].p;
          minY = Math.min(minY, +p[0][0].slice(0, 4)); maxY = Math.max(maxY, +p[p.length - 1][0].slice(0, 4));
        });
        if (state.mode === "max") { state.from = minY; state.to = maxY; }
        else if (state.mode !== "custom") { state.to = maxY; state.from = Math.max(minY, maxY - (+state.mode)); }
        range = setupRange(fig, minY, maxY, state, render);
        render();
        onResize(render);
      }).catch(function () { titleEl.textContent = "The comparison data could not be loaded. Try reloading the page."; });
    }
    // Load the (larger) full-history file only when the tool is about to be seen.
    if ("IntersectionObserver" in window && location.hash !== "#compare") {
      var io = new IntersectionObserver(function (es) {
        if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); start(); }
      }, { rootMargin: "400px" });
      io.observe(root);
    } else start();
  }
  // ------------------------------------------------------------------ budget flow (Sankey)
  var sk = document.querySelector("figure.sankey");
  if (sk) setupSankey(sk);

  function setupSankey(fig) {
    var D = JSON.parse(fig.querySelector(".skdata").textContent);
    var plot = fig.querySelector(".sk-plot"), sel = fig.querySelector(".sk-fy"), yearCap = fig.querySelector(".sk-year");
    var mode = "usd", fy = D["default"];
    // Display names: Treasury's line names in sentence case, with short forms for narrow screens.
    var NAMES = {
      "Individual Income Taxes": ["Individual income taxes", "Individual tax"],
      "Corporation Income Taxes": ["Corporation income taxes", "Corporate tax"],
      "Social Insurance and Retirement Receipts": ["Social insurance and retirement", "Social insurance"],
      "Excise Taxes": ["Excise taxes", "Excise taxes"],
      "Estate and Gift Taxes": ["Estate and gift taxes", "Estate & gift"],
      "Customs Duties": ["Customs duties", "Customs duties"],
      "Miscellaneous Receipts": ["Miscellaneous receipts", "Miscellaneous"],
      "Social Security": ["Social Security", "Social Security"],
      "Medicare": ["Medicare", "Medicare"], "Health": ["Health", "Health"],
      "Net Interest": ["Net interest", "Net interest"], "National Defense": ["National defense", "Defense"],
      "Income Security": ["Income security", "Income security"],
      "Veterans Benefits and Services": ["Veterans’ benefits and services", "Veterans"],
      "Transportation": ["Transportation", "Transportation"],
      "Education, Training, Employment, and Social Services": ["Education and social services", "Education"],
      "Natural Resources and Environment": ["Natural resources and environment", "Environment"],
      "Administration of Justice": ["Administration of justice", "Justice"],
      "Community and Regional Development": ["Community development", "Community dev."],
      "International Affairs": ["International affairs", "International"],
      "Agriculture": ["Agriculture", "Agriculture"],
      "General Science, Space, and Technology": ["Science, space and technology", "Science & space"],
      "Energy": ["Energy", "Energy"], "General Government": ["General government", "General gov’t"],
      "Commerce and Housing Credit": ["Commerce and housing credit", "Commerce & housing"],
      "Undistributed Offsetting Receipts": ["Undistributed offsetting receipts", "Offsetting receipts"]
    };
    function nm(raw, narrow) {
      var e = NAMES[raw];
      if (e) return e[narrow ? 1 : 0];
      var lower = raw.toLowerCase();
      return lower.charAt(0).toUpperCase() + lower.slice(1);
    }
    function span(rd) {
      var m = +rd.slice(5, 7);
      return m === 10 ? "Oct" : "Oct\u2013" + MONTHS[m - 1];
    }
    function yearLabel(k) {
      var y = D.years[k];
      return "FY " + k + (y.complete ? "" : " (" + span(y.record_date) + ", so far)");
    }
    function money(v, tight) {
      var a = Math.abs(v), sgn = v < 0 ? "\u2212" : "";
      if (a >= 1000) return sgn + "$" + num(a / 1000, 2) + (tight ? "T" : " trillion");
      return sgn + "$" + num(a, a >= 100 ? 0 : 1) + (tight ? "B" : " billion");
    }
    Object.keys(D.years).sort(function (a, b) { return b - a; }).forEach(function (k) {
      sel.appendChild(new Option(yearLabel(k), k));
    });
    sel.value = fy;
    sel.addEventListener("change", function () { fy = sel.value; render(); });
    fig.querySelector(".sk-controls .range").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-mode]");
      if (!b) return;
      mode = b.getAttribute("data-mode");
      [].forEach.call(this.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      render();
    });

    function model(y) {
      var rec = y.totals.receipts, out = y.totals.outlays;
      var left = y.receipts.filter(function (r) { return r[1] > 0; }).map(function (r) {
        return { raw: r[0], v: r[1], p: r[2], parts: r[3] || null, side: "in" };
      }).sort(function (a, b) { return b.v - a.v; });
      if (out > rec) left.push({ raw: "Deficit", label: "Deficit (outlays minus receipts)", short: "Deficit", v: out - rec, side: "gap" });
      var pos = y.outlays.filter(function (r) { return r[1] > 0; }).sort(function (a, b) { return b[1] - a[1]; });
      var n = Math.min(9, pos.length), right, other;
      // Show the largest functions; everything else (including negative lines) is netted into one node.
      // Fewer named nodes if needed so that the netted remainder stays positive.
      for (; n >= 3; n--) {
        var top = pos.slice(0, n), sum = top.reduce(function (a, r) { return a + r[1]; }, 0);
        other = out - sum;
        if (other > out * 0.01 || n === pos.length) break;
      }
      right = pos.slice(0, n).map(function (r) { return { raw: r[0], v: r[1], p: r[2], side: "out" }; });
      var rest = y.outlays.filter(function (r) { return right.every(function (x) { return x.raw !== r[0]; }); });
      if (rest.length && other > 0) {
        right.push({ raw: "Other", label: "All other functions (net)", short: "All other (net)", v: other, side: "out",
          parts: rest.slice().sort(function (a, b) { return b[1] - a[1]; }) });
      }
      if (rec > out) right.push({ raw: "Surplus", label: "Surplus (receipts minus outlays)", short: "Surplus", v: rec - out, side: "gap" });
      return { left: left, right: right, rec: rec, out: out, total: Math.max(rec, out) };
    }

    function render() {
      var y = D.years[fy], M = model(y);
      yearCap.textContent = yearLabel(fy);
      var W = Math.max(320, Math.round(plot.clientWidth || 700)), narrow = W < 600;
      var LW = narrow ? 104 : 232, RW = narrow ? 112 : 232, NW = narrow ? 10 : 14, PAD = narrow ? 6 : 8;
      var H = narrow ? 540 : 520, TOP = 8, BOT = 44;
      var avail = H - TOP - BOT;
      var k = Math.min((avail - PAD * (M.left.length - 1)) / M.total, (avail - PAD * (M.right.length - 1)) / M.total);
      var xL = LW, xR = W - RW - NW, xM = Math.round((xL + xR) / 2 - NW / 2);
      function stack(nodes) {
        var hsum = nodes.reduce(function (a, n) { return a + n.v * k; }, 0) + PAD * (nodes.length - 1);
        var yy = TOP + (avail - hsum) / 2;
        nodes.forEach(function (n) { n.h = Math.max(n.v * k, 1); n.y = yy; yy += n.v * k + PAD; });
      }
      stack(M.left); stack(M.right);
      var mh = M.total * k, my = TOP + (avail - mh) / 2;
      var parts = [], labs = [];
      function band(x0, a0, a1, x1, b0, b1, cls, i) {
        var xm = (x0 + x1) / 2;
        return '<path class="sk-link ' + cls + '" data-i="' + i + '" d="M' + x0 + "," + a0.toFixed(1) + "C" + xm + "," + a0.toFixed(1) + " " + xm + "," + b0.toFixed(1) + " " + x1 + "," + b0.toFixed(1) +
          "L" + x1 + "," + b1.toFixed(1) + "C" + xm + "," + b1.toFixed(1) + " " + xm + "," + a1.toFixed(1) + " " + x0 + "," + a1.toFixed(1) + 'Z"/>';
      }
      var all = M.left.concat(M.right), off = my;
      M.left.forEach(function (n, i) {
        var h = n.v * k;
        parts.push(band(xL + NW, n.y, n.y + h, xM, off, off + h, n.side === "gap" ? "gap" : "in", i));
        off += h;
      });
      off = my;
      M.right.forEach(function (n, j) {
        var h = n.v * k;
        parts.push(band(xM + NW, off, off + h, xR, n.y, n.y + h, n.side === "gap" ? "gap" : "out", M.left.length + j));
        off += h;
      });
      all.forEach(function (n, i) {
        var x = i < M.left.length ? xL : xR;
        parts.push('<rect class="sk-node' + (n.side === "gap" ? " gap" : "") + '" x="' + x + '" y="' + n.y.toFixed(1) + '" width="' + NW + '" height="' + n.h.toFixed(1) + '"/>');
      });
      parts.push('<rect class="sk-node mid" x="' + xM + '" y="' + my.toFixed(1) + '" width="' + NW + '" height="' + mh.toFixed(1) + '"/>');
      // labels: name + amount, pushed apart so they never overlap; a leader line when moved off the node
      function value(n) {
        if (mode === "per100") return "$" + (n.v / M.out * 100).toFixed(n.v / M.out * 100 < 10 ? 1 : 0) + " per $100 spent";
        return money(n.v, true);
      }
      function place(nodes, left) {
        var LH = narrow ? 26 : 30, prev = -Infinity;
        nodes.forEach(function (n) {
          var c = n.y + n.h / 2, ly = Math.max(c, prev + LH);
          n.ly = ly; prev = ly;
        });
        var over = nodes.length ? nodes[nodes.length - 1].ly - (H - BOT + 4) : 0;
        if (over > 0) {  // shift up, keeping order, if the stack runs off the bottom
          var next = Infinity;
          for (var i = nodes.length - 1; i >= 0; i--) { nodes[i].ly = Math.min(nodes[i].ly - over, next - LH); next = nodes[i].ly; }
        }
        nodes.forEach(function (n) {
          var x = left ? xL - 6 : xR + NW + 6, anc = left ? "end" : "start";
          var c = n.y + n.h / 2;
          if (Math.abs(n.ly - c) > 3) {
            var xe = left ? xL - 1 : xR + NW + 1, xs = left ? xL - 5 : xR + NW + 5;
            labs.push('<path class="sk-leader" d="M' + xe + "," + c.toFixed(1) + "L" + xs + "," + (n.ly - 4).toFixed(1) + '"/>');
          }
          var name = n.label ? (narrow ? n.short : n.label) : nm(n.raw, narrow);
          labs.push('<text class="sk-lab" x="' + x + '" y="' + (n.ly - 3).toFixed(1) + '" text-anchor="' + anc + '">' +
            '<tspan class="sk-name">' + esc(trim(name, narrow ? 15 : 34)) + '</tspan>' +
            '<tspan class="sk-val" x="' + x + '" dy="' + (narrow ? 12 : 14) + '">' + esc(value(n)) + "</tspan></text>");
        });
      }
      place(M.left, true); place(M.right, false);
      var midY = my + mh + 16;
      labs.push('<text class="sk-lab sk-mid" x="' + (xM + NW / 2) + '" y="' + midY.toFixed(1) + '" text-anchor="middle">' +
        '<tspan class="sk-name">' + (narrow ? "Outlays" : "Total outlays") + '</tspan><tspan class="sk-val" x="' + (xM + NW / 2) + '" dy="14">' + esc(money(M.out, true)) + "</tspan></text>");
      var label = "Flow of federal money, " + yearLabel(fy) + ": receipts of " + money(M.rec) + " from " +
        M.left.filter(function (n) { return n.side === "in"; }).map(function (n) { return nm(n.raw) + " " + money(n.v, true); }).join(", ") +
        (M.out > M.rec ? "; deficit of " + money(M.out - M.rec) : "") + "; outlays of " + money(M.out) + " to " +
        M.right.filter(function (n) { return n.side === "out"; }).map(function (n) { return (n.label || nm(n.raw)) + " " + money(n.v, true); }).join(", ") + ".";
      plot.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '" role="img" aria-label="' + esc(label) + '">' +
        parts.join("") + labs.join("") + "</svg><div class=\"tip\" hidden></div>";
      interact(M, all);
      tables(y);
    }

    function tables(y) {
      var box = fig.querySelector(".sk-tables"), sum = fig.querySelector(".datatable summary");
      if (!box) return;
      function rows(list) {
        return list.slice().sort(function (a, b) { return b[1] - a[1]; }).map(function (r) {
          return "<tr><th scope='row'>" + esc(r[0]) + "</th><td class='num'>" + esc(money(r[1])) + "</td></tr>";
        }).join("");
      }
      box.innerHTML = '<table class="plain"><caption>Receipts by source</caption><tbody>' + rows(y.receipts) +
        '</tbody></table><table class="plain"><caption>Outlays by budget function</caption><tbody>' + rows(y.outlays) + "</tbody></table>";
      sum.textContent = "Data as tables (" + yearLabel(fy) + ")";
    }

    function interact(M, all) {
      var svg = plot.querySelector("svg"), tip = plot.querySelector(".tip"), links = svg.querySelectorAll(".sk-link");
      var y = D.years[fy], prevLabel = y.complete ? "FY " + (fy - 1) : "same months of FY " + (fy - 1);
      function info(n) {
        var lines = ["<strong>" + esc(n.label || nm(n.raw)) + "</strong>"];
        if (!n.label && nm(n.raw) !== n.raw) lines.push('<span class="sk-official">Treasury line: ' + esc(n.raw) + "</span>");
        lines.push(esc(money(n.v)));
        if (n.side === "in") lines.push((n.v / M.rec * 100).toFixed(1) + "% of receipts");
        if (n.side !== "in") lines.push((n.v / M.out * 100).toFixed(1) + "% of outlays");
        lines.push("$" + (n.v / M.out * 100).toFixed(2) + " of every $100 spent");
        if (n.p && n.p > 0) lines.push((n.v >= n.p ? "+" : "\u2212") + Math.abs((n.v / n.p - 1) * 100).toFixed(1) + "% vs. " + prevLabel);
        if (n.parts) {
          var shown = n.parts.slice(0, 8).map(function (r) { return "\u2022 " + esc(nm(r[0])) + ": " + esc(money(r[1], true)); });
          if (n.parts.length > 8) shown.push("\u2022 \u2026and " + (n.parts.length - 8) + " more");
          lines.push(shown.join("<br>"));
        }
        if (n.side === "gap" && n.raw === "Deficit") lines.push("Covered, for example, by borrowing from the public");
        return lines.join("<br>");
      }
      function show(i, evt) {
        [].forEach.call(links, function (l) { l.classList.toggle("dim", +l.getAttribute("data-i") !== i); });
        tip.innerHTML = info(all[i]); tip.hidden = false;
        var r = plot.getBoundingClientRect(), x, yy;
        if (evt && evt.clientX) { x = evt.clientX - r.left; yy = evt.clientY - r.top; }
        else { var bb = links[i].getBoundingClientRect(); x = bb.left - r.left + bb.width / 2; yy = bb.top - r.top + bb.height / 2; }
        tip.style.left = Math.min(Math.max(x - tip.offsetWidth / 2, 0), r.width - tip.offsetWidth) + "px";
        tip.style.top = Math.max(yy - tip.offsetHeight - 14, 0) + "px";
      }
      function hide() {
        tip.hidden = true;
        [].forEach.call(links, function (l) { l.classList.remove("dim"); });
      }
      [].forEach.call(links, function (l) {
        var i = +l.getAttribute("data-i");
        l.setAttribute("tabindex", "0");
        l.setAttribute("role", "button");
        l.setAttribute("aria-label", (all[i].label || nm(all[i].raw)) + ": " + money(all[i].v));
        l.addEventListener("pointermove", function (e) { show(i, e); });
        l.addEventListener("pointerdown", function (e) { show(i, e); });
        l.addEventListener("focus", function () { show(i); });
        l.addEventListener("blur", hide);
      });
      svg.addEventListener("pointerleave", hide);
    }
    render();
    onResize(render);
  }
})();
