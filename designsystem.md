Design Tokens Specification:

A arquitetura do Design System foi estruturada seguindo o padrão da indústria de duas camadas:

Global Tokens (Valores Literais): Armazenam os valores brutos (cores exatas, tamanhos de fonte em rem/px, tempos de transição, etc.).
Semantic Tokens (Valores de Contexto): Vinculam os Global Tokens a papéis funcionais específicos (cor do texto principal, espaçamento interno de containers, etc.), facilitando temas (light/dark mode) e escalabilidade.
1. Typography Tokens
O sistema tipográfico do site utiliza uma fonte proprietária chamada Goga como primária, com fallbacks padrão do sistema. O tamanho base de fonte (html / body) no desktop é 20px (1.25rem), o que resulta em textos de leitura altamente legíveis e imponentes.

Global Tokens: Typography
Font Families
--font-family-primary: Goga, sans-serif
--font-family-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace
Font Weights
--font-weight-regular: 400
--font-weight-medium: 500
--font-weight-semibold: 600
--font-weight-bold: 700
--font-weight-extrabold: 800
Font Scale & Line-Height (Literal Values)
Token Name	Font Size (px)	Font Size (rem)	Line Height	Letter Spacing
--font-size-2xs	10px	0.625rem	14px (1.4)	0
--font-size-xs	12px	0.75rem	16px (1.333)	0
--font-size-sm	14px	0.875rem	18px (1.285)	0
--font-size-base	16px	1rem	1.3	0
--font-size-lg	20px	1.25rem	1.3	0
--font-size-xl	24px	1.5rem	1.2	0
--font-size-2xl	32px	2rem	1.2	0
--font-size-3xl	36px	2.25rem	1.2	0
--font-size-4xl	42px	2.625rem	1.1	0
--font-size-5xl	46px	2.875rem	1.15	0
--font-size-6xl	64px	4rem	1.2	-1px (-0.0625rem)
--font-size-7xl	84px	5.25rem	1.1	-1.2px (-0.075rem)
--font-size-8xl	140px	8.75rem	1.0	-1.7px (-0.10625rem)
--font-size-9xl	180px	11.25rem	1.0	-1.7px (-0.10625rem)
--font-size-clamp	clamp(36px, 4.5vw, 84px)	clamp(2.25rem, 4.5vw, 5.25rem)	0.9	0
Semantic Tokens: Typography
--text-display-giant: var(--font-weight-extrabold) var(--font-size-9xl)/var(--line-height-1.0) var(--font-family-primary)
--text-display-large: var(--font-weight-extrabold) var(--font-size-8xl)/var(--line-height-1.0) var(--font-family-primary)
--text-heading-h1: var(--font-weight-bold) var(--font-size-6xl)/var(--line-height-1.2) var(--font-family-primary)
--text-heading-h2: var(--font-weight-bold) var(--font-size-4xl)/var(--line-height-1.1) var(--font-family-primary)
--text-heading-h3: var(--font-weight-medium) var(--font-size-2xl)/var(--line-height-1.2) var(--font-family-primary)
--text-body-large: var(--font-weight-normal) var(--font-size-lg)/1.3 var(--font-family-primary)
--text-body-medium: var(--font-weight-normal) var(--font-size-base)/1.3 var(--font-family-primary)
--text-caption: var(--font-weight-normal) var(--font-size-sm)/1.285 var(--font-family-primary)
--text-button-label: var(--font-weight-medium) var(--font-size-base)/1.3 var(--font-family-primary)
2. Spacing & Sizing Tokens
O Digitown utiliza uma escala de espaçamento consistente derivada do padrão TailwindCSS, aplicando unidades base de 4px (0.25rem). Os layouts adaptam-se de forma responsiva expandindo margens de acordo com breakpoints.

Global Tokens: Spacing
Mapeado na escala base (T-shirt sizing):

