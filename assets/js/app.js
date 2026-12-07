/* ==========================================================================
   X NEWS — سكربت الواجهة (المحتوى متولّد في HTML، السكربت للتفاعل فقط)
   ========================================================================== */
(function () {
  "use strict";

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function clock() {
    var now = new Date();
    var h = now.getHours();
    var m = now.getMinutes();
    var el = document.getElementById("clock");
    if (el) el.textContent = (h % 12 || 12) + ":" + (m < 10 ? "0" + m : m) + " " + (h < 12 ? "ص" : "م");
  }

  function chrome() {
    clock();
    setInterval(clock, 30000);

    var drawer = $("#drawer");
    $$("[data-drawer-toggle]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        if (!drawer) return;
        drawer.classList.toggle("is-open");
        document.body.classList.toggle("drawer-open");
      });
    });
    if (drawer) {
      drawer.addEventListener("click", function (e) {
        if (e.target === drawer || e.target.closest("a")) {
          drawer.classList.remove("is-open");
          document.body.classList.remove("drawer-open");
        }
      });
    }

    var nl = $("#newsletter-form");
    if (nl) {
      nl.addEventListener("submit", function (e) {
        e.preventDefault();
        var msg = $("#newsletter-msg");
        if (msg) msg.classList.add("is-on");
        nl.reset();
      });
    }

    var form = $("#contact-form");
    if (form) {
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var name = ($("#c-name") || {}).value || "";
        var mail = ($("#c-mail") || {}).value || "";
        var body = ($("#c-msg") || {}).value || "";
        location.href = "mailto:info@xnews.example" +
          "?subject=" + encodeURIComponent("رسالة من موقع X News — " + name) +
          "&body=" + encodeURIComponent(body + "\n\n— " + name + " (" + mail + ")");
      });
    }
  }

  /* ---------------- البحث (الصفحة الوحيدة اللي بتعتمد على JS) ---------------- */

  var AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو",
    "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"];

  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function timeAgo(iso) {
    var diff = Math.floor((Date.now() - new Date(iso).getTime()) / 1000);
    if (isNaN(diff)) return "";
    if (diff < 60) return "الآن";
    var m = Math.floor(diff / 60);
    if (m < 60) return "منذ " + (m === 1 ? "دقيقة" : m === 2 ? "دقيقتين" : m <= 10 ? m + " دقائق" : m + " دقيقة");
    var h = Math.floor(m / 60);
    if (h < 24) return "منذ " + (h === 1 ? "ساعة" : h === 2 ? "ساعتين" : h <= 10 ? h + " ساعات" : h + " ساعة");
    var d = Math.floor(h / 24);
    return "منذ " + (d === 1 ? "يوم" : d === 2 ? "يومين" : d <= 10 ? d + " أيام" : d + " يوم");
  }

  function bodyText(a) {
    return (a.body || []).join(" ").replace(/^[#>*]\s+/gm, "");
  }

  function readLabel(a) {
    var w = bodyText(a).split(/\s+/).filter(Boolean).length;
    var m = Math.max(1, Math.round(w / 180));
    return m === 1 ? "دقيقة قراءة" : m === 2 ? "دقيقتين قراءة" : m + " دقائق قراءة";
  }

  function renderSearch() {
    var mount = $("#search-results");
    if (!mount) return;
    var q = (new URLSearchParams(location.search).get("q") || "").trim();
    var input = $("#search-input");
    if (input) input.value = q;
    var head = $("#search-head");

    if (!q) {
      if (head) head.innerHTML = "";
      return;
    }

    fetch("data/articles.json").then(function (r) { return r.json(); }).then(function (data) {
      var needle = q.toLowerCase();
      var results = data.articles.filter(function (a) {
        var hay = [a.title, a.summary, bodyText(a), (a.tags || []).join(" ")].join(" ").toLowerCase();
        return hay.indexOf(needle) !== -1;
      });
      results.sort(function (x, y) { return new Date(y.date) - new Date(x.date); });

      if (head) {
        head.innerHTML = '<h2 class="section__title">نتائج البحث عن «' + esc(q) + '»</h2>' +
          '<span class="section__sub">' + (results.length ? results.length + " نتيجة" : "مفيش نتائج") + "</span>";
      }
      if (!results.length) {
        mount.innerHTML = '<div class="empty"><strong>مفيش نتائج عن «' + esc(q) + '»</strong>جرّب كلمة أقصر أو مختلفة.</div>';
        return;
      }
      mount.innerHTML = results.map(function (a) {
        var cat = (data.categories.filter(function (c) { return c.key === a.category; })[0] || {}).label || "";
        return '<div class="result-row">' +
          '<a class="result-row__media" href="article-' + esc(a.id) + '.html">' +
          '<img src="' + esc(a.image) + '" alt="' + esc(a.title) + '" loading="lazy"></a>' +
          '<div class="result-row__body"><h3><a href="article-' + esc(a.id) + '.html">' + esc(a.title) + "</a></h3>" +
          "<p>" + esc(a.summary) + "</p>" +
          '<div class="result-row__meta"><span class="cat">' + esc(cat) + "</span>" +
          "<span>" + timeAgo(a.date) + "</span><span>•</span><span>" + readLabel(a) + "</span></div></div></div>";
      }).join("");
    }).catch(function () {
      mount.innerHTML = '<div class="empty"><strong>البحث محتاج جافاسكريبت</strong>' +
        "الصفحة دي بتستخدم الجافاسكريبت للبحث بس. باقي صفحات الموقع بتفتح عادي من غيره.</div>";
    });
  }

  function boot() {
    chrome();
    if (document.getElementById("search-results")) renderSearch();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
