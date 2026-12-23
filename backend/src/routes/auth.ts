import type { FastifyInstance } from 'fastify';
import type { DataStore, UserRecord } from '../db/store.js';
import {
  clearSessionCookie,
  getAuthUserId,
  hashPassword,
  setSessionCookie,
  verifyPassword
} from '../services/authService.js';

async function serializeUser(store: DataStore, user: UserRecord) {
  const cls = user.classId ? await store.findClassById(user.classId) : null;
  return {
    id: user.id,
    username: user.username,
    displayName: user.displayName,
    role: user.role,
    classId: user.classId,
    classCode: cls?.code ?? null,
    className: cls?.name ?? null
  };
}

export function registerAuthRoutes(app: FastifyInstance, store: DataStore): void {
  // Student self-registration (always role='student', optional classCode)
  app.post<{ Body: { username?: string; password?: string; displayName?: string; classCode?: string } }>(
    '/auth/register',
    async (req, reply) => {
      const username = String(req.body?.username ?? '').trim().toLowerCase();
      const password = String(req.body?.password ?? '');
      const displayName = String(req.body?.displayName ?? '').trim() || username;
      const classCode = String(req.body?.classCode ?? '').trim().toUpperCase();

      if (!/^[a-z0-9_.-]{3,32}$/.test(username)) {
        return reply.code(400).send({
          error: 'Tên tài khoản gồm 3–32 ký tự chữ thường, số hoặc dấu gạch dưới (_).'
        });
      }
      if (password.length < 4) {
        return reply.code(400).send({ error: 'Mật khẩu cần ít nhất 4 ký tự.' });
      }

      const exists = await store.findUserByUsername(username);
      if (exists) {
        return reply.code(409).send({ error: 'Tên tài khoản này đã tồn tại. Hãy chọn tên khác!' });
      }

      let classId: number | null = null;
      if (classCode) {
        const cls = await store.findClassByCode(classCode);
        if (!cls) {
          return reply.code(400).send({ error: `Không tìm thấy mã lớp "${classCode}". Hãy kiểm tra lại với giáo viên!` });
        }
        classId = cls.id;
      }

      const user = await store.createUser(username, displayName, hashPassword(password), 'student', classId);
      setSessionCookie(reply, user.id);
      return reply.code(201).send({ user: await serializeUser(store, user) });
    }
  );

  app.post<{ Body: { username?: string; password?: string } }>('/auth/login', async (req, reply) => {
    const username = String(req.body?.username ?? '').trim().toLowerCase();
    const password = String(req.body?.password ?? '');

    const user = await store.findUserByUsername(username);
    if (!user || !verifyPassword(password, user.passwordHash)) {
      return reply.code(401).send({ error: 'Sai tên tài khoản hoặc mật khẩu.' });
    }

    setSessionCookie(reply, user.id);
    return reply.send({ user: await serializeUser(store, user) });
  });

  app.post('/auth/logout', async (_req, reply) => {
    clearSessionCookie(reply);
    return reply.send({ ok: true });
  });

  app.get('/auth/me', async (req, reply) => {
    const uid = getAuthUserId(req);
    if (!uid) return reply.send({ user: null });
    const user = await store.findUserById(uid);
    if (!user) return reply.send({ user: null });
    return reply.send({ user: await serializeUser(store, user) });
  });
}