--spacing-3xs: 0.125rem (2px)
--spacing-2xs: 0.25rem (4px)
--spacing-xs: 0.5rem (8px)
--spacing-sm: 0.75rem (12px)
--spacing-md: 1rem (16px)
--spacing-lg: 1.25rem (20px)
--spacing-xl: 1.5rem (24px)
--spacing-2xl: 2rem (32px)
--spacing-3xl: 3rem (48px)
--spacing-4xl: 4rem (64px)
--spacing-5xl: 5rem (80px)
--spacing-6xl: 6rem (96px)
--spacing-7xl: 8rem (128px)
--spacing-8xl: 11rem (176px)
Global Tokens: Sizing (Max-Width & Element Sizing)
--size-max-w-lg: 32rem (512px)
--size-max-w-5xl: 64rem (1024px)
--size-max-w-6xl: 72rem (1152px)
--size-max-w-7xl: 80rem (1280px)
--size-max-w-container: 90rem (1440px)
--size-max-w-wide: 112.5rem (1800px)
--size-icon-xs: 0.5rem (8px)
--size-icon-sm: 0.75rem (12px)
--size-icon-md: 1rem (16px)
--size-icon-lg: 1.25rem (20px)
--size-icon-xl: 1.5rem (24px)
--size-cursor-default: 1.25rem (20px)
--size-cursor-active: 2.5rem (40px)
--size-cursor-interactive: 3rem (48px)
Semantic Tokens: Spacing & Sizing
--layout-container-padding-x-mobile: var(--spacing-md) (16px)
--layout-container-padding-x-desktop: var(--spacing-xl) (24px)
--layout-grid-gap-base: var(--spacing-md) (16px)
--layout-grid-gap-section: var(--spacing-3xl) (48px)
--button-padding-y-mobile: 0.375rem (6px)
--button-padding-x-mobile: var(--spacing-md) (16px)
--button-padding-y-desktop: var(--spacing-xs) (8px)
--button-padding-x-desktop: var(--spacing-lg) (20px)
3. Shape & Elevation Tokens
A estética do Digitown é essencialmente Flat / Neo-Minimalist. Ela não utiliza efeitos de sombra borrada (box-shadow) ou gradientes complexos para definir altitude de camadas. A hierarquia e profundidade visual baseiam-se em:

Linhas finas pretas/brancas (border-width: 1px).
Altíssimo contraste de cores sólidas e planos alternados de cor.
Z-Index controlado de sobreposição (ex: Header fixo, Custom Cursor flutuando e telas de transição).
Global Tokens: Shape
--radius-none: 0px (Usado na maior parte das imagens, grids estruturais e divisórias)
--radius-sm: 0.375rem (6px)
--radius-md: 0.75rem (12px)
--radius-lg: 1rem (16px)
--radius-pill: 9999px (Usado para botões e cursor dinâmico)
--border-width-thin: 1px
Semantic Tokens: Shape & Elevation
Como o sistema é flat, as sombras tradicionais dão lugar a estados de bordas e planos de cores.

--border-primary: var(--border-width-thin) solid var(--color-border-primary)
--elevation-level-0: z-index: auto (Conteúdo comum do site)
--elevation-level-1: z-index: 10 (Elementos de cards ou interações flutuantes mais simples)
--elevation-level-2: z-index: 30 (Seções com tema alternado de fundo e transições de página)
--elevation-level-3: z-index: 40 (Menu/Header fixo)
--elevation-level-4: z-index: 50 (Cursor customizado flutuante, introdução com loader SVG)
--shadow-none: 0 0 0 rgba(0, 0, 0, 0)
4. Motion & Animation Tokens
O Digitown é rico em micro-interações, rolagem suave (suportada por Lenis Scroll), transições de temas (Dark/Light com fades longos) e animações elásticas marcantes no carregamento inicial da marca.

