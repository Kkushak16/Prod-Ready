# ux: usability and accessibility

Make the existing design work for everyone, on every screen. Keep its look:
this is not a restyle. Only change visual design where a check fails.

## Accessibility (WCAG 2.2 AA)

| Item | Check |
|---|---|
| Contrast | Text 4.5:1, large text (24 px, or 19 px bold) 3:1, icons and borders that carry meaning 3:1 |
| Keyboard | Every action works with Tab, Enter, Space, Escape and arrows; no traps; logical order |
| Focus | Visible focus on every interactive element; never `outline: none` without a replacement |
| Semantics | One `h1`, headings in order, landmarks (`header`, `nav`, `main`, `footer`), real `<button>` and `<a>` elements |
| Forms | Every input has a label; errors are linked with `aria-describedby` and announced; required fields are marked |
| Images | Meaningful images have alt text; decorative ones `alt=""` |
| Dynamic content | Toasts and async results use a live region; dialogs trap and return focus |
| Touch targets | At least 24 x 24 px (WCAG 2.5.8), 44 px recommended for main actions |
| Motion | `prefers-reduced-motion` swaps movement for a fade or instant change. Don't kill all transitions, or users lose feedback. Nothing flashes more than 3 times a second |
| Zoom | Usable at 200 % zoom and with larger browser text |

Run axe (browser extension or `@axe-core/cli`) and Lighthouse accessibility,
then check by keyboard. Automated tools catch about a third of issues.

## States

Every view that loads data needs four states:

- **Loading:** a skeleton shaped like the content, not a blank page.
- **Empty:** what this is, and the next action (create, import, clear filters).
- **Error:** what happened, what to do, and a retry.
- **Success:** confirmation for actions that aren't otherwise visible.

Optimistic updates suit quick, reversible actions (like, toggle, reorder). Roll
back and explain on failure. Don't use them for payments or deletes.

## Layout and responsive

- No layout shift: reserve space for images, embeds, ads and late content.
- Test at 360, 768 and 1280 px widths. No horizontal scroll, no clipped text.
- Fixed widths become `max-width`; tables scroll inside their own container.

## Theming

- Colours, spacing and radii come from tokens or CSS variables, not literals
  repeated across files.
- If dark mode exists, every text and icon keeps its contrast in both themes.

## Page transitions

150-300 ms, using the View Transitions API or the framework's router. They must
respect reduced motion and never block input.
