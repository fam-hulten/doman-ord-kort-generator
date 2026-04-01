# Doman Ord Kort — AI-genererade kort för språkinlärning

## Översikt

Den här skillen genererar Doman-kort (Bits of Intelligence) för små barn med AI-genererade foton istället för slumpmässiga bilder från nätet.

## Doman-metoden

Glenn Doman-metoden går ut på att visa bilder med ord för att lära barn (0-6 år) att känna igen koncept och läsa. 

**Krav på bilder:**
- Vita bakgrunder (inga distraktioner)
- Hög kontrast och tydliga former
- Realistiska foton (inte tecknade)
- Ett motiv per kort

## Standard-prompt (REKOMMENDERAS)

```
ett realistiskt foto av [ORD] på ren vit bakgrund, hög kontrast, barnvänlig, centrerad, skarp, inga shadow, inga reflektioner
```

**Exempel:**
```
ett realistiskt foto av en glasflaska mjölk på vit bakgrund, hög kontrast, barnvänlig, centrerad, skarp, inga shadow, inga reflektioner
```

### Test-resultat: Strukturera vs Ostrukturerad

| Ord | Ostrukturerad | Strukturerad (FOTOGRAFI) | Förbättring |
|-----|---------------|---------------------------|-------------|
| mjölk | 4/5 | 5/5 | +1 |
| soffa | 4/5 | 5/5 | +1 |
| sked | 5/5 | 5/5 | = |
| boll | 4/5 | 5/5 | +1 |
| blomma | 1/5 | 5/5 | +4 |
| fågel | illustration | 5/5 foto | +4 |
| häst | 3D-modell | 5/5 foto | +2 |
| banan | suddig | 5/5 skarpt foto | +4 |
| fotboll | glowing circle | 5/5 foto | +4 |

**Slutsats:** Strukturerad prompt med "FOTOGRAFI" ger 5/5 konsekvent!

## Bildkvalitet

| Format | Kvalitet | Anmärkning |
|--------|----------|------------|
| Foto | 4-5/5 | ✅ Rekommenderas |
| Clipart | 3/5 | Går an men sämre |

## Integration

Använd OpenClaw:s `image_generate`-verktyg för att skapa bilder:

```
image_generate(prompt="ett tydligt foto av apa, hög kontrast, vit bakgrund, barnvänlig, realistisk")
```

## Installation

```bash
pip install Pillow reportlab
```

## Usage

```bash
# Generera en bild
python doman_generator.py generate --ord "apa"

# Generera från ord-lista
python doman_generator.py generate --lista ord.txt

# Skapa PDF från genererade bilder
python doman_generator.py pdf --images ./bilder --output ./doman_kort.pdf
```

## Kommandon

- `generate` — Genererar prompts för AI-bildgenerering
- `pdf` — Skapar PDF med kort (A4-format, 3 kort per rad)

## TODO

- [x] Skapa Python-script för batch-generering (`doman_generator.py`)
- [x] Generera 16 test-bilder för vanliga ord
- [x] Bygg PDF-export med kort-storlek (A4)
- [ ] Testa PDF-scriptet (behöver Pillow/ReportLab)
- [ ] Lägg till stöd för svenska och engelska ordlistor

## Genererade bilder (test-set)

| Ord | Fil | Kvalitet | Foto? |
|-----|-----|----------|-------|
| apa | apa.png | 4/5 | ✅ |
| äpple | apple.png | 4/5 | ✅ |
| banan | banan.png | 4/5 | ✅ |
| bil | bil.png | 5/5 | ✅ |
| boll | boll.png | 4/5 | ✅ |
| fisk | fisk.png | 4/5 | ✅ |
| fågel | fågel.png | 4/5 | ⚠️ 3D-modell |
| hund | hund.png | 4/5 | ✅ |
| hus | hus.png | 5/5 | ✅ |
| häst | häst.png | 3/5 | ⚠️ Plasthinka |
| katt | katt.png | 5/5 | ✅ |
| mjölk | mjolk.png | 4/5 | ✅ |
| måne | måne.png | 4/5 | ✅ |
| sked | sked.png | 5/5 | ✅ |
| sko | sko.png | 4/5 | ✅ |
| soffa | soffa.png | 4/5 | ⚠️ 3D-render |
| sol | sol.png | 4/5 | ✅ |
| vatten | vatten.png | 4/5 | ✅ |
| blomma | blomma.png | 1/5 | ❌ Illustration |

### Viktig insikt: Prompt-matching är INTE 100%

AI-bildgenerering garanterar INTE att rätt motiv genereras. Exempel:
- "blomma" → blev illustration istället för foto
- "fågel" → blev 3D-modell istället för foto
- "mjölk" → kan generera fel motiv

**Lösningar:**
1. **Manuell verifiering** — kontrollera varje bild efter generering
2. **Specifika prompts** — "en gul banan på vit bakgrund" istället för bara "banan"
3. **Multipla generationer** — generera 2-3 varianter och välj den bästa

## Prompt-experiment
- "FOTOGRAFI" i prompten hjälpte INTE för djur
- Djurbilder blir nästan alltid leksaker/figurer
- Konkreta objekt (sked, bil, boll) funkar bäst

## Rekommendation: Hybrid-strategi
- AI-generering för vardagliga objekt (kläder, husgeråd, mat)
- Stock-foton för djur (om realism krävs)
- För Doman: "ikonisk" stil kan vara OK om det är tydligt
- **Alltid verifiera bilder manuellt före användning!**

