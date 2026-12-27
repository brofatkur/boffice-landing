/* BOffice site: ID default, EN/ZH switcher, mobile nav, blog filter, price format */
(function(){
  var KEY = "boffice_lang";
  var L = ["id","en","zh"];
  var HL = {id:"id", en:"en", zh:"zh-Hans"};
  var WA = "https://wa.me/62811392146?text=";
  var T = window.BOFFICE_I18N || {};

  function detect(){
    try { var s = localStorage.getItem(KEY); if (L.indexOf(s) > -1) return s; } catch(e){}
    return "id";
  }
  function fmt(n, lg){
    var s = Number(n).toLocaleString("en-US");
    return "Rp " + (lg === "id" ? s.replace(/,/g, ".") : s);
  }
  function txt(h){ var d = document.createElement("div"); d.innerHTML = h; return d.textContent; }
  function q(s){ return document.querySelectorAll(s); }

  function apply(lg){
    var x = L.indexOf(lg); if (x < 0) { lg = "id"; x = 0; }
    document.documentElement.lang = HL[lg];
    q("[data-i18n]").forEach(function(e){
      var v = T[e.getAttribute("data-i18n")];
      if (v) e.innerHTML = v[x];
    });
    q("[data-i18n-attr]").forEach(function(e){
      e.getAttribute("data-i18n-attr").split(";").forEach(function(p){
        var a = p.split(":"), v = T[a[1]];
        if (v) e.setAttribute(a[0], txt(v[x]));
      });
    });
    q("[data-p]").forEach(function(e){ e.textContent = fmt(e.getAttribute("data-p"), lg); });
    q("[data-wa]").forEach(function(e){
      var v = T[e.getAttribute("data-wa")];
      if (v) e.href = WA + encodeURIComponent(v[x]);
    });
    var t = document.querySelector("[data-i18n-title]");
    if (t && T[t.getAttribute("data-i18n-title")]) document.title = txt(T[t.getAttribute("data-i18n-title")][x]);
    q("[data-i18n-meta]").forEach(function(e){
      var v = T[e.getAttribute("data-i18n-meta")];
      if (v) e.setAttribute("content", txt(v[x]));
    });
    q("[data-lang]").forEach(function(b){
      b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lg ? "true" : "false");
    });
  }

  function initNav(){
    var btn = document.querySelector(".menu-btn");
    var panel = document.querySelector(".mnav");
    if (!btn || !panel) return;
    btn.addEventListener("click", function(){
      var open = panel.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  function initBlog(){
    var input = document.getElementById("blog-q");
    var more = document.getElementById("blog-more");
    var cards = Array.prototype.slice.call(document.querySelectorAll("[data-blog-item]"));
    if (!cards.length) return;
    var shown = 12;
    function render(){
      var qv = input ? input.value.trim().toLowerCase() : "";
      var match = cards.filter(function(card){
        var hay = (card.getAttribute("data-search") || "").toLowerCase();
        return !qv || hay.indexOf(qv) > -1;
      });
      cards.forEach(function(card){ card.style.display = "none"; });
      match.forEach(function(card, i){
        card.style.display = (qv || i < shown) ? "" : "none";
      });
      if (more) more.style.display = (!qv && shown < match.length) ? "flex" : "none";
    }
    if (input) input.addEventListener("input", render);
    if (more) more.addEventListener("click", function(){ shown += 12; render(); });
    render();
  }

  function init(){
    apply(detect());
    q("[data-lang]").forEach(function(b){
      b.addEventListener("click", function(){
        var lg = b.getAttribute("data-lang");
        try { localStorage.setItem(KEY, lg); } catch(e){}
        apply(lg);
      });
    });
    initNav();
    initBlog();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
