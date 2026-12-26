"""Страницы PDF -> PNG для проверки вёрстки: preview.py <файл.pdf> <папка>.

Сообщает, если текст обрезан нижним полем или вышел за правое (поля страницы — в style.css).
"""
import sys
from pathlib import Path

import pypdfium2

pdf, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
pages = pypdfium2.PdfDocument(pdf)
for i, page in enumerate(pages, 1):
    image = page.render(scale=1.3).to_pil()
    image.save(out / f"{pdf.resolve().parent.name}-{pdf.stem}-{i}.png")
    gray, (w, h) = image.convert("L"), image.size
    bottom, right = int(277 / 297 * h), int(195 / 210 * w)
    for place, box in (("нижнее", (0, bottom - 4, w, bottom + 3)), ("правое", (right + 2, 0, w, h))):
        if gray.crop(box).getextrema()[0] < 150:
            print(f"{pdf}, с. {i}: текст заходит на {place} поле")
print(f"{pdf}: страниц {len(pages)}")
