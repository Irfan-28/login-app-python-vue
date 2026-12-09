import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    // Let the ngrok tunnel reach the dev server (Vite blocks unknown Host headers).
    allowedHosts: ['gradation-earpiece-tadpole.ngrok-free.dev'],
  },
})
