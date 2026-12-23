(() => {
  const FALLBACK_PRESETS = [
    {
      id: "apk",
      label: "File .apk Palsu",
      tag: "Scam",
      tone: "danger",
      text: "Yth. Wajib Pajak, segera unduh dan instal berkas Pembaruan_Coretax_DJP.apk untuk verifikasi NPWP agar terhindar dari denda administratif.",
    },
    {
      id: "domain",
      label: "Link Pajak Palsu",
      tag: "Scam",
      tone: "danger",
      text: "Pemberitahuan resmi Direktorat Jenderal Pajak: terdapat selisih SPT Tahunan Anda. Segera login melalui https://djp-coretax-verifikasi.xyz/login sebelum pukul 17.00 WIB.",
    },
    {
      id: "official",
      label: "Chat Resmi DJP",
      tag: "Aman",
      tone: "safe",
      text: "Direktorat Jenderal Pajak mengimbau Wajib Pajak melaporkan SPT Tahunan tepat waktu melalui laman resmi https://djponline.pajak.go.id atau hubungi Kring Pajak 1500200.",
    },
  ];

  const SVG_NS = "http://www.w3.org/2000/svg";

  function createSvgIcon(kind) {
    const svg = document.createElementNS(SVG_NS, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "2");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");

    if (kind === "danger") {
      const circle = document.createElementNS(SVG_NS, "circle");
      circle.setAttribute("cx", "12");
      circle.setAttribute("cy", "12");
      circle.setAttribute("r", "10");
      const l1 = document.createElementNS(SVG_NS, "line");
      l1.setAttribute("x1", "15");
      l1.setAttribute("x2", "9");
      l1.setAttribute("y1", "9");
      l1.setAttribute("y2", "15");
      const l2 = document.createElementNS(SVG_NS, "line");
      l2.setAttribute("x1", "9");
      l2.setAttribute("x2", "15");
      l2.setAttribute("y1", "9");
      l2.setAttribute("y2", "15");
      svg.append(circle, l1, l2);
    } else if (kind === "warn") {
      const path = document.createElementNS(SVG_NS, "path");
      path.setAttribute(
        "d",
        "M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"
      );
      const l1 = document.createElementNS(SVG_NS, "line");
      l1.setAttribute("x1", "12");
      l1.setAttribute("x2", "12");
      l1.setAttribute("y1", "9");
      l1.setAttribute("y2", "13");
      const l2 = document.createElementNS(SVG_NS, "line");
      l2.setAttribute("x1", "12");
      l2.setAttribute("x2", "12.01");
      l2.setAttribute("y1", "17");
      l2.setAttribute("y2", "17");
      svg.append(path, l1, l2);
    } else {
      const p1 = document.createElementNS(SVG_NS, "path");
      p1.setAttribute("d", "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z");
      const p2 = document.createElementNS(SVG_NS, "path");
      p2.setAttribute("d", "m9 12 2 2 4-4");
      svg.append(p1, p2);
    }
    return svg;
  }

  const el = {
    navTabs: document.querySelectorAll(".nav-tab"),
    tabPanels: document.querySelectorAll(".tab-panel"),
    pasteBtn: document.getElementById("paste-btn"),
    clearBtn: document.getElementById("clear-btn"),
    input: document.getElementById("message-input"),
    charCount: document.getElementById("char-count"),
    inputAlert: document.getElementById("input-alert"),
    checkBtn: document.getElementById("check-btn"),
    checkBtnLabel: document.querySelector("#check-btn .btn-label"),
    checkBtnSpinner: document.querySelector("#check-btn .btn-spinner"),
    presetsList: document.getElementById("presets-list"),
    emptyState: document.getElementById("empty-state"),
    errorState: document.getElementById("error-state"),
    errorStateMessage: document.getElementById("error-state-message"),
    retryCheckBtn: document.getElementById("retry-check-btn"),
    resultState: document.getElementById("result-state"),
    verdictBanner: document.getElementById("verdict-banner"),
    verdictIcon: document.getElementById("verdict-icon"),
    verdictBadge: document.getElementById("verdict-badge"),
    confidenceNote: document.getElementById("confidence-note"),
    verdictTitle: document.getElementById("verdict-title"),
    verdictSummary: document.getElementById("verdict-summary"),
    meterFill: document.getElementById("meter-fill"),
    highlightedText: document.getElementById("highlighted-text"),
    highlightInspector: document.getElementById("highlight-inspector"),
    triggerChipsRow: document.getElementById("trigger-chips-row"),
    reasonsList: document.getElementById("reasons-list"),
    actionsList: document.getElementById("actions-list"),
    copyWarningBtn: document.getElementById("copy-warning-btn"),
    waShareLink: document.getElementById("wa-share-link"),
    apkEmergencyCta: document.getElementById("apk-emergency-cta"),
    copyToast: document.getElementById("copy-toast"),
    backToCheckerBtn: document.getElementById("back-to-checker-btn"),
    scamChecks: document.querySelectorAll(".scam-check"),
    checklistFeedback: document.getElementById("checklist-feedback"),
    openAcademicBtn: document.getElementById("open-academic-btn"),
    closeAcademicBtn: document.getElementById("close-academic-btn"),
    academicDialog: document.getElementById("academic-dialog"),
    academicContent: document.getElementById("academic-content"),
    acadTabs: document.querySelectorAll(".acad-tab"),
    acadPanels: document.querySelectorAll(".acad-panel"),
    acadPanelSummary: document.getElementById("acad-panel-summary"),
    acadPanelMatrix: document.getElementById("acad-panel-matrix"),
    acadPanelInspector: document.getElementById("acad-panel-inspector"),
    acadPanelExtension: document.getElementById("acad-panel-extension"),
  };

  let lastResult = null;
  let lastCheckedText = "";
  let inspectorResult = null;
  let inspectorText = "";
  let academicSummaryData = null;
  let showFullBenchmarkTable = false;
  let presetsCache = FALLBACK_PRESETS;
  let toastTimer = null;
  let activeCheckController = null;
  let activeSummaryController = null;
  let activeInspectorController = null;
  let supportsDisplayTransition;

  function canTransitionDisplay() {
    if (supportsDisplayTransition !== undefined) return supportsDisplayTransition;
    if (!window.CSS?.supports?.("transition-behavior", "allow-discrete") || !document.body) {
      supportsDisplayTransition = false;
      return false;
    }
    const probe = document.createElement("div");
    probe.style.cssText = "transition: display 1s allow-discrete !important; display: block;";
    document.body.appendChild(probe);
    getComputedStyle(probe).display;
    probe.style.display = "none";
    supportsDisplayTransition = getComputedStyle(probe).display === "block";
    probe.remove();
    return supportsDisplayTransition;
  }

  function supportsTopLayerExit() {
    return Boolean(window.CSS?.supports?.("overlay", "auto") && canTransitionDisplay());
  }

  async function closeTopLayer(dialogEl) {
    if (!dialogEl.open) return;
    if (!supportsTopLayerExit()) {
      dialogEl.setAttribute("data-closing", "");
      const animations = dialogEl.getAnimations({ subtree: true });
      if (animations.length > 0) {
        await Promise.race([
          Promise.allSettled(animations.map((a) => a.finished)),
          new Promise((resolve) => setTimeout(resolve, 400)),
        ]);
      }
      if (!dialogEl.hasAttribute("data-closing")) return;
      dialogEl.removeAttribute("data-closing");
    }
    dialogEl.close();
  }

  function setupTablistKeyboard(tabButtons, activateFn) {
    const buttons = Array.from(tabButtons);
    buttons.forEach((btn, idx) => {
      btn.addEventListener("keydown", (event) => {
        let nextIdx = -1;
        if (event.key === "ArrowRight") nextIdx = (idx + 1) % buttons.length;
        else if (event.key === "ArrowLeft") nextIdx = (idx - 1 + buttons.length) % buttons.length;
        else if (event.key === "Home") nextIdx = 0;
        else if (event.key === "End") nextIdx = buttons.length - 1;
        if (nextIdx >= 0) {
          event.preventDefault();
          activateFn(buttons[nextIdx]);
          buttons[nextIdx].focus();
        }
      });
    });
  }

  function switchTab(tabName) {
    el.navTabs.forEach((btn) => {
      const isMatch = btn.dataset.tab === tabName;
      btn.classList.toggle("active", isMatch);
      btn.setAttribute("aria-selected", String(isMatch));
      btn.tabIndex = isMatch ? 0 : -1;
    });
    el.tabPanels.forEach((panel) => {
      panel.hidden = panel.dataset.panel !== tabName;
    });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function showInputAlert(msg) {
    if (!msg) {
      el.inputAlert.hidden = true;
      el.inputAlert.textContent = "";
      return;
    }
    el.inputAlert.textContent = msg;
    el.inputAlert.hidden = false;
  }

  function updateInputControls() {
    const len = el.input.value.length;
    el.charCount.textContent = `${len.toLocaleString("id-ID")} / 5.000`;
    el.clearBtn.hidden = len === 0;
  }

  function setLoading(loading) {
    el.checkBtn.disabled = loading;
    el.checkBtnSpinner.hidden = !loading;
    el.checkBtnLabel.textContent = loading ? "Memeriksa..." : "Periksa Pesan";
  }

  function clearActivePreset() {
    el.presetsList.querySelectorAll(".preset-pill").forEach((btn) => {
      btn.classList.remove("active");
    });
  }

  function renderPresets(presets) {
    el.presetsList.replaceChildren();
    presets.forEach((preset) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "preset-pill";
      btn.dataset.presetId = preset.id;

      const tag = document.createElement("span");
      tag.className = `preset-tag tone-${preset.tone}`;
      tag.textContent = preset.tag;

      const name = document.createElement("span");
      name.className = "preset-name";
      name.textContent = preset.label;

      btn.append(tag, name);
      btn.addEventListener("click", () => {
        clearActivePreset();
        btn.classList.add("active");
        el.input.value = preset.text;
        updateInputControls();
        showInputAlert("");
        runCheck(preset.text);
      });
      el.presetsList.appendChild(btn);
    });
  }

  function renderHighlightedBubble(rawText, highlights, triggerWords) {
    el.highlightedText.replaceChildren();
    el.highlightInspector.hidden = true;
    el.triggerChipsRow.replaceChildren();
    el.triggerChipsRow.hidden = true;

    if (!highlights || highlights.length === 0) {
      el.highlightedText.textContent = rawText;
    } else {
      const sorted = [...highlights].sort((a, b) => a.start - b.start);
      let cursor = 0;
      const highlightButtons = [];
      const showHandlers = [];

      sorted.forEach((span) => {
        if (span.start > cursor) {
          el.highlightedText.appendChild(
            document.createTextNode(rawText.slice(cursor, span.start))
          );
        }
        const hlBtn = document.createElement("button");
        hlBtn.type = "button";
        hlBtn.className = `hl hl-${span.kind}`;
        hlBtn.setAttribute("aria-pressed", "false");
        hlBtn.textContent = rawText.slice(span.start, span.end);
        hlBtn.title = span.reason;
        highlightButtons.push(hlBtn);

        const showReason = () => {
          highlightButtons.forEach((btn) => {
            btn.setAttribute("aria-pressed", String(btn === hlBtn));
          });
          el.highlightInspector.replaceChildren();
          const strong = document.createElement("strong");
          strong.textContent = `${hlBtn.textContent}: `;
          el.highlightInspector.append(strong, document.createTextNode(span.reason));
          el.highlightInspector.hidden = false;
        };
        hlBtn.addEventListener("mouseenter", showReason);
        hlBtn.addEventListener("click", showReason);
        hlBtn.addEventListener("focus", showReason);
        showHandlers.push({ kind: span.kind, showReason });

        el.highlightedText.appendChild(hlBtn);
        cursor = span.end;
      });

      if (cursor < rawText.length) {
        el.highlightedText.appendChild(document.createTextNode(rawText.slice(cursor)));
      }

      if (showHandlers.length > 0) {
        const preferred =
          showHandlers.find((h) => h.kind === "apk" || h.kind === "suspicious_url") ||
          showHandlers[0];
        preferred.showReason();
      }
    }

    if (Array.isArray(triggerWords) && triggerWords.length > 0) {
      const label = document.createElement("span");
      label.textContent = "Kata pemicu:";
      el.triggerChipsRow.appendChild(label);
      triggerWords.slice(0, 4).forEach((word) => {
        const chip = document.createElement("span");
        chip.className = "trigger-chip";
        chip.textContent = word;
        el.triggerChipsRow.appendChild(chip);
      });
      el.triggerChipsRow.hidden = false;
    }
  }

  function buildShareMessage(rawText, data) {
    const snippet = rawText.length > 120 ? `${rawText.slice(0, 117)}...` : rawText;
    return (
      `[Cek Pesan Pajak]\n` +
      `Status: ${data.risk_title}\n` +
      `Pesan: "${snippet}"\n` +
      `Saran: ${data.recommendation}`
    );
  }

  function renderResult(rawText, data) {
    lastResult = data;
    lastCheckedText = rawText;

    const risk = (data.risk_level || "RENDAH").toLowerCase();
    el.verdictBanner.className = `verdict-banner tone-${risk}`;
    const iconKind = risk === "tinggi" ? "danger" : risk === "sedang" ? "warn" : "safe";
    el.verdictIcon.replaceChildren(createSvgIcon(iconKind));
    el.verdictBadge.textContent = data.risk_badge || data.label_text;
    el.confidenceNote.textContent = data.confidence_note || "";
    el.verdictTitle.textContent = data.risk_title || data.label_text;
    el.verdictSummary.textContent = data.verdict_summary || data.recommendation;

    const rawPct = Math.round((data.svm_probability || 0) * 100);
    const meterPct =
      risk === "tinggi"
        ? Math.max(rawPct, data.has_apk ? 92 : 75)
        : risk === "sedang"
          ? Math.max(rawPct, 45)
          : Math.max(100 - rawPct, 12);
    const meterRatio = Math.max(0, Math.min(1, meterPct / 100));
    el.meterFill.style.setProperty("--meter-scale", String(meterRatio));

    renderHighlightedBubble(rawText, data.highlights || [], data.trigger_words || []);

    el.reasonsList.replaceChildren();
    (data.plain_reasons || []).forEach((item) => {
      const li = document.createElement("li");
      li.className = `type-${item.type || "warning"}`;

      const dot = document.createElement("span");
      dot.className = "reason-dot";
      dot.setAttribute("aria-hidden", "true");

      const content = document.createElement("div");
      content.className = "reason-line";
      const title = document.createElement("strong");
      title.className = "reason-title";
      title.textContent = `${item.title}: `;

      const detail = document.createElement("span");
      detail.className = "reason-detail";
      detail.textContent = item.detail;

      content.append(title, detail);
      li.append(dot, content);
      el.reasonsList.appendChild(li);
    });

    el.actionsList.replaceChildren();
    (data.action_steps || []).forEach((stepText) => {
      const li = document.createElement("li");
      li.textContent = stepText;
      el.actionsList.appendChild(li);
    });

    const shareText = buildShareMessage(rawText, data);
    el.waShareLink.href = `https://wa.me/?text=${encodeURIComponent(shareText)}`;
    el.apkEmergencyCta.hidden = !data.has_apk;
    el.copyToast.hidden = true;

    el.emptyState.hidden = true;
    el.errorState.hidden = true;
    el.resultState.hidden = false;

    if (window.innerWidth <= 1024) {
      el.resultState.scrollIntoView({ behavior: "smooth", block: "nearest" });
    }
  }

  function renderErrorState(messageText) {
    lastResult = null;
    lastCheckedText = "";
    el.emptyState.hidden = true;
    el.resultState.hidden = true;
    el.errorStateMessage.textContent = messageText;
    el.errorState.hidden = false;
  }

  async function runCheck(textOverride) {
    const text = (textOverride ?? el.input.value).trim();
    if (!text) {
      showInputAlert("Tempel atau ketik isi chat WhatsApp terlebih dahulu.");
      el.input.focus();
      return;
    }

    if (activeCheckController) {
      activeCheckController.abort();
    }
    const controller = new AbortController();
    activeCheckController = controller;

    showInputAlert("");
    setLoading(true);
    try {
      const resp = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, top_k: 8 }),
        signal: controller.signal,
      });
      if (!resp.ok) {
        const errPayload = await resp.json().catch(() => ({}));
        throw new Error(errPayload.detail || `HTTP ${resp.status}`);
      }
      const data = await resp.json();
      renderResult(text, data);
    } catch (err) {
      if (err && err.name === "AbortError") return;
      const errMsg = `Gagal memeriksa pesan: ${err.message}.`;
      showInputAlert(errMsg);
      renderErrorState(errMsg);
    } finally {
      if (activeCheckController === controller) {
        activeCheckController = null;
        setLoading(false);
      }
    }
  }

  function showToast(msg) {
    el.copyToast.textContent = msg;
    el.copyToast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      el.copyToast.hidden = true;
    }, 3000);
  }

  async function loadPresets() {
    try {
      const resp = await fetch("/api/presets");
      if (!resp.ok) throw new Error("failed");
      const data = await resp.json();
      if (Array.isArray(data.presets) && data.presets.length > 0) {
        presetsCache = data.presets;
        renderPresets(presetsCache);
        return;
      }
    } catch {
      // Gunakan fallback bawaan bila gagal memuat.
    }
    presetsCache = FALLBACK_PRESETS;
    renderPresets(presetsCache);
  }

  function formatIdDecimal(val, digits = 2, isPct = false) {
    if (val === undefined || val === null || val === "") return "-";
    const num = Number(val);
    if (Number.isNaN(num)) return String(val);
    const scaled = isPct ? num * 100 : num;
    return (
      scaled.toLocaleString("id-ID", {
        minimumFractionDigits: digits,
        maximumFractionDigits: digits,
      }) + (isPct ? "%" : "")
    );
  }

  function switchAcadTab(tabName) {
    el.acadTabs.forEach((btn) => {
      const isMatch = btn.dataset.acadTab === tabName;
      btn.classList.toggle("active", isMatch);
      btn.setAttribute("aria-selected", String(isMatch));
      btn.tabIndex = isMatch ? 0 : -1;
    });
    el.acadPanels.forEach((panel) => {
      panel.hidden = panel.dataset.acadPanel !== tabName;
    });

    if (tabName === "matrix") {
      renderAcademicMatrixPanel(academicSummaryData);
    } else if (tabName === "inspector") {
      renderAcademicInspector();
    } else if (tabName === "extension") {
      renderExtensionSimulation();
    }
  }

  function shortenStageName(rawStage) {
    const map = {
      "Tahap 1: Baseline Holdout 80:20": "Baseline Holdout",
      "Tahap 1: 10-Fold CV Default (Latih)": "10-Fold CV Default",
      "Tahap 2: 10-Fold CV Tuned (Latih)": "10-Fold CV Tuned",
      "Tahap 3: Holdout Tuned & Kalibrasi": "Holdout Final (80:20)",
      "Tahap 4A: Kontrol Tanpa Korpus Pajak (SMS Umum Saja)": "Kontrol Tanpa Pajak",
      "Tahap 4A: Subset Pajak Holdout": "Subset Pajak (n=45)",
      "Tahap 4A: 10-Fold CV Korpus Pajak 260": "CV Korpus Pajak (260)",
      "Tahap 4B: Zero-Shot Eksternal (Unseen)": "Zero-Shot Eksternal",
      "Tahap 4C: Holdout Korpus Diperluas 2519 (80:20)": "Holdout 2.519 Teks",
      "Tahap 4C: 10-Fold CV Korpus Diperluas 2519": "10-Fold CV 2.519",
    };
    return map[rawStage] || rawStage || "-";
  }

  function isKeyComparisonRow(row) {
    const st = row.tahap_evaluasi || "";
    const mdl = row.model || "";
    if (
      st === "Tahap 2: 10-Fold CV Tuned (Latih)" ||
      st === "Tahap 4A: Kontrol Tanpa Korpus Pajak (SMS Umum Saja)" ||
      st === "Tahap 4A: Subset Pajak Holdout" ||
      st === "Tahap 4A: 10-Fold CV Korpus Pajak 260" ||
      st === "Tahap 4C: Holdout Korpus Diperluas 2519 (80:20)"
    ) {
      return true;
    }
    if (st === "Tahap 3: Holdout Tuned & Kalibrasi") {
      return mdl.includes("Platt Sigmoid") || mdl.includes("Random Forest");
    }
    return false;
  }

  function renderAcademicSummaryPanel(data) {
    const meta = data.metadata || {};
    const thesis = data.thesis || {};
    const allRows = data.evaluation_rows || [];
    const bench = data.latency_benchmark || {};
    const verif = data.verification_summary || {};
    const synthesis = data.research_synthesis || {};
    const highlights = synthesis.highlights || {};

    const container = document.createElement("div");
    container.className = "acad-panel";

    const hero = document.createElement("div");
    hero.className = "acad-hero-card";
    const heroTitle = document.createElement("p");
    heroTitle.className = "acad-hero-title";
    heroTitle.textContent = thesis.title || "";
    const heroSub = document.createElement("p");
    heroSub.className = "acad-hero-meta";
    heroSub.textContent =
      `${thesis.author || "Wan Mirza Dhani (240101020194)"} | ` +
      `Pembimbing: ${thesis.advisor || "Bapak Novi Dian Nathasia, S.Kom., MMSI."} | ` +
      `${thesis.program || "PJJ Sistem Informasi, Universitas Siber Asia"}`;

    const heroBadges = document.createElement("div");
    heroBadges.className = "acad-hero-badges";
    const badgeTexts = [
      thesis.scheme || "Tugas Akhir Prototype (TKT Level 6)",
      thesis.period || "Desember 2026",
    ];
    if (typeof verif.pytest_passed === "number" && typeof verif.pytest_total === "number") {
      const secText =
        typeof verif.pytest_seconds === "number"
          ? ` (${formatIdDecimal(verif.pytest_seconds, 2, false)} dtk)`
          : "";
      badgeTexts.push(`${verif.pytest_passed}/${verif.pytest_total} Pytest Lulus${secText}`);
    }
    badgeTexts.forEach((txt) => {
      const pill = document.createElement("span");
      pill.className = "acad-hero-pill";
      pill.textContent = txt;
      heroBadges.appendChild(pill);
    });

    hero.append(heroTitle, heroSub, heroBadges);
    container.appendChild(hero);

    const findRow = (stage, modelPart) =>
      allRows.find(
        (r) => r.tahap_evaluasi === stage && (r.model || "").includes(modelPart)
      );

    const cvSvmRow = findRow("Tahap 2: 10-Fold CV Tuned (Latih)", "SVM Linear");
    const cvRfRow = findRow("Tahap 2: 10-Fold CV Tuned (Latih)", "Random Forest");
    const ctrlSvmRow = findRow(
      "Tahap 4A: Kontrol Tanpa Korpus Pajak (SMS Umum Saja)",
      "Platt"
    );
    const taxSvmRow = findRow("Tahap 4A: Subset Pajak Holdout", "Platt");
    const taxCvSvmRow = findRow("Tahap 4A: 10-Fold CV Korpus Pajak 260", "SVM Linear");
    const extSvmRow = findRow("Tahap 4C: Holdout Korpus Diperluas 2519 (80:20)", "Platt");
    const extRfRow = findRow("Tahap 4C: Holdout Korpus Diperluas 2519 (80:20)", "Random Forest");
    const holdoutRfRow = findRow("Tahap 3: Holdout Tuned & Kalibrasi", "Random Forest");

    const sampleCount =
      typeof meta.n_samples === "number"
        ? `${meta.n_samples.toLocaleString("id-ID")} Teks Unik`
        : "1.159 Teks Unik";
    const rawRows = highlights.raw_corpus_rows || 1164;
    const taxRows = highlights.tax_rows || 260;
    const smsRows = rawRows - taxRows;

    const cvF1Svm = cvSvmRow ? formatIdDecimal(cvSvmRow.f1, 2, true) : "97,16%";
    const cvAccSvm = cvSvmRow ? formatIdDecimal(cvSvmRow.accuracy, 2, true) : "97,74%";
    const cvF1Rf = cvRfRow ? formatIdDecimal(cvRfRow.f1, 2, true) : "94,07%";
    const speedup = highlights.cv_speedup_vs_rf
      ? formatIdDecimal(highlights.cv_speedup_vs_rf, 2, false)
      : "110,89";

    const ctrlAcc = ctrlSvmRow ? formatIdDecimal(ctrlSvmRow.accuracy, 2, true) : "42,22%";
    const taxAcc = taxSvmRow ? formatIdDecimal(taxSvmRow.accuracy, 2, true) : "95,56%";
    const taxCvF1 = taxCvSvmRow ? formatIdDecimal(taxCvSvmRow.f1, 2, true) : "98,17%";
    const safeRatio = highlights.tax_safe_pass_ratio || "20/21";

    const brierSvm = meta.holdout_brier_svm_calibrated
      ? formatIdDecimal(meta.holdout_brier_svm_calibrated, 5, false)
      : "0,02542";
    const brierRf = holdoutRfRow
      ? formatIdDecimal(holdoutRfRow.brier_score, 5, false)
      : "0,04214";
    const brierRed = highlights.brier_reduction_pct
      ? formatIdDecimal(highlights.brier_reduction_pct, 2, false)
      : "39,68";
    const doubtSvm = highlights.doubt_zone_svm_pct
      ? formatIdDecimal(highlights.doubt_zone_svm_pct, 2, false)
      : "9,48";
    const doubtRf = highlights.doubt_zone_rf_pct
      ? formatIdDecimal(highlights.doubt_zone_rf_pct, 2, false)
      : "25,43";

    const svmAcc = meta.holdout_accuracy_svm
      ? formatIdDecimal(meta.holdout_accuracy_svm, 2, true)
      : "95,69%";
    const extSvmAcc = extSvmRow ? formatIdDecimal(extSvmRow.accuracy, 2, true) : "96,03%";
    const extRfAcc = extRfRow ? formatIdDecimal(extRfRow.accuracy, 2, true) : "92,46%";
    const mcnemarP = highlights.mcnemar_p_value
      ? formatIdDecimal(highlights.mcnemar_p_value, 4, false)
      : "0,7266";

    const apiMean =
      typeof bench.api_mean_ms === "number"
        ? `${formatIdDecimal(bench.api_mean_ms, 2, false)} ms`
        : typeof bench.api_p50_ms === "number"
          ? `${formatIdDecimal(bench.api_p50_ms, 2, false)} ms`
          : "-";
    const apiP95 =
      typeof bench.api_p95_ms === "number"
        ? `${formatIdDecimal(bench.api_p95_ms, 2, false)} ms`
        : "-";
    const directMean =
      typeof bench.direct_mean_ms === "number"
        ? `${formatIdDecimal(bench.direct_mean_ms, 2, false)} ms`
        : typeof bench.direct_p50_ms === "number"
          ? `${formatIdDecimal(bench.direct_p50_ms, 2, false)} ms`
          : "-";

    const statsGrid = document.createElement("div");
    statsGrid.className = "acad-meta-grid";
    const stats = [
      [
        "Korpus Utama",
        sampleCount,
        `Dari ${rawRows.toLocaleString("id-ID")} baris (${smsRows} SMS + ${taxRows} pajak)`,
      ],
      [
        "10-Fold CV Tuned",
        `F1 ${cvF1Svm}`,
        `Akurasi ${cvAccSvm} vs RF ${cvF1Rf} | ${speedup}× cepat`,
      ],
      [
        "Mitigasi Bias Pajak",
        `${ctrlAcc} \u2192 ${taxAcc}`,
        `${safeRatio} pesan DJP aman | CV Pajak ${taxCvF1}`,
      ],
      [
        "Kalibrasi Platt",
        `Brier ${brierSvm}`,
        `vs RF ${brierRf} (-${brierRed}%) | Ragu ${doubtSvm}% vs ${doubtRf}%`,
      ],
      [
        "Holdout & Diperluas",
        `${svmAcc} / ${extSvmAcc}`,
        `Holdout McNemar p=${mcnemarP} | 2.519 baris vs RF ${extRfAcc}`,
      ],
      [
        "Latensi API (Lokal)",
        apiMean,
        `P95 ${apiP95} | Direct ${directMean}`,
      ],
    ];
    stats.forEach(([label, val, sub]) => {
      const box = document.createElement("div");
      box.className = "acad-stat";
      const s = document.createElement("span");
      s.textContent = label;
      const st = document.createElement("strong");
      st.textContent = val;
      const sm = document.createElement("small");
      sm.textContent = sub;
      box.append(s, st, sm);
      statsGrid.appendChild(box);
    });
    container.appendChild(statsGrid);

    if (allRows.length > 0) {
      const tableToolbar = document.createElement("div");
      tableToolbar.className = "acad-table-toolbar";
      const tableTitle = document.createElement("h3");
      tableTitle.id = "acad-eval-table-heading";
      tableTitle.className = "xai-section-title acad-table-heading";
      tableTitle.textContent = showFullBenchmarkTable
        ? `Tabel Evaluasi Lengkap (${allRows.length} Baris)`
        : "Perbandingan Inti Bab IV (12 Baris Utama)";

      const toggleBtn = document.createElement("button");
      toggleBtn.type = "button";
      toggleBtn.className = "xai-preset-btn";
      toggleBtn.textContent = showFullBenchmarkTable
        ? "Tampilkan Inti (12 Baris)"
        : `Tampilkan Semua (${allRows.length} Baris)`;
      toggleBtn.addEventListener("click", () => {
        showFullBenchmarkTable = !showFullBenchmarkTable;
        renderAcademicSummaryPanel(data);
      });
      tableToolbar.append(tableTitle, toggleBtn);
      container.appendChild(tableToolbar);

      const visibleRows = showFullBenchmarkTable ? allRows : allRows.filter(isKeyComparisonRow);
      const colSpecs = [
        ["tahap_evaluasi", "Tahap Evaluasi"],
        ["model", "Model"],
        ["n_sampel", "Sampel"],
        ["accuracy", "Akurasi"],
        ["precision", "Presisi"],
        ["recall", "Recall"],
        ["f1", "F1"],
        ["roc_auc", "ROC-AUC"],
      ];
      const wrap = document.createElement("div");
      wrap.className = "acad-table-wrap";
      wrap.tabIndex = 0;
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-labelledby", "acad-eval-table-heading");
      const table = document.createElement("table");
      table.className = "acad-table";

      const thead = document.createElement("thead");
      const headRow = document.createElement("tr");
      colSpecs.forEach(([, label]) => {
        const th = document.createElement("th");
        th.scope = "col";
        th.textContent = label;
        headRow.appendChild(th);
      });
      thead.appendChild(headRow);

      const tbody = document.createElement("tbody");
      visibleRows.forEach((row) => {
        const tr = document.createElement("tr");
        if ((row.model || "").includes("Platt Sigmoid")) {
          tr.className = "row-highlight";
        }
        colSpecs.forEach(([key]) => {
          const td = document.createElement("td");
          const rawVal = row[key];
          if (key === "tahap_evaluasi") {
            td.textContent = shortenStageName(rawVal);
          } else if (key === "n_sampel") {
            const n = Number(rawVal);
            td.textContent = Number.isNaN(n) ? rawVal || "-" : n.toLocaleString("id-ID");
          } else if (
            key === "accuracy" ||
            key === "precision" ||
            key === "recall" ||
            key === "f1"
          ) {
            td.textContent = formatIdDecimal(rawVal, 2, true);
          } else if (key === "roc_auc") {
            td.textContent = formatIdDecimal(rawVal, 4, false);
          } else {
            td.textContent = rawVal || "-";
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      table.append(thead, tbody);
      wrap.appendChild(table);
      container.appendChild(wrap);
    }

    el.acadPanelSummary.replaceChildren(container);
  }

  function renderAcademicMatrixPanel(data) {
    el.acadPanelMatrix.replaceChildren();
    if (!data) {
      const waitMsg = document.createElement("p");
      waitMsg.className = "dialog-loading";
      waitMsg.textContent = "Memuat matriks penyelesaian masalah dan dampak lapangan...";
      el.acadPanelMatrix.appendChild(waitMsg);
      return;
    }

    const synthesis = data.research_synthesis || {};
    const rmMatrix = Array.isArray(synthesis.rm_matrix) ? synthesis.rm_matrix : [];
    const impactRows = Array.isArray(synthesis.field_impact_rows)
      ? synthesis.field_impact_rows
      : [];

    const rmHeading = document.createElement("h3");
    rmHeading.className = "xai-section-title";
    rmHeading.textContent = "Matriks Penyelesaian Rumusan Masalah (Subbab 4.6 \u2014 Tabel 4.3)";
    el.acadPanelMatrix.appendChild(rmHeading);

    const matrixList = document.createElement("div");
    matrixList.className = "acad-matrix-list";
    rmMatrix.forEach((item) => {
      const card = document.createElement("article");
      card.className = "acad-matrix-card";

      const head = document.createElement("div");
      head.className = "acad-matrix-head";
      const codePill = document.createElement("span");
      codePill.className = "acad-hero-pill";
      codePill.textContent = item.code || "";
      const problemText = document.createElement("p");
      problemText.className = "acad-matrix-problem";
      problemText.textContent = item.problem || "";
      head.append(codePill, problemText);

      const cols = document.createElement("div");
      cols.className = "acad-matrix-cols";
      [
        ["Implementasi (Bab III)", item.implementation],
        ["Hasil Pengujian (Bab IV)", item.result],
        ["Dampak Penyelesaian", item.impact],
      ].forEach(([colTitle, colBody]) => {
        const col = document.createElement("div");
        col.className = "acad-matrix-col";
        const label = document.createElement("span");
        label.className = "acad-matrix-col-label";
        label.textContent = colTitle;
        const body = document.createElement("p");
        body.className = "acad-matrix-col-body";
        body.textContent = colBody || "-";
        col.append(label, body);
        cols.appendChild(col);
      });

      card.append(head, cols);
      matrixList.appendChild(card);
    });
    el.acadPanelMatrix.appendChild(matrixList);

    if (impactRows.length > 0) {
      const impactHeading = document.createElement("h3");
      impactHeading.id = "acad-impact-table-heading";
      impactHeading.className = "xai-section-title";
      impactHeading.textContent = "Kondisi Nyata & Implikasi Operasional (Tabel 4.2)";
      el.acadPanelMatrix.appendChild(impactHeading);

      const wrap = document.createElement("div");
      wrap.className = "acad-table-wrap";
      wrap.tabIndex = 0;
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-labelledby", "acad-impact-table-heading");

      const table = document.createElement("table");
      table.className = "acad-table acad-impact-table";

      const thead = document.createElement("thead");
      const headRow = document.createElement("tr");
      ["Aspek", "Hasil Pengujian Penelitian", "Kondisi Nyata & Implikasi"].forEach((colName) => {
        const th = document.createElement("th");
        th.scope = "col";
        th.textContent = colName;
        headRow.appendChild(th);
      });
      thead.appendChild(headRow);

      const tbody = document.createElement("tbody");
      impactRows.forEach((row) => {
        const tr = document.createElement("tr");
        [row.aspect, row.result, row.implication].forEach((val, idx) => {
          const td = document.createElement("td");
          if (idx === 0) {
            const strong = document.createElement("strong");
            strong.textContent = val || "-";
            td.appendChild(strong);
          } else {
            td.textContent = val || "-";
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      table.append(thead, tbody);
      wrap.appendChild(table);
      el.acadPanelMatrix.appendChild(wrap);
    }
  }

  async function loadAcademicSummary() {
    if (activeSummaryController) {
      activeSummaryController.abort();
    }
    const controller = new AbortController();
    activeSummaryController = controller;

    el.acadPanelSummary.replaceChildren();
    const loading = document.createElement("p");
    loading.className = "dialog-loading";
    loading.textContent = "Memuat ringkasan riset...";
    el.acadPanelSummary.appendChild(loading);
    try {
      const resp = await fetch("/api/academic-summary", { signal: controller.signal });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      academicSummaryData = data;
      renderAcademicSummaryPanel(data);
      if (!el.acadPanelMatrix.hidden) {
        renderAcademicMatrixPanel(data);
      }
    } catch (err) {
      if (err && err.name === "AbortError") return;
      el.acadPanelSummary.textContent = `Gagal memuat ringkasan: ${err.message}`;
    } finally {
      if (activeSummaryController === controller) {
        activeSummaryController = null;
      }
    }
  }

  async function fetchPredictionForInspector(sampleText) {
    if (activeInspectorController) {
      activeInspectorController.abort();
    }
    const controller = new AbortController();
    activeInspectorController = controller;

    try {
      const resp = await fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: sampleText, top_k: 6 }),
        signal: controller.signal,
      });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      inspectorText = sampleText;
      inspectorResult = await resp.json();
      renderInspectorContents();
    } finally {
      if (activeInspectorController === controller) {
        activeInspectorController = null;
      }
    }
  }

  function renderInspectorContents() {
    el.acadPanelInspector.replaceChildren();

    const toolbar = document.createElement("div");
    toolbar.className = "xai-toolbar";
    const tbLabel = document.createElement("span");
    tbLabel.className = "xai-toolbar-label";
    tbLabel.textContent = lastResult
      ? "Hasil pesan terakhir (atau pilih contoh):"
      : "Pilih contoh uji:";

    const presetBtns = document.createElement("div");
    presetBtns.className = "xai-preset-btns";
    presetsCache.forEach((p) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "xai-preset-btn";
      btn.textContent = p.label;
      btn.addEventListener("click", () => {
        fetchPredictionForInspector(p.text).catch((err) => {
          if (err && err.name === "AbortError") return;
          el.acadPanelInspector.textContent = `Gagal memuat XAI: ${err.message}`;
        });
      });
      presetBtns.appendChild(btn);
    });
    toolbar.append(tbLabel, presetBtns);
    el.acadPanelInspector.appendChild(toolbar);

    const data = inspectorResult;
    if (!data) {
      const waitMsg = document.createElement("p");
      waitMsg.className = "dialog-loading";
      waitMsg.textContent = "Memuat inspeksi XAI...";
      el.acadPanelInspector.appendChild(waitMsg);
      return;
    }

    const msgSnippet = document.createElement("div");
    msgSnippet.className = "xai-msg-preview";
    msgSnippet.textContent = inspectorText;
    el.acadPanelInspector.appendChild(msgSnippet);

    const compareGrid = document.createElement("div");
    compareGrid.className = "xai-compare-grid";

    const svmProb = Number(data.svm_probability || 0);
    const rfProb = Number(data.rf_probability || 0);
    const modelCards = [
      {
        name: "LinearSVC (Platt)",
        tag: data.inference_ms ? `Produksi | ${data.inference_ms} ms` : "Produksi",
        prob: svmProb,
        note: `Status: ${data.risk_level} (${data.label_text})`,
        winner: true,
      },
      {
        name: "Random Forest (100 Pohon)",
        tag: "Pembanding",
        prob: rfProb,
        note: `Selisih: ${formatIdDecimal(Math.abs(svmProb - rfProb), 2, true)}`,
        winner: false,
      },
    ];
    modelCards.forEach((mc) => {
      const card = document.createElement("div");
      card.className = `xai-model-card${mc.winner ? " winner" : ""}`;
      const head = document.createElement("div");
      head.className = "xai-model-head";
      const nm = document.createElement("strong");
      nm.textContent = mc.name;
      const tg = document.createElement("span");
      tg.className = "xai-model-tag";
      tg.textContent = mc.tag;
      head.append(nm, tg);

      const probEl = document.createElement("div");
      probEl.className = "xai-prob-value";
      probEl.textContent = formatIdDecimal(mc.prob, 2, true);

      const track = document.createElement("div");
      track.className = "xai-bar-track";
      const fill = document.createElement("div");
      fill.className = `xai-bar-fill ${mc.prob >= 0.5 ? "tone-danger" : "tone-safe"}`;
      fill.style.setProperty("--bar-scale", String(Math.max(0.04, Math.min(1, mc.prob))));
      track.appendChild(fill);

      const nt = document.createElement("div");
      nt.className = "xai-model-note";
      nt.textContent = mc.note;

      card.append(head, probEl, track, nt);
      compareGrid.appendChild(card);
    });
    el.acadPanelInspector.appendChild(compareGrid);

    const triggers = (data.top_triggers || []).slice(0, 6);
    if (triggers.length > 0) {
      const trigBox = document.createElement("div");
      trigBox.className = "xai-section-box";
      const trigTitle = document.createElement("h3");
      trigTitle.className = "xai-section-title";
      trigTitle.textContent = "Bobot Fitur Teratas (TF-IDF x Koefisien w)";

      const list = document.createElement("div");
      list.className = "xai-weights-list";
      triggers.forEach((t) => {
        const row = document.createElement("div");
        row.className = "xai-weight-row";

        const tok = document.createElement("span");
        tok.className = "xai-stem-token";
        tok.textContent = t.token;

        const score = document.createElement("span");
        score.className = "xai-weight-score";
        score.textContent = `${t.contribution > 0 ? "+" : ""}${Number(t.contribution).toFixed(3)} (w=${t.svm_coef > 0 ? "+" : ""}${Number(t.svm_coef).toFixed(2)})`;

        const pill = document.createElement("span");
        pill.className = `xai-dir-pill ${t.direction === "phishing" ? "phishing" : "resmi"}`;
        pill.textContent = t.direction === "phishing" ? "Scam (+)" : "Aman (-)";

        row.append(tok, score, pill);
        list.appendChild(row);
      });
      trigBox.append(trigTitle, list);
      el.acadPanelInspector.appendChild(trigBox);
    }

    const prepBox = document.createElement("div");
    prepBox.className = "xai-clean-line";
    const prepLabel = document.createElement("strong");
    prepLabel.textContent = "Hasil Praproses Sastrawi: ";
    const prepText = document.createElement("code");
    prepText.textContent = data.cleaned_text || "(kosong)";
    prepBox.append(prepLabel, prepText);
    el.acadPanelInspector.appendChild(prepBox);

    const rulesBox = document.createElement("div");
    rulesBox.className = "xai-rules-note";
    const rulesLabel = document.createElement("strong");
    rulesLabel.textContent = "Aturan Hibrida (Bab III 3.4): ";
    const rulesText = document.createTextNode(
      "TINGGI jika ada .apk atau p \u2265 75% | WASPADA jika 50%\u201374% atau domain luar pajak.go.id | AMAN jika p < 50% tanpa indikator bahaya."
    );
    rulesBox.append(rulesLabel, rulesText);
    el.acadPanelInspector.appendChild(rulesBox);
  }

  function renderAcademicInspector() {
    if (lastResult && lastCheckedText) {
      inspectorResult = lastResult;
      inspectorText = lastCheckedText;
      renderInspectorContents();
      return;
    }
    if (!inspectorResult) {
      renderInspectorContents();
      fetchPredictionForInspector(presetsCache[0].text).catch((err) => {
        if (err && err.name === "AbortError") return;
        el.acadPanelInspector.textContent = `Gagal memuat analisis model: ${err.message}`;
      });
      return;
    }
    renderInspectorContents();
  }

  function renderExtensionSimulation() {
    if (el.acadPanelExtension.dataset.initialized === "1") return;
    el.acadPanelExtension.dataset.initialized = "1";
    el.acadPanelExtension.replaceChildren();

    const head = document.createElement("div");
    head.className = "sim-ext-head";
    const headText = document.createElement("span");
    headText.textContent =
      "Simulasi pemindaian langsung di WhatsApp Web (Manifest V3 v1.2.0) untuk menuntaskan hambatan salin-tempel (RM 3):";

    const headActions = document.createElement("div");
    headActions.className = "sim-head-actions";

    const runAllBtn = document.createElement("button");
    runAllBtn.type = "button";
    runAllBtn.className = "sim-scan-btn";
    runAllBtn.textContent = "Uji Semua 3 Pesan";

    const openFullLink = document.createElement("a");
    openFullLink.className = "btn-soft-link";
    openFullLink.href = "/simulasi-wa";
    openFullLink.target = "_blank";
    openFullLink.rel = "noopener noreferrer";
    openFullLink.textContent = "Buka Layar Penuh";

    headActions.append(runAllBtn, openFullLink);
    head.append(headText, headActions);
    el.acadPanelExtension.appendChild(head);

    const list = document.createElement("div");
    list.className = "sim-wa-list";
    const senderLabels = [
      "+62 812-9901-xxxx (Tidak Dikenal)",
      "+62 857-4410-xxxx (Pesan Terusan)",
      "Kring Pajak / DJP Resmi",
    ];
    const scanButtons = [];

    presetsCache.forEach((preset, idx) => {
      const bubble = document.createElement("div");
      bubble.className = "sim-wa-bubble";

      const sender = document.createElement("div");
      sender.className = "sim-wa-sender";
      sender.textContent = senderLabels[idx] || preset.label;

      const msg = document.createElement("div");
      msg.className = "sim-wa-msg";
      msg.textContent = preset.text;

      const actions = document.createElement("div");
      actions.className = "sim-wa-actions";
      const scanBtn = document.createElement("button");
      scanBtn.type = "button";
      scanBtn.className = "sim-scan-btn";
      scanBtn.textContent = "Periksa";

      const badge = document.createElement("div");
      badge.className = "sim-wa-badge";
      badge.hidden = true;

      const runBubbleScan = async () => {
        scanBtn.disabled = true;
        scanBtn.textContent = "Memeriksa...";
        try {
          const resp = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: preset.text, top_k: 5 }),
          });
          if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
          const res = await resp.json();
          const riskCls = (res.risk_level || "RENDAH").toLowerCase();
          badge.className = `sim-wa-badge ${riskCls}`;
          badge.replaceChildren();
          const strong = document.createElement("strong");
          strong.textContent = `${res.risk_badge}: ${res.risk_title}`;
          badge.appendChild(strong);
          badge.appendChild(document.createElement("br"));
          const sub = document.createElement("small");
          const detailText =
            res.plain_reasons && res.plain_reasons.length > 0
              ? res.plain_reasons[0].title
              : res.recommendation;
          sub.textContent = `${detailText}${res.inference_ms ? ` (${res.inference_ms} ms)` : ""}`;
          badge.appendChild(sub);
          badge.hidden = false;
          scanBtn.textContent = "Periksa Ulang";
        } catch (err) {
          badge.className = "sim-wa-badge sedang";
          badge.textContent = `Gagal memeriksa: ${err.message}`;
          badge.hidden = false;
          scanBtn.textContent = "Periksa";
        } finally {
          scanBtn.disabled = false;
        }
      };

      scanBtn.addEventListener("click", runBubbleScan);
      scanButtons.push(runBubbleScan);
      actions.appendChild(scanBtn);
      bubble.append(sender, msg, actions, badge);
      list.appendChild(bubble);
    });

    runAllBtn.addEventListener("click", () => {
      scanButtons.forEach((fn) => fn());
    });

    el.acadPanelExtension.appendChild(list);
  }

  setupTablistKeyboard(el.navTabs, (btn) => switchTab(btn.dataset.tab));
  setupTablistKeyboard(el.acadTabs, (btn) => switchAcadTab(btn.dataset.acadTab));

  el.navTabs.forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  el.acadTabs.forEach((btn) => {
    btn.addEventListener("click", () => switchAcadTab(btn.dataset.acadTab));
  });

  el.backToCheckerBtn.addEventListener("click", () => switchTab("checker"));
  el.apkEmergencyCta.addEventListener("click", () => switchTab("emergency"));
  el.retryCheckBtn.addEventListener("click", () => runCheck());

  el.input.addEventListener("input", () => {
    clearActivePreset();
    updateInputControls();
    if (el.input.value.trim()) showInputAlert("");
  });

  el.input.addEventListener("keydown", (event) => {
    if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
      event.preventDefault();
      runCheck();
    }
  });

  el.checkBtn.addEventListener("click", () => runCheck());

  el.pasteBtn.addEventListener("click", async () => {
    if (!navigator.clipboard || !navigator.clipboard.readText) {
      showInputAlert("Browser tidak mengizinkan tempel otomatis. Tekan Ctrl+V secara manual.");
      el.input.focus();
      return;
    }
    try {
      const clipText = await navigator.clipboard.readText();
      if (!clipText.trim()) {
        showInputAlert("Clipboard masih kosong. Salin pesan WhatsApp terlebih dahulu.");
        return;
      }
      clearActivePreset();
      el.input.value = clipText.slice(0, 5000);
      updateInputControls();
      showInputAlert("");
      runCheck(el.input.value);
    } catch {
      showInputAlert("Izin clipboard ditolak browser. Tekan Ctrl+V secara manual.");
      el.input.focus();
    }
  });

  el.clearBtn.addEventListener("click", () => {
    clearActivePreset();
    el.input.value = "";
    updateInputControls();
    showInputAlert("");
    lastResult = null;
    lastCheckedText = "";
    el.resultState.hidden = true;
    el.errorState.hidden = true;
    el.emptyState.hidden = false;
    el.input.focus();
  });

  el.copyWarningBtn.addEventListener("click", async () => {
    if (!lastResult) return;
    const textToCopy = buildShareMessage(lastCheckedText, lastResult);
    try {
      await navigator.clipboard.writeText(textToCopy);
      showToast("Peringatan disalin. Siap dibagikan ke grup WA.");
    } catch {
      showToast("Gagal menyalin otomatis. Gunakan tombol Bagikan ke WA.");
    }
  });

  el.scamChecks.forEach((box) => {
    box.addEventListener("change", () => {
      const checkedCount = Array.from(el.scamChecks).filter((c) => c.checked).length;
      if (checkedCount === 0) {
        el.checklistFeedback.className = "checklist-feedback";
        el.checklistFeedback.textContent =
          "Ditemukan 1 tanda saja, jangan buka tautan atau berkas tersebut.";
      } else {
        el.checklistFeedback.className = "checklist-feedback alert";
        el.checklistFeedback.textContent =
          `${checkedCount} ciri ditemukan. Jangan klik tautan, pasang berkas, atau kirim OTP.`;
      }
    });
  });

  el.openAcademicBtn.addEventListener("click", () => {
    switchAcadTab("summary");
    el.academicDialog.removeAttribute("data-closing");
    document.body.classList.add("modal-open");
    if (typeof el.academicDialog.showModal === "function") {
      el.academicDialog.showModal();
    } else {
      el.academicDialog.setAttribute("open", "true");
    }
    loadAcademicSummary();
  });

  el.closeAcademicBtn.addEventListener("click", () => {
    closeTopLayer(el.academicDialog);
  });

  el.academicDialog.addEventListener("cancel", (event) => {
    event.preventDefault();
    closeTopLayer(el.academicDialog);
  });

  el.academicDialog.addEventListener("close", () => {
    document.body.classList.remove("modal-open");
  });

  if (!("closedBy" in HTMLDialogElement.prototype)) {
    el.academicDialog.addEventListener("click", (event) => {
      if (event.target !== el.academicDialog) return;
      const rect = el.academicDialog.getBoundingClientRect();
      const isDialogContent =
        rect.top <= event.clientY &&
        event.clientY <= rect.top + rect.height &&
        rect.left <= event.clientX &&
        event.clientX <= rect.left + rect.width;
      if (isDialogContent) return;
      closeTopLayer(el.academicDialog);
    });
  }

  updateInputControls();
  loadPresets();
})();
