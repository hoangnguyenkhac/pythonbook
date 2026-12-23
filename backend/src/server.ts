import 'dotenv/config';
import Fastify from 'fastify';
import cors from '@fastify/cors';
import cookie from '@fastify/cookie';
import { createStore } from './db/store.js';
import { hashPassword } from './services/authService.js';
import { loadQuizCatalog } from './services/quizCatalog.js';
import { registerAuthRoutes } from './routes/auth.js';
import { registerProgressRoutes } from './routes/progress.js';
import { registerQuizRoutes } from './routes/quiz.js';
import { registerCertificateRoutes } from './routes/certificates.js';
import { registerAdminRoutes } from './routes/admin.js';

const PORT = Number(process.env.PORT || 3001);
const FRONTEND_URL = process.env.FRONTEND_URL || 'http://127.0.0.1:4173';
const DEFAULT_ADMIN_USER = process.env.ADMIN_USERNAME || 'admin';
const DEFAULT_ADMIN_PASS = process.env.ADMIN_PASSWORD || 'admin123';

async function bootstrap() {
  const app = Fastify({ logger: false });

  await app.register(cors, {
    origin: (origin, cb) => {
      if (!origin) return cb(null, true);
      const allowed = [FRONTEND_URL, 'http://localhost:4173', 'http://localhost:5173', 'http://127.0.0.1:5173'];
      cb(null, allowed.includes(origin));
    },
    credentials: true
  });

  await app.register(cookie);

  const store = createStore();
  await store.init();

  // Seed default Admin account & initial sample class if none exist
  const existingAdmin = await store.findUserByUsername(DEFAULT_ADMIN_USER);
  if (!existingAdmin) {
    await store.createUser(DEFAULT_ADMIN_USER, 'Quản trị viên AI Robotic', hashPassword(DEFAULT_ADMIN_PASS), 'admin', null);
    console.log(`[Seed] Created default admin account: ${DEFAULT_ADMIN_USER}`);
  }
  const existingClasses = await store.listClasses();
  if (existingClasses.length === 0) {
    await store.createClass('PY6A-2026', 'Lớp Python THCS 6A', 'Khóa học lập trình Python nền tảng — Trung tâm AI Robotic');
    console.log('[Seed] Created initial sample class: PY6A-2026');
  }

  const qCount = loadQuizCatalog();
  console.log(`[Quiz] Loaded ${qCount} server-side quiz answer keys from content/`);

  app.get('/health', async () => ({ ok: true, service: 'python-book-backend', quizKeys: qCount }));

  registerAuthRoutes(app, store);
  registerProgressRoutes(app, store);
  registerQuizRoutes(app, store);
  registerCertificateRoutes(app, store);
  registerAdminRoutes(app, store);

  await app.listen({ port: PORT, host: '127.0.0.1' });
  console.log(`[Backend] Listening on http://127.0.0.1:${PORT} (CORS: ${FRONTEND_URL})`);
}

bootstrap().catch((err) => {
  console.error('Failed to start backend:', err);
  process.exit(1);
});
