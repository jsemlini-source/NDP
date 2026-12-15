# Kapitola 5 – Technická dokumentace v LaTeXu a Markdownu

Ukázka sazby matematických vzorců, tabulek a křížových odkazů v systému LaTeX a strukturované dokumentace v Markdownu na téma **derivace funkcí jedné proměnné**.

## Obsah složky
- `cviceni.tex` / `cviceni.pdf` – řešení 7 průběžných cvičení v LaTeXu
- `derivace_projekt.tex` / `derivace_projekt.pdf` – závěrečný odborný text s obsahem a schématem tečny
- `muj-projekt.md` – závěrečný dokument v jazyce Markdown

## Jak znovu vytvořit PDF z LaTeXu
Zdrojové soubory `.tex` používají balíček `fontspec` a české fonty, proto je překládejte pomocí `xelatex` (nebo v editoru Overleaf s nastaveným kompilátorem XeLaTeX):
```bash
xelatex cviceni.tex
xelatex derivace_projekt.tex
