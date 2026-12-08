"use strict";

const catalogItems = [...document.querySelectorAll("[data-catalog-item]")];
if (catalogItems.length) setupCatalog(catalogItems);
if (document.querySelector("[data-records]")) setupExample();

function setupCatalog(items) {
  const query = document.querySelector("#catalog-query");
  const category = document.querySelector("#catalog-category");
  const count = document.querySelector("[data-catalog-count]");
  const empty = document.querySelector("[data-catalog-empty]");
  const params = new URLSearchParams(location.search);

  function filter() {
    const needle = query.value.trim().toLowerCase();
    let visible = 0;
    for (const item of items) {
      item.hidden = (category.value !== "" && item.dataset.category !== category.value)
        || !item.textContent.toLowerCase().includes(needle);
      if (!item.hidden) visible += 1;
    }
    count.textContent = `${visible} ตัวอย่าง`;
    empty.hidden = visible !== 0;
    for (const [name, value] of [["q", query.value], ["category", category.value]]) {
      if (value) params.set(name, value); else params.delete(name);
    }
    const search = params.toString();
    try { history.replaceState(null, "", location.pathname + (search ? "?" + search : "") + location.hash); }
    catch (_) { /* Some file viewers prohibit changing history. */ }
  }

  query.value = params.get("q") ?? "";
  category.value = params.get("category") ?? "";
  query.addEventListener("input", filter);
  category.addEventListener("change", filter);
  filter();

  const selected = params.get("selected");
  if (!/^UI(0[1-9]|[12][0-9]|3[0-6])$/.test(selected ?? "")) return;
  const selection = document.querySelector("#selection");
  const code = document.querySelector("#selection-code");
  const feedback = document.querySelector("[data-copy-feedback]");
  selection.hidden = false;
  selection.querySelector("[data-selected]").textContent = `เลือก ${selected} แล้ว`;
  code.value = selected;
  selection.querySelector("[data-copy]").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(selected);
      feedback.textContent = "คัดลอกรหัสแล้ว";
    } catch (_) {
      code.focus();
      code.select();
      feedback.textContent = "กด Ctrl+C หรือ Command+C เพื่อคัดลอก";
    }
  });
}

function setupExample() {
  const kind = document.body.dataset.kind;
  const buttons = [...document.querySelectorAll("[data-open]")];
  const query = document.querySelector("#record-search");
  const stateFilter = document.querySelector("#state-filter");
  const count = document.querySelector("[data-count]");
  const shortcuts = [...document.querySelectorAll("[data-state-shortcut]")];
  const empty = document.querySelector("[data-empty]");
  const details = document.querySelector("[data-detail]");
  const heading = document.querySelector("[data-heading]");
  const summary = document.querySelector("[data-summary]");
  const state = document.querySelector("[data-detail-state]");
  const result = document.querySelector("[data-result]");
  const action = document.querySelector("[data-action]");
  let current = buttons[0];

  function filter() {
    const needle = query?.value.trim().toLowerCase() ?? "";
    let shown = 0;
    for (const button of buttons) {
      const row = button.closest("[data-record]");
      row.hidden = !button.textContent.toLowerCase().includes(needle)
        || Boolean(stateFilter?.value && row.dataset.state !== stateFilter.value);
      if (!row.hidden) shown += 1;
    }
    for (const shortcut of shortcuts) {
      shortcut.setAttribute("aria-pressed", String(shortcut.dataset.stateShortcut === stateFilter?.value));
    }
    if (count) count.textContent = `แสดง ${shown} จาก ${buttons.length} งาน`;
    empty.hidden = shown > 0;
  }

  function select(button, reveal = true) {
    current = button;
    for (const item of buttons) item.setAttribute("aria-pressed", String(item === current));
    heading.textContent = button.querySelector("strong").textContent;
    summary.firstChild.textContent = button.querySelector(".record-text span").textContent + " ";
    state.textContent = button.querySelector(".state").textContent;
    result.textContent = "";
    if (action && kind === "queue") action.disabled = state.textContent === "อนุมัติแล้ว";
    if (!reveal) return;
    if (details instanceof HTMLDialogElement) details.showModal();
    heading.focus();
  }

  for (const button of buttons) button.addEventListener("click", () => select(button));
  query?.addEventListener("input", filter);
  stateFilter?.addEventListener("change", filter);
  for (const shortcut of shortcuts) {
    shortcut.addEventListener("click", () => {
      stateFilter.value = stateFilter.value === shortcut.dataset.stateShortcut ? "" : shortcut.dataset.stateShortcut;
      filter();
    });
  }
  empty.querySelector("[data-reset]").addEventListener("click", () => {
    if (query) query.value = "";
    if (stateFilter) stateFilter.value = "";
    filter();
    (query ?? stateFilter)?.focus();
  });

  action?.addEventListener("click", () => {
    if (kind === "queue") {
      current.closest("[data-record]").dataset.state = "อนุมัติแล้ว";
      current.querySelector(".state").textContent = "อนุมัติแล้ว";
      state.textContent = "อนุมัติแล้ว";
      action.disabled = true;
      result.textContent = "อนุมัติรายการตัวอย่างแล้ว";
      filter();
    } else {
      result.textContent = "บันทึกรายการตัวอย่างแล้ว";
    }
  });

  for (const tab of document.querySelectorAll("[data-tab]")) {
    tab.addEventListener("click", () => {
      for (const other of document.querySelectorAll("[data-tab]")) {
        other.setAttribute("aria-pressed", String(other === tab));
      }
      const history = tab.dataset.tab === "history";
      document.querySelector("[data-history]").hidden = !history;
      summary.hidden = history;
    });
  }

  document.querySelector("[data-book]")?.addEventListener("submit", event => {
    event.preventDefault();
    result.textContent = `เลือก${event.currentTarget.elements.slot.value}แล้ว (ข้อมูลจำลอง)`;
  });

  document.querySelector("[data-request]")?.addEventListener("submit", event => {
    event.preventDefault();
    const form = event.currentTarget;
    const fields = [form.elements.subject, form.elements.details];
    const invalid = fields.filter(field => !field.value.trim());
    const error = form.querySelector("[data-error]");
    for (const field of fields) {
      field.setAttribute("aria-invalid", String(invalid.includes(field)));
      document.getElementById(field.getAttribute("aria-describedby")).hidden = !invalid.includes(field);
      error.querySelector(`[data-error-for="${field.id}"]`).hidden = !invalid.includes(field);
    }
    error.hidden = invalid.length === 0;
    if (!error.hidden) {
      result.textContent = "";
      error.focus();
      return;
    }
    result.textContent = `ส่งคำขอจำลอง “${fields[0].value.trim()}” แล้ว`;
  });

  filter();
  select(current, false);
}

