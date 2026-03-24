# Antigravity Coding Style Guide for Raj Trading Mini Project

As Antigravity, when you are working on this project, you must strictly adhere to the following coding style and architectural patterns established in the project.

## 1. Project Architecture & Setup
- **Core Stack:** Use Vanilla HTML5, Vanilla CSS3, and Vanilla JavaScript.
- **No Frameworks:** DO NOT use CSS frameworks (like Tailwind, Bootstrap) or JS frameworks (like React, Next.js, Vue) unless explicitly requested by the user.
- **File Structure:** Maintain the current flat file structure where `index.html`, `style.css`, and media assets reside in the same root directory. Only create subdirectories (e.g., `/assets`, `/js`) if explicitly asked to refactor.

## 2. HTML Guidelines (`index.html`)
- **Semantic HTML:** Always use proper HTML5 semantic tags (`<nav>`, `<header>`, `<main>`, `<section>`, `<footer>`).
- **Naming Conventions:** Strictly use **kebab-case** for classes (e.g., `hero-section`, `products-title`, `product-card`).
- **IDs for Navigation:** Use unique IDs for sections (bottom anchors) to support the smooth scrolling navigation menu (e.g., `id="raj-trading"`, `id="relief-products"`).
- **Icons:** Use FontAwesome standard tags (`<i class="fas fa-..."></i>`).

## 3. CSS Guidelines (`style.css`)
- **Theme & Aesthetics:** Maintain the premium dark-theme aesthetic. Use dark backgrounds (`#161922`, `#1c1f29`, `black`) and metallic gold accents (`#d4af37`).
- **Typography Output:** Heavily utilize the project's signature text-clipping gradient for important headings to create a metallic gold-and-white text effect:
  ```css
  background: linear-gradient(90deg, #ffffff, #d4af37, #ffffff);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  ```
- **Layouts:**
  - Use **Flexbox** (`display: flex`) for horizontal alignment, centering, and 2-column text/image layouts.
  - Use **CSS Grid** (`display: grid`) for uniformly spaced elements like product cards and footer columns.
- **Interactive Hover States:** Ensure interactive elements (cards, images, buttons) have smooth transitions (`transition: 0.3s ease` or `0.4s ease`). Common effects include scaling (`transform: scale(1.05)`), translating (`transform: translateY(-10px)`), and adding/enhancing `box-shadow` to simulate depth.

## 4. JavaScript Guidelines (Inline/Vanilla)
- **Placement:** Keep all custom DOM-manipulation script logic at the absolute bottom of the `<body>` tag to ensure DOM readiness before execution.
- **Modern Syntax:** Use modern ES6+ features (`const`, `let`, arrow functions `() =>`, template literals).
- **DOM Selection:** Rely exclusively on `document.querySelector` and `document.querySelectorAll`.
- **Scroll Animations:** Leverage the `IntersectionObserver` API to toggle animation classes (like `.reveal-active`) for performant scroll-based animations instead of standard scroll event listeners where possible.

## 5. Execution Rules
- **Responsive Design:** Ensure any new additions are mobile-responsive by utilizing fluid sizing (`vw`, `vh`, `%`) or adding appropriate standard `@media` queries.
- **Precision Modifications:** When making changes, modify the specific lines or blocks necessary instead of rewriting entire unassociated sections. Maintain the exact formatting and spacing style currently present in the files.
