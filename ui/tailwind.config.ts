import type { Config } from 'tailwindcss';

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        // Kief Studio brand
        brand: {
          magenta: '#BD00E2',
          'magenta-light': '#D64AF0',
          'magenta-dark': '#9800B8',
          orange: '#FF6B35',
          green: '#23AE4B',
          'green-light': '#4AC76A',
          yellow: '#EDC903',
        },
        // Dark theme backgrounds
        bg: {
          DEFAULT: '#0a0a0a',
          paper: '#111111',
          elevated: '#161616',
          hover: '#1a1a1a',
        },
        // Text colors
        text: {
          primary: '#F8FAFC',
          secondary: '#A1A1AA',
          muted: '#52525B',
        },
      },
      fontFamily: {
        sans: ['Poppins', 'Segoe UI', 'Roboto', 'sans-serif'],
        mono: ['Fira Code', 'Consolas', 'Monaco', 'monospace'],
      },
      borderRadius: {
        DEFAULT: '8px',
        sm: '4px',
        md: '8px',
        lg: '12px',
      },
      backgroundImage: {
        'gradient-brand': 'linear-gradient(135deg, #BD00E2 0%, #FF6B35 100%)',
        'gradient-green': 'linear-gradient(135deg, #23AE4B 0%, #4AC76A 100%)',
      },
    },
  },
  plugins: [],
};

export default config;
