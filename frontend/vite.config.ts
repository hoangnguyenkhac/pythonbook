import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  build: {
    target: 'es2022',
    outDir: 'dist',
    rollupOptions: {
      output: {
        manualChunks: {
          three: ['three'],
          codemirror: [
            'codemirror',
            '@codemirror/lang-python',
            '@codemirror/view',
            '@codemirror/state',
            '@codemirror/language',
            '@codemirror/commands',
            '@codemirror/autocomplete',
            '@codemirror/theme-one-dark'
          ]
        }
      }
    }
  },
  worker: {
    format: 'es'
  }
});

