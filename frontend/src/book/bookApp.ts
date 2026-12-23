import type { BookStorageState, ChapterGroup, LessonData, LessonTab, LocalCertificate } from '../types';
import { getAdjacentLessons, getAllLessons, getChapters, getLessonById, searchLessons } from './contentLoader';
import {
  awardXPAndTouchStreak,
  BADGE_CATALOG,
  computeLessonStars,
  exportProgressJSON,
  getLessonProgress,
  importProgressJSON,
  isLessonNodePassed,
  loadBookState,
  saveBookState
} from './storage';
import { playPageFlip, playSuccessChime, setSoundEnabled } from './sound';
import { SimulationHost } from '../scenes/simulationHost';
import { CodeNotebookOverlay } from '../runner/codeNotebook';
import { InlineBookPractice } from '../runner/inlinePractice';
import { renderApplyExercises, renderSelfCheckQuiz, renderWarmupWidget } from '../quiz/quizWidgets';
import { renderMiniGamesTab, type MiniGameKind } from '../games/gameEngine';
import { BossChallengeModal } from '../games/bossChallenge';
import { downloadCertificatePNG, drawCertificateCanvas, printCertificatePDF } from '../games/certificate';
import { bookApi, type AuthUser } from '../api/client';

function escapeHtml(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

const ICONS = {
  menu: `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>`,
  book: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>`,
  map: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21"/><line x1="9" y1="3" x2="9" y2="18"/><line x1="15" y1="6" x2="15" y2="21"/></svg>`,
  award: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg>`,
  search: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>`,
  user: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>`,
  sliders: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="1" y1="14" x2="7" y2="14"/><line x1="9" y1="8" x2="15" y2="8"/><line x1="17" y1="16" x2="23" y2="16"/></svg>`,
  code: `<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>`,
  cube: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>`
};

const CHAPTER_THEMES: Record<string, { color: string; bg: string; icon: string }> = {
  'chuong-00': { color: '#0072ce', bg: '#f0f7ff', icon: '🧭' },
  'chuong-01': { color: '#0284c7', bg: '#f0f9ff', icon: '📦' },
  'chuong-02': { color: '#d97706', bg: '#fffbeb', icon: '🚦' },
  'chuong-03': { color: '#6d28d9', bg: '#f5f3ff', icon: '🌀' },
  'chuong-04': { color: '#be123c', bg: '#fff1f2', icon: '🔤' },
  'chuong-05': { color: '#0f766e', bg: '#f0fdfa', icon: '🗄️' },
  'chuong-06': { color: '#15803d', bg: '#f0fdf4', icon: '⚙️' },
  'chuong-07': { color: '#c2410c', bg: '#fff7ed', icon: '🐞' },
  'chuong-08': { color: '#3730a3', bg: '#eef2ff', icon: '⚡' },
  'chuong-09': { color: '#047857', bg: '#ecfdf5', icon: '🏆' },
  'phu-luc': { color: '#475569', bg: '#f8fafc', icon: '📑' }
};

export interface BookAppOptions {
  user: AuthUser;
  onLogout: () => void;
  onBackToAdmin?: () => void;
}

export class PythonBookApp {
  private root: HTMLElement;
  private state: BookStorageState;
  private currentLesson: LessonData;
  private currentTab: LessonTab;
  // Ưu tiên học sinh mới vào: hiển thị Tiến trình học (path) trước, chọn bài rồi mới vào học trực tiếp!
  private activeView: 'path' | 'book' = 'path';
  private simModalOpen = false;
  private simHost!: SimulationHost;
  private notebook!: CodeNotebookOverlay;
  private inlinePractice = new InlineBookPractice();
  private bossModal!: BossChallengeModal;
  private currentUser: AuthUser;
  private onLogout: () => void;
  private onBackToAdmin?: () => void;
  private pendingPracticeOpts: { initialFilter?: string; initialExerciseId?: string } | null = null;
  private pendingGameMode: MiniGameKind | 'mix' | undefined = undefined;

  constructor(root: HTMLElement, options: BookAppOptions) {
    this.root = root;
    this.currentUser = options.user;
    this.onLogout = options.onLogout;
    this.onBackToAdmin = options.onBackToAdmin;
    this.state = loadBookState();
    setSoundEnabled(this.state.settings.soundEnabled);

    const all = getAllLessons();
    this.currentLesson = getLessonById(this.state.lastLessonId) ?? all[0];
    this.currentTab = this.normalizeTab(this.currentLesson, this.state.lastTab);

    this.mountShell();
    this.applySettingsClasses();
    // Khởi đầu ở màn Tiến trình học để học sinh nắm rõ tiến độ trước khi bấm vào bài học!
    this.setView('path');
    void this.syncInitialSession();
  }

  private async syncInitialSession(): Promise<void> {
    const res = await bookApi.fetchProgress();
    if (res.ok && res.data) {
      const sp = res.data.progress;
      this.state.xp = Math.max(this.state.xp, sp.xp);
      this.state.streakDays = Math.max(this.state.streakDays, sp.streakDays);
      this.state.hearts = sp.hearts;
      this.state.badges = Array.from(new Set([...this.state.badges, ...sp.badges]));
      this.state.bossPassed = Array.from(new Set([...this.state.bossPassed, ...sp.bossPassed]));
      for (const c of res.data.certificates) {
        if (!this.state.certificates.some((x) => x.code === c.code)) {
          this.state.certificates.push({
            code: c.code,
            displayName: c.displayName,
            chapterId: c.chapterId,
            chapterTitle: c.chapterTitle,
            issuedAt: c.issuedAt
          });
        }
      }
      saveBookState(this.state);
    }
    this.updateGamificationHud();
    this.updateSyncBadge();
    if (this.activeView === 'path') this.renderLearningPath();
  }

  private updateSyncBadge(): void {
    const el = this.root.querySelector<HTMLElement>('#footer-sync-status');
    if (!el) return;
    const roleLabel =
      this.currentUser.role === 'admin'
        ? 'Quản trị viên'
        : this.currentUser.classCode
          ? `Lớp ${this.currentUser.classCode}`
          : 'Học sinh';
    el.textContent = `● ${this.currentUser.displayName} (${roleLabel})`;
    el.className = 'sync-badge is-online';
  }

  private async pushProgressToBackend(): Promise<void> {
    await bookApi.syncProgress({
      xp: this.state.xp,
      hearts: this.state.hearts,
      lessons: this.state.progress as Record<string, unknown>,
      bossPassed: this.state.bossPassed,
      wrongQueue: this.state.wrongQueue.map((w) => ({
        id: w.id,
        lessonId: w.lessonId,
        prompt: w.prompt,
        addedAt: w.addedAt
      }))
    });
  }

  private normalizeTab(lesson: LessonData, tab: LessonTab): LessonTab {
    if (tab === 'examples') tab = 'theory';
    if (tab === 'apply') tab = 'games';
    const valid = this.getAvailableTabs(lesson).map((t) => t.id);
    return valid.includes(tab) ? tab : valid[0];
  }

  private getAvailableTabs(
    lesson: LessonData
  ): Array<{ id: LessonTab; stepNum: string; label: string; done?: boolean; meta?: string }> {
    const prog = getLessonProgress(this.state, lesson.id);
    if (lesson.kind === 'appendix') {
      if (lesson.appendixData?.kind === 'exams') {
        return [
          { id: 'theory', stepNum: '1', label: 'Hướng dẫn' },
          { id: 'practice', stepNum: '2', label: '10 Đề & Chấm', meta: `${prog.codingSolved.length}/10` }
        ];
      }
      return [{ id: 'theory', stepNum: '1', label: 'Bảng tra cứu' }];
    }
    if (lesson.kind === 'project') {
      return [
        { id: 'theory', stepNum: '1', label: 'Đề bài & Mẫu', done: prog.visited },
        {
          id: 'practice',
          stepNum: '2',
          label: 'Viết code & Chấm',
          done: prog.codingSolved.length >= 1,
          meta: `${prog.codingSolved.length}/${lesson.codingExercises.length}`
        }
      ];
    }

    const tabs: Array<{ id: LessonTab; stepNum: string; label: string; done?: boolean; meta?: string }> = [];
    let n = 1;
    if (lesson.warmup) {
      tabs.push({ id: 'warmup', stepNum: String(n++), label: 'Khởi động', done: prog.warmupDone });
    }
    tabs.push({ id: 'theory', stepNum: String(n++), label: 'Bài học & Ví dụ', done: prog.visited && prog.warmupDone });
    tabs.push({
      id: 'games',
      stepNum: String(n++),
      label: 'Trò chơi & Áp dụng',
      done: (prog.gameBestPct ?? 0) >= 70 || prog.applySolved.length >= 2,
      meta: prog.gameBestPct ? `${prog.gameBestPct}%` : undefined
    });
    if (lesson.codingExercises.length > 0) {
      tabs.push({
        id: 'practice',
        stepNum: String(n++),
        label: 'Luyện code & Chấm',
        done: prog.codingSolved.length >= 1,
        meta: `${prog.codingSolved.length}/${lesson.codingExercises.length}`
      });
    }
    if (lesson.summary) {
      tabs.push({
        id: 'summary',
        stepNum: String(n++),
        label: 'Tổng kết',
        done: prog.selfCheckBest >= 4 || prog.completed,
        meta: prog.selfCheckBest > 0 ? `${prog.selfCheckBest}/${lesson.summary.selfCheck.length}` : undefined
      });
    }
    return tabs;
  }

  private mountShell(): void {
    this.root.innerHTML = `
      <div class="desk-stage">
        <header class="top-bar">
          <div class="top-left">
            <button type="button" class="icon-nav-btn toc-trigger" id="btn-toc" title="Mở mục lục sách">
              ${ICONS.menu}
              <span class="hide-xs">Mục lục</span>
            </button>
            <div class="brand-lockup" id="brand-home" title="Sách Python — Trung tâm AI Robotic">
              <div class="brand-logo-badge">
                <img src="./logo-ai-robotic.png" alt="Logo AI Robotic" class="brand-logo-img" />
              </div>
              <div class="brand-text">
                <div class="brand-title">Sách Python</div>
                <div class="brand-org">Trung tâm AI Robotic</div>
              </div>
            </div>
            ${
              this.onBackToAdmin
                ? `<button type="button" class="icon-nav-btn admin-back-btn" id="btn-back-admin" title="Quay về Bảng Quản trị">← Quản trị</button>`
                : ''
            }
          </div>

          <nav class="top-nav-seg" aria-label="Điều hướng chính">
            <button type="button" class="seg-btn is-active" id="nav-path">
              ${ICONS.map} <span>Tiến trình học</span>
            </button>
            <button type="button" class="seg-btn" id="nav-book">
              ${ICONS.book} <span>Đang học</span>
            </button>
            <button type="button" class="seg-btn" id="nav-certs">
              ${ICONS.award} <span>Chứng nhận</span>
            </button>
          </nav>

          <div class="top-right">
            <div class="hud-capsule" aria-label="Điểm thưởng học tập">
              <span class="hud-item xp" id="hud-xp" title="Tổng điểm XP">⚡ 0</span>
              <span class="hud-sep"></span>
              <span class="hud-item streak" id="hud-streak" title="Chuỗi ngày học liên tiếp">🔥 0</span>
              <span class="hud-sep"></span>
              <button type="button" class="hud-item hearts" id="hud-hearts" title="Tim chơi trò chơi — Bấm để ôn câu sai hồi tim">❤️ 5</button>
            </div>

            <button type="button" class="icon-nav-btn" id="btn-search" title="Tìm kiếm bài học, cú pháp (Ctrl+K)">
              ${ICONS.search}
            </button>

            <button type="button" class="icon-nav-btn account-btn" id="btn-auth" title="Hồ sơ học sinh">
              ${ICONS.user}
              <span class="hide-md" id="auth-label">Tài khoản</span>
            </button>

            <div class="popover-anchor">
              <button type="button" class="icon-nav-btn" id="btn-utilities" title="Tiện ích & Cài đặt" aria-expanded="false">
                ${ICONS.sliders}
              </button>
              <div class="utilities-popover hidden" id="utilities-popover" role="menu">
                <div class="pop-section">
                  <div class="pop-label">Cỡ chữ đọc sách</div>
                  <div class="pop-seg-row">
                    <button type="button" class="pop-choice font-btn" data-fs="sm">Nhỏ A-</button>
                    <button type="button" class="pop-choice font-btn" data-fs="md">Vừa A</button>
                    <button type="button" class="pop-choice font-btn" data-fs="lg">Lớn A+</button>
                  </div>
                </div>
                <div class="pop-divider"></div>
                <button type="button" class="pop-action" id="btn-sound">
                  <span>Âm thanh hiệu ứng</span>
                  <strong id="sound-state-lbl">Đang bật</strong>
                </button>
                <button type="button" class="pop-action" id="btn-bookmarks">
                  <span>Trang đã đánh dấu</span>
                  <span class="pop-count" id="bm-count">0</span>
                </button>
                <button type="button" class="pop-action" id="btn-scratchpad">
                  <span>Sổ tay code tự do</span>
                  ${ICONS.code}
                </button>
              </div>
            </div>
          </div>
        </header>

        <!-- VIEW 1 (DEFAULT): TIẾN TRÌNH HỌC & ĐƯỜNG BẬC -->
        <main class="path-wrapper" id="path-view"></main>

        <!-- VIEW 2: KHÔNG GIAN HỌC TRỰC TIẾP RỘNG RÃI (Mô phỏng 3D/2D ở dạng nút mở Mockup!) -->
        <main class="study-wrapper hidden" id="book-view">
          <div class="study-canvas" id="book-spread">
            <div class="study-top-bar">
              <div class="study-top-left">
                <button type="button" class="btn btn-ghost btn-sm" id="btn-back-path">← Tiến trình học</button>
                <span class="chapter-chip" id="left-chapter"></span>
              </div>

              <!-- NÚT MỞ MOCKUP MÔ PHỎNG & NÚT CHUYỂN CHẾ ĐỘ 2D / 3D -->
              <div class="study-sim-actions">
                <button type="button" class="btn-sim-open" id="btn-open-sim" title="Mở khung mô phỏng trực quan của bài này">
                  ${ICONS.cube}
                  <span id="open-sim-label">Xem mô phỏng 3D</span>
                </button>
                <button type="button" class="btn-mode-toggle" id="btn-mode-toggle" title="Chuyển nhanh chế độ mô phỏng 3D hoặc 2D">
                  3D
                </button>
              </div>
            </div>

            <div class="study-title-row">
              <div style="flex:1;min-width:220px;">
                <h1 class="lesson-title" id="left-title"></h1>
              </div>
              <div class="page-meta-right">
                <span class="time-chip" id="left-time"></span>
                <span class="star-chip" id="left-stars">☆☆☆</span>
                <button type="button" class="bookmark-toggle" id="btn-bookmark-toggle" title="Đánh dấu bài này">☆</button>
              </div>
            </div>

            <!-- COMPACT GOAL & NEXT ACTION STRIP -->
            <div class="goal-strip" id="goal-strip"></div>

            <!-- 5-STEP CLEAN LESSON STEPPER -->
            <nav class="lesson-stepper" id="lesson-tabs" aria-label="Các bước học trong bài"></nav>

            <!-- FULL-WIDTH READING, MINI-GAMES & INLINE CODE GRADER -->
            <div class="study-body" id="left-content"></div>

            <footer class="page-footer">
              <button type="button" class="btn btn-ghost btn-sm" id="btn-prev-lesson">← Bài trước</button>
              <button type="button" class="btn btn-ghost btn-sm" id="btn-mark-done">✓ Đã học xong</button>
              <button type="button" class="btn btn-primary btn-sm" id="btn-next-lesson">Bài tiếp →</button>
            </footer>
          </div>
        </main>

        <!-- SIMULATION MOCKUP MODAL (Chỉ mở khi học sinh bấm nút "Xem mô phỏng"!) -->
        <div class="modal-backdrop hidden" id="sim-mockup-backdrop">
          <div class="sim-mockup-modal" role="dialog" aria-modal="true" aria-label="Mô phỏng trực quan bài học">
            <div class="sim-mockup-head">
              <div class="sim-mockup-title-wrap">
                ${ICONS.cube}
                <div>
                  <h3 id="sim-modal-heading">Mô phỏng trực quan</h3>
                  <small id="sim-modal-sub">Đồng bộ từng dòng lệnh Python</small>
                </div>
              </div>
              <div style="display:flex;align-items:center;gap:8px;">
                <button type="button" class="btn-mode-toggle in-modal" id="btn-modal-mode-toggle" title="Chuyển nhanh 3D / 2D">
                  Chế độ: 3D
                </button>
                <button type="button" class="btn-icon" id="sim-mockup-close" title="Đóng mô phỏng (Esc)">✕</button>
              </div>
            </div>
            <div class="sim-mockup-body" id="right-sim-host"></div>
          </div>
        </div>

        <!-- BRANDED ORGANIZATION FOOTER -->
        <footer class="brand-footer">
          <div class="brand-footer-left">
            <img src="./logo-ai-robotic.png" alt="AI Robotic" class="footer-logo" />
            <span><strong>Sách Python</strong> · Trung tâm AI Robotic</span>
          </div>
          <span class="sync-badge" id="footer-sync-status">● Đang đồng bộ...</span>
        </footer>

        <!-- TOC DRAWER (Mở sẵn toàn bộ chương!) -->
        <aside class="drawer-backdrop hidden" id="toc-backdrop">
          <div class="toc-drawer" role="dialog" aria-label="Mục lục sách">
            <div class="toc-brand-banner">
              <img src="./logo-ai-robotic.png" alt="AI Robotic" class="toc-logo" />
              <div style="flex:1;min-width:0;">
                <h2>Mục lục Sách Python</h2>
                <div class="toc-org-sub">Trung tâm AI Robotic · Lớp 6–9</div>
              </div>
              <button type="button" class="btn-icon" id="toc-close">✕</button>
            </div>
            <div class="toc-progress-summary" id="toc-progress-summary"></div>
            <div class="toc-progress-bar"><div class="toc-progress-fill" id="toc-progress-fill"></div></div>
            <div class="toc-list" id="toc-list"></div>
            <div class="toc-footer">
              <button type="button" class="btn btn-ghost btn-sm" id="btn-export-progress">⬇ Xuất tiến độ</button>
              <button type="button" class="btn btn-ghost btn-sm" id="btn-import-progress">⬆ Nhập tiến độ</button>
              <input type="file" id="import-file-input" accept="application/json" class="hidden" />
            </div>
          </div>
        </aside>

        <!-- SEARCH MODAL -->
        <div class="modal-backdrop hidden" id="search-backdrop">
          <div class="mini-modal" role="dialog">
            <div class="mini-modal-head">
              <h3>🔍 Tìm kiếm bài học, cú pháp, thuật ngữ</h3>
              <button type="button" class="btn-icon" id="search-close">✕</button>
            </div>
            <input type="search" id="search-input" class="search-field" placeholder="Gõ từ khóa: range, while, list, Caesar, Eratosthenes..." />
            <div id="search-results" class="search-results"></div>
          </div>
        </div>

        <!-- BOOKMARKS MODAL -->
        <div class="modal-backdrop hidden" id="bm-backdrop">
          <div class="mini-modal" role="dialog">
            <div class="mini-modal-head">
              <h3>🔖 Các trang đã đánh dấu</h3>
              <button type="button" class="btn-icon" id="bm-close">✕</button>
            </div>
            <div id="bm-list" class="search-results"></div>
          </div>
        </div>

        <!-- CERTIFICATES & BADGES MODAL -->
        <div class="modal-backdrop hidden" id="cert-backdrop">
          <div class="mini-modal cert-modal" role="dialog">
            <div class="mini-modal-head">
              <h3>🎓 Giấy chứng nhận &amp; Huy hiệu — Trung tâm AI Robotic</h3>
              <button type="button" class="btn-icon" id="cert-close">✕</button>
            </div>
            <div id="cert-modal-body" class="cert-modal-body"></div>
          </div>
        </div>

        <!-- ACCOUNT MODAL -->
        <div class="modal-backdrop hidden" id="auth-backdrop">
          <div class="mini-modal" role="dialog">
            <div class="mini-modal-head">
              <h3>👤 Hồ sơ tài khoản — Trung tâm AI Robotic</h3>
              <button type="button" class="btn-icon" id="auth-close">✕</button>
            </div>
            <div id="auth-modal-body"></div>
          </div>
        </div>
      </div>
    `;

    this.simHost = new SimulationHost(
      this.root.querySelector('#right-sim-host')!,
      this.state.settings.mode2D
    );
    this.notebook = new CodeNotebookOverlay(this.root);
    this.bossModal = new BossChallengeModal(this.root);

    this.bindGlobalEvents();
  }

  private openSimulationMockup(): void {
    const backdrop = this.root.querySelector<HTMLElement>('#sim-mockup-backdrop')!;
    this.root.querySelector('#sim-modal-heading')!.textContent = this.currentLesson.scene.title;
    this.root.querySelector('#sim-modal-sub')!.textContent = `${this.currentLesson.title} · ${this.state.settings.mode2D ? 'Chế độ 2D nhẹ' : 'Chế độ 3D tương tác'}`;
    backdrop.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
    this.simModalOpen = true;
    // Wait one animation frame so modal viewport has exact dimensions before mounting Three.js/Canvas
    requestAnimationFrame(() => {
      this.simHost.setMode2D(this.state.settings.mode2D);
      this.simHost.loadScene(this.currentLesson.scene);
    });
  }

  private closeSimulationMockup(): void {
    if (!this.simModalOpen) return;
    this.simModalOpen = false;
    this.simHost.releaseRenderer(); // Giải phóng ngay WebGL/3D khi đóng mockup!
    this.root.querySelector('#sim-mockup-backdrop')?.classList.add('hidden');
    document.body.style.overflow = '';
  }

  private toggleSimMode(): void {
    this.state.settings.mode2D = !this.state.settings.mode2D;
    saveBookState(this.state);
    this.applySettingsClasses();
    if (this.simModalOpen) {
      this.simHost.setMode2D(this.state.settings.mode2D);
      this.root.querySelector('#sim-modal-sub')!.textContent = `${this.currentLesson.title} · ${this.state.settings.mode2D ? 'Chế độ 2D nhẹ' : 'Chế độ 3D tương tác'}`;
    }
  }

  private bindGlobalEvents(): void {
    this.root.querySelector('#nav-path')?.addEventListener('click', () => this.setView('path'));
    this.root.querySelector('#brand-home')?.addEventListener('click', () => this.setView('path'));
    this.root.querySelector('#btn-back-path')?.addEventListener('click', () => this.setView('path'));
    this.root.querySelector('#nav-book')?.addEventListener('click', () => {
      this.openLesson(this.currentLesson.id, this.currentTab, false);
    });
    this.root.querySelector('#nav-certs')?.addEventListener('click', () => this.openCertificatesModal());
    this.root.querySelector('#btn-back-admin')?.addEventListener('click', () => this.onBackToAdmin?.());

    // On-demand Simulation Mockup open/close + direct 3D/2D button
    this.root.querySelector('#btn-open-sim')?.addEventListener('click', () => this.openSimulationMockup());
    this.root.querySelector('#btn-mode-toggle')?.addEventListener('click', () => this.toggleSimMode());
    this.root.querySelector('#btn-modal-mode-toggle')?.addEventListener('click', () => this.toggleSimMode());
    this.root.querySelector('#sim-mockup-close')?.addEventListener('click', () => this.closeSimulationMockup());
    this.root.querySelector('#sim-mockup-backdrop')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) this.closeSimulationMockup();
    });
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && this.simModalOpen) this.closeSimulationMockup();
    });

    // Utilities popover
    const utilBtn = this.root.querySelector<HTMLButtonElement>('#btn-utilities')!;
    const utilPop = this.root.querySelector<HTMLElement>('#utilities-popover')!;
    const closePopover = () => {
      utilPop.classList.add('hidden');
      utilBtn.setAttribute('aria-expanded', 'false');
    };
    utilBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      const willOpen = utilPop.classList.contains('hidden');
      utilPop.classList.toggle('hidden', !willOpen);
      utilBtn.setAttribute('aria-expanded', String(willOpen));
    });
    document.addEventListener('click', (e) => {
      if (!utilPop.contains(e.target as Node) && e.target !== utilBtn) closePopover();
    });

    // Hearts pill -> jump to Games/Review of current lesson
    this.root.querySelector('#hud-hearts')?.addEventListener('click', () => {
      this.openLesson(this.currentLesson.id, 'games', false);
    });

    // Certificates & Auth modals
    this.root.querySelector('#cert-close')?.addEventListener('click', () => {
      this.root.querySelector('#cert-backdrop')?.classList.add('hidden');
    });
    this.root.querySelector('#cert-backdrop')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) this.root.querySelector('#cert-backdrop')?.classList.add('hidden');
    });

    this.root.querySelector('#btn-auth')?.addEventListener('click', () => this.openAuthModal());
    this.root.querySelector('#auth-close')?.addEventListener('click', () => {
      this.root.querySelector('#auth-backdrop')?.classList.add('hidden');
    });
    this.root.querySelector('#auth-backdrop')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) this.root.querySelector('#auth-backdrop')?.classList.add('hidden');
    });

    // TOC
    this.root.querySelector('#btn-toc')?.addEventListener('click', () => this.openTOC());
    this.root.querySelector('#toc-close')?.addEventListener('click', () => this.closeTOC());
    this.root.querySelector('#toc-backdrop')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) this.closeTOC();
    });

    // Search (+ Ctrl+K)
    const openSearch = () => {
      closePopover();
      this.root.querySelector('#search-backdrop')?.classList.remove('hidden');
      const inp = this.root.querySelector<HTMLInputElement>('#search-input')!;
      inp.focus();
      inp.select();
    };
    this.root.querySelector('#btn-search')?.addEventListener('click', openSearch);
    window.addEventListener('keydown', (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        openSearch();
      }
    });
    this.root.querySelector('#search-close')?.addEventListener('click', () => {
      this.root.querySelector('#search-backdrop')?.classList.add('hidden');
    });
    this.root.querySelector('#search-backdrop')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) this.root.querySelector('#search-backdrop')?.classList.add('hidden');
    });
    this.root.querySelector<HTMLInputElement>('#search-input')?.addEventListener('input', (e) => {
      this.renderSearchResults((e.target as HTMLInputElement).value);
    });

    // Bookmarks
    this.root.querySelector('#btn-bookmarks')?.addEventListener('click', () => {
      closePopover();
      this.openBookmarksModal();
    });
    this.root.querySelector('#bm-close')?.addEventListener('click', () => {
      this.root.querySelector('#bm-backdrop')?.classList.add('hidden');
    });
    this.root.querySelector('#bm-backdrop')?.addEventListener('click', (e) => {
      if (e.target === e.currentTarget) this.root.querySelector('#bm-backdrop')?.classList.add('hidden');
    });
    this.root.querySelector('#btn-bookmark-toggle')?.addEventListener('click', () => this.toggleCurrentBookmark());

    // Scratchpad
    this.root.querySelector('#btn-scratchpad')?.addEventListener('click', () => {
      closePopover();
      const saved =
        this.state.savedCode['scratchpad'] ??
        '# Sổ tay Python tự do — Trung tâm AI Robotic\nprint("Xin chào Python!")\n';
      this.notebook.open({
        title: 'Sổ tay code tự do',
        subtitle: 'Thử nghiệm code Python, turtle hoặc tệp ảo bất kỳ lúc nào',
        code: saved,
        starterCode: 'print("Xin chào Python!")\n',
        useTurtle: true,
        onCodeChange: (c) => {
          this.state.savedCode['scratchpad'] = c;
          saveBookState(this.state);
        }
      });
    });

    // Font size
    this.root.querySelectorAll<HTMLButtonElement>('.font-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        this.state.settings.fontSize = (btn.dataset.fs as 'sm' | 'md' | 'lg') || 'md';
        saveBookState(this.state);
        this.applySettingsClasses();
      });
    });

    // Sound
    this.root.querySelector('#btn-sound')?.addEventListener('click', () => {
      this.state.settings.soundEnabled = !this.state.settings.soundEnabled;
      setSoundEnabled(this.state.settings.soundEnabled);
      saveBookState(this.state);
      this.applySettingsClasses();
    });

    // Prev / Next lesson
    this.root.querySelector('#btn-prev-lesson')?.addEventListener('click', () => {
      const { prev } = getAdjacentLessons(this.currentLesson.id);
      if (prev) this.openLesson(prev.id, undefined, true);
    });
    this.root.querySelector('#btn-next-lesson')?.addEventListener('click', () => {
      const { next } = getAdjacentLessons(this.currentLesson.id);
      if (next) this.openLesson(next.id, undefined, true);
    });

    // Mark completed toggle
    this.root.querySelector('#btn-mark-done')?.addEventListener('click', () => {
      const prog = getLessonProgress(this.state, this.currentLesson.id);
      prog.completed = !prog.completed;
      this.state.progress[this.currentLesson.id] = prog;
      if (prog.completed) {
        awardXPAndTouchStreak(this.state, 15);
        playSuccessChime();
      } else {
        saveBookState(this.state);
      }
      void this.pushProgressToBackend();
      this.updateHeaderMeta();
      this.renderGoalStrip();
      this.renderTabs();
    });

    // Export / Import progress
    this.root.querySelector('#btn-export-progress')?.addEventListener('click', () => {
      const json = exportProgressJSON(this.state);
      const blob = new Blob([json], { type: 'application/json' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `tien-do-sach-python-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
      URL.revokeObjectURL(url);
    });

    const importInput = this.root.querySelector<HTMLInputElement>('#import-file-input')!;
    this.root.querySelector('#btn-import-progress')?.addEventListener('click', () => importInput.click());
    importInput.addEventListener('change', async () => {
      const file = importInput.files?.[0];
      if (!file) return;
      const text = await file.text();
      const imported = importProgressJSON(text);
      if (!imported) {
        window.alert('Tệp tiến độ không hợp lệ!');
        return;
      }
      this.state = imported;
      saveBookState(this.state);
      setSoundEnabled(this.state.settings.soundEnabled);
      this.applySettingsClasses();
      this.setView('path');
      this.openTOC();
      importInput.value = '';
    });
  }

  private setView(view: 'path' | 'book'): void {
    if (view === 'path') this.closeSimulationMockup();
    this.activeView = view;
    const bookEl = this.root.querySelector('#book-view')!;
    const pathEl = this.root.querySelector('#path-view')!;
    this.root.querySelector('#nav-book')?.classList.toggle('is-active', view === 'book');
    this.root.querySelector('#nav-path')?.classList.toggle('is-active', view === 'path');

    if (view === 'path') {
      bookEl.classList.add('hidden');
      pathEl.classList.remove('hidden');
      this.renderLearningPath();
    } else {
      pathEl.classList.add('hidden');
      bookEl.classList.remove('hidden');
    }
  }

  private updateGamificationHud(): void {
    this.root.querySelector('#hud-xp')!.textContent = `⚡ ${this.state.xp}`;
    this.root.querySelector('#hud-streak')!.textContent = `🔥 ${this.state.streakDays}`;
    this.root.querySelector('#hud-hearts')!.textContent = `❤️ ${this.state.hearts}`;
    const authLbl = this.root.querySelector('#auth-label');
    if (authLbl) authLbl.textContent = this.currentUser.displayName.slice(0, 12);
  }

  private applySettingsClasses(): void {
    document.documentElement.dataset.fontsize = this.state.settings.fontSize;
    document.documentElement.dataset.mode = this.state.settings.mode2D ? '2d' : '3d';

    this.root.querySelectorAll<HTMLButtonElement>('.font-btn').forEach((b) => {
      b.classList.toggle('is-active', b.dataset.fs === this.state.settings.fontSize);
    });

    const is2D = this.state.settings.mode2D;
    const modeBtn = this.root.querySelector<HTMLButtonElement>('#btn-mode-toggle');
    const modalModeBtn = this.root.querySelector<HTMLButtonElement>('#btn-modal-mode-toggle');
    const openSimLbl = this.root.querySelector<HTMLElement>('#open-sim-label');
    if (modeBtn) {
      modeBtn.textContent = is2D ? '2D' : '3D';
      modeBtn.classList.toggle('is-2d', is2D);
    }
    if (modalModeBtn) {
      modalModeBtn.textContent = is2D ? 'Chế độ: 2D (Bấm đổi 3D)' : 'Chế độ: 3D (Bấm đổi 2D)';
      modalModeBtn.classList.toggle('is-2d', is2D);
    }
    if (openSimLbl) {
      openSimLbl.textContent = is2D ? 'Xem mô phỏng 2D' : 'Xem mô phỏng 3D';
    }

    const soundLbl = this.root.querySelector<HTMLElement>('#sound-state-lbl');
    if (soundLbl) soundLbl.textContent = this.state.settings.soundEnabled ? 'Đang bật' : 'Đã tắt';

    const bmCount = this.root.querySelector<HTMLElement>('#bm-count');
    if (bmCount) bmCount.textContent = String(this.state.bookmarks.length);
    this.updateGamificationHud();
  }

  private triggerPageFlip(): void {
    const spread = this.root.querySelector<HTMLElement>('#book-spread');
    if (!spread) return;
    spread.classList.remove('is-flipping');
    void spread.offsetWidth;
    spread.classList.add('is-flipping');
    playPageFlip();
  }

  private openLesson(
    lessonId: string,
    preferredTab?: LessonTab,
    animate = true,
    launchOpts?: { practiceFilter?: string; practiceExerciseId?: string; gameMode?: MiniGameKind | 'mix' }
  ): void {
    const lesson = getLessonById(lessonId);
    if (!lesson) return;
    this.closeSimulationMockup();
    this.setView('book');
    this.currentLesson = lesson;
    this.currentTab = this.normalizeTab(lesson, preferredTab ?? this.getAvailableTabs(lesson)[0].id);
    this.pendingPracticeOpts =
      launchOpts?.practiceFilter || launchOpts?.practiceExerciseId
        ? { initialFilter: launchOpts.practiceFilter, initialExerciseId: launchOpts.practiceExerciseId }
        : null;
    this.pendingGameMode = launchOpts?.gameMode;

    const prog = getLessonProgress(this.state, lesson.id);
    prog.visited = true;
    this.state.progress[lesson.id] = prog;
    this.state.lastLessonId = lesson.id;
    this.state.lastTab = this.currentTab;
    saveBookState(this.state);

    if (animate) this.triggerPageFlip();

    this.updateHeaderMeta();
    this.renderGoalStrip();
    this.renderTabs();
    this.renderCurrentTab();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  private renderGoalStrip(): void {
    const el = this.root.querySelector<HTMLElement>('#goal-strip')!;
    const l = this.currentLesson;
    const prog = getLessonProgress(this.state, l.id);

    if (l.kind === 'appendix') {
      el.innerHTML = `<div class="goal-text"><span class="goal-kicker">Tra cứu</span> ${escapeHtml(l.subtitle)}</div>`;
      return;
    }

    let nextLabel = 'Bắt đầu học →';
    let nextTab: LessonTab = 'theory';
    if (l.warmup && !prog.warmupDone) {
      nextLabel = '① Làm Khởi động →';
      nextTab = 'warmup';
    } else if (l.kind === 'lesson' && (prog.gameBestPct ?? 0) < 70 && prog.applySolved.length < 2) {
      nextLabel = '③ Chơi luyện tập →';
      nextTab = 'games';
    } else if (l.codingExercises.length > 0 && prog.codingSolved.length === 0) {
      nextLabel = '④ Viết code & Chấm →';
      nextTab = 'practice';
    } else if (l.summary && prog.selfCheckBest < 4 && !prog.completed) {
      nextLabel = '⑤ Làm Tổng kết →';
      nextTab = 'summary';
    } else {
      nextLabel = '✅ Đã xong bài này';
      nextTab = 'practice';
    }

    el.innerHTML = `
      <div class="goal-text">
        <span class="goal-kicker">Mục tiêu</span>
        <span>${escapeHtml(l.subtitle)}</span>
      </div>
      <button type="button" class="goal-cta" data-go="${nextTab}">${nextLabel}</button>
    `;

    el.querySelector<HTMLButtonElement>('.goal-cta')?.addEventListener('click', () => {
      const t = el.querySelector<HTMLButtonElement>('.goal-cta')!.dataset.go as LessonTab;
      if (this.getAvailableTabs(l).some((x) => x.id === t)) {
        this.currentTab = t;
        this.state.lastTab = t;
        saveBookState(this.state);
        this.renderTabs();
        this.renderCurrentTab();
      }
    });
  }

  private updateHeaderMeta(): void {
    const l = this.currentLesson;
    const prog = getLessonProgress(this.state, l.id);
    const stars = computeLessonStars(l, prog);

    this.root.querySelector('#left-chapter')!.textContent = l.chapterTitle;
    this.root.querySelector('#left-time')!.textContent = `~${l.estimatedMinutes} phút`;
    this.root.querySelector('#left-stars')!.textContent = '★'.repeat(stars) + '☆'.repeat(3 - stars);
    this.root.querySelector('#left-title')!.textContent = l.title;

    const bmBtn = this.root.querySelector<HTMLButtonElement>('#btn-bookmark-toggle')!;
    const isBm = this.state.bookmarks.includes(l.id);
    bmBtn.textContent = isBm ? '🔖' : '☆';
    bmBtn.classList.toggle('is-active', isBm);

    const doneBtn = this.root.querySelector<HTMLButtonElement>('#btn-mark-done')!;
    doneBtn.textContent = prog.completed ? '✅ Đã học xong' : '✓ Đánh dấu đã học';
    doneBtn.classList.toggle('btn-done', prog.completed);

    const { prev, next } = getAdjacentLessons(l.id);
    const prevBtn = this.root.querySelector<HTMLButtonElement>('#btn-prev-lesson')!;
    const nextBtn = this.root.querySelector<HTMLButtonElement>('#btn-next-lesson')!;
    prevBtn.disabled = !prev;
    nextBtn.disabled = !next;
    prevBtn.textContent = prev ? `← Bài ${prev.id}` : '← Đầu sách';
    nextBtn.textContent = next ? `Bài ${next.id} →` : 'Cuối sách →';

    this.applySettingsClasses();
  }

  private renderTabs(): void {
    const tabsEl = this.root.querySelector('#lesson-tabs')!;
    const tabs = this.getAvailableTabs(this.currentLesson);
    tabsEl.innerHTML = tabs
      .map(
        (t) => `
      <button type="button" class="step-tab ${t.id === this.currentTab ? 'is-active' : ''} ${t.done ? 'is-done' : ''}" data-tab="${t.id}">
        <span class="step-dot">${t.done ? '✓' : t.stepNum}</span>
        <span class="step-label">${escapeHtml(t.label)}</span>
        ${t.meta ? `<span class="step-meta">${escapeHtml(t.meta)}</span>` : ''}
      </button>
    `
      )
      .join('');

    tabsEl.querySelectorAll<HTMLButtonElement>('.step-tab').forEach((btn) => {
      btn.addEventListener('click', () => {
        const nextTab = btn.dataset.tab as LessonTab;
        if (nextTab === this.currentTab) return;
        this.currentTab = nextTab;
        this.state.lastTab = nextTab;
        saveBookState(this.state);
        playPageFlip();
        this.renderTabs();
        this.renderCurrentTab();
      });
    });
  }

  private renderCurrentTab(): void {
    this.inlinePractice.dispose();
    const host = this.root.querySelector<HTMLElement>('#left-content')!;
    const lesson = this.currentLesson;
    const prog = getLessonProgress(this.state, lesson.id);

    if (lesson.kind === 'appendix' && this.currentTab === 'theory' && lesson.appendixData && lesson.appendixData.kind !== 'exams') {
      this.renderAppendixTable(host, lesson);
      return;
    }

    switch (this.currentTab) {
      case 'warmup':
        if (lesson.warmup) {
          renderWarmupWidget(host, lesson.warmup, prog.warmupDone, () => {
            if (!prog.warmupDone) awardXPAndTouchStreak(this.state, 10);
            prog.warmupDone = true;
            this.state.progress[lesson.id] = prog;
            saveBookState(this.state);
            void this.pushProgressToBackend();
            this.updateHeaderMeta();
            this.renderGoalStrip();
            this.renderTabs();
          });
        }
        break;

      case 'theory':
        this.renderTheoryAndExamplesTab(host, lesson);
        break;

      case 'games':
        this.renderGamesAndApplyTab(host, lesson);
        break;

      case 'practice': {
        const pOpts = this.pendingPracticeOpts ?? undefined;
        this.pendingPracticeOpts = null;
        this.inlinePractice.mount(
          host,
          lesson,
          this.state,
          {
            onExpandFullNotebook: (ex) => {
              const saveKey = `${lesson.id}:${ex.id}`;
              this.notebook.open({
                title: ex.title,
                subtitle: lesson.title,
                code: this.state.savedCode[saveKey] ?? ex.starterCode,
                starterCode: ex.starterCode,
                sampleInput: ex.sampleInput ?? ex.tests[0]?.input ?? '',
                virtualFiles: ex.virtualFiles,
                useTurtle: ex.useTurtle,
                exercise: ex,
                onCodeChange: (c) => {
                  this.state.savedCode[saveKey] = c;
                  saveBookState(this.state);
                },
                onExercisePassed: (passedId) => {
                  const p = getLessonProgress(this.state, lesson.id);
                  if (!p.codingSolved.includes(passedId)) {
                    p.codingSolved.push(passedId);
                    awardXPAndTouchStreak(this.state, 30, 'cham-code-chuan');
                  }
                  this.state.progress[lesson.id] = p;
                  saveBookState(this.state);
                  void this.pushProgressToBackend();
                  this.updateHeaderMeta();
                  this.renderGoalStrip();
                  this.renderTabs();
                  this.renderCurrentTab();
                }
              });
            },
            onGraded: (_ex, passedAll, score, usedHint) => {
              void bookApi.completeLesson(lesson.id, {
                kind: 'code',
                score,
                maxScore: 100,
                passed: passedAll,
                usedHint
              });
              void this.pushProgressToBackend();
              this.updateHeaderMeta();
              this.renderGoalStrip();
              this.renderTabs();
            }
          },
          pOpts
        );
        break;
      }

      case 'summary':
        this.renderSummaryTab(host, lesson);
        break;
    }
  }

  private renderTheoryAndExamplesTab(host: HTMLElement, lesson: LessonData): void {
    const theoryHtml = lesson.theory
      .map(
        (sec) => `
      <article class="theory-section">
        <h2 class="sec-heading">${escapeHtml(sec.heading)}</h2>
        ${sec.paragraphs.map((p) => `<p class="book-para">${escapeHtml(p).replace(/\n/g, '<br/>')}</p>`).join('')}

        ${
          sec.syntax
            ? `
          <div class="syntax-box">
            <div class="syntax-head">${escapeHtml(sec.syntax.title || 'Cú pháp')}</div>
            <pre class="book-code"><code>${escapeHtml(sec.syntax.code)}</code></pre>
            ${sec.syntax.caption ? `<div class="syntax-caption">${escapeHtml(sec.syntax.caption)}</div>` : ''}
          </div>
        `
            : ''
        }

        ${
          sec.remember && sec.remember.length > 0
            ? `
          <div class="callout callout-remember">
            <div class="callout-title">📌 Cần nhớ</div>
            <ul>${sec.remember.map((r) => `<li>${escapeHtml(r)}</li>`).join('')}</ul>
          </div>
        `
            : ''
        }

        ${
          sec.understand && sec.understand.length > 0
            ? `
          <div class="callout callout-understand">
            <div class="callout-title">🧠 Cần hiểu</div>
            <ul>${sec.understand.map((u) => `<li>${escapeHtml(u)}</li>`).join('')}</ul>
          </div>
        `
            : ''
        }

        ${
          sec.commonMistakes && sec.commonMistakes.length > 0
            ? `
          <div class="callout callout-mistake">
            <div class="callout-title">⚠️ Lỗi hay gặp</div>
            ${sec.commonMistakes
              .map(
                (m) => `
              <div class="mistake-row">
                <div><span class="badge-bad">Sai</span> <code>${escapeHtml(m.wrong)}</code></div>
                <div><span class="badge-ok">Đúng</span> <code>${escapeHtml(m.right)}</code></div>
                <div class="mistake-reason">${escapeHtml(m.reason)}</div>
              </div>
            `
              )
              .join('')}
          </div>
        `
            : ''
        }

        ${
          sec.glossary && sec.glossary.length > 0
            ? `
          <div class="glossary-box">
            <div class="glossary-title">🔤 Thuật ngữ Anh – Việt</div>
            <div class="glossary-grid">
              ${sec.glossary
                .map(
                  (g) => `
                <div class="glossary-chip">
                  <strong>${escapeHtml(g.term)}</strong>: ${escapeHtml(g.vietnamese)}
                  ${g.note ? `<small>${escapeHtml(g.note)}</small>` : ''}
                </div>
              `
                )
                .join('')}
            </div>
          </div>
        `
            : ''
        }
      </article>
    `
      )
      .join('');

    const examplesHtml =
      lesson.examples.length > 0
        ? `
      <div class="section-divider-head">
        <h3>💡 Ví dụ minh họa chạy được (${lesson.examples.length})</h3>
        <button type="button" class="btn btn-ghost btn-sm inline-open-sim-cta">${ICONS.cube} Mở mô phỏng trực quan</button>
      </div>
      ${lesson.examples
        .map(
          (ex, idx) => `
        <div class="example-card">
          <div class="example-head">
            <div>
              <span class="example-tag">Ví dụ ${idx + 1}</span>
              <h4>${escapeHtml(ex.title)}</h4>
            </div>
            <button type="button" class="btn btn-primary btn-sm run-example-btn" data-exidx="${idx}">▶ Chạy thử</button>
          </div>
          <p class="book-para">${escapeHtml(ex.description)}</p>
          <pre class="book-code"><code>${escapeHtml(ex.code)}</code></pre>
          ${
            ex.lineExplanations.length > 0
              ? `
            <div class="line-exp-list">
              ${ex.lineExplanations
                .map(
                  (le) => `<div class="line-exp-item"><span class="ln-badge">Dòng ${le.line}</span> <span>${escapeHtml(le.text)}</span></div>`
                )
                .join('')}
            </div>
          `
              : ''
          }
        </div>
      `
        )
        .join('')}
    `
        : '';

    host.innerHTML = theoryHtml + examplesHtml;

    host.querySelector('.inline-open-sim-cta')?.addEventListener('click', () => this.openSimulationMockup());
    host.querySelectorAll<HTMLButtonElement>('.run-example-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const ex = lesson.examples[Number(btn.dataset.exidx)];
        if (!ex) return;
        this.notebook.open({
          title: `Ví dụ: ${ex.title}`,
          subtitle: `${lesson.title} — Thử chỉnh sửa và chạy lại code nhé!`,
          code: ex.code,
          starterCode: ex.code,
          sampleInput: ex.defaultInput ?? '',
          virtualFiles: ex.virtualFiles,
          useTurtle: ex.useTurtle
        });
      });
    });
  }

  private renderGamesAndApplyTab(host: HTMLElement, lesson: LessonData): void {
    const prog = getLessonProgress(this.state, lesson.id);
    let subMode: 'games' | 'apply' = 'games';

    const drawSub = () => {
      host.innerHTML = `
        <div class="submode-bar">
          <button type="button" class="submode-btn ${subMode === 'games' ? 'is-active' : ''}" data-sm="games">🎮 Trò chơi tương tác</button>
          <button type="button" class="submode-btn ${subMode === 'apply' ? 'is-active' : ''}" data-sm="apply">📝 Bài tập Áp dụng (${prog.applySolved.length}/${lesson.applyExercises.length})</button>
        </div>
        <div id="games-apply-body"></div>
      `;

      host.querySelectorAll<HTMLButtonElement>('.submode-btn').forEach((b) => {
        b.addEventListener('click', () => {
          subMode = (b.dataset.sm as 'games' | 'apply') || 'games';
          drawSub();
        });
      });

      const body = host.querySelector<HTMLElement>('#games-apply-body')!;
      if (subMode === 'games') {
        const autoMode = this.pendingGameMode;
        this.pendingGameMode = undefined;
        renderMiniGamesTab(
          body,
          lesson,
          this.state,
          (_xp, bestPct) => {
            this.updateHeaderMeta();
            this.renderGoalStrip();
            this.renderTabs();
            if (bestPct !== undefined && bestPct >= 70) {
              void bookApi.completeLesson(lesson.id, { kind: 'game', score: bestPct, maxScore: 100, passed: true });
            }
            void this.pushProgressToBackend();
          },
          autoMode
        );
      } else {
        renderApplyExercises(body, lesson.applyExercises, prog.applySolved, (exId) => {
          if (!prog.applySolved.includes(exId)) {
            prog.applySolved.push(exId);
            awardXPAndTouchStreak(this.state, 10);
            this.state.progress[lesson.id] = prog;
            saveBookState(this.state);
            void this.pushProgressToBackend();
            this.updateHeaderMeta();
            this.renderGoalStrip();
            this.renderTabs();
          }
        });
      }
    };

    drawSub();
  }

  // ==================== TIẾN TRÌNH HỌC (MÀN HÌNH CHÍNH KHI HỌC SINH VÀO) ====================
  private renderLearningPath(): void {
    const host = this.root.querySelector<HTMLElement>('#path-view')!;
    const allChapters = getChapters();
    const courseChapters = allChapters.filter((c) => c.chapterId !== 'phu-luc');
    const appendixChapter = allChapters.find((c) => c.chapterId === 'phu-luc');
    const allLessons = getAllLessons();
    const completedCount = allLessons.filter((l) => isLessonNodePassed(l, this.state.progress[l.id])).length;
    const totalStars = allLessons.reduce((acc, l) => acc + computeLessonStars(l, this.state.progress[l.id]), 0);
    const pctAll = Math.round((completedCount / Math.max(1, allLessons.length)) * 100);

    // Aggregate coding challenge stats across the entire book
    let totalChallenges = 0;
    let solvedChallenges = 0;
    let debugTotal = 0;
    let debugSolved = 0;
    let completeTotal = 0;
    let completeSolved = 0;
    let advTotal = 0;
    let advSolved = 0;
    for (const l of allLessons) {
      const solvedIds = this.state.progress[l.id]?.codingSolved ?? [];
      for (const ex of l.codingExercises) {
        totalChallenges += 1;
        const isDone = solvedIds.includes(ex.id);
        if (isDone) solvedChallenges += 1;
        if (ex.level === 'sua-loi') {
          debugTotal += 1;
          if (isDone) debugSolved += 1;
        } else if (ex.level === 'hoan-thien') {
          completeTotal += 1;
          if (isDone) completeSolved += 1;
        } else if (ex.level === 'nang-cao') {
          advTotal += 1;
          if (isDone) advSolved += 1;
        }
      }
    }

    // Recommend next uncompleted lesson (or last opened lesson)
    const nextSuggested =
      allLessons.find((l) => l.kind !== 'appendix' && !isLessonNodePassed(l, this.state.progress[l.id])) ??
      this.currentLesson;

    const findChallengeTarget = (level?: string): { lessonId: string; exerciseId?: string } => {
      const lessonPool = allLessons.filter((l) => l.kind === 'lesson' && l.codingExercises.length > 0);
      // Prefer unsolved challenge in current/next lesson first, then scan in curriculum order
      const ordered = [
        ...lessonPool.filter((l) => l.id === nextSuggested.id),
        ...lessonPool.filter((l) => l.id !== nextSuggested.id)
      ];
      for (const l of ordered) {
        const solvedIds = this.state.progress[l.id]?.codingSolved ?? [];
        const hit = l.codingExercises.find((e) => (!level || e.level === level) && !solvedIds.includes(e.id));
        if (hit) return { lessonId: l.id, exerciseId: hit.id };
      }
      for (const l of ordered) {
        const hit = l.codingExercises.find((e) => !level || e.level === level);
        if (hit) return { lessonId: l.id, exerciseId: hit.id };
      }
      return { lessonId: nextSuggested.id };
    };

    const pickRandomUnsolvedChallenge = (): { lessonId: string; exerciseId?: string; level?: string } => {
      const pool: Array<{ lessonId: string; exerciseId: string; level: string }> = [];
      for (const l of allLessons) {
        if (l.kind !== 'lesson') continue;
        const solvedIds = this.state.progress[l.id]?.codingSolved ?? [];
        for (const e of l.codingExercises) {
          if (!solvedIds.includes(e.id)) pool.push({ lessonId: l.id, exerciseId: e.id, level: e.level });
        }
      }
      if (pool.length === 0) return { lessonId: nextSuggested.id };
      const pick = pool[Math.floor(Math.random() * pool.length)];
      return pick;
    };

    host.innerHTML = `
      <div class="path-container">
        <div class="path-hero">
          <div class="path-hero-left">
            <img src="./logo-ai-robotic.png" alt="Logo AI Robotic" class="path-hero-logo" />
            <div>
              <span class="chapter-chip">
                ${escapeHtml(this.currentUser.displayName)}
                ${this.currentUser.classCode ? ` · Lớp ${escapeHtml(this.currentUser.classCode)}` : ''}
              </span>
              <h1 class="lesson-title" style="margin:6px 0 4px;">Tiến trình học Sách Python</h1>
              <p class="book-para" style="margin:0;">
                Hoàn thành <strong>${completedCount}/${allLessons.length} bài (${pctAll}%)</strong> · 🎯 <strong>${solvedChallenges}/${totalChallenges} thử thách code</strong> · <strong>${totalStars} ★</strong> · <strong>${this.state.xp} XP</strong>.
              </p>
              <div class="toc-progress-bar" style="max-width:460px;margin:10px 0 0;">
                <div class="toc-progress-fill" style="width:${pctAll}%"></div>
              </div>
            </div>
          </div>
          <div class="path-hero-actions">
            <button type="button" class="btn btn-primary" id="path-continue-btn">
              ▶ Học tiếp: Bài ${escapeHtml(nextSuggested.id)}
            </button>
            <button type="button" class="btn btn-amber" id="path-open-certs">
              🎓 Chứng nhận (${this.state.certificates.length})
            </button>
          </div>
        </div>

        <!-- KHO THỬ THÁCH & ĐẤU TRƯỜNG GHI NHỚ NHANH NGAY TẠI TIẾN TRÌNH -->
        <section class="path-arena-card">
          <div class="path-arena-head">
            <div>
              <span class="arena-eyebrow">🔥 Kho thử thách đa dạng &amp; rèn trí nhớ</span>
              <h2 class="path-arena-title">Luyện nhanh theo dạng thử thách (${totalChallenges} bài code · 6 trò chơi nhớ sâu)</h2>
            </div>
            <button type="button" class="btn btn-primary btn-sm" id="arena-random-btn">🎲 Thử thách ngẫu nhiên</button>
          </div>
          <div class="path-arena-grid">
            <button type="button" class="arena-tile is-debug" id="arena-debug-btn">
              <div class="arena-tile-top"><span class="arena-ico">🐞</span><span class="arena-count">${debugSolved}/${debugTotal}</span></div>
              <strong>Săn &amp; Sửa lỗi</strong>
              <small>Tìm lỗi cú pháp &amp; logic trong code Python</small>
            </button>
            <button type="button" class="arena-tile is-complete" id="arena-complete-btn">
              <div class="arena-tile-top"><span class="arena-ico">🧩</span><span class="arena-count">${completeSolved}/${completeTotal}</span></div>
              <strong>Hoàn thiện mã</strong>
              <small>Điền phần lệnh còn khuyết để thuộc cú pháp</small>
            </button>
            <button type="button" class="arena-tile is-adv" id="arena-adv-btn">
              <div class="arena-tile-top"><span class="arena-ico">🏆</span><span class="arena-count">${advSolved}/${advTotal}</span></div>
              <strong>Thử thách Nâng cao</strong>
              <small>Bài toán thực tế &amp; tư duy thuật toán</small>
            </button>
            <button type="button" class="arena-tile is-tf" id="arena-tf-btn">
              <div class="arena-tile-top"><span class="arena-ico">⚡</span><span class="arena-count">Combo xN</span></div>
              <strong>Đúng hay Sai siêu tốc</strong>
              <small>Phản xạ nhanh 8 câu, giữ chuỗi Combo thưởng XP</small>
            </button>
            <button type="button" class="arena-tile is-match" id="arena-match-btn">
              <div class="arena-tile-top"><span class="arena-ico">🔗</span><span class="arena-count">6 chế độ</span></div>
              <strong>Ghép cặp Kiến thức</strong>
              <small>Nối thuật ngữ – cú pháp giúp nhớ lâu ngay lập tức</small>
            </button>
          </div>
        </section>

        <div class="path-chapters">
          ${courseChapters
            .map((ch, chIdx) => {
              const theme = CHAPTER_THEMES[ch.chapterId] ?? CHAPTER_THEMES['chuong-00'];
              const bossDone = this.state.bossPassed.includes(ch.chapterId);
              const passedLessons = ch.lessons.filter((l) => isLessonNodePassed(l, this.state.progress[l.id])).length;
              const chCodeTotal = ch.lessons.reduce((acc, l) => acc + l.codingExercises.length, 0);
              const chCodeSolved = ch.lessons.reduce(
                (acc, l) => acc + l.codingExercises.filter((e) => (this.state.progress[l.id]?.codingSolved ?? []).includes(e.id)).length,
                0
              );
              const chSpecialTotal = ch.lessons.reduce(
                (acc, l) => acc + l.codingExercises.filter((e) => e.level === 'sua-loi' || e.level === 'hoan-thien' || e.level === 'nang-cao').length,
                0
              );
              const chSpecialSolved = ch.lessons.reduce(
                (acc, l) =>
                  acc +
                  l.codingExercises.filter(
                    (e) =>
                      (e.level === 'sua-loi' || e.level === 'hoan-thien' || e.level === 'nang-cao') &&
                      (this.state.progress[l.id]?.codingSolved ?? []).includes(e.id)
                  ).length,
                0
              );
              const chGameLessons = ch.lessons.filter((l) => l.kind === 'lesson');
              const chGamesPassed = chGameLessons.filter((l) => (this.state.progress[l.id]?.gameBestPct ?? 0) >= 70).length;

              return `
                <section class="path-chapter-card" style="--ch-color:${theme.color};--ch-bg:${theme.bg};">
                  <div class="path-ch-head">
                    <div>
                      <span class="path-ch-badge">${theme.icon} Khóa ${chIdx}</span>
                      <h2 class="path-ch-title">${escapeHtml(ch.chapterTitle)}</h2>
                      <div class="path-ch-meta">
                        Tiến độ: <strong>${passedLessons}/${ch.lessons.length} bài</strong>
                        · 🎯 Thử thách code: <strong>${chCodeSolved}/${chCodeTotal}</strong>
                        · ${bossDone ? '👑 Đã hạ Trùm cuối' : 'Chưa hạ Trùm cuối'}
                      </div>
                    </div>
                    <div class="path-ch-actions">
                      ${
                        !bossDone
                          ? `<button type="button" class="btn btn-ghost btn-sm path-placement-btn" data-chid="${ch.chapterId}">⚡ Thi vượt cấp</button>`
                          : `<button type="button" class="btn btn-success btn-sm path-cert-btn" data-chid="${ch.chapterId}">🎓 Nhận chứng nhận</button>`
                      }
                    </div>
                  </div>

                  <div class="path-nodes-track">
                    ${ch.lessons
                      .map((l, idx) => {
                        const prog = this.state.progress[l.id];
                        const stars = computeLessonStars(l, prog);
                        const done = isLessonNodePassed(l, prog);
                        const isNext = l.id === nextSuggested.id;
                        const isOptional = l.id === '6.5';
                        const exTotal = l.codingExercises.length;
                        const exSolved = l.codingExercises.filter((e) => (prog?.codingSolved ?? []).includes(e.id)).length;
                        const allExDone = exTotal > 0 && exSolved === exTotal;
                        return `
                          <button type="button" class="path-node ${done ? 'is-done' : ''} ${isNext ? 'is-next' : ''} ${isOptional ? 'is-branch' : ''}" data-lid="${l.id}">
                            <span class="node-circle">${done ? '✓' : idx + 1}</span>
                            <span class="node-label">Bài ${escapeHtml(l.id)}</span>
                            <span class="node-title">${escapeHtml(l.title.replace(/^Bài \d+\.\d+\.\s*|^Dự án \d+\.\d+\.\s*/, ''))}</span>
                            ${
                              exTotal > 0
                                ? `<span class="node-challenge-pill ${allExDone ? 'is-all' : exSolved > 0 ? 'is-some' : ''}">💻 ${exSolved}/${exTotal} thử thách</span>`
                                : ''
                            }
                            <span class="node-stars">${'★'.repeat(stars)}${'☆'.repeat(3 - stars)}</span>
                            ${isNext && !done ? '<span class="next-tag">Học ngay</span>' : isOptional ? '<span class="branch-tag">Tự chọn</span>' : ''}
                          </button>
                        `;
                      })
                      .join('')}

                    ${
                      chSpecialTotal > 0
                        ? `
                      <button type="button" class="path-node path-challenge-node ${chSpecialSolved === chSpecialTotal ? 'is-done' : ''}" data-ch-challenge="${ch.chapterId}">
                        <span class="node-circle challenge-circle">🎯</span>
                        <span class="node-label">THỬ THÁCH CODE</span>
                        <span class="node-title">🐞 Sửa lỗi · 🧩 Hoàn thiện · 🏆 Nâng cao</span>
                        <span class="node-challenge-pill ${chSpecialSolved === chSpecialTotal ? 'is-all' : 'is-some'}">${chSpecialSolved}/${chSpecialTotal} bài</span>
                        <span class="node-stars">${chSpecialSolved === chSpecialTotal ? '✅ HOÀN TẤT' : '⚔️ Luyện ngay'}</span>
                      </button>
                    `
                        : ''
                    }

                    ${
                      chGameLessons.length > 0
                        ? `
                      <button type="button" class="path-node path-game-node ${chGamesPassed === chGameLessons.length ? 'is-done' : ''}" data-ch-game="${ch.chapterId}">
                        <span class="node-circle game-circle">🎮</span>
                        <span class="node-label">ĐẤU TRƯỜNG NHỚ</span>
                        <span class="node-title">⚡ Đúng/Sai · 🔗 Ghép cặp · 6 trò chơi</span>
                        <span class="node-challenge-pill ${chGamesPassed === chGameLessons.length ? 'is-all' : 'is-some'}">${chGamesPassed}/${chGameLessons.length} bài ≥70%</span>
                        <span class="node-stars">${chGamesPassed === chGameLessons.length ? '🌟 THÀNH THẠO' : '🎲 Chơi ngay'}</span>
                      </button>
                    `
                        : ''
                    }

                    <button type="button" class="path-node path-boss-node ${bossDone ? 'is-done' : ''}" data-boss="${ch.chapterId}">
                      <span class="node-circle boss-circle">👑</span>
                      <span class="node-label">TRÙM CUỐI</span>
                      <span class="node-title">10 câu + 2 code (≥80%)</span>
                      <span class="node-stars">${bossDone ? '🏆 ĐÃ VƯỢT' : '⚔️ Khiêu chiến'}</span>
                    </button>
                  </div>
                </section>
              `;
            })
            .join('')}

          ${
            appendixChapter
              ? `
            <section class="path-chapter-card" style="--ch-color:#475569;--ch-bg:#f8fafc;">
              <div class="path-ch-head">
                <div>
                  <span class="path-ch-badge">📑 Tài liệu &amp; Luyện đề</span>
                  <h2 class="path-ch-title">${escapeHtml(appendixChapter.chapterTitle)}</h2>
                </div>
              </div>
              <div class="path-nodes-track">
                ${appendixChapter.lessons
                  .map(
                    (l, idx) => `
                  <button type="button" class="path-node" data-lid="${l.id}">
                    <span class="node-circle">${idx + 1}</span>
                    <span class="node-label">${escapeHtml(l.id)}</span>
                    <span class="node-title">${escapeHtml(l.title.replace(/^Phụ lục \d+\.\s*/, ''))}</span>
                  </button>
                `
                  )
                  .join('')}
              </div>
            </section>
          `
              : ''
          }
        </div>
      </div>
    `;

    host.querySelector('#path-continue-btn')?.addEventListener('click', () => {
      this.openLesson(nextSuggested.id, undefined, true);
    });
    host.querySelector('#path-open-certs')?.addEventListener('click', () => this.openCertificatesModal());

    // Quick Challenge Arena handlers
    host.querySelector('#arena-debug-btn')?.addEventListener('click', () => {
      const target = findChallengeTarget('sua-loi');
      this.openLesson(target.lessonId, 'practice', true, {
        practiceFilter: 'sua-loi',
        practiceExerciseId: target.exerciseId
      });
    });
    host.querySelector('#arena-complete-btn')?.addEventListener('click', () => {
      const target = findChallengeTarget('hoan-thien');
      this.openLesson(target.lessonId, 'practice', true, {
        practiceFilter: 'hoan-thien',
        practiceExerciseId: target.exerciseId
      });
    });
    host.querySelector('#arena-adv-btn')?.addEventListener('click', () => {
      const target = findChallengeTarget('nang-cao');
      this.openLesson(target.lessonId, 'practice', true, {
        practiceFilter: 'nang-cao',
        practiceExerciseId: target.exerciseId
      });
    });
    host.querySelector('#arena-tf-btn')?.addEventListener('click', () => {
      const targetLesson = nextSuggested.kind === 'lesson' ? nextSuggested : allLessons.find((l) => l.kind === 'lesson') ?? nextSuggested;
      this.openLesson(targetLesson.id, 'games', true, { gameMode: 'truefalse' });
    });
    host.querySelector('#arena-match-btn')?.addEventListener('click', () => {
      const targetLesson = nextSuggested.kind === 'lesson' ? nextSuggested : allLessons.find((l) => l.kind === 'lesson') ?? nextSuggested;
      this.openLesson(targetLesson.id, 'games', true, { gameMode: 'match' });
    });
    host.querySelector('#arena-random-btn')?.addEventListener('click', () => {
      const pick = pickRandomUnsolvedChallenge();
      this.openLesson(pick.lessonId, 'practice', true, {
        practiceFilter: 'all',
        practiceExerciseId: pick.exerciseId
      });
    });

    const chMap = new Map<string, ChapterGroup>(courseChapters.map((c) => [c.chapterId, c]));

    host.querySelectorAll<HTMLButtonElement>('.path-node[data-lid]').forEach((btn) => {
      btn.addEventListener('click', () => this.openLesson(btn.dataset.lid!, undefined, true));
    });

    // Per-chapter Coding Challenge node -> jump straight into first unsolved Debug/Complete/Advanced challenge of that chapter
    host.querySelectorAll<HTMLButtonElement>('[data-ch-challenge]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const ch = chMap.get(btn.dataset.chChallenge!);
        if (!ch) return;
        for (const l of ch.lessons) {
          const solvedIds = this.state.progress[l.id]?.codingSolved ?? [];
          const ex = l.codingExercises.find(
            (e) => (e.level === 'sua-loi' || e.level === 'hoan-thien' || e.level === 'nang-cao') && !solvedIds.includes(e.id)
          );
          if (ex) {
            this.openLesson(l.id, 'practice', true, { practiceFilter: ex.level, practiceExerciseId: ex.id });
            return;
          }
        }
        const fallback = ch.lessons.find((l) => l.codingExercises.length > 0) ?? ch.lessons[0];
        if (fallback) this.openLesson(fallback.id, 'practice', true);
      });
    });

    // Per-chapter Memory Game Arena node -> jump straight into the 6-mode Game Hub for the active lesson of that chapter
    host.querySelectorAll<HTMLButtonElement>('[data-ch-game]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const ch = chMap.get(btn.dataset.chGame!);
        if (!ch) return;
        const target =
          ch.lessons.find((l) => l.kind === 'lesson' && (this.state.progress[l.id]?.gameBestPct ?? 0) < 70) ??
          ch.lessons.find((l) => l.kind === 'lesson') ??
          ch.lessons[0];
        if (target) this.openLesson(target.id, 'games', true);
      });
    });

    host.querySelectorAll<HTMLButtonElement>('[data-boss]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const ch = chMap.get(btn.dataset.boss!);
        if (!ch) return;
        this.bossModal.open(ch, this.state, 'boss', async (chapterId, scorePct) => {
          await bookApi.completeLesson(chapterId, {
            kind: 'boss',
            score: scorePct,
            maxScore: 100,
            passed: true,
            chapterBossId: chapterId
          });
          await this.ensureCertificateIssued(chapterId, ch.chapterTitle);
          void this.pushProgressToBackend();
          this.updateGamificationHud();
          this.renderLearningPath();
        });
      });
    });

    host.querySelectorAll<HTMLButtonElement>('.path-placement-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const ch = chMap.get(btn.dataset.chid!);
        if (!ch) return;
        this.bossModal.open(ch, this.state, 'placement', async (chapterId, scorePct) => {
          await bookApi.completeLesson(chapterId, {
            kind: 'placement',
            score: scorePct,
            maxScore: 100,
            passed: true,
            chapterBossId: chapterId
          });
          await this.ensureCertificateIssued(chapterId, ch.chapterTitle);
          void this.pushProgressToBackend();
          this.updateGamificationHud();
          this.renderLearningPath();
        });
      });
    });

    host.querySelectorAll<HTMLButtonElement>('.path-cert-btn').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const ch = chMap.get(btn.dataset.chid!);
        if (!ch) return;
        await this.ensureCertificateIssued(ch.chapterId, ch.chapterTitle);
        this.openCertificatesModal(ch.chapterId);
      });
    });
  }

  private async ensureCertificateIssued(chapterId: string, chapterTitle: string): Promise<LocalCertificate> {
    const existing = this.state.certificates.find((c) => c.chapterId === chapterId);
    if (existing) return existing;

    const res = await bookApi.requestCertificate(chapterId);
    if (res.ok && res.data?.certificate) {
      const c = res.data.certificate;
      const local: LocalCertificate = {
        code: c.code,
        displayName: c.displayName,
        chapterId: c.chapterId,
        chapterTitle: c.chapterTitle,
        issuedAt: c.issuedAt
      };
      this.state.certificates.push(local);
      saveBookState(this.state);
      return local;
    }

    const tag = chapterId === 'toan-khoa' ? 'FULL' : chapterId.replace('chuong-', 'CH');
    const rnd = Math.random().toString(16).slice(2, 8).toUpperCase();
    const local: LocalCertificate = {
      code: `PY-${tag}-${new Date().getFullYear()}-${rnd}`,
      displayName: this.currentUser.displayName || 'Học viên',
      chapterId,
      chapterTitle,
      issuedAt: new Date().toISOString()
    };
    this.state.certificates.push(local);
    saveBookState(this.state);
    return local;
  }

  // ==================== CERTIFICATES & BADGES MODAL ====================
  private openCertificatesModal(previewChapterId?: string): void {
    const backdrop = this.root.querySelector('#cert-backdrop')!;
    const body = this.root.querySelector<HTMLElement>('#cert-modal-body')!;
    const chapters = getChapters().filter((c) => c.chapterId !== 'phu-luc');
    const allTenDone = chapters.every((c) => this.state.bossPassed.includes(c.chapterId));
    const displayName = this.currentUser.displayName;

    const allCertSlots = [
      ...chapters.map((c) => ({
        id: c.chapterId,
        title: c.chapterTitle,
        isFull: false,
        unlocked: this.state.bossPassed.includes(c.chapterId)
      })),
      { id: 'toan-khoa', title: 'Toàn khóa lập trình Python THCS', isFull: true, unlocked: allTenDone }
    ];

    const selectedCert =
      (previewChapterId && this.state.certificates.find((c) => c.chapterId === previewChapterId)) ||
      this.state.certificates[this.state.certificates.length - 1] ||
      null;

    body.innerHTML = `
      <div class="cert-section">
        <h4>🏅 Huy hiệu đã mở khóa (${this.state.badges.length}/${BADGE_CATALOG.length})</h4>
        <div class="badges-grid">
          ${BADGE_CATALOG.map((b) => {
            const has = this.state.badges.includes(b.id);
            return `
              <div class="badge-tile ${has ? 'is-earned' : ''}">
                <span class="badge-ico">${b.icon}</span>
                <div><strong>${escapeHtml(b.name)}</strong><small>${escapeHtml(b.desc)}</small></div>
              </div>
            `;
          }).join('')}
        </div>
      </div>

      <div class="cert-section">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
          <h4 style="margin:0;">📜 Giấy chứng nhận khóa học (10 chương + Toàn khóa)</h4>
          <div style="display:flex;gap:6px;align-items:center;">
            <label style="font-size:0.8rem;">Họ tên in trên chứng nhận:</label>
            <input type="text" id="cert-name-input" class="fill-input" style="max-width:200px;padding:5px 9px;" value="${escapeHtml(displayName)}" />
          </div>
        </div>
        <div class="cert-slots-grid">
          ${allCertSlots
            .map(
              (s) => `
            <button type="button" class="cert-slot-btn ${s.unlocked ? 'is-unlocked' : ''} ${s.isFull ? 'is-full' : ''}" data-cslot="${s.id}" data-ctitle="${escapeHtml(s.title)}" ${s.unlocked ? '' : 'disabled'}>
              <span>${s.unlocked ? '🎓' : '🔒'}</span>
              <span>${escapeHtml(s.title)}</span>
            </button>
          `
            )
            .join('')}
        </div>
      </div>

      <div class="cert-preview-box">
        <canvas id="cert-canvas" class="cert-canvas"></canvas>
        <div class="cert-actions">
          <button type="button" class="btn btn-primary btn-sm" id="cert-dl-png">⬇ Tải ảnh PNG (A4 ngang)</button>
          <button type="button" class="btn btn-amber btn-sm" id="cert-print-pdf">🖨️ In / Lưu PDF (A4 ngang)</button>
        </div>
      </div>

      <div class="cert-section cert-lookup">
        <h4>🔍 Tra cứu mã chứng nhận</h4>
        <div class="fill-row">
          <input type="text" id="cert-lookup-input" class="fill-input" placeholder="Nhập mã (ví dụ: PY-CH03-2026-...)" />
          <button type="button" class="btn btn-primary btn-sm" id="cert-lookup-btn">Tra cứu</button>
        </div>
        <div id="cert-lookup-res"></div>
      </div>
    `;

    backdrop.classList.remove('hidden');

    const canvas = body.querySelector<HTMLCanvasElement>('#cert-canvas')!;
    const nameInput = body.querySelector<HTMLInputElement>('#cert-name-input')!;
    let currentDrawn: LocalCertificate =
      selectedCert ?? {
        code: 'PY-CH00-2026-0000',
        displayName,
        chapterId: 'chuong-00',
        chapterTitle: 'Chương 0. Làm quen với lập trình',
        issuedAt: new Date().toISOString()
      };

    const redraw = () => {
      const studentName = nameInput.value.trim() || displayName;
      const d = new Date(currentDrawn.issuedAt);
      const dateStr = `${String(d.getDate()).padStart(2, '0')}/${String(d.getMonth() + 1).padStart(2, '0')}/${d.getFullYear()}`;
      void drawCertificateCanvas(canvas, {
        studentName,
        chapterTitle: currentDrawn.chapterTitle,
        issuedDate: dateStr,
        code: currentDrawn.code,
        isFullCourse: currentDrawn.chapterId === 'toan-khoa'
      });
    };
    redraw();
    nameInput.addEventListener('input', redraw);

    body.querySelectorAll<HTMLButtonElement>('.cert-slot-btn.is-unlocked').forEach((btn) => {
      btn.addEventListener('click', async () => {
        currentDrawn = await this.ensureCertificateIssued(btn.dataset.cslot!, btn.dataset.ctitle!);
        redraw();
      });
    });

    body.querySelector('#cert-dl-png')?.addEventListener('click', () => {
      downloadCertificatePNG(canvas, `chung-nhan-ai-robotic-${currentDrawn.chapterId}-${currentDrawn.code}`);
    });
    body.querySelector('#cert-print-pdf')?.addEventListener('click', () => {
      printCertificatePDF(canvas, `Giấy chứng nhận - ${currentDrawn.chapterTitle}`);
    });

    body.querySelector('#cert-lookup-btn')?.addEventListener('click', async () => {
      const code = body.querySelector<HTMLInputElement>('#cert-lookup-input')!.value.trim();
      const resBox = body.querySelector<HTMLElement>('#cert-lookup-res')!;
      if (!code) return;
      resBox.innerHTML = '<div class="muted-note">Đang tra cứu...</div>';

      const apiRes = await bookApi.verifyCertificate(code);
      if (apiRes.ok && apiRes.data?.certificate) {
        const c = apiRes.data.certificate;
        resBox.innerHTML = `<div class="fb-good">✅ <strong>Hợp lệ (Trung tâm AI Robotic)!</strong> Học viên: <strong>${escapeHtml(c.displayName)}</strong> · Khóa: ${escapeHtml(c.chapterTitle)} · Mã: <code>${escapeHtml(c.code)}</code></div>`;
        return;
      }
      const localMatch = this.state.certificates.find((c) => c.code.toUpperCase() === code.toUpperCase());
      if (localMatch) {
        resBox.innerHTML = `<div class="fb-info">✅ <strong>Tìm thấy trong máy này!</strong> Học viên: <strong>${escapeHtml(localMatch.displayName)}</strong> · Khóa: ${escapeHtml(localMatch.chapterTitle)} · Mã: <code>${escapeHtml(localMatch.code)}</code></div>`;
      } else {
        resBox.innerHTML = `<div class="fb-gentle">❌ Không tìm thấy chứng nhận với mã "${escapeHtml(code)}".</div>`;
      }
    });
  }

  // ==================== ACCOUNT / PROFILE MODAL ====================
  private openAuthModal(): void {
    const backdrop = this.root.querySelector('#auth-backdrop')!;
    const body = this.root.querySelector<HTMLElement>('#auth-modal-body')!;
    const u = this.currentUser;
    const roleLabel = u.role === 'admin' ? 'Quản trị viên (Admin)' : 'Học sinh';
    const classLine =
      u.role === 'student'
        ? u.classCode
          ? `Lớp học: <strong>${escapeHtml(u.className || '')}</strong> (Mã lớp: <code>${escapeHtml(u.classCode)}</code>)`
          : 'Lớp học: <em>Chưa tham gia lớp (liên hệ giáo viên Trung tâm AI Robotic để nhận mã lớp)</em>'
        : 'Quyền quản lý lớp học, mã lớp và học sinh.';

    body.innerHTML = `
      <div class="fb-info" style="margin-top:0;">
        <div><strong>${escapeHtml(u.displayName)}</strong> (<code>@${escapeHtml(u.username)}</code>)</div>
        <div style="margin-top:4px;">Vai trò: <strong>${roleLabel}</strong></div>
        <div style="margin-top:4px;">${classLine}</div>
      </div>
      <div style="display:flex;gap:8px;margin-top:14px;flex-wrap:wrap;">
        <button type="button" class="btn btn-primary btn-sm" id="auth-sync-now">🔄 Đồng bộ tiến độ ngay</button>
        ${this.onBackToAdmin ? `<button type="button" class="btn btn-amber btn-sm" id="auth-go-admin">🏫 Về Bảng Quản trị</button>` : ''}
        <button type="button" class="btn btn-ghost btn-sm" id="auth-logout" style="color:#b91c1c;">Đăng xuất</button>
      </div>
      <div id="auth-msg" class="muted-note"></div>
    `;

    body.querySelector('#auth-sync-now')?.addEventListener('click', async () => {
      await this.pushProgressToBackend();
      body.querySelector('#auth-msg')!.textContent = '✅ Đã đồng bộ tiến độ thành công!';
    });
    body.querySelector('#auth-go-admin')?.addEventListener('click', () => {
      backdrop.classList.add('hidden');
      this.onBackToAdmin?.();
    });
    body.querySelector('#auth-logout')?.addEventListener('click', () => {
      backdrop.classList.add('hidden');
      this.onLogout();
    });

    backdrop.classList.remove('hidden');
  }

  private renderSummaryTab(host: HTMLElement, lesson: LessonData): void {
    const sum = lesson.summary;
    if (!sum) return;
    const prog = getLessonProgress(this.state, lesson.id);

    host.innerHTML = `
      <div class="keycards-grid">
        ${sum.keyCards
          .map(
            (kc) => `
          <div class="keycard">
            <div class="keycard-title">🗂 ${escapeHtml(kc.title)}</div>
            <p>${escapeHtml(kc.content)}</p>
            ${kc.code ? `<pre class="book-code mini"><code>${escapeHtml(kc.code)}</code></pre>` : ''}
          </div>
        `
          )
          .join('')}
      </div>
      <div id="selfcheck-host"></div>
    `;

    renderSelfCheckQuiz(host.querySelector('#selfcheck-host')!, sum.selfCheck, prog.selfCheckBest, (score) => {
      if (score > prog.selfCheckBest) prog.selfCheckBest = score;
      if (score >= 4) {
        prog.completed = true;
        awardXPAndTouchStreak(this.state, 20);
      }
      this.state.progress[lesson.id] = prog;
      saveBookState(this.state);
      void bookApi.completeLesson(lesson.id, {
        kind: 'lesson',
        score,
        maxScore: sum.selfCheck.length,
        passed: score >= 4
      });
      void this.pushProgressToBackend();
      this.updateHeaderMeta();
      this.renderGoalStrip();
      this.renderTabs();
    });
  }

  private renderAppendixTable(host: HTMLElement, lesson: LessonData): void {
    const app = lesson.appendixData;
    if (!app) return;

    if (app.kind === 'syntax' && app.syntaxRows) {
      host.innerHTML = `
        <div class="appendix-table-wrap">
          <table class="appendix-table">
            <thead><tr><th>Nhóm</th><th>Cú pháp</th><th>Ý nghĩa &amp; Ví dụ</th></tr></thead>
            <tbody>
              ${app.syntaxRows
                .map(
                  (r) => `
                <tr>
                  <td><strong>${escapeHtml(r.category)}</strong></td>
                  <td><code>${escapeHtml(r.syntax)}</code></td>
                  <td>${escapeHtml(r.meaning)}<br/><code class="ex-inline">${escapeHtml(r.example)}</code></td>
                </tr>
              `
                )
                .join('')}
            </tbody>
          </table>
        </div>
      `;
    } else if (app.kind === 'errors' && app.errorRows) {
      host.innerHTML = app.errorRows
        .map(
          (r) => `
        <div class="mistake-card">
          <div class="mistake-card-head">
            <strong>${escapeHtml(r.errorType)}</strong>
            <span>${escapeHtml(r.vietnamese)}</span>
          </div>
          <p class="book-para">${escapeHtml(r.cause)}</p>
          <div class="mistake-compare">
            <div><span class="badge-bad">Sai</span><pre class="book-code mini"><code>${escapeHtml(r.badCode)}</code></pre></div>
            <div><span class="badge-ok">Sửa</span><pre class="book-code mini"><code>${escapeHtml(r.fixCode)}</code></pre></div>
          </div>
        </div>
      `
        )
        .join('');
    } else if (app.kind === 'glossary' && app.glossaryRows) {
      host.innerHTML = `
        <div class="glossary-grid full">
          ${app.glossaryRows
            .map(
              (g) => `
            <div class="glossary-chip">
              <strong>${escapeHtml(g.term)}</strong> — ${escapeHtml(g.vietnamese)}
              ${g.note ? `<small>${escapeHtml(g.note)}</small>` : ''}
            </div>
          `
            )
            .join('')}
        </div>
      `;
    }
  }

  // MỤC LỤC: MỞ SẴN TOÀN BỘ CHƯƠNG (kéo ra hết!)
  private openTOC(): void {
    const chapters = getChapters();
    const all = getAllLessons();
    const completedCount = all.filter((l) => isLessonNodePassed(l, this.state.progress[l.id])).length;
    const totalStars = all.reduce((acc, l) => acc + computeLessonStars(l, this.state.progress[l.id]), 0);
    const maxStars = all.length * 3;

    this.root.querySelector('#toc-progress-summary')!.textContent =
      `Hoàn thành ${completedCount}/${all.length} bài · ${totalStars}/${maxStars} ★ · ${this.state.xp} XP`;
    (this.root.querySelector('#toc-progress-fill') as HTMLElement).style.width =
      `${Math.round((completedCount / Math.max(1, all.length)) * 100)}%`;

    const listEl = this.root.querySelector('#toc-list')!;
    listEl.innerHTML = chapters
      .map(
        (ch) => `
      <details class="toc-chapter" open>
        <summary class="toc-ch-title">${escapeHtml(ch.chapterTitle)} ${this.state.bossPassed.includes(ch.chapterId) ? '👑' : ''}</summary>
        <div class="toc-ch-lessons">
          ${ch.lessons
            .map((l) => {
              const prog = this.state.progress[l.id];
              const stars = computeLessonStars(l, prog);
              const isCur = this.activeView === 'book' && l.id === this.currentLesson.id;
              return `
              <button type="button" class="toc-item ${isCur ? 'is-current' : ''}" data-lid="${l.id}">
                <span class="toc-item-tick">${isLessonNodePassed(l, prog) ? '✅' : prog?.visited ? '📖' : '○'}</span>
                <span class="toc-item-name">${escapeHtml(l.title)}</span>
                <span class="toc-item-stars">${'★'.repeat(stars)}${'☆'.repeat(3 - stars)}</span>
              </button>
            `;
            })
            .join('')}
        </div>
      </details>
    `
      )
      .join('');

    listEl.querySelectorAll<HTMLButtonElement>('.toc-item').forEach((btn) => {
      btn.addEventListener('click', () => {
        const lid = btn.dataset.lid!;
        this.closeTOC();
        this.openLesson(lid, undefined, true);
      });
    });

    this.root.querySelector('#toc-backdrop')?.classList.remove('hidden');
  }

  private closeTOC(): void {
    this.root.querySelector('#toc-backdrop')?.classList.add('hidden');
  }

  private renderSearchResults(query: string): void {
    const box = this.root.querySelector('#search-results')!;
    if (!query.trim()) {
      box.innerHTML =
        '<div class="muted-note">Gõ từ khóa bất kỳ (ví dụ: <code>range</code>, <code>dict</code>, <code>Caesar</code>, <code>Eratosthenes</code>, <code>SyntaxError</code>).</div>';
      return;
    }
    const hits = searchLessons(query);
    if (hits.length === 0) {
      box.innerHTML = '<div class="muted-note">Không tìm thấy nội dung phù hợp. Thử từ khóa ngắn hơn nhé!</div>';
      return;
    }
    box.innerHTML = hits
      .map(
        (h) => `
      <button type="button" class="search-hit" data-lid="${h.lesson.id}">
        <div class="search-hit-title">${escapeHtml(h.lesson.title)}</div>
        <div class="search-hit-meta">${escapeHtml(h.matchedIn)}</div>
        <div class="search-hit-snippet">${escapeHtml(h.snippet)}</div>
      </button>
    `
      )
      .join('');

    box.querySelectorAll<HTMLButtonElement>('.search-hit').forEach((btn) => {
      btn.addEventListener('click', () => {
        this.root.querySelector('#search-backdrop')?.classList.add('hidden');
        this.openLesson(btn.dataset.lid!, undefined, true);
      });
    });
  }

  private toggleCurrentBookmark(): void {
    const id = this.currentLesson.id;
    const idx = this.state.bookmarks.indexOf(id);
    if (idx >= 0) this.state.bookmarks.splice(idx, 1);
    else this.state.bookmarks.push(id);
    saveBookState(this.state);
    this.updateHeaderMeta();
  }

  private openBookmarksModal(): void {
    const list = this.root.querySelector('#bm-list')!;
    if (this.state.bookmarks.length === 0) {
      list.innerHTML =
        '<div class="muted-note">Em chưa đánh dấu trang nào. Bấm biểu tượng ☆ ở góc phải bài học để lưu nhanh nhé!</div>';
    } else {
      list.innerHTML = this.state.bookmarks
        .map((id) => getLessonById(id))
        .filter((l): l is LessonData => Boolean(l))
        .map(
          (l) => `
        <button type="button" class="search-hit" data-lid="${l.id}">
          <div class="search-hit-title">🔖 ${escapeHtml(l.title)}</div>
          <div class="search-hit-meta">${escapeHtml(l.chapterTitle)}</div>
        </button>
      `
        )
        .join('');
      list.querySelectorAll<HTMLButtonElement>('.search-hit').forEach((btn) => {
        btn.addEventListener('click', () => {
          this.root.querySelector('#bm-backdrop')?.classList.add('hidden');
          this.openLesson(btn.dataset.lid!, undefined, true);
        });
      });
    }
    this.root.querySelector('#bm-backdrop')?.classList.remove('hidden');
  }
}
