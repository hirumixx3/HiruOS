# HiruOS — ícones v2 (assets locais, NÃO aplicados na tree)

Gerados localmente com Python PIL, supersampling 4x (desenho em 1728×1728,
redução Lanczos para 432×432). Recriação original em estilo iOS — gradientes,
glifos limpos — sem copiar arte de terceiros. **Nada testado no aparelho.**

Para cada app: `<app>_foreground.png`, `<app>_background.png`,
`<app>_monochrome.png` (432×432, padrão adaptive-icon xxxhdpi).
`preview.png` = grade já mascarada em squircle Samsung.
`preview_circle_vs_squircle.png` = círculo (errado) × squircle (certo).
Regenerar: `python3 generate_icons.py`.

Destaques pedidos:
- **Settings/HiruOS sem EvoX**: engrenagens grafite sobre cinza com cubo azul
  próprio; Evolver vira "HiruOS" roxo com sliders.
- **Relógio alta qualidade**: mostrador branco grande, 60 traços de minuto,
  12 de hora, ponteiros 10:09 + segundeiro laranja, tudo vetorial em 4x.
  Camadas separadas em `clock_layers/` (face/hour/minute/second) para ícone
  dinâmico: girar hour/minute/second em runtime (DeskClock dynamic icon /
  launcher) sobre a face. Estático já vai no foreground.
- **Agenda dinâmica**: foreground estático SEG 21 + `calendar_days/`
  com 31 foregrounds (dia 01–31). Obs.: o dia da semana baked em cada arquivo
  segue ciclo a partir de segunda no dia 01 — para dinâmico de verdade o
  Etar precisa escolher o drawable por data (activity-alias por dia ou
  gerar em runtime); os PNGs são a matéria-prima. Não prometer dinâmico
  só trocando PNG.

## Máscara squircle Samsung — estado conferido na tree (só leitura, 21/12/2026)

A máscara **já é squircle** nos dois lugares, com o mesmo path
(superelipse n=3.8, comentário "Samsung One UI squircle"):

1. `vendor/lineage/overlay/common/frameworks/base/core/res/res/values/config.xml`
   → `config_icon_mask` (embutido no framework-res)
2. `vendor/pixel-style/rro_overlays/PixelConfigOverlayCommonGMS/res/values/strings.xml:47`
   → `config_icon_mask`, RRO estático `android:priority="1"`,
   targetPackage `android` (vence o framework-res por ser RRO)

Nenhum outro overlay Pixel define `config_icon_mask` (conferido
PixelConfigOverlay2021GMS priority 8, Pixelframework-res priority 2 etc. —
não definem a string, então não vencem). Também não há overlay
`IconShape*` em `frameworks/base/packages/overlays/` nem referência em
vendor/device mk.

Ou seja: se no aparelho saiu redondo, a causa provável **não** é a máscara
do framework — é uma destas, nesta ordem:
- build anterior ao patch da máscara (prints da HiruOS 1.0 podem ser dela);
- forma de ícone escolhida no launcher/ThemePicker (icon shape = círculo
  gravado em settings, que sobrepõe `config_icon_mask`);
- ícone legado não-adaptativo do app (PNG redondo pré-desenhado, ex.
  `ic_launcher_round.png` do Etar, PNG único do Settings) — o launcher
  mostra o PNG como está / dentro de badge circular;
- icon pack / themed icons ativos.

Path correto (o que já está na tree — manter nos dois lugares):

```
M100.0 50.0L99.94 61.9L99.77 67.12L99.49 71.15L99.1 74.55L98.59 77.51L97.96 80.16L97.22 82.55L96.35 84.72L95.37 86.7L94.26 88.51L93.03 90.16L91.66 91.66L90.16 93.03L88.51 94.26L86.7 95.37L84.72 96.35L82.55 97.22L80.16 97.96L77.51 98.59L74.55 99.1L71.15 99.49L67.12 99.77L61.9 99.94L50.0 100.0L38.1 99.94L32.88 99.77L28.85 99.49L25.45 99.1L22.49 98.59L19.84 97.96L17.45 97.22L15.28 96.35L13.3 95.37L11.49 94.26L9.84 93.03L8.34 91.66L6.97 90.16L5.74 88.51L4.63 86.7L3.65 84.72L2.78 82.55L2.04 80.16L1.41 77.51L0.9 74.55L0.51 71.15L0.23 67.12L0.06 61.9L0.0 50.0L0.06 38.1L0.23 32.88L0.51 28.85L0.9 25.45L1.41 22.49L2.04 19.84L2.78 17.45L3.65 15.28L4.63 13.3L5.74 11.49L6.97 9.84L8.34 8.34L9.84 6.97L11.49 5.74L13.3 4.63L15.28 3.65L17.45 2.78L19.84 2.04L22.49 1.41L25.45 0.9L28.85 0.51L32.88 0.23L38.1 0.06L50.0 0.0L61.9 0.06L67.12 0.23L71.15 0.51L74.55 0.9L77.51 1.41L80.16 2.04L82.55 2.78L84.72 3.65L86.7 4.63L88.51 5.74L90.16 6.97L91.66 8.34L93.03 9.84L94.26 11.49L95.37 13.3L96.35 15.28L97.22 17.45L97.96 19.84L98.59 22.49L99.1 25.45L99.49 28.85L99.77 32.88L99.94 38.1Z
```

