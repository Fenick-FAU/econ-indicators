(function () {
  "use strict";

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

  // Search box: filters the table of contents; Enter jumps to the first match.
  var q = document.getElementById("q");
  var links = Array.prototype.slice.call(document.querySelectorAll(".tocgroup a[data-k]"));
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

  // Chart hover: crosshair + tooltip with the nearest period's values.
  var NS = "http://www.w3.org/2000/svg";
  document.querySelectorAll("figure.chart").forEach(function (fig) {
    var series = JSON.parse(fig.getAttribute("data-hover"));
    var svg = fig.querySelector("svg"), tip = fig.querySelector(".tip");
    var hair = svg.querySelector(".xhair"), hit = svg.querySelector(".hit");
    var dots = series.map(function (s, i) {
      var c = document.createElementNS(NS, "circle");
      c.setAttribute("r", "4.5"); c.setAttribute("class", "hov dot s" + i);
      c.setAttribute("visibility", "hidden"); svg.appendChild(c); return c;
    });
    function nearest(pts, x) {
      var best = null, bd = Infinity;
      for (var i = 0; i < pts.length; i++) {
        var dd = Math.abs(pts[i][0] - x);
        if (dd < bd) { bd = dd; best = pts[i]; }
      }
      return best;
    }
    function show(evt) {
      var r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
      var x = (evt.clientX - r.left) * vb.width / r.width;
      var lines = [], hx = null;
      series.forEach(function (s, i) {
        var p = nearest(s.p, x);
        if (!p) return;
        if (hx === null) { hx = p[0]; lines.push("<strong>" + p[2] + "</strong>"); }
        dots[i].setAttribute("cx", p[0]); dots[i].setAttribute("cy", p[1]);
        dots[i].setAttribute("visibility", "visible");
        lines.push((series.length > 1 ? s.n + ": " : "") + p[3]);
      });
      if (hx === null) return;
      hair.setAttribute("x1", hx); hair.setAttribute("x2", hx); hair.setAttribute("visibility", "visible");
      tip.innerHTML = lines.join("<br>"); tip.hidden = false;
      var px = hx * r.width / vb.width;
      tip.style.left = Math.min(Math.max(px - tip.offsetWidth / 2, 0), r.width - tip.offsetWidth) + "px";
      tip.style.top = "0px";
    }
    function hide() {
      tip.hidden = true; hair.setAttribute("visibility", "hidden");
      dots.forEach(function (d) { d.setAttribute("visibility", "hidden"); });
    }
    hit.addEventListener("pointermove", show);
    hit.addEventListener("pointerdown", show);
    hit.addEventListener("pointerleave", hide);
  });
})();
