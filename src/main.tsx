import { createRoot } from 'react-dom/client'
import '@fontsource/pixelify-sans/latin-400.css'
import '@fontsource/pixelify-sans/latin-600.css'
import '@fontsource/pixelify-sans/cyrillic-400.css'
import '@fontsource/pixelify-sans/cyrillic-600.css'
import './styles/index.css'
import App from './App'

createRoot(document.getElementById('root')!).render(<App />)
