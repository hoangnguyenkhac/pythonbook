import type { ChapterGroup, LessonData } from '../types';

// Dynamically import every lesson JSON in /content/** so adding a new lesson
// never requires editing any UI code!
const lessonModules = import.meta.glob<LessonData>('../../content/**/*.json', {
  eager: true,
  import: 'default'
});

let cachedLessons: LessonData[] | null = null;
let cachedChapters: ChapterGroup[] | null = null;

export function getAllLessons(): LessonData[] {
  if (cachedLessons) return cachedLessons;
  const lessons = (Object.values(lessonModules) as unknown[]).filter(
    (item): item is LessonData =>
      Boolean(item && typeof item === 'object' && 'id' in item && 'title' in item)
  );
  lessons.sort((a, b) => a.order - b.order);
  cachedLessons = lessons;
  return lessons;
}

export function getChapters(): ChapterGroup[] {
  if (cachedChapters) return cachedChapters;
  const lessons = getAllLessons();
  const map = new Map<string, ChapterGroup>();
  for (const lesson of lessons) {
    let group = map.get(lesson.chapterId);
    if (!group) {
      group = {
        chapterId: lesson.chapterId,
        chapterTitle: lesson.chapterTitle,
        lessons: []
      };
      map.set(lesson.chapterId, group);
    }
    group.lessons.push(lesson);
  }
  cachedChapters = Array.from(map.values());
  return cachedChapters;
}

export function getLessonById(id: string): LessonData | undefined {
  return getAllLessons().find((l) => l.id === id);
}

export function getAdjacentLessons(id: string): { prev: LessonData | null; next: LessonData | null } {
  const all = getAllLessons();
  const idx = all.findIndex((l) => l.id === id);
  if (idx === -1) return { prev: null, next: null };
  return {
    prev: idx > 0 ? all[idx - 1] : null,
    next: idx < all.length - 1 ? all[idx + 1] : null
  };
}

export interface SearchHit {
  lesson: LessonData;
  matchedIn: string;
  snippet: string;
}

export function searchLessons(query: string): SearchHit[] {
  const q = query.trim().toLowerCase();
  if (!q) return [];
  const hits: SearchHit[] = [];

  for (const lesson of getAllLessons()) {
    if (
      lesson.title.toLowerCase().includes(q) ||
      lesson.subtitle.toLowerCase().includes(q) ||
      lesson.id.toLowerCase().includes(q)
    ) {
      hits.push({
        lesson,
        matchedIn: 'Tiêu đề bài học',
        snippet: lesson.subtitle
      });
      continue;
    }

    let found = false;
    for (const page of lesson.theory) {
      const joined = [
        page.heading,
        ...page.paragraphs,
        ...(page.remember ?? []),
        ...(page.understand ?? []),
        page.syntax?.code ?? '',
        ...(page.glossary?.map((g) => `${g.term} ${g.vietnamese}`) ?? [])
      ].join(' ');
      const idx = joined.toLowerCase().indexOf(q);
      if (idx !== -1) {
        const start = Math.max(0, idx - 30);
        const end = Math.min(joined.length, idx + 85);
        hits.push({
          lesson,
          matchedIn: page.heading,
          snippet: (start > 0 ? '…' : '') + joined.slice(start, end) + (end < joined.length ? '…' : '')
        });
        found = true;
        break;
      }
    }
    if (found) continue;

    for (const ex of lesson.codingExercises) {
      if (ex.title.toLowerCase().includes(q) || ex.prompt.toLowerCase().includes(q)) {
        hits.push({
          lesson,
          matchedIn: `Bài tập: ${ex.title}`,
          snippet: ex.prompt.slice(0, 100)
        });
        found = true;
        break;
      }
    }
    if (found) continue;

    if (lesson.appendixData) {
      const raw = JSON.stringify(lesson.appendixData).toLowerCase();
      if (raw.includes(q)) {
        hits.push({
          lesson,
          matchedIn: 'Phụ lục',
          snippet: lesson.subtitle
        });
      }
    }
  }
  return hits.slice(0, 20);
}
