/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        navy: '#031525',
        medblue: '#0077FF',
        cyan: '#00D9FF',
        mint: '#00E5B0',
        arctic: '#F5FAFF',
        lavender: '#A78BFA',
        dashbg: '#F4F8FC',
        dashtext: '#102A43',
        dashmuted: '#627D98',
        dashprimary: '#0066FF',
      },
      fontFamily: {
        heading: ['Manrope', 'Inter', 'Noto Sans Kannada', 'Noto Sans Devanagari', 'sans-serif'],
        body: ['Inter', 'Noto Sans Kannada', 'Noto Sans Devanagari', 'sans-serif'],
      },
    },
  },
  plugins: [],
};