Para garantir que vença qualquer RRO GMS futuro, a rota segura é um RRO
próprio HiruOS estático targetPackage `android` com priority alta
(ex. 999) definindo só `config_icon_mask` com o path acima — ou subir a
priority do PixelConfigOverlayCommonGMS. Não aplicar sem ele mandar.

## Mapa app → onde substituir na tree (conferido por find, só leitura)

Padrão: copiar `*_foreground.png`/`*_monochrome.png` para
`res/drawable-xxxhdpi/ic_launcher_foreground.png` /
`ic_launcher_monochrome.png` do app e trocar o background (XML de cor/
gradiente ou PNG `ic_launcher_background.png` + ajustar o adaptive-icon
XML). Onde o foreground hoje é vetor XML, trocar a referência no
`mipmap-anydpi/ic_launcher.xml` para o PNG ou recriar o vetor.

| Asset | App na tree | Arquivos atuais |
|---|---|---|
| settings | `packages/apps/Settings` | `res/mipmap/ic_launcher_settings.xml` (bg `@color/icon_launcher_setting_color`, fg `@drawable/ic_launcher_settings`, mono `@drawable/themed_icon_settings`), `res/drawable-xxxhdpi/ic_launcher_settings.png` |
| camera | `packages/apps/Aperture` | `app/src/main/res/mipmap-anydpi/ic_launcher.xml` |
| gallery | `packages/apps/Gallery2` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_background.xml`, `res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` (idem `ic_launcher_camera_*`) |
| browser | `packages/apps/Jelly` | `app/src/main/res/mipmap-anydpi/ic_launcher.xml` |
| calendar | `packages/apps/Etar` | `app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml` (+ `ic_launcher_round.xml` e PNGs legados `mipmap-*/ic_launcher*.png` — remover/trocar p/ não voltar redondo) |
| clock | `packages/apps/DeskClock` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_background.xml`, `res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` |
| calculator | `packages/apps/ExactCalculator` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_background.xml`, `res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` |
| files | `packages/apps/DocumentsUI` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_background.xml`, `res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` |
| evolver | `packages/apps/Evolver` | `res/mipmap-anydpi-v26/ic_launcher_evolver.xml`, `res/drawable/ic_launcher_evolver_background.xml`, `res/drawable-xxxhdpi/ic_launcher_evolver_foreground.png`, `ic_launcher_evolver_monochrome.png` |
| themestore | `packages/apps/ThemeStore` | `res/mipmap-anydpi-v26/ic_launcher.xml`, `res/drawable/ic_launcher_background.xml`, `res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` |
| updater | `packages/apps/Updater` | `app/src/main/res/mipmap-anydpi/ic_launcher.xml`, `app/src/main/res/drawable/ic_launcher_background.xml`, `app/src/main/res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` |
| gamespace | `packages/apps/GameSpace` | `app/src/main/res/mipmap-anydpi/ic_launcher.xml` |
| launcher | `packages/apps/Launcher3` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_background.xml`, `res/drawable-xxxhdpi/ic_launcher_foreground.png`, `ic_launcher_monochrome.png` |
| phone | `packages/apps/Dialer` | `java/com/android/dialer/app/res/mipmap-anydpi/ic_launcher.xml` |
| contacts | `packages/apps/Contacts` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_{foreground,background,monochrome}.xml` (vetores) |
| messages | `packages/apps/Messaging` | `res/mipmap-anydpi/ic_launcher.xml`, `res/drawable/ic_launcher_{foreground,background,monochrome}.xml` (vetores) |
| weather | — | Não há app de clima em `packages/apps/` (só OmniStyle); asset pronto para quando houver app/widget de clima |

## Notas

- Monochrome = silhueta preta com recortes transparentes (themed icons).
- Foregrounds respeitam a zona segura do adaptive icon; backgrounds são
  full-bleed com gradiente (a máscara squircle corta os cantos).
- Nada foi editado no servidor; conferência foi só leitura via SSH.
- Nada testado no aparelho.