Global Tokens: Motion
Transition Durations
--duration-fast: 150ms (0.15s) - Hover padrão de links, preenchimento de botões e ativação de itens.
--duration-medium: 300ms (0.3s) - Mudanças de estado de logo, cards menores e cursor customizado.
--duration-slow: 500ms (0.5s) - Transição de entrada/saída de páginas Nuxt e animações de containers de projetos.
--duration-theme: 700ms (0.7s) - Duração de troca de cores do tema (transição de CSS background-color suave).
--duration-ambient: 1000ms (1s) - Animações secundárias, fade-in de elementos de mídia grandes.
--duration-intro: 1500ms (1.5s) - Entrada das letras no carregamento da marca dot.
Easing Curves
--ease-default: cubic-bezier(0.4, 0, 0.2, 1) - O clássico ease-in-out do Tailwind, usado para quase todas as transições de cores e opacidade.
--ease-elastic: cubic-bezier(0.68, -0.6, 0.32, 1.4) - Curva spring com leve recuo inferior e avanço elástico no fim, usada para o carregamento do logo dot no site.
--ease-scroll: linear - Utilizada na animação infinita de texto em movimento (marquee).
Semantic Tokens: Motion
--transition-color-theme: color var(--duration-theme) var(--ease-default), background-color var(--duration-theme) var(--ease-default), border-color var(--duration-theme) var(--ease-default)
--transition-hover-quick: all var(--duration-fast) var(--ease-default)
--transition-cursor-scale: width var(--duration-medium) var(--ease-default), height var(--duration-medium) var(--ease-default)
--transition-page-route: opacity var(--duration-slow) var(--ease-default), transform var(--duration-slow) var(--ease-default)
Motion Patterns & Keyframes
Marquee Infinito (Efeito Text Scroll)
css

@keyframes scroll {
  0% {
    transform: translate(0);
  }
  100% {
    transform: translate(-100%);
  }
}
Bounce de Direção (Foco e Indicador Visual)
css

@keyframes bounce {
  0%, 100% {
    animation-timing-function: cubic-bezier(.8, 0, 1, 1);
    transform: translateY(-25%);
  }
  50% {
    animation-timing-function: cubic-bezier(0, 0, .2, 1);
    transform: none;
  }
}
Intro Loader (Efeito Staggered Elastic BounceInUp)
As letras d, o, t, e o ponto . entram de baixo para cima com tempos de atraso (delay) sequenciais, utilizando a curva elástica:

css

@keyframes bounceInUp {
  0% {
    transform: translateY(100%);
  }
  100% {
    transform: translateY(0);
  }
}
.dot-d   { animation: bounceInUp var(--duration-intro) var(--ease-elastic) 0.75s forwards; }
.dot-o   { animation: bounceInUp var(--duration-intro) var(--ease-elastic) 1.0s forwards; }
.dot-t   { animation: bounceInUp var(--duration-intro) var(--ease-elastic) 1.25s forwards; }
.dot-dot { animation: bounceInUp var(--duration-intro) var(--ease-elastic) 1.5s forwards; }
Reduced Motion (Acessibilidade)
Para garantir conformidade com as diretrizes de acessibilidade (WCAG), o sistema substitui as propriedades elásticas por fades discretos e remove animações contínuas quando há indicação de preferência por menor movimentação.

css

@media (prefers-reduced-motion: reduce) {
  *, :after, :before {
    animation-delay: 0s !important;
    animation-duration: 0s !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0s !important;
    scroll-behavior: auto !important;
    transform: none !important;
  }
  
  /* Mantém apenas transições de fade sutis, se necessário */
  .page-enter-active, .page-leave-active {
    transition: opacity 150ms linear !important;
  }
}
5. Color Tokens (Mapeamento Completo)
A paleta de cores é enxuta, com foco em uma identidade visual forte sustentada pelo contraste puro e uma cor de destaque enérgica.

