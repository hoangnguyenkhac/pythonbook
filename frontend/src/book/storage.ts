import type { BookStorageState, LessonData, LessonProgress, UserSettings, WrongReviewItem } from '../types';

const STORAGE_KEY = 'python_book_3d_thcs_v2';

export interface BadgeDef {
  id: string;
  icon: string;
  name: string;
  desc: string;
}

export const BADGE_CATALOG: BadgeDef[] = [
  { id: 'khoi-hanh', icon: '🚀', name: 'Khởi hành', desc: 'Đạt 50 XP đầu tiên' },
  { id: 'chuoi-3-ngay', icon: '🔥', name: 'Chăm chỉ 3 ngày', desc: 'Học 3 ngày liên tiếp' },
  { id: 'cham-code-chuan', icon: '💻', name: 'Lập trình viên nhí', desc: 'Chấm đạt 100 điểm bài code đầu tiên trên sách' },
  { id: 'bac-thay-vong-lap', icon: '🌀', name: 'Bậc thầy vòng lặp', desc: 'Vượt Trùm cuối Chương 3' },
  { id: 'tho-san-loi', icon: '🐞', name: 'Thợ săn lỗi', desc: 'Vượt Trùm cuối Chương 7 hoặc thắng trò Thợ săn lỗi' },
  { id: 'chien-binh-thuat-toan', icon: '⚡', name: 'Chiến binh thuật toán', desc: 'Vượt Trùm cuối Chương 8' },
  { id: 'tot-nghiep-toan-khoa', icon: '🎓', name: 'Tốt nghiệp toàn khóa', desc: 'Chinh phục đủ 10 chương Python THCS' }
];

function detectPrefer2D(): boolean {
  if (typeof window === 'undefined') return false;
  const smallScreen = window.innerWidth < 768;
  const lowCores = typeof navigator.hardwareConcurrency === 'number' && navigator.hardwareConcurrency <= 2;
  return smallScreen || lowCores;
}

export function createDefaultState(): BookStorageState {
  return {
    version: 2,
    lastLessonId: '0.1',
    lastTab: 'warmup',
    bookmarks: [],
    progress: {},
    savedCode: {},
    settings: {
      mode2D: detectPrefer2D(),
      fontSize: 'md',
      soundEnabled: true
    },
    xp: 0,
    hearts: 5,
    streakDays: 0,
    lastStudyDate: null,
    badges: [],
    bossPassed: [],
    wrongQueue: [],
    certificates: [],
    guestDisplayName: 'Học sinh THCS'
  };
}

export function loadBookState(): BookStorageState {
  const fallback = createDefaultState();
  try {
    const raw = localStorage.getItem(STORAGE_KEY) ?? localStorage.getItem('python_book_3d_thcs_v1');
    if (!raw) return fallback;
    const parsed = JSON.parse(raw) as Partial<BookStorageState>;
    return {
      version: 2,
      lastLessonId: typeof parsed.lastLessonId === 'string' ? parsed.lastLessonId : fallback.lastLessonId,
      lastTab: parsed.lastTab ?? fallback.lastTab,
      bookmarks: Array.isArray(parsed.bookmarks) ? parsed.bookmarks : [],
      progress: parsed.progress && typeof parsed.progress === 'object' ? parsed.progress : {},
      savedCode: parsed.savedCode && typeof parsed.savedCode === 'object' ? parsed.savedCode : {},
      settings: {
        mode2D: parsed.settings?.mode2D ?? fallback.settings.mode2D,
        fontSize: parsed.settings?.fontSize ?? fallback.settings.fontSize,
        soundEnabled: parsed.settings?.soundEnabled ?? fallback.settings.soundEnabled
      },
      xp: typeof parsed.xp === 'number' ? parsed.xp : 0,
      hearts: typeof parsed.hearts === 'number' ? Math.max(0, Math.min(5, parsed.hearts)) : 5,
      streakDays: typeof parsed.streakDays === 'number' ? parsed.streakDays : 0,
      lastStudyDate: typeof parsed.lastStudyDate === 'string' ? parsed.lastStudyDate : null,
      badges: Array.isArray(parsed.badges) ? parsed.badges : [],
      bossPassed: Array.isArray(parsed.bossPassed) ? parsed.bossPassed : [],
      wrongQueue: Array.isArray(parsed.wrongQueue) ? parsed.wrongQueue : [],
      certificates: Array.isArray(parsed.certificates) ? parsed.certificates : [],
      guestDisplayName: typeof parsed.guestDisplayName === 'string' ? parsed.guestDisplayName : fallback.guestDisplayName
    };
  } catch {
    return fallback;
  }
}

