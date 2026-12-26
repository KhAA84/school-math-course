#!/usr/bin/env node
// Markdown с LaTeX-формулами -> PDF рядом с исходником: pandoc -> KaTeX -> Chrome.
import { execFileSync } from "node:child_process";
import { copyFileSync, existsSync, mkdtempSync, rmSync, statSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const assets = path.join(path.dirname(fileURLToPath(import.meta.url)), "../assets");
const katex = createRequire(import.meta.url)(path.join(assets, "katex/katex.min.js"));

const chrome = [
  process.env.CHROME_PATH,
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/Applications/Chromium.app/Contents/MacOS/Chromium",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
].find((p) => p && existsSync(p));

const unescapeHtml = (s) =>
  s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&");

const url = (p) => pathToFileURL(p).href;

function build(source) {
  const md = path.resolve(source);
  if (path.extname(md) !== ".md" || !statSync(md).isFile()) throw new Error("нужен файл .md");
  const pdf = md.replace(/\.md$/, ".pdf");
  const errors = [];

  const body = execFileSync("pandoc", ["-f", "gfm+tex_math_dollars+hard_line_breaks", "-t", "html", "--math-method=katex", md], {
    encoding: "utf8",
  })
    .replace(/<span\s+class="math (inline|display)">([\s\S]*?)<\/span>/g, (_, mode, raw) => {
      const tex = unescapeHtml(raw);
      try {
        // strict: "ignore" — кириллица внутри \text{} допустима
        // \displaystyle: дроби в строке печатаются в полный размер, иначе показатели в них не прочитать
        const source = mode === "display" ? tex : `\\displaystyle ${tex}`;
        return katex.renderToString(source, { displayMode: mode === "display", output: "html", strict: "ignore" }) + (mode === "display" ? "<!--block-->" : "");
      } catch (e) {
        errors.push(`${tex}\n    ${e.message}`);
        return "";
      }
    })
    // выносная формула — отдельный блок, перенос строки после неё дал бы пустую строку
    .replace(/<!--block-->\s*<br\s*\/?>/g, "")
    // разобранный пример не разрывается между страницами
    .replace(/<h2[^>]*>Пример \d[\s\S]*?(?=<h2|$)/g, (example) => `<section class="example">${example}</section>`)
    .replace(/<p>(?=Источники?:)/g, '<p class="sources">');
  if (errors.length) throw new Error(`ошибки в формулах:\n  ${errors.join("\n  ")}`);

  const title = body.match(/<h1[^>]*>([\s\S]*?)<\/h1>/)?.[1].replace(/<[^>]+>/g, "") ?? path.basename(md, ".md");
  const html = `<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>${title}</title>
<base href="${url(path.dirname(md))}/">
<link rel="stylesheet" href="${url(path.join(assets, "katex/katex.min.css"))}">
<link rel="stylesheet" href="${url(path.join(assets, "style.css"))}"></head><body>${body}
<script src="${url(path.join(assets, "layout.js"))}"></script></body></html>`;

  const tmp = mkdtempSync(path.join(tmpdir(), "lecture-pdf-"));
  try {
    const page = path.join(tmp, "page.html");
    const out = path.join(tmp, "out.pdf");
    writeFileSync(page, html);
    execFileSync(
      chrome,
      ["--headless", "--disable-gpu", "--no-first-run", `--user-data-dir=${path.join(tmp, "profile")}`,
        "--no-pdf-header-footer", `--print-to-pdf=${out}`, url(page)],
      { stdio: "pipe", timeout: 60_000 },
    );
    if (!existsSync(out)) throw new Error("Chrome не создал PDF");
    copyFileSync(out, pdf);
  } finally {
    rmSync(tmp, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
  }
  return pdf;
}

const files = process.argv.slice(2);
if (!files.length) {
  console.error("Использование: node build.mjs <файл.md> [ещё.md ...]");
  process.exit(2);
}
if (!chrome) {
  console.error("Не найден Google Chrome или Chromium. Укажи путь в CHROME_PATH.");
  process.exit(2);
}
for (const f of files) {
  try {
    console.log(`готово: ${build(f)}`);
  } catch (e) {
    console.error(`ошибка: ${f}: ${e.message}`);
    process.exitCode = 1;
  }
}