Global Tokens: Colors
--color-black-900: #1F1E1C (Off-black/Carvão, suaviza o impacto de telas pretas puras em displays OLED/LED)
--color-white-50: #FFFAFA (Warm white/Neve, minimiza a fadiga ocular em telas brancas puras)
--color-gray-100: #EEEEEF (Soft gray, utilizado para divisórias discretas e botões secundários)
--color-blue-500: #0052CC (Cor marca/Azul Executivo, utilizado para pontos focais e hover)
--color-alpha-black-15: rgba(31, 30, 28, 0.15)
--color-alpha-blue-selection: rgba(0, 82, 204, 0.15)
Semantic Tokens: Colors (Light vs Dark Theme)
Semantic Context	Light Mode Value	Dark Mode Value
--color-bg-primary	var(--color-white-50)	var(--color-black-900)
--color-text-primary	var(--color-black-900)	var(--color-white-50)
--color-border-primary	var(--color-black-900)	var(--color-white-50)
--color-text-brand	var(--color-blue-500)	var(--color-blue-500)
--color-bg-brand	var(--color-blue-500)	var(--color-blue-500)
--color-bg-card	var(--color-gray-100)	rgba(255, 250, 250, 0.05)
--color-selection-bg	var(--color-blue-500)	var(--color-blue-500)
--color-selection-text	var(--color-white-50)	var(--color-white-50)
6. Representações em Código
CSS Variables Declarations
css

:root {
  /* Color - Global */
  --color-black-900: #1F1E1C;
  --color-white-50: #FFFAFA;
  --color-gray-100: #EEEEEF;
  --color-blue-500: #0052CC;
  --color-alpha-black-15: rgba(31, 30, 28, 0.15);
  /* Typography - Global Sizes */
  --font-size-2xs: 0.625rem;
  --font-size-xs: 0.75rem;
  --font-size-sm: 0.875rem;
  --font-size-base: 1rem;
  --font-size-lg: 1.25rem;
  --font-size-xl: 1.5rem;
  --font-size-2xl: 2rem;
  --font-size-3xl: 2.25rem;
  --font-size-4xl: 2.625rem;
  --font-size-5xl: 2.875rem;
  --font-size-6xl: 4rem;
  --font-size-7xl: 5.25rem;
  --font-size-8xl: 8.75rem;
  --font-size-9xl: 11.25rem;
  --font-size-clamp: clamp(2.25rem, 4.5vw, 5.25rem);
  /* Typography - Global Weights */
  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-bold: 700;
  --font-weight-extrabold: 800;
  /* Spacing - Global */
  --spacing-3xs: 0.125rem;
  --spacing-2xs: 0.25rem;
  --spacing-xs: 0.5rem;
  --spacing-sm: 0.75rem;
  --spacing-md: 1rem;
  --spacing-lg: 1.25rem;
  --spacing-xl: 1.5rem;
  --spacing-2xl: 2rem;
  --spacing-3xl: 3rem;
  --spacing-4xl: 4rem;
  --spacing-5xl: 5rem;
  --spacing-6xl: 6rem;
  --spacing-7xl: 8rem;
  --spacing-8xl: 11rem;
  /* Shape - Global */
  --radius-none: 0px;
  --radius-sm: 0.375rem;
  --radius-md: 0.75rem;
  --radius-lg: 1rem;
  --radius-pill: 9999px;
  /* Motion - Global */
  --duration-fast: 150ms;
  --duration-medium: 300ms;
  --duration-slow: 500ms;
  --duration-theme: 700ms;
  --duration-ambient: 1000ms;
  --duration-intro: 1500ms;
  --ease-default: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-elastic: cubic-bezier(0.68, -0.6, 0.32, 1.4);
  --ease-scroll: linear;
  /* Theme Semantic - Default (Light Mode) */
  --color-bg-primary: var(--color-white-50);
  --color-text-primary: var(--color-black-900);
  --color-border-primary: var(--color-black-900);
  --color-text-brand: var(--color-blue-500);
  --color-bg-brand: var(--color-blue-500);
  --color-bg-card: var(--color-gray-100);
  --color-selection-bg: var(--color-blue-500);
  --color-selection-text: var(--color-white-50);
}
/* Theme Semantic - Dark Mode override */
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg-primary: var(--color-black-900);
    --color-text-primary: var(--color-white-50);
    --color-border-primary: var(--color-white-50);
    --color-bg-card: rgba(255, 250, 250, 0.05);
  }
}
/* Explicit class-based overrides for theme swapping */
.theme-light {
  --color-bg-primary: var(--color-white-50);
  --color-text-primary: var(--color-black-900);
  --color-border-primary: var(--color-black-900);
  --color-bg-card: var(--color-gray-100);
}
.theme-dark {
  --color-bg-primary: var(--color-black-900);
  --color-text-primary: var(--color-white-50);
  --color-border-primary: var(--color-white-50);
  --color-bg-card: rgba(255, 250, 250, 0.05);
}
JSON Schema (Design Tokens Format style)
json

