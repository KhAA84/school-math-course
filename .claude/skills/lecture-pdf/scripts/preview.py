"""Страницы PDF -> PNG для проверки вёрстки: preview.py <файл.pdf> <папка>."""
import sys
from pathlib import Path

import pypdfium2

pdf, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
pages = pypdfium2.PdfDocument(pdf)
for i, page in enumerate(pages, 1):
    page.render(scale=1.3).to_pil().save(out / f"{pdf.resolve().parent.name}-{pdf.stem}-{i}.png")
print(f"{pdf}: страниц {len(pages)}")
