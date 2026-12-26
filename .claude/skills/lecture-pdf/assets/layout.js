// KaTeX разрешает перенос строки после любого знака, в том числе внутри скобок.
// Оставляем перенос только после знаков отношения (=, <, ...) и не отрываем от формулы пунктуацию.
const SHORT = 130; // px: такую формулу не переносим совсем
const MAX_WIDTH = 400; // px: более длинный кусок не поместится в строку, его переносит KaTeX

for (const root of document.querySelectorAll(".katex-html")) {
  if (root.closest(".katex-display")) continue;
  const short = root.getBoundingClientRect().width < SHORT;
  const groups = [[]];
  for (const base of [...root.children]) {
    groups.at(-1).push(base);
    const last = [...base.children].filter((e) => !e.classList.contains("mspace")).at(-1);
    if (!short && last?.classList.contains("mrel")) groups.push([]);
  }
  let tail = null;
  for (const group of groups.filter((g) => g.length)) {
    tail = null;
    if (group.reduce((w, b) => w + b.getBoundingClientRect().width, 0) > MAX_WIDTH) continue;
    tail = document.createElement("span");
    tail.style.whiteSpace = "nowrap";
    group[0].before(tail);
    tail.append(...group);
  }
  const next = root.closest(".katex").nextSibling;
  const mark = next?.nodeType === Node.TEXT_NODE && next.data.match(/^[.,;:!?»)]+/)?.[0];
  if (tail && mark) {
    next.data = next.data.slice(mark.length);
    const span = document.createElement("span");
    span.className = "mark";
    span.textContent = mark;
    tail.append(span);
  }
}