{
  "global": {
    "color": {
      "black": { "900": { "$value": "#1F1E1C", "$type": "color" } },
      "white": { "50": { "$value": "#FFFAFA", "$type": "color" } },
      "gray": { "100": { "$value": "#EEEEEF", "$type": "color" } },
      "blue": { "500": { "$value": "#0052CC", "$type": "color" } }
    },
    "font": {
      "family": {
        "primary": { "$value": "Goga, sans-serif", "$type": "fontFamily" }
      },
      "weight": {
        "regular": { "$value": "400", "$type": "fontWeight" },
        "medium": { "$value": "500", "$type": "fontWeight" },
        "bold": { "$value": "700", "$type": "fontWeight" },
        "extrabold": { "$value": "800", "$type": "fontWeight" }
      },
      "size": {
        "xs": { "$value": "0.75rem", "$type": "dimension" },
        "base": { "$value": "1rem", "$type": "dimension" },
        "lg": { "$value": "1.25rem", "$type": "dimension" },
        "xl": { "$value": "1.5rem", "$type": "dimension" },
        "2xl": { "$value": "2rem", "$type": "dimension" },
        "6xl": { "$value": "4rem", "$type": "dimension" },
        "8xl": { "$value": "8.75rem", "$type": "dimension" }
      }
    },
    "spacing": {
      "xs": { "$value": "0.5rem", "$type": "dimension" },
      "sm": { "$value": "0.75rem", "$type": "dimension" },
      "md": { "$value": "1rem", "$type": "dimension" },
      "lg": { "$value": "1.25rem", "$type": "dimension" },
      "xl": { "$value": "1.5rem", "$type": "dimension" },
      "3xl": { "$value": "3rem", "$type": "dimension" }
    },
    "radius": {
      "none": { "$value": "0px", "$type": "dimension" },
      "md": { "$value": "0.75rem", "$type": "dimension" },
      "pill": { "$value": "9999px", "$type": "dimension" }
    },
    "motion": {
      "duration": {
        "fast": { "$value": "150ms", "$type": "duration" },
        "medium": { "$value": "300ms", "$type": "duration" },
        "slow": { "$value": "500ms", "$type": "duration" },
        "theme": { "$value": "700ms", "$type": "duration" }
      },
      "easing": {
        "default": { "$value": "cubic-bezier(0.4, 0, 0.2, 1)", "$type": "cubicBezier" },
        "elastic": { "$value": "cubic-bezier(0.68, -0.6, 0.32, 1.4)", "$type": "cubicBezier" }
      }
    }
  },
  "semantic": {
    "color": {
      "background": {
        "primary": { "$value": "{global.color.white.50}", "$type": "color" }
      },
      "text": {
        "primary": { "$value": "{global.color.black.900}", "$type": "color" },
        "brand": { "$value": "{global.color.blue.500}", "$type": "color" }
      },
      "border": {
        "primary": { "$value": "{global.color.black.900}", "$type": "color" }
      }
    }
  }
}
