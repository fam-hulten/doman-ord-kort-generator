---
name: doman-ord-kort
description: Skapa Doman-kort (flashcards) för Phoenix och andra barn. Används när Johanna ber om doman-kort, flashkort, ordkort, eller när vi ska göra kort för ett nytt ämne/ord-segment. Genererar LaTeX→PDF med duplex-utskriftsvänlig layout. Stödjer nu AI-bildgenerering.
---

> **Experiment 2026-04-01:** AI-generering med MiniMax funkar för objekt/mat/möbler (5/5). För djur/blommor: använd specifika prompts eller stock-foton.

## AI-bildgenerering (NYTT!)

### Standard-prompt för Doman-kort

```
ett realistiskt foto av [ORD] på ren vit bakgrund, hög kontrast, barnvänlig, centrerad, skarp, inga shadow, inga reflektioner
```

### Tips för specifika ord

| Typ | Exempel-prompt | Resultat |
|-----|----------------|----------|
| Fordon | `en röd fotboll` | ✅ 5/5 |
| Mat | `en gul banan` | ✅ 5/5 |
| Möbler | `en soffa` | ✅ 4-5/5 |
| Köksredskap | `en sked` | ✅ 5/5 |
| Färgad boll | `en röd boll` | ✅ 5/5 vs `boll` → pumice |
| Vit blomma | `en vit blomma` | ✅ 5/5 vs `blomma` → clipart |

### Regler
- ✅ Använd **specifika adjektiv** (färg, typ)
- ✅ Lägg till `FOTOGRAFI` för att undvika 3D-modeller
- ❌ Undvik `leksak`, `docka`, `figurine`
- ⚠️ För **djur**: regenerera om det blir toy/figurine
- ⚠️ För **blommor**: använd specifik färg + `fotografi`

### Workflow med AI

1. **Generera 3 varianter** per ord
2. **Välj den bästa** (foto > 3D > illustration)
3. **Om alla blir toy/figurine** → byt till stock-foto eller specifik prompt
4. **Spara godkända bilder** i `Foton/` mappen

## Snabbstart

1. **Hämta orden** — Lista orden (t.ex. kläder, djur, fordon)
2. **Generera bilder** — AI-generera med `image_generate` verktyget (se ovan)
3. **Verifiera bilder** — Kontrollera att varje bild är foto-kvalitet (4-5/5)
4. **Skapa .tex** — med `../../Mallar/flashcard-package/flashcard.sty` och `../../../Foton/`
5. **Kompilera** — `tectonic fil.tex`
6. **Kopiera PDF** — till workspace så Johanna kan ladda ner

## Mappar och sökvägar

```
upload/Material till Phoenix/
├── Foton/                              # Originalfoton (jpg, webp, avif)
├── Mallar/
│   └── flashcard-package/
│       └── flashcard.sty               # STYL mall för flashcards
└── Doman ord/
    └── YYYY-MM-[Kategori]/             # Output-mapp per ämne
        └── flashcards_[kategori].tex   # LaTeX-filen
```

**Relative paths från `Doman ord/YYYY-MM-[Kategori]/`:**
- Bilder: `../../../Foton/[bild].jpg`
- Mall: `../../Mallar/flashcard-package/flashcard.sty`

## Bildkonvertering

Alla bilder måste vara JPG med vit bakgrund:

```bash
cd upload/Material till Phoenix/Foton
convert bild.webp -background white -flatten bild.jpg
convert bild.avif -background white -flatten bild.jpg
```

## LaTeX-mall

```latex
\documentclass[10pt,a4paper]{article}
\usepackage{../../Mallar/flashcard-package/flashcard}

\begin{document}

% PAR 1: ORD1 + ORD2
\ImageSheet{nounAlive}{../../../Foton/ord1.jpg}{nounAlive}{../../../Foton/ord2.jpg}
\TextSheet{nounAlive}{ord1}{nounAlive}{ord2}

% PAR 2: ORD3 + ORD4
\ImageSheet{nounAlive}{../../../Foton/ord3.jpg}{nounAlive}{../../../Foton/ord4.jpg}
\TextSheet{nounAlive}{ord3}{nounAlive}{ord4}

% SISTA PARET (utan ny sida)
\ImageSheet{nounAlive}{../../../Foton/ord5.jpg}{nounAlive}{../../../Foton/ord6.jpg}
\TextSheetFinal{nounAlive}{ord5}{nounAlive}{ord6}

\end{document}
```

### Ordregler
- **Lowercase** — `sko` inte `SKO` eller `skor`
- **Grundform** — singular, inte plural (`sko` inte `skor`)
- **Par ihop bild+text** — varje par på 2 sidor (bild, text)

## Kompilering

```bash
cd upload/Material till Phoenix/Doman ord/YYYY-MM-[Kategori]
tectonic flashcards_[kategori].tex --keep-intermediates
```

## Output

Kopiera PDF till workspace:
```bash
cp flashcards_[kategori].pdf /home/node/.openclaw/workspace/
```

## Word Classes (för framtida behov)

| Klass | Färg | Ikon |
|-------|------|------|
| `nounAlive` | Röd #E63946 | Kvadrat |
| `nounObject` | Dark red #A4161A | Cirkel |
| `verb` | Blå #5BC0EB | Triangel |

Använd `nounAlive` för alla substantiv just nu.
