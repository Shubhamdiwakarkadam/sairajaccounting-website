(function () {
  "use strict";

  // Where enquiries go. Change these if the office prefers other numbers.
  var WHATSAPP_NUMBER = "919322894750"; // +91 93228 94750
  var ENQUIRY_EMAIL = "sairajfinancial@gmail.com";

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      nav.style.top = document.querySelector(".site-header").getBoundingClientRect().bottom + "px";
      toggle.setAttribute("aria-expanded", String(!open));
      toggle.setAttribute("aria-label", open ? "Open menu" : "Close menu");
      nav.classList.toggle("open", !open);
      document.body.style.overflow = open ? "" : "hidden";
    });
  }
  // Dropdown buttons (click on touch / small screens, keyboard everywhere)
  document.querySelectorAll(".has-dd > button").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var li = btn.parentElement;
      var isOpen = li.classList.contains("open");
      document.querySelectorAll(".has-dd.open").forEach(function (o) {
        o.classList.remove("open");
        o.querySelector("button").setAttribute("aria-expanded", "false");
      });
      if (!isOpen) { li.classList.add("open"); btn.setAttribute("aria-expanded", "true"); }
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      document.querySelectorAll(".has-dd.open").forEach(function (o) {
        o.classList.remove("open");
        o.querySelector("button").setAttribute("aria-expanded", "false");
      });
    }
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".has-dd")) {
      document.querySelectorAll(".has-dd.open").forEach(function (o) {
        o.classList.remove("open");
        o.querySelector("button").setAttribute("aria-expanded", "false");
      });
    }
  });

  /* ---------- Hero slider ---------- */
  var hero = document.querySelector(".hero");
  if (hero) {
    var slides = Array.prototype.slice.call(hero.querySelectorAll(".slide"));
    var dotsBox = hero.querySelector(".dots");
    var current = 0, timer = null;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    slides.forEach(function (s, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", "Show slide " + (i + 1));
      b.addEventListener("click", function () { go(i); restart(); });
      dotsBox.appendChild(b);
    });
    var dots = dotsBox.querySelectorAll("button");
    function go(i) {
      slides[current].classList.remove("is-active");
      slides[current].setAttribute("aria-hidden", "true");
      dots[current].removeAttribute("aria-current");
      current = (i + slides.length) % slides.length;
      slides[current].classList.add("is-active");
      slides[current].removeAttribute("aria-hidden");
      dots[current].setAttribute("aria-current", "true");
    }
    var bar = hero.querySelector(".hero-progress span");
    function restartBar() {
      if (!bar) return;
      bar.classList.remove("run");
      void bar.offsetWidth; // restart the CSS animation
      if (!reduce) bar.classList.add("run");
    }
    function restart() {
      restartBar();
      if (reduce) return;
      clearInterval(timer);
      timer = setInterval(function () { go(current + 1); restartBar(); }, 6000);
    }
    slides.forEach(function (s, i) { if (i) s.setAttribute("aria-hidden", "true"); });
    dots[0].setAttribute("aria-current", "true");
    hero.querySelector(".prev").addEventListener("click", function () { go(current - 1); restart(); });
    hero.querySelector(".next").addEventListener("click", function () { go(current + 1); restart(); });
    hero.addEventListener("mouseenter", function () { clearInterval(timer); if (bar) bar.classList.remove("run"); });
    hero.addEventListener("mouseleave", restart);
    restart();
  }

  /* ---------- "What we do" tabs ---------- */
  document.querySelectorAll(".wwd").forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var k = e.key, n = null;
        if (k === "ArrowDown" || k === "ArrowRight") n = tabs[(i + 1) % tabs.length];
        if (k === "ArrowUp" || k === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (n) { e.preventDefault(); select(n); n.focus(); }
      });
    });
  });

  /* ---------- Call-back modal ---------- */
  var modal = document.getElementById("callback");
  function openModal(service) {
    if (!modal) return;
    modal.classList.add("open");
    var sel = modal.querySelector("select");
    if (service && sel) sel.value = service;
    var first = modal.querySelector("input");
    if (first) first.focus();
  }
  function closeModal() { if (modal) modal.classList.remove("open"); }
  document.querySelectorAll("[data-callback]").forEach(function (b) {
    b.addEventListener("click", function (e) { e.preventDefault(); openModal(b.getAttribute("data-callback")); });
  });
  if (modal) {
    modal.addEventListener("click", function (e) { if (e.target === modal) closeModal(); });
    modal.querySelector(".modal-close").addEventListener("click", closeModal);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeModal(); });
  }

  /* ---------- Enquiry forms → WhatsApp or email ---------- */
  document.querySelectorAll("form[data-enquiry]").forEach(function (form) {
    var err = form.querySelector(".form-err");
    function build() {
      var get = function (n) { var f = form.elements[n]; return f ? f.value.trim() : ""; };
      var name = get("name"), phone = get("phone");
      if (!name || !/^[0-9+\-\s]{8,15}$/.test(phone)) {
        if (err) err.classList.add("show");
        return null;
      }
      if (err) err.classList.remove("show");
      var lines = ["Enquiry from sairajaccounting.com", "Name: " + name, "Phone: " + phone];
      if (get("email")) lines.push("Email: " + get("email"));
      if (get("service")) lines.push("Service: " + get("service"));
      if (get("city")) lines.push("City: " + get("city"));
      if (get("message")) lines.push("Message: " + get("message"));
      return lines.join("\n");
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var text = build();
      if (!text) return;
      var via = (e.submitter && e.submitter.value) || "whatsapp";
      if (via === "email") {
        window.location.href = "mailto:" + ENQUIRY_EMAIL + "?subject=" + encodeURIComponent("Website enquiry") + "&body=" + encodeURIComponent(text);
      } else {
        window.open("https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(text), "_blank", "noopener");
      }
    });
  });

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0, rootMargin: "0px 0px -40px 0px" });
    document.querySelectorAll(".reveal").forEach(function (el) { io.observe(el); });
    // Safety net: never leave content hidden if the observer does not fire.
    setTimeout(function () { document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("in"); }); }, 2500);
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Count-up numbers ---------- */
  function countUp(el) {
    var end = parseInt(el.getAttribute("data-count"), 10), start = null, dur = 1400;
    function step(ts) {
      if (!start) start = ts;
      var t = Math.min((ts - start) / dur, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - t, 3)));
      if (t < 1) requestAnimationFrame(step);
    }
    el.textContent = "0";
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { countUp(en.target); co.unobserve(en.target); } });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { co.observe(el); });
  }

  /* ---------- Header shrink + scroll progress ---------- */
  var headerEl = document.querySelector(".site-header");
  var progress = document.querySelector(".scroll-progress");
  var ticking = false;
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (headerEl) headerEl.classList.toggle("scrolled", y > 40);
    if (progress) {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.transform = "scaleX(" + (max > 0 ? Math.min(y / max, 1) : 0) + ")";
    }
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { requestAnimationFrame(onScroll); ticking = true; }
  }, { passive: true });
  onScroll();

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
