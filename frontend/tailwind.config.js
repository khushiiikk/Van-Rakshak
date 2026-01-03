/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                forest: {
                    900: '#1B2D24', // Deep Forest Green
                    800: '#2D4439', // Medium Forest Green
                    700: '#3D5A4C',
                    accent: '#A67C5D', // Earthy Brown
                    cream: '#E5E0D8', // Background
                }
            }
        },
    },
    plugins: [],
}
