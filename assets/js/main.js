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
  const hdr = document.querySelector(".header");
  if (toggle && nav && hdr) {
    const setOpen = open => {
      if (open) document.documentElement.style.setProperty("--nav-top", Math.max(0, hdr.getBoundingClientRect().bottom) + "px");
      nav.classList.toggle("is-open", open);
      document.body.classList.toggle("menu-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    };
    toggle.addEventListener("click", () => setOpen(!nav.classList.contains("is-open")));
    const closeBtn = nav.querySelector(".nav-close");
    if (closeBtn) closeBtn.addEventListener("click", () => { setOpen(false); toggle.focus(); });
    nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => setOpen(false)));
    // Toucher le fond assombri ferme le menu
    document.addEventListener("click", e => {
      if (nav.classList.contains("is-open") && !nav.contains(e.target) && !toggle.contains(e.target)) setOpen(false);
    });
    document.addEventListener("keydown", e => {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { setOpen(false); toggle.focus(); }
    });
    window.matchMedia("(min-width: 1341px)").addEventListener("change", e => e.matches && setOpen(false));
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

  /* ---------- Carrousel de l'équipe ---------- */
  document.querySelectorAll("[data-team-carousel]").forEach(car => {
    const cards = [...car.querySelectorAll(".tc-card")];
    const n = cards.length;
    if (!n) return;
    let active = 0;
    const GAP = 18, SIDE = .86, CENTER = 1.12;
    const layout = () => {
      const w = cards[0].offsetWidth;
      cards.forEach((card, i) => {
        // décalage le plus court autour du cercle : …, -2, -1, 0, 1, 2, …
        let off = (i - active) % n;
        if (off > n / 2) off -= n;
        if (off < -n / 2) off += n;
        const abs = Math.abs(off);
        const dist = abs === 0 ? 0 : (w * (CENTER + SIDE) / 2 + GAP) + (abs - 1) * (w * SIDE + GAP);
        const x = Math.sign(off) * dist;
        card.style.transform = `translateX(calc(-50% + ${x}px)) scale(${abs === 0 ? CENTER : SIDE})`;
        card.style.zIndex = 10 - abs;
        card.style.opacity = abs > 2 ? 0 : 1;
        card.style.pointerEvents = abs > 2 ? "none" : "";
        card.classList.toggle("is-active", abs === 0);
        card.setAttribute("aria-hidden", abs === 0 ? "false" : "true");
        card.querySelectorAll(".tc-social a").forEach(a => a.tabIndex = abs === 0 ? 0 : -1);
      });
    };
    const go = i => { active = (i + n) % n; layout(); };
    cards.forEach((card, i) => card.addEventListener("click", () => { if (i !== active) go(i); }));
    car.querySelector(".tc-arrow--prev")?.addEventListener("click", () => go(active - 1));
    car.querySelector(".tc-arrow--next")?.addEventListener("click", () => go(active + 1));
    car.tabIndex = 0;
    car.addEventListener("keydown", e => {
      if (e.key === "ArrowLeft") go(active - 1);
      if (e.key === "ArrowRight") go(active + 1);
    });
    let startX = null;
    car.addEventListener("pointerdown", e => { startX = e.clientX; });
    car.addEventListener("pointerup", e => {
      if (startX === null) return;
      const dx = e.clientX - startX;
      if (Math.abs(dx) > 40) go(active + (dx < 0 ? 1 : -1));
      startX = null;
    });
    window.addEventListener("resize", layout);
    layout();
  });

  /* ---------- Zones : « Trouver ma commune » ---------- */
  const norm = t => t.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[\s-]+/g, "");
  document.querySelectorAll("[data-zone-finder]").forEach(zf => {
    const input = zf.querySelector("input");
    const list = zf.querySelector(".zf-suggest");
    const clear = zf.querySelector(".zf-clear");
    const result = zf.querySelector(".zf-result");
    const emptyHTML = result.innerHTML;
    const chips = [...zf.querySelectorAll(".zf-chip")];
    const tabs = [...zf.querySelectorAll(".zf-tab")];
    const communes = chips.map(c => ({ name: c.dataset.commune, status: c.dataset.status, district: c.dataset.district, chip: c }));
    const ICONS = {
      ok: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
      req: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
      none: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>'
    };
    let options = [], cursor = -1;

    const setTab = d => {
      tabs.forEach(t => { const on = t.dataset.district === d; t.classList.toggle("is-active", on); t.setAttribute("aria-pressed", on); });
      chips.forEach(c => { c.hidden = d !== "all" && c.dataset.district !== d; });
    };
    tabs.forEach(t => t.addEventListener("click", () => setTab(t.dataset.district)));

    const closeList = () => { list.hidden = true; input.setAttribute("aria-expanded", "false"); cursor = -1; };
    const highlight = i => {
      cursor = i;
      [...list.children].forEach((li, k) => li.setAttribute("aria-selected", k === i ? "true" : "false"));
      const li = list.children[i];
      if (li && li.id) input.setAttribute("aria-activedescendant", li.id); else input.removeAttribute("aria-activedescendant");
    };

    const show = item => {
      chips.forEach(c => c.classList.remove("is-match"));
      closeList();
      if (!item) return;
      input.value = item.name;
      clear.hidden = false;
      item.chip.classList.add("is-match");
      const activeTab = tabs.find(t => t.classList.contains("is-active"));
      if (activeTab && activeTab.dataset.district !== "all" && activeTab.dataset.district !== item.district) setTab(item.district);
      const rdv = `rendez-vous.html?commune=${encodeURIComponent(item.name)}`;
      const wa = `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(`Bonjour JE SUIS VÉTO, intervenez-vous à ${item.name} ?`)}`;
      result.innerHTML = item.status === "ok"
        ? `<div class="zf-answer ok"><div class="zf-answer-head"><span class="zf-answer-icon">${ICONS.ok}</span><h3>${item.name} est desservie</h3></div>
           <p>Nous intervenons régulièrement dans cette commune (district de ${item.district}).</p>
           <div class="actions"><a class="btn btn--primary" href="${rdv}">Prendre rendez-vous</a></div></div>`
        : `<div class="zf-answer req"><div class="zf-answer-head"><span class="zf-answer-icon">${ICONS.req}</span><h3>${item.name} n'est pas encore desservie</h3></div>
           <p>Nous pouvons parfois y intervenir sur demande, selon nos tournées. Écrivez-nous pour vérifier.</p>
           <div class="actions"><a class="btn btn--wa" href="${wa}" target="_blank" rel="noopener">Nous demander</a>
           <a class="btn btn--ghost" href="${rdv}">Faire une demande</a></div></div>`;
    };
    const showNotFound = q => {
      chips.forEach(c => c.classList.remove("is-match"));
      closeList();
      const wa = `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(`Bonjour JE SUIS VÉTO, intervenez-vous à ${q} ?`)}`;
      result.innerHTML = `<div class="zf-answer none"><div class="zf-answer-head"><span class="zf-answer-icon">${ICONS.none}</span><h3>Commune introuvable</h3></div>
        <p>Nous ne trouvons pas « ${q.replace(/[<>&"]/g, "")} ». Vérifiez l'orthographe ou écrivez-nous.</p>
        <div class="actions"><a class="btn btn--wa" href="${wa}" target="_blank" rel="noopener">Nous écrire</a></div></div>`;
    };

    input.addEventListener("input", () => {
      const q = norm(input.value.trim());
      clear.hidden = !input.value;
      if (!q) { closeList(); result.innerHTML = emptyHTML; chips.forEach(c => c.classList.remove("is-match")); return; }
      options = communes.filter(c => norm(c.name).includes(q))
        .sort((x, y) => norm(y.name).startsWith(q) - norm(x.name).startsWith(q)).slice(0, 7);
      list.innerHTML = options.length
        ? options.map((c, i) => `<li role="option" id="${input.id}-opt-${i}" aria-selected="false">${c.name}<small class="${c.status}">${c.status === "ok" ? "Desservie" : "Non desservie"}</small></li>`).join("")
        : `<li class="zf-none">Aucune commune trouvée</li>`;
      list.querySelectorAll("li[role=option]").forEach((li, i) => li.addEventListener("mousedown", e => { e.preventDefault(); show(options[i]); }));
      list.hidden = false;
      input.setAttribute("aria-expanded", "true");
      highlight(options.length ? 0 : -1);
    });
    input.addEventListener("keydown", e => {
      if (e.key === "ArrowDown" && options.length) { e.preventDefault(); list.hidden = false; highlight((cursor + 1) % options.length); }
      else if (e.key === "ArrowUp" && options.length) { e.preventDefault(); highlight((cursor - 1 + options.length) % options.length); }
      else if (e.key === "Enter") {
        e.preventDefault();
        if (!input.value.trim()) return;
        if (cursor >= 0 && options[cursor]) show(options[cursor]); else showNotFound(input.value.trim());
      } else if (e.key === "Escape") closeList();
    });
    input.addEventListener("blur", () => setTimeout(closeList, 120));
    clear.addEventListener("click", () => {
      input.value = ""; clear.hidden = true; closeList(); result.innerHTML = emptyHTML;
      chips.forEach(c => c.classList.remove("is-match")); input.focus();
    });
    chips.forEach(chip => chip.addEventListener("click", () => {
      show(communes.find(c => c.chip === chip));
      if (window.innerWidth < 900) result.scrollIntoView({ behavior: "smooth", block: "center" });
    }));
  });

  /* ---------- Champs présélectionnés : rendez-vous.html?service=…&commune=… ---------- */
  const params = new URLSearchParams(location.search);
  [["service", "#service"], ["commune", "#commune"]].forEach(([key, sel]) => {
    const wanted = params.get(key);
    const field = document.querySelector(sel);
    if (!wanted || !field) return;
    const opt = [...field.options].find(o => o.text === wanted);
    if (opt) field.value = opt.value;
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
    }), { threshold: 0, rootMargin: "0px 0px -6% 0px" });
    reveals.forEach(r => io.observe(r));
  } else reveals.forEach(r => r.classList.add("is-visible"));

  /* ---------- Confirmation avant d'appeler, d'écrire ou de quitter le site ---------- */
  const LEAVE_ICONS = {
    tel: '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    mail: '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    wa: '<path d="M3 21l1.65-4.6A9 9 0 1 1 7.6 19.35L3 21z"/><path d="M9 10c.5 2 2 3.5 4 4l1.2-1.2 2 1-.5 1.7c-3.5 0-7.2-3.7-7.2-7.2l1.7-.5 1 2L9 10z"/>',
    out: '<path d="M14 3h7v7"/><path d="M10 14 21 3"/><path d="M21 14v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5"/>'
  };
  const SHARE_NAMES = { facebook: "Facebook", whatsapp: "WhatsApp", x: "X", linkedin: "LinkedIn" };

  const describeLink = a => {
    const href = a.getAttribute("href") || "";
    if (!href || href === "#") return null;
    if (href.startsWith("tel:")) {
      const num = decodeURIComponent(href.slice(4));
      const shown = /\d/.test(a.textContent) ? a.textContent.trim() : num;
      return { icon: "tel", title: "Appeler JE SUIS VÉTO ?", detail: shown, text: "Votre téléphone va lancer l'appel.", ok: "Appeler" };
    }
    if (href.startsWith("mailto:")) {
      return { icon: "mail", title: "Écrire un e-mail ?", detail: decodeURIComponent(href.slice(7).split("?")[0]), text: "Votre messagerie va s'ouvrir avec notre adresse.", ok: "Écrire" };
    }
    if (a.dataset.share) {
      const n = SHARE_NAMES[a.dataset.share] || "ce réseau";
      return { icon: a.dataset.share === "whatsapp" ? "wa" : "out", title: `Partager sur ${n} ?`, detail: "", text: `${n} va s'ouvrir dans un nouvel onglet pour partager cette page.`, ok: "Partager" };
    }
    if (a.hasAttribute("data-wa") || a.hasAttribute("data-wa-result") || /(^|\/\/)(wa\.me|api\.whatsapp\.com)/.test(href)) {
      return { icon: "wa", title: "Continuer sur WhatsApp ?", detail: "", text: "WhatsApp va s'ouvrir avec un message déjà rédigé pour JE SUIS VÉTO. Vous pourrez le relire avant de l'envoyer.", ok: "Ouvrir WhatsApp" };
    }
    if (/^https?:/i.test(href)) {
      let host = "";
      try { host = new URL(href).hostname.replace(/^www\./, ""); } catch (_) { return null; }
      if (host === location.hostname.replace(/^www\./, "")) return null;
      return { icon: "out", title: "Quitter le site ?", detail: host, text: "Ce lien ouvre un autre site, qui n'appartient pas à JE SUIS VÉTO.", ok: "Continuer" };
    }
    return null;
  };

  const leave = document.createElement("div");
  leave.className = "leave";
  leave.hidden = true;
  leave.innerHTML = `
    <div class="leave-box" role="dialog" aria-modal="true" aria-labelledby="leave-title" aria-describedby="leave-text">
      <div class="leave-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"></svg></div>
      <h2 id="leave-title"></h2>
      <p class="leave-detail"></p>
      <p id="leave-text" class="leave-text"></p>
      <div class="leave-actions">
        <button type="button" class="leave-btn leave-btn--cancel">Annuler</button>
        <button type="button" class="leave-btn leave-btn--ok"></button>
      </div>
    </div>`;
  document.body.appendChild(leave);
  const leaveBox = leave.querySelector(".leave-box");
  const leaveOk = leave.querySelector(".leave-btn--ok");
  let pending = null, lastFocus = null;

  const closeLeave = () => {
    leave.classList.remove("is-open");
    document.body.classList.remove("leave-open");
    setTimeout(() => { if (!leave.classList.contains("is-open")) leave.hidden = true; }, 250);
    if (lastFocus) lastFocus.focus({ preventScroll: true });
    pending = null;
  };
  const openLeave = (a, info) => {
    pending = a; lastFocus = a;
    leave.querySelector(".leave-icon svg").innerHTML = LEAVE_ICONS[info.icon];
    leave.querySelector("#leave-title").textContent = info.title;
    const det = leave.querySelector(".leave-detail");
    det.textContent = info.detail; det.hidden = !info.detail;
    leave.querySelector("#leave-text").textContent = info.text;
    leaveOk.textContent = info.ok;
    leave.hidden = false;
    document.body.classList.add("leave-open");
    requestAnimationFrame(() => { leave.classList.add("is-open"); leaveOk.focus({ preventScroll: true }); });
  };

  document.addEventListener("click", e => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest("a[href]");
    if (!a || leave.contains(a)) return;
    const info = describeLink(a);
    if (!info) return;
    e.preventDefault();
    e.stopPropagation();
    openLeave(a, info);
  }, true);

  leave.querySelector(".leave-btn--cancel").addEventListener("click", closeLeave);
  leave.addEventListener("click", e => { if (!leaveBox.contains(e.target)) closeLeave(); });
  leaveOk.addEventListener("click", () => {
    if (!pending) return;
    const href = pending.href, newTab = pending.target === "_blank";
    closeLeave();
    if (newTab) window.open(href, "_blank", "noopener");
    else location.href = href;
  });
  document.addEventListener("keydown", e => {
    if (leave.hidden) return;
    if (e.key === "Escape") closeLeave();
    if (e.key === "Tab") {           // garder le focus dans la fenêtre
      const f = [...leave.querySelectorAll("button")];
      const i = f.indexOf(document.activeElement);
      e.preventDefault();
      f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
    }
  });

  /* ---------- Boutons : remplissage puis changement de page en douceur ---------- */
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const PRESSABLE = ".btn, .svc-book, .nav > a, .nav-contact a";
  document.addEventListener("pointerdown", e => {
    const el = e.target.closest(PRESSABLE);
    if (!el) return;
    el.classList.add("is-pressed");
    const release = () => setTimeout(() => el.classList.remove("is-pressed"), 380);
    el.addEventListener("pointerup", release, { once: true });
    el.addEventListener("pointercancel", release, { once: true });
  }, { passive: true });

  const isInternalPage = a => {
    if (!a || a.target === "_blank" || a.hasAttribute("download") || a.hasAttribute("data-wa")) return false;
    const href = a.getAttribute("href");
    if (!href || href.startsWith("#") || /^(tel:|mailto:|https?:|\/\/)/i.test(href)) return false;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin) return false;
    return !(url.pathname === location.pathname && url.hash);   // ancre sur la même page
  };
  document.addEventListener("click", e => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest("a");
    if (!isInternalPage(a)) return;
    e.preventDefault();
    const pressed = a.matches(PRESSABLE);
    if (pressed) a.classList.add("is-pressed");
    const go = () => { location.href = a.href; };
    if (reduce) return go();
    setTimeout(() => document.body.classList.add("is-leaving"), pressed ? 220 : 0);
    setTimeout(go, pressed ? 420 : 200);
  });
  // Retour arrière (cache du navigateur) : réafficher la page
  window.addEventListener("pageshow", ev => {
    if (ev.persisted) {
      document.body.classList.remove("is-leaving");
      document.querySelectorAll(".is-pressed").forEach(el => el.classList.remove("is-pressed"));
    }
  });

  /* ---------- Barre de lecture (page article) ---------- */
  const bar = document.querySelector(".read-progress span");
  const post = document.querySelector(".post-body");
  if (bar && post) {
    let ticking = false;
    const update = () => {
      const r = post.getBoundingClientRect();
      const total = r.height - innerHeight * .6;
      const p = Math.min(1, Math.max(0, (innerHeight * .4 - r.top) / Math.max(1, total)));
      bar.style.transform = `scaleX(${p})`;
      ticking = false;
    };
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  /* ---------- Année du pied de page ---------- */
  document.querySelectorAll("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
});
