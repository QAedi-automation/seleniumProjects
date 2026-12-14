# Selenium Hidden Elements Lab

A small local website for practicing Selenium WebDriver visibility and hidden-element scenarios. It requires no backend or build tools.

## Run locally

1. Download and extract the project folder.
2. Open `index.html` in Chrome or Firefox.
3. Start writing Selenium tests against the page.

For a local HTTP server (optional), run this command from the project directory:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.

## Files

- `index.html` — page structure and stable element IDs.
- `styles.css` — layout and visibility states.
- `script.js` — reveal button, form submission, delayed message, and dropdown interactions.

## Suggested test targets

| CSS selector | Initial state / behavior |
|---|---|
| `#visibleElement` | Visible |
| `#displayNoneElement` | `display: none` |
| `#visibilityHiddenElement` | `visibility: hidden` |
| `#opacityZeroElement` | `opacity: 0` |
| `#hiddenActionButton` | Hidden until Reveal button is clicked |
| `#hiddenUserId` | `type="hidden"`, value `USR-1024` |
| `#dynamicMessage` | Added after a 2-second delay |
| `#dropdownMenu` | Hidden until dropdown trigger is clicked |

## Important Selenium note

`find_element()` can locate elements that exist in the DOM even when they are hidden. `is_displayed()` should return `False` for the three CSS-hidden examples and the hidden input. A hidden input is not a normal visible control; read its value with `get_attribute("value")`.

The opacity-zero example is transparent but still occupies layout space. Do not assume that every invisible element behaves identically.
