import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export interface ServerQuizKey {
  lessonId: string;
  questionKey: string;
  answerIndex?: number;
  acceptedAnswers?: string[];
  explanation: string;
}

const catalog = new Map<string, ServerQuizKey>();

function walkJson(dir: string, out: string[]): void {
  if (!fs.existsSync(dir)) return;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walkJson(full, out);
    else if (entry.name.endsWith('.json')) out.push(full);
  }
}

export function loadQuizCatalog(): number {
  catalog.clear();
  const here = path.dirname(fileURLToPath(import.meta.url));
  const contentDir = path.resolve(here, '../../../frontend/content');
  const files: string[] = [];
  walkJson(contentDir, files);

  for (const f of files) {
    try {
      const lesson = JSON.parse(fs.readFileSync(f, 'utf-8'));
      const lid = String(lesson.id);
      if (lesson.warmup) {
        catalog.set(`${lid}:warmup`, {
          lessonId: lid,
          questionKey: 'warmup',
          answerIndex: lesson.warmup.answerIndex,
          explanation: lesson.warmup.explanation || ''
        });
      }
      for (const ex of lesson.applyExercises ?? []) {
        catalog.set(`${lid}:${ex.id}`, {
          lessonId: lid,
          questionKey: ex.id,
          answerIndex: ex.answerIndex,
          acceptedAnswers: ex.acceptedAnswers,
          explanation: ex.explanation || ''
        });
      }
      (lesson.summary?.selfCheck ?? []).forEach((q: { answerIndex: number; explanation: string }, idx: number) => {
        catalog.set(`${lid}:sc-${idx}`, {
          lessonId: lid,
          questionKey: `sc-${idx}`,
          answerIndex: q.answerIndex,
          explanation: q.explanation || ''
        });
      });
    } catch {
      // Skip unreadable JSON
    }
  }
  return catalog.size;
}

export function gradeQuizSubmission(
  lessonId: string,
  answers: Array<{ questionKey: string; value: string | number }>
): { score: number; maxScore: number; details: Array<{ questionKey: string; correct: boolean; explanation: string }> } {
  let score = 0;
  const details: Array<{ questionKey: string; correct: boolean; explanation: string }> = [];

  for (const item of answers) {
    const key = catalog.get(`${lessonId}:${item.questionKey}`);
    if (!key) {
      details.push({ questionKey: item.questionKey, correct: false, explanation: 'Không tìm thấy câu hỏi.' });
      continue;
    }
    let correct = false;
    if (key.answerIndex !== undefined && typeof item.value === 'number') {
      correct = item.value === key.answerIndex;
    } else if (key.acceptedAnswers && typeof item.value === 'string') {
      const norm = (s: string) => s.trim().toLowerCase().replace(/\s+/g, ' ');
      correct = key.acceptedAnswers.map(norm).includes(norm(item.value));
    }
    if (correct) score += 1;
    details.push({ questionKey: item.questionKey, correct, explanation: key.explanation });
  }

  return { score, maxScore: answers.length, details };
}

