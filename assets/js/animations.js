/* GSAP motion layer. Needs gsap (loaded before this file).
   Respects prefers-reduced-motion and does nothing if GSAP failed to load. */
(function () {
  "use strict";
  if (!window.gsap) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  var ease = "power3.out";

  /* ---------- Inner-page hero: staggered entrance ---------- */
  var pageHero = document.querySelector(".page-hero");
  if (pageHero) {
    gsap.from(pageHero.querySelectorAll("h1, p, .btn, .btn-row"), {
      opacity: 0, y: 28, duration: 0.9, stagger: 0.14, ease: ease, clearProps: "transform,opacity"
    });
  }

  /* ---------- Home hero: animate the text of each slide as it becomes active ---------- */
  document.querySelectorAll(".hero .slide").forEach(function (slide) {
    var txt = slide.querySelector(".slide-txt");
    if (!txt) return;
    function play() {
      gsap.fromTo(txt.children, { opacity: 0, y: 30 },
        { opacity: 1, y: 0, duration: 0.85, stagger: 0.12, ease: ease, clearProps: "transform" });
    }
    if (slide.classList.contains("is-active")) play();
    // Replay each time the slider moves this slide into view.
    new MutationObserver(function () {
      if (slide.classList.contains("is-active")) play();
    }).observe(slide, { attributes: true, attributeFilter: ["class"] });
  });

  /* ---------- "What we do" tabs: animate the panel when a tab is chosen ---------- */
  document.querySelectorAll(".wwd-panel").forEach(function (panel) {
    function play() {
      if (panel.hidden) return;
      gsap.fromTo(panel, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.5, ease: ease, clearProps: "transform" });
      var items = panel.querySelectorAll(".wwd-item");
      if (items.length) {
        gsap.fromTo(items, { opacity: 0, x: -16 },
          { opacity: 1, x: 0, duration: 0.5, stagger: 0.08, ease: ease, clearProps: "transform" });
      }
    }
    new MutationObserver(play).observe(panel, { attributes: true, attributeFilter: ["hidden"] });
  });

  /* ---------- Section headings: gentle rise as they scroll into view ---------- */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        gsap.fromTo(en.target, { opacity: 0, y: 22 },
          { opacity: 1, y: 0, duration: 0.8, ease: ease, clearProps: "transform" });
        io.unobserve(en.target);
      });
    }, { threshold: 0.2 });
    document.querySelectorAll(".sec-head").forEach(function (el) { io.observe(el); });
  }
})();