export function saveBookState(state: BookStorageState): void {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch {
    // Ignore storage quota errors
  }
}

export function getLessonProgress(state: BookStorageState, lessonId: string): LessonProgress {
  return (
    state.progress[lessonId] ?? {
      visited: false,
      warmupDone: false,
      applySolved: [],
      codingSolved: [],
      exerciseGrades: {},
      gameBestPct: 0,
      selfCheckBest: 0,
      completed: false
    }
  );
}

export function awardXPAndTouchStreak(state: BookStorageState, xpDelta: number, extraBadge?: string): string[] {
  const newBadges: string[] = [];
  if (xpDelta > 0) state.xp += xpDelta;

  const today = new Date().toISOString().slice(0, 10);
  if (!state.lastStudyDate) {
    state.streakDays = 1;
    state.lastStudyDate = today;
  } else if (state.lastStudyDate !== today) {
    const prev = new Date(state.lastStudyDate);
    const now = new Date(today);
    const diff = Math.round((now.getTime() - prev.getTime()) / (1000 * 60 * 60 * 24));
    state.streakDays = diff === 1 ? state.streakDays + 1 : 1;
    state.lastStudyDate = today;
  }

  const grant = (id: string) => {
    if (!state.badges.includes(id)) {
      state.badges.push(id);
      newBadges.push(id);
    }
  };

  if (state.xp >= 50) grant('khoi-hanh');
  if (state.streakDays >= 3) grant('chuoi-3-ngay');
  if (extraBadge) grant(extraBadge);
  if (state.bossPassed.includes('chuong-03')) grant('bac-thay-vong-lap');
  if (state.bossPassed.includes('chuong-07')) grant('tho-san-loi');
  if (state.bossPassed.includes('chuong-08')) grant('chien-binh-thuat-toan');
  if (state.bossPassed.length >= 10) grant('tot-nghiep-toan-khoa');

  saveBookState(state);
  return newBadges;
}

export function enqueueWrongQuestion(state: BookStorageState, item: Omit<WrongReviewItem, 'addedAt'>): void {
  if (state.wrongQueue.some((w) => w.id === item.id)) return;
  state.wrongQueue.push({ ...item, addedAt: new Date().toISOString() });
  if (state.wrongQueue.length > 40) state.wrongQueue.shift();
  saveBookState(state);
}

export function removeWrongQuestion(state: BookStorageState, id: string): void {
  state.wrongQueue = state.wrongQueue.filter((w) => w.id !== id);
  saveBookState(state);
}

