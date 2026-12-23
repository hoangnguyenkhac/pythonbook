import type { FastifyInstance } from 'fastify';
import type { DataStore } from '../db/store.js';
import { getAuthUserId, updateStreakAndBadges } from '../services/authService.js';

export function registerProgressRoutes(app: FastifyInstance, store: DataStore): void {
  app.get('/me/progress', async (req, reply) => {
    const uid = getAuthUserId(req);
    if (!uid) return reply.code(401).send({ error: 'Chưa đăng nhập.' });
    const progress = await store.getProgress(uid);
    const certificates = await store.listUserCertificates(uid);
    const recentAttempts = await store.listAttempts(uid, 20);
    return reply.send({ progress, certificates, recentAttempts });
  });

  app.put<{
    Body: {
      xp?: number;
      hearts?: number;
      lessons?: Record<string, unknown>;
      bossPassed?: string[];
      wrongQueue?: Array<{ id: string; lessonId: string; prompt: string; addedAt: string }>;
    };
  }>('/me/progress', async (req, reply) => {
    const uid = getAuthUserId(req);
    if (!uid) return reply.code(401).send({ error: 'Chưa đăng nhập.' });
    const prog = await store.getProgress(uid);

    if (typeof req.body?.xp === 'number') prog.xp = Math.max(prog.xp, req.body.xp);
    if (typeof req.body?.hearts === 'number') prog.hearts = Math.max(0, Math.min(5, req.body.hearts));
    if (req.body?.lessons && typeof req.body.lessons === 'object') {
      prog.lessons = { ...prog.lessons, ...req.body.lessons };
    }
    if (Array.isArray(req.body?.bossPassed)) {
      prog.bossPassed = Array.from(new Set([...prog.bossPassed, ...req.body.bossPassed]));
    }
    if (Array.isArray(req.body?.wrongQueue)) {
      prog.wrongQueue = req.body.wrongQueue.slice(0, 50);
    }

    updateStreakAndBadges(prog);
    const saved = await store.saveProgress(prog);
    return reply.send({ progress: saved });
  });

  app.post<{
    Params: { id: string };
    Body: {
      kind?: string;
      score?: number;
      maxScore?: number;
      passed?: boolean;
      usedHint?: boolean;
      chapterBossId?: string;
    };
  }>('/lessons/:id/complete', async (req, reply) => {
    const uid = getAuthUserId(req);
    if (!uid) return reply.code(401).send({ error: 'Chưa đăng nhập.' });

    const lessonId = req.params.id;
    const kind = req.body?.kind || 'lesson';
    const score = Number(req.body?.score ?? 100);
    const maxScore = Math.max(1, Number(req.body?.maxScore ?? 100));
    const passed = Boolean(req.body?.passed ?? score / maxScore >= 0.7);
    const usedHint = Boolean(req.body?.usedHint);

    await store.addAttempt({ userId: uid, lessonId, kind, score, maxScore, passed, usedHint });

    const prog = await store.getProgress(uid);
    let xpEarned = 0;
    if (passed) {
      xpEarned = kind === 'boss' ? 80 : kind === 'code' ? 30 : 20;
      if (!usedHint) xpEarned += 10; // Bonus XP for no hints!
      prog.xp += xpEarned;
      if (req.body?.chapterBossId && !prog.bossPassed.includes(req.body.chapterBossId)) {
        prog.bossPassed.push(req.body.chapterBossId);
      }
    }
    updateStreakAndBadges(prog);
    const saved = await store.saveProgress(prog);
    return reply.send({ ok: true, xpEarned, progress: saved });
  });
}

