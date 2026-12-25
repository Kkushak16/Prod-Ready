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

- **Loading:** a skeleton shaped like the content, not a blank page. Show real
  progress for uploads and anything over about 10 seconds.
- **Empty:** what this is, and the next action (create, import, clear filters).
- **Error:** what happened, what to do, and a Retry button that repeats only
  the failed action and keeps the user's input.
- **Success:** confirmation for actions that aren't otherwise visible.

Optimistic updates suit quick, reversible actions (like, toggle, reorder). Roll
back and explain on failure. Don't use them for payments or deletes.

## Feedback

| Item | Check |
|---|---|
| Instant feedback | Every click or tap changes something within 100 ms: a pressed state, a spinner in the button, or the optimistic result. Buttons are disabled while their action runs |
| Toasts | Success, error, warning and info look different (icon and colour, not colour alone); live region (`role="status"`, `role="alert"` for errors); dismissible; errors stay until dismissed; never the only place an error appears |
| Form validation | A specific message next to each invalid field ("Enter a date after today", not "Invalid"); linked with `aria-describedby` and `aria-invalid`; first checked on blur or submit, then live as the user corrects it (never while they first type); server errors mapped to their fields; focus moves to the first invalid field; typed input is kept |
| Undo | Deletes, archives, moves and bulk actions show a toast with Undo for 5-10 seconds, backed by a soft delete on the server. Confirm dialogs only for actions that truly can't be undone |

## Navigation

- Back returns to the same scroll position, filters, tab and page of results.
  Use the router's scroll restoration, keep filters in the URL, and cache list
  data so the page has its height before scrolling. A new page starts at the top
  with focus moved to its heading.

## Layout and responsive

- No layout shift: reserve space for images, embeds, ads and late content.
- Test at 360, 768 and 1280 px widths. No horizontal scroll, no clipped text.
- Fixed widths become `max-width`; tables scroll inside their own container.

## Theming

- Colours, type, spacing, shadows and radii come from one file of tokens or CSS
  variables, not literals repeated across files. Name them by role
  (`--color-danger`), not by value (`--red-500`).
- Outdoors and on dim screens, 4.5:1 is the floor. Aim for 7:1 on body text and
  main actions if the app is used outside.
- Dark mode: follows `prefers-color-scheme`, with a toggle saved per user. Set
  the theme before first paint so the wrong theme never flashes. Every text and
  icon keeps its contrast in both themes; check charts and images too.
- Consistency: one type scale, one spacing scale, one button component with the
  same variants (primary, secondary, danger) and states (hover, focus,
  disabled, loading) everywhere. The same interaction works the same way on
  every page. List the one-off styles you find and fold them into the tokens.

## Page transitions

150-300 ms, using the View Transitions API or the framework's router. They must
respect reduced motion and never block input.
