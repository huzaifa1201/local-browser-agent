/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        surface: "#FAF6EF",
        "surface-dim": "#F2EBE0",
        "surface-bright": "#FFFDF8",
        "surface-card": "#FFFFFF",
        "surface-low": "#F7F2E9",
        "surface-container": "#F0E9DC",
        "surface-high": "#E8E1D3",
        "on-surface": "#1A1A18",
        "on-surface-variant": "#605C55",
        "inverse-surface": "#121212",
        "inverse-on-surface": "#F4F0E9",
        primary: "#FF5C00",
        "primary-hover": "#E05200",
        "primary-light": "#FFE8DC",
        "primary-dark": "#370E00",
        secondary: "#FFB800",
        "secondary-light": "#FFF3D6",
        border: "#EAE4D9",
        "border-dark": "#DDD6C8",
      },
      fontFamily: {
        headline: ["'Space Grotesk'", "sans-serif"],
        body: ["'Hanken Grotesk'", "sans-serif"],
        mono: ["'JetBrains Mono'", "monospace"],
      },
      borderRadius: {
        pill: "9999px",
      },
      boxShadow: {
        subtle: "0 1px 3px rgba(18, 18, 18, 0.04)",
        card: "0 4px 12px rgba(18, 18, 18, 0.05)",
      }
    },
  },
  plugins: [],
}
