# HiruOS 1.2 — ícones (v3)

21 ícones em camadas de adaptive icon, gerados localmente por
`generate_icons.py` (Pillow, desenho vetorial por código com supersampling
4×: desenhado em 1728×1728, reduzido para 432×432 com LANCZOS).

## Limite declarado (arte)

**Nenhuma arte da Apple foi baixada, copiada ou traçada.** Cada ícone é uma
recriação própria, desenhada do zero com primitivas geométricas (engrenagem,
relógio, balão de conversa, flor de pétalas etc. são conceitos genéricos),
inspirada no *visual* estilo iOS — cores e composição aproximadas, sem
reproduzir os arquivos/paths originais. É o mais fiel que dá pra entregar
sem usar material protegido de fonte pirata; diferenças de detalhe em
relação aos ícones originais existem e são intencionais nesse sentido.
O ícone `hiruos` (H com slider) é design próprio da HiruOS, pensado para
substituir a marca roxa da EvoX nas Configurações.

## Formato / máscara squircle Samsung

- Camadas 432×432 px = 108 dp @ xxxhdpi (padrão adaptive icon).
- `ic_launcher_background.png` — fundo opaco full-bleed.
- `ic_launcher_foreground.png` — glifo com transparência, conteúdo entre
  ~110–321 px (bbox máx. 211 px), ou seja **dentro da safe zone central de
  264 px** (66 dp) com margem; no viewport visível do launcher (centro
  288 px) o glifo ocupa ~73% do tile, proporção próxima à do iOS, sem
  corte na máscara squircle (superelipse) nem na circular.
- `ic_launcher_monochrome.png` — silhueta branca com alfa (themed icons);
  detalhes escuros do foreground viram furos (ponteiros, furo da
  engrenagem, agulha da bússola etc.).
- `preview_full.png` — composição bg+fg do quadrado cheio 432 (sem crop).
- `ic_launcher.xml` — adaptive-icon pronto (background/foreground/monochrome).

## Ícones

settings (engrenagem cinza), clock (preto, ponteiros + seg. laranja),
calendar (SEG 21), camera, photos (flor colorida), calculator (preto,
botões cinza/laranja), files (pasta azul), contacts (silhueta + abas),
phone (verde), messages (verde), browser (bússola tipo Safari), weather
(sol + nuvem), mail, music, maps (pin), notes, reminders, store, health,
wallet e **hiruos** (H/slider, substitui EvoX nas Configurações).

## Previews

- `preview.png` — grade dos 21 já com crop do viewport do launcher +
  máscara squircle (como aparece no aparelho).
- `preview_compare.png` — comparação p/ 6 ícones: quadrado cheio ×
  squircle Samsung × círculo × monochrome.

## Uso na ROM

Copiar as 3 camadas para `res/mipmap-xxxhdpi/` do app (ou overlay) e o
`ic_launcher.xml` para `res/mipmap-anydpi-v26/`. Para densidades menores,
reduzir proporcionalmente (xxhdpi 324, xhdpi 216, hdpi 162, mdpi 108).
Regenerar tudo: `python3 generate_icons.py`. MD5 de todos os arquivos em
`MD5SUMS.txt`.