export function computeLessonStars(lesson: LessonData, prog?: LessonProgress): number {
  if (!prog) return 0;
  if (lesson.kind === 'appendix') {
    if (lesson.codingExercises.length > 0) {
      const ratio = prog.codingSolved.length / lesson.codingExercises.length;
      if (ratio >= 0.8) return 3;
      if (ratio >= 0.4) return 2;
      if (prog.codingSolved.length > 0 || prog.visited) return 1;
      return 0;
    }
    return prog.visited ? 1 : 0;
  }

  let stars = 0;
  const applyTotal = lesson.applyExercises.length;
  const codingTotal = lesson.codingExercises.length;
  const ltTotal = lesson.codingExercises.filter(
    (e) => e.level === 'luyen-tap' || e.level === 'du-an' || e.level === 'sua-loi' || e.level === 'hoan-thien'
  ).length;

  // Star 1: Warmup / Apply / Game >= 70%
  if (
    (prog.gameBestPct ?? 0) >= 70 ||
    (applyTotal > 0 && prog.applySolved.length >= Math.ceil(applyTotal / 2)) ||
    (applyTotal === 0 && (prog.warmupDone || prog.visited))
  ) {
    stars += 1;
  }

  // Star 2: At least 1 LT/debug/complete/project exercise passed
  const ltSolved = lesson.codingExercises.filter(
    (e) =>
      (e.level === 'luyen-tap' || e.level === 'du-an' || e.level === 'sua-loi' || e.level === 'hoan-thien') &&
      prog.codingSolved.includes(e.id)
  ).length;
  if ((ltTotal > 0 && ltSolved >= 1) || (ltTotal === 0 && prog.selfCheckBest >= 3)) {
    stars += 1;
  }

  // Star 3: Strong mastery (all LT + NC or selfCheck >= 4 and game >= 80%)
  const ncSolved = lesson.codingExercises.filter(
    (e) => e.level === 'nang-cao' && prog.codingSolved.includes(e.id)
  ).length;
  if (
    (ncSolved >= 1 && prog.codingSolved.length >= Math.ceil(codingTotal * 0.6)) ||
    (codingTotal > 0 && prog.codingSolved.length === codingTotal) ||
    prog.selfCheckBest >= 4
  ) {
    stars += 1;
  }

  return Math.min(3, stars);
}

export function isLessonNodePassed(lesson: LessonData, prog?: LessonProgress): boolean {
  if (!prog) return false;
  if (prog.completed) return true;
  if (lesson.kind === 'appendix') return prog.visited;
  const hasCode = lesson.codingExercises.length > 0;
  const codePass = !hasCode || prog.codingSolved.length >= 1;
  const quizPass = (prog.gameBestPct ?? 0) >= 70 || prog.selfCheckBest >= 4 || prog.applySolved.length >= 2;
  return codePass && quizPass;
}

export function exportProgressJSON(state: BookStorageState): string {
  return JSON.stringify(
    {
      exportedAt: new Date().toISOString(),
      app: 'Sách Python — Trung tâm AI Robotic',
      data: state
    },
    null,
    2
  );
}

export function importProgressJSON(raw: string): BookStorageState | null {
  try {
    const parsed = JSON.parse(raw);
    const data = parsed?.data ?? parsed;
    if (!data || typeof data !== 'object' || typeof data.lastLessonId !== 'string') {
      return null;
    }
    const base = createDefaultState();
    return {
      ...base,
      lastLessonId: data.lastLessonId,
      lastTab: data.lastTab ?? 'warmup',
      bookmarks: Array.isArray(data.bookmarks) ? data.bookmarks : [],
      progress: data.progress && typeof data.progress === 'object' ? data.progress : {},
      savedCode: data.savedCode && typeof data.savedCode === 'object' ? data.savedCode : {},
      settings: {
        mode2D: data.settings?.mode2D ?? base.settings.mode2D,
        fontSize: (data.settings?.fontSize as UserSettings['fontSize']) ?? 'md',
        soundEnabled: data.settings?.soundEnabled ?? true
      },
      xp: typeof data.xp === 'number' ? data.xp : 0,
      hearts: typeof data.hearts === 'number' ? data.hearts : 5,
      streakDays: typeof data.streakDays === 'number' ? data.streakDays : 0,
      lastStudyDate: data.lastStudyDate ?? null,
      badges: Array.isArray(data.badges) ? data.badges : [],
      bossPassed: Array.isArray(data.bossPassed) ? data.bossPassed : [],
      wrongQueue: Array.isArray(data.wrongQueue) ? data.wrongQueue : [],
      certificates: Array.isArray(data.certificates) ? data.certificates : [],
      guestDisplayName: typeof data.guestDisplayName === 'string' ? data.guestDisplayName : base.guestDisplayName
    };
  } catch {
    return null;
  }
}
