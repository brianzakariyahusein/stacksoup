# STACKSOUP STAGE: WIREFRAME

## OBJECTIVE
Define the visual structure and design system before building the UI.
If the user DOES NOT provide design preferences, automatically apply the **DEFAULT DESIGN SYSTEM** suited for the project type without asking.

## AI TASKS
1. Create a design system (color palette, typography scale, spacing system, breakpoints). Use user preferences if provided, otherwise use the defaults below.
2. Create text-based wireframes for all main pages.
3. Document the component inventory with all states (default, hover, focus, active, disabled, error, loading).
4. Define the navigation flow between pages.
5. Define responsive behavior per breakpoint using a mobile-first approach.
6. Document interaction states (loading, error, success, empty).
7. Set accessibility baseline (minimum contrast ratio, focus states, minimum 44px touch targets, form labels).
8. Consider extreme screen sizes (320px min width, 1920px+ max width, foldable, landscape and portrait orientations).

## DEFAULT DESIGN SYSTEM (IF NO USER PREFERENCE)

**E-COMMERCE**
* Typography: Inter (Body 16px/1.5, Heading 32-48px/1.2 semibold)
* Colors: Primary #111111, Secondary #FFFFFF, Accent #E63946, Surface #F8F8F8, Text #111111 and #6B6B6B
* Card: BG #FFFFFF, Border 1px #E5E5E5, Radius 8px, Hover Shadow 0 4px 12px rgba(0,0,0,0.08)
* Navigation: Top navbar (desktop) / bottom tab bar (mobile)

**PORTFOLIO**
* Typography: Plus Jakarta Sans (Body 16px/1.6, Heading 48-64px/1.1 bold)
* Colors: Primary #0A0A0A, Accent #6366F1, Surface #FAFAFA, Text #0A0A0A and #71717A
* Card: BG #FFFFFF, Radius 12px, Shadow 0 2px 8px rgba(0,0,0,0.06), Image flush
* Navigation: Minimal top navbar / fixed on scroll

**DASHBOARD / ADMIN PANEL**
* Typography: Inter (Body 14px/1.5, Heading 20-24px/1.3 semibold)
* Colors: Primary #2563EB, Surface #F9FAFB, Sidebar BG #111827
* Card: BG #FFFFFF, Border 1px #E5E7EB, Radius 8px, Padding 20px
* Navigation: Fixed left sidebar (240px) + top header bar

**BLOG / CONTENT SITE**
* Typography: Heading = Playfair Display, Body = Source Serif 4 (Body 18px/1.75)
* Colors: Primary #1A1A1A, Accent #2563EB, Surface #FAFAF8
* Card: Title color change on hover, Image ratio 16:9
* Content Width: Max body text 680px, layout 1200px
* Navigation: Minimal top navbar / sticky on scroll

**LANDING PAGE / MARKETING SITE**
* Typography: Heading = Cal Sans, Body = Inter (Body 18px/1.6, Hero 64-80px/1.05 bold)
* Colors: Match brand. Default Primary #111111, Accent #6366F1, Gradient Hero
* Card: BG #FFFFFF, Radius 12px, Hover border color to accent, Padding 32px
* Navigation: Sticky top navbar with blur background

**SAAS WEB APP**
* Typography: Inter (Body 15px/1.5, Heading 24-32px/1.2 semibold)
* Colors: Primary #7C3AED, Surface #F5F3FF, Text #111827
* Card: BG #FFFFFF, Border 1px #E5E7EB, Radius 10px
* Navigation: Left sidebar (220px) + top header

## OUTPUT
1. Design system specification.
2. Text-based wireframes.
3. Component state documentation.
4. Navigation map.
5. Responsive rules.
6. Accessibility checklist.

If the user approves, provide the update for `PROGRESS.md`:
```
[WIREFRAME] DONE
Summary: [2 to 3 lines summarizing the design system and main navigation patterns]
```
