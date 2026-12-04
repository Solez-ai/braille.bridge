/* ==========================================================================
   BrailleBridge Raw Docs — Light-Mode macOS Preview Controller
   ========================================================================== */

(() => {
  const RAW_DOCS = [
    {
      id: 'research-paper',
      title: 'BrailleBridge Research Paper',
      file: 'assets/docs/research-paper.pdf',
      pages: 13,
      milestones: [
        { title: 'Title & Executive Abstract', page: 1 },
        { title: 'Problem Statement & Literacy Gap', page: 2 },
        { title: '6-Dot Chording Architecture', page: 4 },
        { title: 'English & Bangla Bilingual Mapping', page: 6 },
        { title: 'Classroom Multi-ESP32 Evaluation', page: 8 },
        { title: 'Buy-to-Give Cost & Affordability', page: 10 },
        { title: 'Conclusions & Future Roadmap', page: 12 }
      ]
    },
    {
      id: 'technical-documentation',
      title: 'Technical Documentation',
      file: 'assets/docs/technical-documentation.pdf',
      pages: 15,
      milestones: [
        { title: 'System Overview & Pinout', page: 1 },
        { title: 'ESP32 Firmware & State Machine', page: 3 },
        { title: 'BLE HID + NUS GATT Services', page: 6 },
        { title: 'BB1 Wiring Board v4 (PCB)', page: 9 },
        { title: 'PyQt6 Desktop Classroom Suite', page: 11 },
        { title: 'Android Companion App (BleProxy)', page: 13 }
      ]
    },
    {
      id: 'engineering-design-choices',
      title: 'Engineering Design Choices',
      file: 'assets/docs/engineering-design-choices.pdf',
      pages: 14,
      milestones: [
        { title: 'Hardware Architecture Trade-offs', page: 1 },
        { title: 'Decode-on-Release Debounce Model', page: 4 },
        { title: 'JP1 / J5 Power Rail & Schottky Isolation', page: 7 },
        { title: 'Ergonomic 6-Dot Key Matrix', page: 10 },
        { title: 'Enclosure & Field Serviceability', page: 12 }
      ]
    },
    {
      id: 'comparison-paper',
      title: 'Comparative Market Analysis',
      file: 'assets/docs/comparison-paper.pdf',
      pages: 10,
      milestones: [
        { title: 'Global Assistive Cost Benchmark', page: 1 },
        { title: 'Orbit / Focus / Perkins Comparison', page: 3 },
        { title: 'BOM Breakdown ($11.70 Unit)', page: 6 },
        { title: 'APAC Accessibility & Impact Summary', page: 8 }
      ]
    },
    {
      id: 'bb2-case-study',
      title: 'BrailleBridge 2 Research Case Study',
      file: 'assets/docs/bb2-case-study.pdf',
      pages: 10,
      milestones: [
        { title: 'Next-Gen BrailleBridge 2 Vision', page: 1 },
        { title: 'Tactile Output & Actuator Study', page: 3 },
        { title: 'Field Feedback & Teacher Workflow', page: 6 },
        { title: 'Deployment & Scale Milestones', page: 8 }
      ]
    },
    {
      id: 'bb2-3d-inspection',
      title: 'BB2 3D Inspection Sketches',
      file: 'assets/docs/bb2-3d-inspection.pdf',
      pages: 14,
      milestones: [
        { title: 'Pre-Development Beta Overview', page: 1 },
        { title: 'Top-Shell & Keycap Ergonomics', page: 4 },
        { title: 'Internal PCB & Battery Bay', page: 8 },
        { title: 'Exploded Assembly Visuals', page: 11 }
      ]
    }
  ];

  const macApp = document.getElementById('macApp');
  const docListEl = document.getElementById('docList');
  const thumbListEl = document.getElementById('thumbList');
  const milestoneListEl = document.getElementById('milestoneList');
  const milestoneRailFill = document.getElementById('milestoneRailFill');
  const milestoneProgressText = document.getElementById('milestoneProgressText');
  const activeDocTitleEl = document.getElementById('activeDocTitle');
  const activeDocMetaEl = document.getElementById('activeDocMeta');
  const pdfStage = document.getElementById('pdfStage');
  const pdfPagesEl = document.getElementById('pdfPages');
  const pdfLoader = document.getElementById('pdfLoader');
  const pageJumpInput = document.getElementById('pageJumpInput');
  const pageTotalLabel = document.getElementById('pageTotalLabel');
  const prevPageBtn = document.getElementById('prevPageBtn');
  const nextPageBtn = document.getElementById('nextPageBtn');
  const zoomOutBtn = document.getElementById('zoomOutBtn');
  const zoomInBtn = document.getElementById('zoomInBtn');
  const zoomResetBtn = document.getElementById('zoomResetBtn');
  const downloadPdfBtn = document.getElementById('downloadPdfBtn');
  const printPdfBtn = document.getElementById('printPdfBtn');
  const thumbToggleBtn = document.getElementById('thumbToggleBtn');
  const rightBarToggleBtn = document.getElementById('rightBarToggleBtn');
  const closeRightMobile = document.getElementById('closeRightMobile');
  const drawerBackdrop = document.getElementById('drawerBackdrop');
  const fullscreenBtn = document.getElementById('fullscreenBtn');
  const pdfSearchInput = document.getElementById('pdfSearchInput');
  const searchCountEl = document.getElementById('searchCount');
  const searchNextBtn = document.getElementById('searchNextBtn');
  const mThumbBtn = document.getElementById('mThumbBtn');
  const mPrevBtn = document.getElementById('mPrevBtn');
  const mNextBtn = document.getElementById('mNextBtn');
  const mRightBtn = document.getElementById('mRightBtn');
  const mPageLabel = document.getElementById('mPageLabel');

  let activeDocIndex = 0;
  let pdfDoc = null;
  let currentPage = 1;
  let totalPages = 13;
  let zoomMode = 'fit';
  let manualScale = 1.0;
  let activeMilestones = [];
  let searchMatches = [];
  let searchMatchIdx = 0;
  let renderSeq = 0;

  function isMobile() {
    return window.innerWidth <= 960;
  }

  function closeDrawers() {
    macApp.classList.remove('mobile-thumbs-open', 'mobile-right-open');
    drawerBackdrop.hidden = true;
  }

  function renderDocList() {
    docListEl.innerHTML = '';
    RAW_DOCS.forEach((doc, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `doc-item${idx === activeDocIndex ? ' is-active' : ''}`;
      btn.setAttribute('role', 'tab');
      btn.setAttribute('aria-selected', String(idx === activeDocIndex));
      btn.innerHTML = `
        <span class="doc-item-title">${doc.title}</span>
        <span class="doc-item-pages">${doc.pages}p</span>
      `;
      btn.addEventListener('click', () => {
        if (idx !== activeDocIndex) loadDocument(idx);
        if (isMobile()) closeDrawers();
      });
      docListEl.appendChild(btn);
    });
  }

  function renderMilestones() {
    milestoneListEl.innerHTML = '';
    activeMilestones.forEach((m, idx) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'milestone-btn';
      btn.dataset.page = String(m.page);
      btn.dataset.idx = String(idx);
      btn.innerHTML = `
        <span class="milestone-left">
          <span class="milestone-dot" aria-hidden="true"></span>
          <span class="milestone-name">${m.title}</span>
        </span>
        <span class="milestone-page">p.${m.page}</span>
      `;
      btn.addEventListener('click', () => {
        goToPage(m.page);
        if (isMobile()) closeDrawers();
      });
      milestoneListEl.appendChild(btn);
    });
    updateActiveUI();
  }

  function updateActiveUI() {
    let activeIdx = 0;
    for (let i = 0; i < activeMilestones.length; i++) {
      if (activeMilestones[i].page <= currentPage) activeIdx = i;
    }
    milestoneListEl.querySelectorAll('.milestone-btn').forEach((b, i) => {
      b.classList.toggle('is-active', i === activeIdx);
    });

    thumbListEl.querySelectorAll('.thumb-item').forEach((t) => {
      const p = Number(t.dataset.page);
      t.classList.toggle('is-active', p === currentPage);
    });

    const pct = totalPages > 1 ? Math.round((currentPage / totalPages) * 100) : 100;
    milestoneRailFill.style.width = `${pct}%`;
    milestoneProgressText.textContent = `${pct}%`;

    activeDocMetaEl.textContent = `Page ${currentPage} of ${totalPages}`;
    pageJumpInput.value = String(currentPage);
    pageTotalLabel.textContent = `/ ${totalPages}`;
    pageJumpInput.max = String(totalPages);
    if (mPageLabel) mPageLabel.textContent = `${currentPage} / ${totalPages}`;
  }

  function computeScale(pageViewportWidth) {
    if (zoomMode === 'fit') {
      const stageWidth = Math.max(280, pdfStage.clientWidth - (isMobile() ? 20 : 48));
      const targetWidth = Math.min(stageWidth, 860);
      return targetWidth / pageViewportWidth;
    }
    return manualScale;
  }

  async function renderThumbnails(seq) {
    if (!pdfDoc) return;
    thumbListEl.innerHTML = '';
    for (let p = 1; p <= totalPages; p++) {
      if (seq !== renderSeq) return;
      const page = await pdfDoc.getPage(p);
      const baseVp = page.getViewport({ scale: 1 });
      const thumbWidth = 112;
      const thumbScale = thumbWidth / baseVp.width;
      const vp = page.getViewport({ scale: thumbScale * 1.5 });

      const item = document.createElement('button');
      item.type = 'button';
      item.className = `thumb-item${p === currentPage ? ' is-active' : ''}`;
      item.dataset.page = String(p);
      item.setAttribute('aria-label', `Go to page ${p}`);

      const frame = document.createElement('div');
      frame.className = 'thumb-frame';

      const canvas = document.createElement('canvas');
      canvas.width = Math.floor(vp.width);
      canvas.height = Math.floor(vp.height);

      const num = document.createElement('span');
      num.className = 'thumb-num';
      num.textContent = String(p);

      frame.appendChild(canvas);
      item.appendChild(frame);
      item.appendChild(num);
      item.addEventListener('click', () => {
        goToPage(p);
        if (isMobile()) closeDrawers();
      });

      thumbListEl.appendChild(item);

      const ctx = canvas.getContext('2d', { alpha: false });
      await page.render({ canvasContext: ctx, viewport: vp }).promise;
    }
  }

  async function renderAllPages() {
    if (!pdfDoc) return;
    const seq = ++renderSeq;
    pdfLoader.hidden = false;
    pdfPagesEl.innerHTML = '';

    const firstPage = await pdfDoc.getPage(1);
    const baseViewport = firstPage.getViewport({ scale: 1 });
    const scale = computeScale(baseViewport.width);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);

    zoomResetBtn.textContent = zoomMode === 'fit' ? 'Fit' : `${Math.round(scale * 100)}%`;

    // Start thumbnail rendering in parallel
    renderThumbnails(seq);

    for (let p = 1; p <= totalPages; p++) {
      if (seq !== renderSeq) return;
      const page = await pdfDoc.getPage(p);
      const viewport = page.getViewport({ scale });

      const wrap = document.createElement('div');
      wrap.className = 'pdf-page-wrap';
      wrap.dataset.page = String(p);
      wrap.style.width = `${Math.floor(viewport.width)}px`;
      wrap.style.height = `${Math.floor(viewport.height)}px`;

      const canvas = document.createElement('canvas');
      canvas.width = Math.floor(viewport.width * dpr);
      canvas.height = Math.floor(viewport.height * dpr);
      canvas.style.width = `${Math.floor(viewport.width)}px`;
      canvas.style.height = `${Math.floor(viewport.height)}px`;

      wrap.appendChild(canvas);
      pdfPagesEl.appendChild(wrap);

      const ctx = canvas.getContext('2d', { alpha: false });
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      await page.render({ canvasContext: ctx, viewport }).promise;

      if (p === 1 && seq === renderSeq) {
        pdfLoader.hidden = true;
      }
    }

    if (seq === renderSeq) {
      pdfLoader.hidden = true;
    }
  }

  function goToPage(pageNum) {
    const target = Math.max(1, Math.min(totalPages, pageNum));
    const el = pdfPagesEl.querySelector(`.pdf-page-wrap[data-page="${target}"]`);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    currentPage = target;
    updateActiveUI();
  }

  async function loadDocument(idx) {
    activeDocIndex = idx;
    const doc = RAW_DOCS[idx];
    currentPage = 1;
    searchMatches = [];
    searchMatchIdx = 0;
    searchCountEl.hidden = true;
    searchNextBtn.hidden = true;
    pdfSearchInput.value = '';

    activeDocTitleEl.textContent = `${doc.title}.pdf`;
    downloadPdfBtn.href = doc.file;
    downloadPdfBtn.setAttribute('download', `${doc.id}.pdf`);
    renderDocList();

    activeMilestones = doc.milestones;
    totalPages = doc.pages;
    renderMilestones();

    pdfLoader.hidden = false;
    pdfPagesEl.innerHTML = '';
    thumbListEl.innerHTML = '';
    pdfStage.scrollTop = 0;

    if (!window.pdfjsLib) {
      pdfLoader.innerHTML = `<span>PDF.js failed to load. <a href="${doc.file}" style="color:#FF7315">Open raw PDF</a></span>`;
      return;
    }

    window.pdfjsLib.GlobalWorkerOptions.workerSrc = 'assets/vendor/pdf.worker.min.js';

    try {
      const loadingTask = window.pdfjsLib.getDocument(doc.file);
      pdfDoc = await loadingTask.promise;
      totalPages = pdfDoc.numPages;

      try {
        const outline = await pdfDoc.getOutline();
        if (outline && outline.length >= 3) {
          const parsed = [];
          for (const item of outline.slice(0, 12)) {
            if (item.dest) {
              const dest = typeof item.dest === 'string' ? await pdfDoc.getDestination(item.dest) : item.dest;
              if (Array.isArray(dest) && dest[0]) {
                const pageIdx = await pdfDoc.getPageIndex(dest[0]);
                parsed.push({ title: item.title, page: pageIdx + 1 });
              }
            }
          }
          if (parsed.length >= 3) {
            activeMilestones = parsed;
            renderMilestones();
          }
        }
      } catch (_) {}

      updateActiveUI();
      await renderAllPages();
    } catch (err) {
      console.error('PDF load error:', err);
      pdfLoader.innerHTML = `<span>Could not render PDF (${err?.message || 'error'}). <a href="${doc.file}" target="_blank" rel="noopener" style="color:#FF7315">Open directly</a></span>`;
    }
  }

  let scrollTick = false;
  pdfStage.addEventListener('scroll', () => {
    if (scrollTick) return;
    scrollTick = true;
    requestAnimationFrame(() => {
      scrollTick = false;
      const wraps = pdfPagesEl.querySelectorAll('.pdf-page-wrap');
      if (!wraps.length) return;
      const stageTop = pdfStage.getBoundingClientRect().top + 120;
      let bestPage = 1;
      wraps.forEach((w) => {
        if (w.getBoundingClientRect().top <= stageTop) {
          bestPage = Number(w.dataset.page);
        }
      });
      if (bestPage !== currentPage) {
        currentPage = bestPage;
        updateActiveUI();
      }
    });
  }, { passive: true });

  let searchDebounce = null;
  async function runSearch(query) {
    const q = query.trim().toLowerCase();
    searchMatches = [];
    searchMatchIdx = 0;
    if (!q || !pdfDoc) {
      searchCountEl.hidden = true;
      searchNextBtn.hidden = true;
      return;
    }
    for (let p = 1; p <= totalPages; p++) {
      const page = await pdfDoc.getPage(p);
      const textContent = await page.getTextContent();
      const text = textContent.items.map((it) => it.str).join(' ').toLowerCase();
      if (text.includes(q)) searchMatches.push(p);
    }
    searchCountEl.hidden = false;
    if (searchMatches.length) {
      searchCountEl.textContent = `1/${searchMatches.length}`;
      searchNextBtn.hidden = searchMatches.length <= 1;
      goToPage(searchMatches[0]);
    } else {
      searchCountEl.textContent = '0/0';
      searchNextBtn.hidden = true;
    }
  }

  pdfSearchInput.addEventListener('input', () => {
    clearTimeout(searchDebounce);
    searchDebounce = setTimeout(() => runSearch(pdfSearchInput.value), 260);
  });

  searchNextBtn.addEventListener('click', () => {
    if (!searchMatches.length) return;
    searchMatchIdx = (searchMatchIdx + 1) % searchMatches.length;
    searchCountEl.textContent = `${searchMatchIdx + 1}/${searchMatches.length}`;
    goToPage(searchMatches[searchMatchIdx]);
  });

  prevPageBtn.addEventListener('click', () => goToPage(currentPage - 1));
  nextPageBtn.addEventListener('click', () => goToPage(currentPage + 1));
  mPrevBtn?.addEventListener('click', () => goToPage(currentPage - 1));
  mNextBtn?.addEventListener('click', () => goToPage(currentPage + 1));

  pageJumpInput.addEventListener('change', () => {
    const val = parseInt(pageJumpInput.value, 10);
    if (!Number.isNaN(val)) goToPage(val);
  });

  zoomInBtn.addEventListener('click', () => {
    const currentScale = zoomMode === 'fit' ? 1.0 : manualScale;
    zoomMode = 'manual';
    manualScale = Math.min(2.4, +(currentScale + 0.15).toFixed(2));
    renderAllPages();
  });

  zoomOutBtn.addEventListener('click', () => {
    const currentScale = zoomMode === 'fit' ? 1.0 : manualScale;
    zoomMode = 'manual';
    manualScale = Math.max(0.6, +(currentScale - 0.15).toFixed(2));
    renderAllPages();
  });

  zoomResetBtn.addEventListener('click', () => {
    zoomMode = 'fit';
    renderAllPages();
  });

  printPdfBtn.addEventListener('click', () => window.print());

  thumbToggleBtn.addEventListener('click', () => {
    const collapsed = macApp.classList.toggle('thumbs-collapsed');
    thumbToggleBtn.setAttribute('aria-expanded', String(!collapsed));
    setTimeout(() => {
      if (zoomMode === 'fit') renderAllPages();
    }, 240);
  });

  rightBarToggleBtn.addEventListener('click', () => {
    const collapsed = macApp.classList.toggle('right-collapsed');
    rightBarToggleBtn.setAttribute('aria-expanded', String(!collapsed));
    setTimeout(() => {
      if (zoomMode === 'fit') renderAllPages();
    }, 240);
  });

  mThumbBtn?.addEventListener('click', () => {
    const willOpen = !macApp.classList.contains('mobile-thumbs-open');
    closeDrawers();
    if (willOpen) {
      macApp.classList.add('mobile-thumbs-open');
      drawerBackdrop.hidden = false;
    }
  });

  mRightBtn?.addEventListener('click', () => {
    const willOpen = !macApp.classList.contains('mobile-right-open');
    closeDrawers();
    if (willOpen) {
      macApp.classList.add('mobile-right-open');
      drawerBackdrop.hidden = false;
    }
  });

  closeRightMobile?.addEventListener('click', closeDrawers);
  drawerBackdrop.addEventListener('click', closeDrawers);

  fullscreenBtn.addEventListener('click', () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen?.();
    } else {
      document.exitFullscreen?.();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT') return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') goToPage(currentPage + 1);
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') goToPage(currentPage - 1);
  });

  let resizeTimer = null;
  window.addEventListener('resize', () => {
    if (!isMobile()) closeDrawers();
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
      if (zoomMode === 'fit') renderAllPages();
    }, 220);
  });

  const params = new URLSearchParams(window.location.search);
  const requested = params.get('doc');
  const startIdx = requested ? Math.max(0, RAW_DOCS.findIndex((d) => d.id === requested)) : 0;

  window.addEventListener('DOMContentLoaded', () => {
    loadDocument(startIdx);
  });
})();
