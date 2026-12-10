import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    host: true,
    port: 5173,
    proxy: {
      // Forward /api/* to the Spring Boot gateway during development
      '/api': { target: 'http://localhost:8080', changeOrigin: true },
    },
  },
});
