import crypto from 'node:crypto';
import type { FastifyInstance, FastifyReply, FastifyRequest } from 'fastify';
import type { DataStore, UserRecord } from '../db/store.js';
import { getAuthUserId, hashPassword } from '../services/authService.js';

async function requireAdmin(
  req: FastifyRequest,
  reply: FastifyReply,
  store: DataStore
): Promise<UserRecord | null> {
  const uid = getAuthUserId(req);
  if (!uid) {
    reply.code(401).send({ error: 'Vui lòng đăng nhập bằng tài khoản Quản trị viên.' });
    return null;
  }
  const user = await store.findUserById(uid);
  if (!user || user.role !== 'admin') {
    reply.code(403).send({ error: 'Bạn không có quyền Quản trị viên (Admin).' });
    return null;
  }
  return user;
}

function generateClassCode(prefix = 'AIR'): string {
  const rnd = crypto.randomBytes(2).toString('hex').toUpperCase();
  return `${prefix}-${rnd}`;
}

export function registerAdminRoutes(app: FastifyInstance, store: DataStore): void {
  // Overview: classes + students with progress stats
  app.get('/admin/overview', async (req, reply) => {
    if (!(await requireAdmin(req, reply, store))) return;

    const classes = await store.listClasses();
    const students = await store.listUsers('student');
    const classMap = new Map(classes.map((c) => [c.id, c]));

    const studentRows = await Promise.all(
      students.map(async (s) => {
        const prog = await store.getProgress(s.id);
        const certs = await store.listUserCertificates(s.id);
        const cls = s.classId ? classMap.get(s.classId) : null;
        const lessonVals = Object.values(prog.lessons ?? {}) as Array<{ completed?: boolean; codingSolved?: string[] }>;
        const completedLessons = lessonVals.filter((l) => l?.completed).length;
        const solvedCodeCount = lessonVals.reduce((acc, l) => acc + (Array.isArray(l?.codingSolved) ? l.codingSolved.length : 0), 0);
        return {
          id: s.id,
          username: s.username,
          displayName: s.displayName,
          classId: s.classId,
          classCode: cls?.code ?? null,
          className: cls?.name ?? null,
          xp: prog.xp,
          streakDays: prog.streakDays,
          completedLessons,
          solvedCodeCount,
          bossPassedCount: prog.bossPassed.length,
          certificatesCount: certs.length,
          createdAt: s.createdAt
        };
      })
    );

    const classRows = classes.map((c) => ({
      ...c,
      studentCount: students.filter((s) => s.classId === c.id).length
    }));

    return reply.send({ classes: classRows, students: studentRows });
  });

  // Create class (generates unique class code if not supplied)
  app.post<{ Body: { name?: string; code?: string; description?: string } }>(
    '/admin/classes',
    async (req, reply) => {
      if (!(await requireAdmin(req, reply, store))) return;
      const name = String(req.body?.name ?? '').trim();
      const description = String(req.body?.description ?? '').trim();
      if (!name) return reply.code(400).send({ error: 'Vui lòng nhập tên lớp học.' });

      let code = String(req.body?.code ?? '').trim().toUpperCase().replace(/[^A-Z0-9-]/g, '');
      if (!code) {
        code = generateClassCode('PY');
        while (await store.findClassByCode(code)) {
          code = generateClassCode('PY');
        }
      } else if (await store.findClassByCode(code)) {
        return reply.code(409).send({ error: `Mã lớp "${code}" đã tồn tại.` });
      }

      const cls = await store.createClass(code, name, description);
      return reply.code(201).send({ classRoom: cls });
    }
  );

  // Delete class
  app.delete<{ Params: { id: string } }>('/admin/classes/:id', async (req, reply) => {
    if (!(await requireAdmin(req, reply, store))) return;
    const ok = await store.deleteClass(Number(req.params.id));
    if (!ok) return reply.code(404).send({ error: 'Không tìm thấy lớp học.' });
    return reply.send({ ok: true });
  });

  // Admin creates a new student and optionally assigns them to a class immediately
  app.post<{ Body: { username?: string; displayName?: string; password?: string; classId?: number | null } }>(
    '/admin/students',
    async (req, reply) => {
      if (!(await requireAdmin(req, reply, store))) return;
      const username = String(req.body?.username ?? '').trim().toLowerCase();
      const displayName = String(req.body?.displayName ?? '').trim() || username;
      const password = String(req.body?.password ?? '123456');
      const classId = req.body?.classId ? Number(req.body.classId) : null;

      if (!/^[a-z0-9_.-]{3,32}$/.test(username)) {
        return reply.code(400).send({ error: 'Tên tài khoản gồm 3–32 ký tự chữ thường, số hoặc gạch dưới.' });
      }
      if (password.length < 4) {
        return reply.code(400).send({ error: 'Mật khẩu cần ít nhất 4 ký tự.' });
      }
      if (await store.findUserByUsername(username)) {
        return reply.code(409).send({ error: `Tài khoản "${username}" đã tồn tại.` });
      }
      if (classId && !(await store.findClassById(classId))) {
        return reply.code(400).send({ error: 'Lớp học không tồn tại.' });
      }

      const student = await store.createUser(username, displayName, hashPassword(password), 'student', classId);
      const cls = classId ? await store.findClassById(classId) : null;
      return reply.code(201).send({
        student: {
          id: student.id,
          username: student.username,
          displayName: student.displayName,
          classId: student.classId,
          classCode: cls?.code ?? null,
          className: cls?.name ?? null
        }
      });
    }
  );

  // Assign / move student into a class (or remove from class with null)
  app.patch<{ Params: { id: string }; Body: { classId?: number | null } }>(
    '/admin/students/:id/class',
    async (req, reply) => {
      if (!(await requireAdmin(req, reply, store))) return;
      const studentId = Number(req.params.id);
      const student = await store.findUserById(studentId);
      if (!student || student.role !== 'student') {
        return reply.code(404).send({ error: 'Không tìm thấy học sinh.' });
      }
      const classId = req.body?.classId ? Number(req.body.classId) : null;
      if (classId && !(await store.findClassById(classId))) {
        return reply.code(400).send({ error: 'Lớp học không tồn tại.' });
      }
      const updated = await store.updateUserClass(studentId, classId);
      const cls = classId ? await store.findClassById(classId) : null;
      return reply.send({
        student: {
          id: updated!.id,
          username: updated!.username,
          displayName: updated!.displayName,
          classId: updated!.classId,
          classCode: cls?.code ?? null,
          className: cls?.name ?? null
        }
      });
    }
  );

  // Reset student password
  app.patch<{ Params: { id: string }; Body: { password?: string } }>(
    '/admin/students/:id/password',
    async (req, reply) => {
      if (!(await requireAdmin(req, reply, store))) return;
      const password = String(req.body?.password ?? '');
      if (password.length < 4) return reply.code(400).send({ error: 'Mật khẩu mới cần ít nhất 4 ký tự.' });
      const student = await store.findUserById(Number(req.params.id));
      if (!student || student.role !== 'student') {
        return reply.code(404).send({ error: 'Không tìm thấy học sinh.' });
      }
      await store.updateUserPassword(student.id, hashPassword(password));
      return reply.send({ ok: true });
    }
  );

  // Delete student
  app.delete<{ Params: { id: string } }>('/admin/students/:id', async (req, reply) => {
    if (!(await requireAdmin(req, reply, store))) return;
    const student = await store.findUserById(Number(req.params.id));
    if (!student || student.role !== 'student') {
      return reply.code(404).send({ error: 'Không tìm thấy học sinh.' });
    }
    await store.deleteUser(student.id);
    return reply.send({ ok: true });
  });
}

