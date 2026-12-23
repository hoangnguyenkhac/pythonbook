export type SceneType =
  | 'robotCards'
  | 'typewriter'
  | 'variableBoxes'
  | 'branchTrack'
  | 'numberLine'
  | 'arrayTape'
  | 'gridCubes'
  | 'cabinetMachine'
  | 'turtlePaper';

export interface SimStep {
  line?: number; // 1-based line number in synchronized code
  label: string;
  detail: string;
  state: Record<string, unknown>;
}

export interface SceneConfig {
  type: SceneType;
  variant: string;
  title: string;
  description: string;
  syncedCode?: string;
  customInput?: {
    label: string;
    placeholder: string;
    defaultValue: string;
    hint?: string;
  };
  params: Record<string, unknown>;
}

export interface GlossaryItem {
  term: string;
  vietnamese: string;
  note?: string;
}

export interface TheoryPage {
  heading: string;
  paragraphs: string[];
  syntax?: {
    title?: string;
    code: string;
    caption?: string;
  };
  remember?: string[];
  understand?: string[];
  commonMistakes?: {
    wrong: string;
    right: string;
    reason: string;
  }[];
  glossary?: GlossaryItem[];
}

export interface WarmupBlock {
  story: string;
  code?: string;
  question: string;
  options: string[];
  answerIndex: number;
  explanation: string;
}

export interface CodeExample {
  id: string;
  title: string;
  description: string;
  code: string;
  defaultInput?: string;
  virtualFiles?: Record<string, string>;
  useTurtle?: boolean;
  lineExplanations: {
    line: number;
    text: string;
  }[];
  sceneOverride?: Partial<SceneConfig>;
}

export interface ApplyExercise {
  id: string;
  type: 'mcq' | 'fill' | 'predict';
  prompt: string;
  code?: string;
  options?: string[];
  answerIndex?: number;
  acceptedAnswers?: string[];
  placeholder?: string;
  hints: string[];
  explanation: string;
}

export interface TestCase {
  input: string;
  expected: string;
  description?: string;
  checkMode?: 'trimmed' | 'exact' | 'nonempty' | 'contains' | 'file';
  expectedFile?: {
    name: string;
    content: string;
  };
}

export interface CodingExercise {
  id: string;
  level: 'luyen-tap' | 'sua-loi' | 'hoan-thien' | 'nang-cao' | 'du-an' | 'de-thi';
  title: string;
  prompt: string;
  starterCode: string;
  sampleInput?: string;
  virtualFiles?: Record<string, string>;
  useTurtle?: boolean;
  tests: TestCase[];
  hints: [string, string, string];
  solutionCode: string;
  solutionExplanation: string;
}

export interface SelfCheckQuestion {
  question: string;
  options: string[];
  answerIndex: number;
  explanation: string;
}

export interface SummaryBlock {
  keyCards: {
    title: string;
    content: string;
    code?: string;
  }[];
  selfCheck: SelfCheckQuestion[];
}

export interface AppendixSyntaxRow {
  category: string;
  syntax: string;
  meaning: string;
  example: string;
}

export interface AppendixErrorRow {
  errorType: string;
  vietnamese: string;
  cause: string;
  badCode: string;
  fixCode: string;
}

export interface AppendixData {
  kind: 'syntax' | 'errors' | 'glossary' | 'exams';
  syntaxRows?: AppendixSyntaxRow[];
  errorRows?: AppendixErrorRow[];
  glossaryRows?: GlossaryItem[];
}

export interface LessonData {
  id: string;
  chapterId: string;
  chapterTitle: string;
  order: number;
  kind: 'lesson' | 'project' | 'appendix';
  title: string;
  subtitle: string;
  estimatedMinutes: number;
  warmup?: WarmupBlock;
  theory: TheoryPage[];
  examples: CodeExample[];
  scene: SceneConfig;
  applyExercises: ApplyExercise[];
  codingExercises: CodingExercise[];
  summary?: SummaryBlock;
  appendixData?: AppendixData;
}

export interface ChapterGroup {
  chapterId: string;
  chapterTitle: string;
  lessons: LessonData[];
}

export type LessonTab = 'warmup' | 'theory' | 'examples' | 'games' | 'apply' | 'practice' | 'summary';

export interface ExerciseGradeRecord {
  passedCount: number;
  totalTests: number;
  score: number; // 0..100
  usedHint: boolean;
  gradedAt: string;
}

export interface WrongReviewItem {
  id: string;
  lessonId: string;
  prompt: string;
  options: string[];
  answerIndex: number;
  explanation: string;
  addedAt: string;
}

export interface LocalCertificate {
  code: string;
  displayName: string;
  chapterId: string;
  chapterTitle: string;
  issuedAt: string;
}

export interface LessonProgress {
  visited: boolean;
  warmupDone: boolean;
  applySolved: string[];
  codingSolved: string[];
  exerciseGrades?: Record<string, ExerciseGradeRecord>;
  gameBestPct?: number; // 0..100
  selfCheckBest: number; // number of correct out of total
  completed: boolean;
}

export interface UserSettings {
  mode2D: boolean;
  fontSize: 'sm' | 'md' | 'lg';
  soundEnabled: boolean;
}

export interface BookStorageState {
  version: number;
  lastLessonId: string;
  lastTab: LessonTab;
  bookmarks: string[];
  progress: Record<string, LessonProgress>;
  savedCode: Record<string, string>; // key: `${lessonId}:${exerciseId}`
  settings: UserSettings;
  // Gamification & Certificates (Section 6)
  xp: number;
  hearts: number; // 0..5
  streakDays: number;
  lastStudyDate: string | null;
  badges: string[];
  bossPassed: string[]; // chapterIds passed Boss (or placement test)
  wrongQueue: WrongReviewItem[];
  certificates: LocalCertificate[];
  guestDisplayName: string;
}

export interface TurtleCommand {
  op: 'move' | 'turn' | 'pen' | 'color' | 'width' | 'clear' | 'goto' | 'begin_fill' | 'end_fill' | 'fillcolor' | 'circle';
  x?: number;
  y?: number;
  angle?: number;
  down?: boolean;
  color?: string;
  width?: number;
  radius?: number;
  extent?: number;
}

export interface PythonRunResult {
  ok: boolean;
  stdout: string;
  stderr: string;
  errorType?: string;
  errorLine?: number;
  friendlyError?: string;
  timedOut?: boolean;
  durationMs: number;
  turtleCommands?: TurtleCommand[];
  virtualFiles?: Record<string, string>;
}

export interface TestCaseResult {
  index: number;
  description: string;
  input: string;
  expected: string;
  actual: string;
  passed: boolean;
  error?: string;
  timedOut?: boolean;
}

