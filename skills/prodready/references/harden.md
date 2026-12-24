# harden: edge cases

Real users type long names, lose signal, click twice and use other languages.
Test each case below and fix what breaks.

## Test cases

| Case | How to test | Expected |
|---|---|---|
| Long text | Names, titles and messages of 100+ characters with no spaces | Wraps or truncates with a tooltip; nothing overflows its box |
| Emoji and symbols | Emoji, accents, `&<>"'` in every text field | Saved and shown exactly; nothing breaks escaping |
| Right-to-left | Arabic or Hebrew text, `dir="rtl"` on the page | Layout mirrors; logical CSS (`margin-inline-start`, `inset-inline-end`) instead of left and right; arrow icons flip |
| CJK | Chinese, Japanese, Korean text | Line breaks and fonts work; nothing clips |
| Numbers, dates, money | Several locales and time zones | Formatted with `Intl`; stored as UTC; money as integer minor units, not floats |
| Offline | Turn off the network mid-action | A clear message and retry; no endless spinner; unsaved input kept |
| Slow network | Throttle to slow 3G | Loading states show; double-submits are blocked |
| Double submit | Click submit 10 times fast | One record created (disabled button plus a server-side idempotency key) |
| Large data | 1,000+ rows or items | Paginated or virtualised; the page stays responsive |
| Empty data | Brand-new account with nothing in it | Empty states with a next action |
| API errors | Force 400, 401, 403, 404, 409, 429 and 500 responses | Each shows a useful message; 401 sends the user to log in and back |
| Session expiry | Let the session lapse mid-form | User re-authenticates without losing the form |
| Concurrent edits | Edit the same record in two tabs | Last write doesn't silently win: conflict detected or merged |
| Interrupted gestures | Release a drag outside the element; switch tabs mid-drag | No stuck state |

## Error messages

Say what happened and what to do next, in plain words: "We couldn't save your
changes. Check your connection and try again." Never show stack traces, error
codes alone, or internal names.
