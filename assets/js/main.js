/* ==========================================================
   JE SUIS VÉTO — Scripts du site
   ========================================================== */

/* ---- Configuration à compléter avant la mise en ligne ---- */
const CONFIG = {
  // Numéro WhatsApp officiel, format international sans « + » ni espaces.
  whatsapp: "243000000000",
  // Adresse du service externe de formulaires (ex. Formspree, Getform…).
  // Laisser vide tant qu'aucun service n'est choisi : la demande est alors
  // proposée en envoi via WhatsApp.
  formEndpoints: {
    "rendez-vous": "",
    "partenariat": "",
    "contact": ""
  }
};

document.addEventListener("DOMContentLoaded", () => {
  /* ---------- Menu mobile ---------- */
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open);
    });
    nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    }));
  }

  /* ---------- En-tête au défilement ---------- */
  const header = document.querySelector(".header");
  const onScroll = () => header && header.classList.toggle("is-scrolled", window.scrollY > 10);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Liens WhatsApp ---------- */
  document.querySelectorAll("[data-wa]").forEach(a => {
    const msg = a.dataset.wa || "Bonjour JE SUIS VÉTO, j'aimerais avoir des informations.";
    a.href = `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(msg)}`;
    a.target = "_blank";
    a.rel = "noopener";
  });

  /* ---------- Diaporama d'accueil ---------- */
  const slides = [...document.querySelectorAll(".hero-slide")];
  if (slides.length > 1) {
    const dotsWrap = document.querySelector(".hero-dots");
    let index = 0, timer;
    const dots = slides.map((_, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", `Diapositive ${i + 1}`);
      b.addEventListener("click", () => { go(i); restart(); });
      dotsWrap && dotsWrap.appendChild(b);
      return b;
    });
    const go = i => {
      index = (i + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle("is-active", k === index));
      dots.forEach((d, k) => d.classList.toggle("is-active", k === index));
    };
    const restart = () => { clearInterval(timer); timer = setInterval(() => go(index + 1), 6500); };
    document.querySelector(".hero-arrow--prev")?.addEventListener("click", () => { go(index - 1); restart(); });
    document.querySelector(".hero-arrow--next")?.addEventListener("click", () => { go(index + 1); restart(); });
    go(0); restart();
  }

  /* ---------- Onglets 01 / 02 / 03 ---------- */
  document.querySelectorAll("[data-tabs]").forEach(wrap => {
    const btns = wrap.querySelectorAll(".split-tabs button");
    const panes = wrap.querySelectorAll(".split-tab");
    btns.forEach((b, i) => b.addEventListener("click", () => {
      btns.forEach(x => { x.classList.remove("is-active"); x.setAttribute("aria-selected", "false"); });
      panes.forEach(x => x.classList.remove("is-active"));
      b.classList.add("is-active"); b.setAttribute("aria-selected", "true");
      panes[i].classList.add("is-active");
    }));
  });

  /* ---------- Filtres (galerie, articles) + recherche ---------- */
  document.querySelectorAll("[data-filter-group]").forEach(group => {
    const target = document.querySelector(group.dataset.filterGroup);
    if (!target) return;
    const items = [...target.children];
    const search = document.querySelector(group.dataset.search || "#none");
    const empty = document.querySelector(group.dataset.empty || "#none");
    let current = "all";
    const apply = () => {
      const q = (search?.value || "").trim().toLowerCase();
      let shown = 0;
      items.forEach(it => {
        const okCat = current === "all" || (it.dataset.cat || "").split(" ").includes(current);
        const okText = !q || it.textContent.toLowerCase().includes(q);
        const show = okCat && okText;
        it.classList.toggle("is-hidden", !show);
        it.style.display = show ? "" : "none";
        if (show) shown++;
      });
      empty && empty.classList.toggle("is-visible", shown === 0);
    };
    group.querySelectorAll(".filter-btn").forEach(btn => btn.addEventListener("click", () => {
      group.querySelectorAll(".filter-btn").forEach(b => { b.classList.remove("is-active"); b.setAttribute("aria-pressed", "false"); });
      btn.classList.add("is-active"); btn.setAttribute("aria-pressed", "true");
      current = btn.dataset.filter;
      apply();
    }));
    search && search.addEventListener("input", apply);
    // Catégorie passée dans l'URL : conseils.html?cat=chiens
    const urlCat = new URLSearchParams(location.search).get("cat");
    if (urlCat) group.querySelector(`[data-filter="${urlCat}"]`)?.click();
  });

  /* ---------- Visionneuse de la galerie ---------- */
  const lightbox = document.querySelector(".lightbox");
  if (lightbox) {
    const img = lightbox.querySelector("img");
    const cap = lightbox.querySelector("p");
    const close = () => lightbox.classList.remove("is-open");
    document.querySelectorAll(".gallery-item").forEach(item => item.addEventListener("keydown", e => {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); item.click(); }
    }));
    document.querySelectorAll(".gallery-item").forEach(item => item.addEventListener("click", () => {
      const src = item.querySelector("img");
      img.src = src.src.replace(/w=\d+/, "w=1400");
      img.alt = src.alt;
      cap.textContent = item.querySelector("figcaption")?.textContent || "";
      lightbox.classList.add("is-open");
      lightbox.querySelector(".lightbox-close").focus();
    }));
    lightbox.querySelector(".lightbox-close").addEventListener("click", close);
    lightbox.addEventListener("click", e => { if (e.target === lightbox) close(); });
    document.addEventListener("keydown", e => { if (e.key === "Escape") close(); });
  }

  /* ---------- Partage d'article ---------- */
  document.querySelectorAll("[data-share]").forEach(a => {
    const url = encodeURIComponent(location.href);
    const title = encodeURIComponent(document.title);
    const links = {
      facebook: `https://www.facebook.com/sharer/sharer.php?u=${url}`,
      whatsapp: `https://wa.me/?text=${title}%20${url}`,
      x: `https://twitter.com/intent/tweet?url=${url}&text=${title}`,
      linkedin: `https://www.linkedin.com/sharing/share-offsite/?url=${url}`
    };
    a.href = links[a.dataset.share];
    a.target = "_blank"; a.rel = "noopener";
  });

  /* ---------- Formulaires ---------- */
  document.querySelectorAll("form[data-form]").forEach(form => {
    const kind = form.dataset.form;
    const success = document.querySelector(form.dataset.success);
    const showError = (field, msg) => {
      field.setAttribute("aria-invalid", "true");
      const err = form.querySelector(`[data-error-for="${field.name}"]`);
      if (err) { err.textContent = msg; err.classList.add("is-visible"); }
    };
    const clearError = field => {
      field.removeAttribute("aria-invalid");
      form.querySelector(`[data-error-for="${field.name}"]`)?.classList.remove("is-visible");
    };
    form.querySelectorAll("input, select, textarea").forEach(f => f.addEventListener("input", () => clearError(f)));

    form.addEventListener("submit", async e => {
      e.preventDefault();
      let firstInvalid = null;
      form.querySelectorAll("[required]").forEach(f => {
        clearError(f);
        let ok = f.type === "checkbox" ? f.checked : f.value.trim() !== "";
        if (ok && f.type === "tel") ok = /^[+0-9 ()-]{9,}$/.test(f.value.trim());
        if (ok && f.type === "email" && f.value) ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value);
        if (!ok) {
          showError(f, f.dataset.msg || "Ce champ est obligatoire.");
          firstInvalid = firstInvalid || f;
        }
      });
      if (firstInvalid) { firstInvalid.focus(); return; }

      const data = new FormData(form);
      const summary = [...data.entries()]
        .filter(([k, v]) => v && k !== "consentement")
        .map(([k, v]) => `• ${form.querySelector(`[name="${k}"]`)?.dataset.label || k} : ${v}`)
        .join("\n");
      const intro = {
        "rendez-vous": "Bonjour JE SUIS VÉTO, voici ma demande d'intervention :",
        "partenariat": "Bonjour JE SUIS VÉTO, voici ma proposition de partenariat :",
        "contact": "Bonjour JE SUIS VÉTO, voici mon message :"
      }[kind];
      const waLink = `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(intro + "\n\n" + summary)}`;

      const btn = form.querySelector("[type=submit]");
      btn.disabled = true;
      const endpoint = CONFIG.formEndpoints[kind];
      let sent = false;
      if (endpoint) {
        try {
          const res = await fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
          sent = res.ok;
        } catch { sent = false; }
      }
      btn.disabled = false;

      if (success) {
        const waBtn = success.querySelector("[data-wa-result]");
        if (waBtn) { waBtn.href = waLink; waBtn.target = "_blank"; waBtn.rel = "noopener"; }
        const txt = success.querySelector("[data-result-text]");
        if (txt) txt.textContent = sent
          ? "Votre demande a bien été transmise. Notre équipe vous recontactera pour confirmer la disponibilité."
          : "Pour finaliser l'envoi, transmettez votre demande à notre équipe sur WhatsApp. Elle vous recontactera pour confirmer la disponibilité.";
        form.hidden = true;
        success.classList.add("is-visible");
        success.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    });
  });

  /* ---------- Consentement aux cookies et contenus tiers ---------- */
  const CONSENT_KEY = "jsv-consent";
  const CONSENT_MAX_AGE = 180 * 24 * 3600 * 1000; // 6 mois
  const banner = document.querySelector(".cookie-banner");
  const readConsent = () => {
    try {
      const c = JSON.parse(localStorage.getItem(CONSENT_KEY));
      if (c && Date.now() - c.date < CONSENT_MAX_AGE) return c;
    } catch { /* stockage indisponible */ }
    return null;
  };
  const applyConsent = c => {
    document.querySelectorAll(".embed[data-embed]").forEach(w => {
      const f = w.querySelector("iframe");
      if (c && c[w.dataset.embed]) {
        if (!f.getAttribute("src")) f.src = f.dataset.src;
        w.classList.add("is-loaded");
      } else {
        f.removeAttribute("src");
        w.classList.remove("is-loaded");
      }
    });
  };
  const saveConsent = cats => {
    const c = { date: Date.now(), cartes: !!cats.cartes };
    try { localStorage.setItem(CONSENT_KEY, JSON.stringify(c)); } catch { /* ignoré */ }
    applyConsent(c);
    if (banner) banner.hidden = true;
  };
  const openBanner = (showPrefs = false) => {
    if (!banner) return;
    const c = readConsent();
    banner.querySelectorAll("[data-cookie-cat]").forEach(i => { i.checked = !!(c && c[i.dataset.cookieCat]); });
    banner.querySelector(".cookie-prefs").hidden = !showPrefs;
    banner.querySelector('[data-cookie="custom"]').hidden = showPrefs;
    banner.querySelector('[data-cookie="save"]').hidden = !showPrefs;
    banner.hidden = false;
    banner.querySelector("button").focus();
  };
  if (banner) {
    banner.querySelector('[data-cookie="accept"]').addEventListener("click", () => saveConsent({ cartes: true }));
    banner.querySelector('[data-cookie="refuse"]').addEventListener("click", () => saveConsent({}));
    banner.querySelector('[data-cookie="custom"]').addEventListener("click", () => openBanner(true));
    banner.querySelector('[data-cookie="save"]').addEventListener("click", () => {
      const cats = {};
      banner.querySelectorAll("[data-cookie-cat]").forEach(i => { cats[i.dataset.cookieCat] = i.checked; });
      saveConsent(cats);
    });
  }
  document.querySelectorAll("[data-cookie-open]").forEach(b => b.addEventListener("click", () => openBanner(true)));
  document.querySelectorAll("[data-consent-enable]").forEach(b => b.addEventListener("click", () => {
    saveConsent({ ...(readConsent() || {}), [b.dataset.consentEnable]: true });
  }));
  const initialConsent = readConsent();
  applyConsent(initialConsent);
  if (!initialConsent && banner) banner.hidden = false;

  /* ---------- Apparition au défilement ---------- */
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
    }), { threshold: .12 });
    reveals.forEach(r => io.observe(r));
  } else reveals.forEach(r => r.classList.add("is-visible"));

  /* ---------- Année du pied de page ---------- */
  document.querySelectorAll("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
});
