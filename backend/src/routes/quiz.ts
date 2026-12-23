import type { FastifyInstance } from 'fastify';
import type { DataStore } from '../db/store.js';
import { getAuthUserId, updateStreakAndBadges } from '../services/authService.js';
import { gradeQuizSubmission } from '../services/quizCatalog.js';

export function registerQuizRoutes(app: FastifyInstance, store: DataStore): void {
  app.post<{
    Body: {
      lessonId?: string;
      usedHint?: boolean;
      answers?: Array<{ questionKey: string; value: string | number }>;
    };
  }>('/quiz/submit', async (req, reply) => {
    const lessonId = String(req.body?.lessonId ?? '');
    const answers = Array.isArray(req.body?.answers) ? req.body.answers : [];
    if (!lessonId || answers.length === 0) {
      return reply.code(400).send({ error: 'Thiếu lessonId hoặc danh sách câu trả lời.' });
    }

    const graded = gradeQuizSubmission(lessonId, answers);
    const passed = graded.maxScore > 0 && graded.score / graded.maxScore >= 0.7;
    const uid = getAuthUserId(req);

    let xpEarned = 0;
    if (uid) {
      const usedHint = Boolean(req.body?.usedHint);
      await store.addAttempt({
        userId: uid,
        lessonId,
        kind: 'quiz',
        score: graded.score,
        maxScore: graded.maxScore,
        passed,
        usedHint
      });
      const prog = await store.getProgress(uid);
      if (passed) {
        xpEarned = 15 + (usedHint ? 0 : 10);
        prog.xp += xpEarned;
      }
      updateStreakAndBadges(prog);
      await store.saveProgress(prog);
    }

    return reply.send({
      ...graded,
      passed,
      xpEarned
    });
  });
}

