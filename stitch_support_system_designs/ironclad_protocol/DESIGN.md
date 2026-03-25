# Design System Specification: The Executive Command Layer

## 1. Overview & Creative North Star: "The Digital Architect"
This design system moves away from the cluttered, "dashboard-fatigue" common in enterprise support and toward **The Digital Architect**. The North Star for this system is the balance of high-density information with an editorial, high-end aesthetic. We achieve this through "Atmospheric Clarity"—using light, space, and tonal shifts rather than rigid lines to guide the eye. 

The system breaks the "standard SaaS template" by utilizing intentional asymmetry in sidebar layouts, overlapping surface elements that imply depth, and a high-contrast typography scale that prioritizes rapid scanning. We are not just building a support tool; we are building a mission-control interface that feels calm under pressure.

---

## 2. Colors & Surface Philosophy
The palette is rooted in a deep, authoritative navy and a series of sophisticated cool greys. 

### The "No-Line" Rule
**Strict Mandate:** Designers are prohibited from using 1px solid borders to section off content. Sectioning must be achieved through background color shifts.
*   **Example:** A `surface-container-low` (#f0f4f7) side-panel sitting against a `background` (#f7f9fb) main stage.

### Surface Hierarchy & Nesting
Treat the UI as a series of stacked, premium materials. Use the surface tiers to create "nested" importance:
1.  **Base Layer:** `surface` (#f7f9fb) – The desk on which everything sits.
2.  **Sectional Layer:** `surface-container-low` (#f0f4f7) – Used for large navigation or secondary utility areas.
3.  **Action Layer:** `surface-container-lowest` (#ffffff) – Used for the primary work cards to make them "pop" against the grey base.
4.  **Elevated Layer:** `surface-container-high` (#e1e9ee) – Reserved for temporary flyouts or active state backgrounds.

### Glass & Gradient Rules
To prevent the UI from feeling "flat" or "cheap," apply these signature touches:
*   **The Command Gradient:** Primary actions (`primary` #4f6073) should utilize a subtle linear gradient toward `primary-dim` (#435467) at a 135-degree angle. This adds a "weighted" feel to buttons.
*   **Frosted Glass:** Floating modals or dropdowns must use `surface-container-lowest` at 80% opacity with a `backdrop-blur` of 12px.

---

## 3. Typography: The Editorial Scale
We pair the structural precision of **Inter** for data with the sophisticated, wide-set nature of **Manrope** for headers.

*   **Display & Headlines (Manrope):** Use these to establish authority. `display-md` (2.75rem) should be used for high-level metrics, while `headline-sm` (1.5rem) defines major module titles.
*   **Body & Labels (Inter):** All "work" happens here. Use `body-md` (0.875rem) for ticket descriptions and `label-sm` (0.6875rem) in All-Caps with 0.05em tracking for metadata headers (e.g., "TIMESTAMP").
*   **Hierarchy via Contrast:** Never use bold for everything. Use `on-surface-variant` (#566166) for secondary labels to create a clear "read-order" against the primary text.

---

## 4. Elevation & Depth
In this system, depth is a functional tool, not a decoration.

### The Layering Principle
Avoid "shadow-overload." Create lift by placing a `surface-container-lowest` (#ffffff) card inside a `surface-container-low` (#f0f4f7) area. The contrast in hex value provides all the separation needed for the human eye.

### Ambient Shadows
Where floating elements (like a "New Ticket" FAB) require a shadow, use a **Tinted Ambient Shadow**:
*   **Shadow Color:** Hex `#2a3439` at 6% opacity.
*   **Blur/Spread:** 24px Blur, 4px Y-offset. This mimics a soft light source rather than a harsh digital drop.

### The "Ghost Border"
If a container holds high-contrast imagery or white-on-white content, use a "Ghost Border": `outline-variant` (#a9b4b9) at **15% opacity**. It should be felt, not seen.

---

## 5. Components & Interaction Patterns

### Buttons (The "Weighted" Action)
*   **Primary:** `primary` gradient background, `on-primary` text. Roundedness: `md` (0.375rem).
*   **Secondary:** `surface-container-highest` background. No border.
*   **Tertiary:** No background. Text color `primary`. Use for low-emphasis actions like "Cancel."

### Cards & Lists (The "Breathable" Grid)
*   **No Dividers:** Prohibit the use of horizontal lines between list items. Use the **Spacing Scale `3` (1rem)** to create clear air between items.
*   **Interactive State:** On hover, a card should shift from `surface-container-lowest` to `surface-bright` with a 2px Y-axis lift.

### Input Fields
*   **Style:** Minimalist. `surface-container-low` background with a bottom-only `outline` (#717c82) at 20% opacity. On focus, the bottom line transitions to `primary` (#4f6073) at 100% opacity.

### Support Specific Components: "The Urgency Badge"
*   **Status Chips:** Use semantic containers (`error_container`, `primary_container`) with a 0.5rem padding and `full` (9999px) roundedness. 
*   **Priority Pulse:** For "Critical" tickets, use a small 8px circle of `error` (#9f403d) with a CSS scale-animation to draw the eye without using intrusive pop-ups.

---

## 6. Do’s and Don’ts

### Do:
*   **Use Asymmetric Margins:** Give the sidebar a `24` (8.5rem) left-margin but keep the main content at `8` (2.75rem) to create a high-end editorial feel.
*   **Embrace Whitespace:** If a screen feels "empty," leave it. Whitespace is a tool for focus in high-pressure support environments.
*   **Use Tonal Shifts:** Distinguish the "Global Nav" from the "Workspace" by shifting the background color by exactly one tier in the Surface Hierarchy.

### Don't:
*   **Don't use 100% Black:** Always use `on-surface` (#2a3439) for text to maintain a premium, softened look.
*   **Don't use Hard Corners:** Avoid `none` or `sm` roundedness for primary containers. Use `lg` (0.5rem) for a more approachable, modern feel.
*   **Don't use Borders for Separation:** If you feel the need to add a border, increase the padding or shift the background color instead.