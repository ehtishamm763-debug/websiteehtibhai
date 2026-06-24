---
name: Lumina Nexus
colors:
  surface: '#131314'
  surface-dim: '#131314'
  surface-bright: '#3a393a'
  surface-container-lowest: '#0e0e0f'
  surface-container-low: '#1c1b1c'
  surface-container: '#201f20'
  surface-container-high: '#2a2a2b'
  surface-container-highest: '#353436'
  on-surface: '#e5e2e3'
  on-surface-variant: '#cbc3d7'
  inverse-surface: '#e5e2e3'
  inverse-on-surface: '#313031'
  outline: '#958ea0'
  outline-variant: '#494454'
  surface-tint: '#d0bcff'
  primary: '#d0bcff'
  on-primary: '#3c0091'
  primary-container: '#a078ff'
  on-primary-container: '#340080'
  inverse-primary: '#6d3bd7'
  secondary: '#4cd7f6'
  on-secondary: '#003640'
  secondary-container: '#03b5d3'
  on-secondary-container: '#00424e'
  tertiary: '#ffafd3'
  on-tertiary: '#620040'
  tertiary-container: '#e364a7'
  on-tertiary-container: '#560038'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#e9ddff'
  primary-fixed-dim: '#d0bcff'
  on-primary-fixed: '#23005c'
  on-primary-fixed-variant: '#5516be'
  secondary-fixed: '#acedff'
  secondary-fixed-dim: '#4cd7f6'
  on-secondary-fixed: '#001f26'
  on-secondary-fixed-variant: '#004e5c'
  tertiary-fixed: '#ffd8e7'
  tertiary-fixed-dim: '#ffafd3'
  on-tertiary-fixed: '#3d0026'
  on-tertiary-fixed-variant: '#85145a'
  background: '#131314'
  on-background: '#e5e2e3'
  surface-variant: '#353436'
typography:
  display-lg:
    fontFamily: Sora
    fontSize: 72px
    fontWeight: '700'
    lineHeight: 80px
    letterSpacing: -0.04em
  display-sm:
    fontFamily: Sora
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.03em
  headline-lg:
    fontFamily: Sora
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Sora
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 48px
  xl: 80px
  container-max: 1280px
  gutter: 24px
---

## Brand & Style

The design system is engineered to project a sense of high-velocity innovation and technical mastery. It targets enterprise leaders and tech-forward founders who seek to automate complex workflows through AI. The aesthetic sits at the intersection of **Minimalism** and **Glassmorphism**, leveraging a "dark-ops" atmosphere that feels both exclusive and hyper-efficient.

The emotional response is one of absolute precision. We use high-end visual metaphors—frosted surfaces, light-leak gradients, and razor-thin lines—to evoke a "Command Center" experience. This isn't just a tool; it's an advanced intelligence layer.

**Key Design Principles:**
- **Reductionist Clarity:** Every pixel must earn its place. Use whitespace as a structural element to separate complex data streams.
- **Atmospheric Depth:** Depth is created through light, not shadow. Surfaces glow from within or reflect ambient "Cyber Cyan" light.
- **Kinetic Energy:** Use the "Electric Violet" accent to draw the eye to primary actions and system-critical status updates.

## Colors

The palette is anchored in a deep charcoal void, allowing the vibrant AI-inspired accents to pop with high luminosity.

- **Primary (Electric Violet):** Used for primary CTAs, active states, and signifying AI "intelligence" moments.
- **Secondary (Cyber Cyan):** Used for data visualization, success states, and secondary accents.
- **Surface Strategy:** Backgrounds utilize `#0A0A0B`. Elevated containers use a slightly lighter `#161618` with a subtle 1px border.
- **Gradients:** Use a linear gradient (135deg) from Electric Violet to Cyber Cyan for high-impact display elements and hero buttons.

## Typography

This system employs a dual-typeface strategy to balance technical precision with modern startup aesthetics.

- **Sora (Headlines):** Its geometric structure and wide stance give headings a futuristic, authoritative presence. Use for all titles and large display copy.
- **Inter (UI & Body):** The industry standard for readability. Used for all functional UI elements, long-form text, and labels to ensure maximum clarity in dense AI-generated data views.
- **Hierarchy:** Maintain high contrast between headlines and body text. Use `label-sm` in all-caps for categories or metadata to provide a technical, "coded" feel.

## Layout & Spacing

The layout philosophy follows a **Fluid Grid** with rigid horizontal alignment. We utilize a 12-column system for desktop to organize complex dashboard components.

- **Whitespace:** Emphasize "macro-spacing" between sections (using `xl`) to maintain a premium, uncluttered feel. 
- **Grid:** On desktop, use a 1280px max-width container. 
- **Mobile Adaptivity:** Breakpoints at 768px (Tablet) and 480px (Mobile). On mobile, stack all columns and reduce global margins to `sm` (16px) to maximize screen real estate for AI output.
- **Rhythm:** All spacing must be a multiple of 4px to maintain mathematical harmony.

## Elevation & Depth

In this dark-mode system, elevation is conveyed through **Glassmorphism** and **Inner Luminescence** rather than traditional drop shadows.

- **Tiers of Surface:**
    - **Level 0 (Base):** `#0A0A0B` - The canvas.
    - **Level 1 (Card/Nav):** Glass effect. `background: rgba(22, 22, 24, 0.7)`, `backdrop-filter: blur(12px)`.
    - **Level 2 (Popovers/Modals):** `background: rgba(30, 30, 32, 0.9)`, `backdrop-filter: blur(20px)`.
- **Outlines:** Use 1px solid borders with `rgba(255, 255, 255, 0.08)`. For active states, transition the border color to `Electric Violet`.
- **Glows:** High-priority elements (like active AI nodes) should feature a subtle outer glow: `box-shadow: 0 0 20px rgba(139, 92, 246, 0.15)`.

## Shapes

The shape language is "Sophisticated-Geometric." We avoid fully circular "pill" shapes for buttons to maintain a more professional, enterprise-SaaS feel, opting instead for a balanced 8px (`rounded-md`) radius.

- **Standard Elements:** 8px radius (Buttons, Input fields).
- **Cards & Containers:** 16px radius (`rounded-lg`) to provide a softer frame for technical content.
- **Status Indicators:** Fully rounded (pill) for small chips only.

## Components

### Navigation
A top-fixed bar with a 12px backdrop blur and a thin bottom border (`rgba(255, 255, 255, 0.05)`). Links use `label-md` with a hover transition to `Cyber Cyan`.

### Buttons
- **Primary:** Gradient background (Violet to Cyan). On hover, add a `0 0 15px` glow in the primary color.
- **Secondary:** Transparent background with a 1px white-alpha border. On hover, the background fills to `rgba(255, 255, 255, 0.05)`.
- **Ghost:** Minimal text-only buttons for utility actions.

### Cards
Cards use the Glassmorphism style. Headers within cards should be separated by a thin horizontal line. Ensure a `md` (24px) internal padding.

### Input Fields
Darker than the surface (`#050505`) with a 1px border. Focus state: border turns to `Electric Violet` with a subtle inner glow.

### AI Process Indicators (Special Component)
Thin, animated progress bars using the primary-to-secondary gradient. Use "pulsing" iconography to indicate active AI computation.

### Icons
Use 24px line icons with a "thin" or "light" weight. Icons representing AI or Automation should incorporate a dual-tone effect using both primary and secondary accent colors.