import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        primary: {
          50: "#eef2ff",
          500: "#4f46e5",
          600: "#4338ca"
        },
        slate: {
          950: "#0f172a"
        }
      }
    }
  },
  plugins: []
};

export default config;
