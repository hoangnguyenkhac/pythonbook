import type { BookStorageState, ChapterGroup, CodingExercise } from '../types';
import { awardXPAndTouchStreak, saveBookState } from '../book/storage';
import { pythonRunner } from '../runner/pythonRunner';
import { playGentleHint, playSuccessChime } from '../book/sound';

interface BossQuestion {
  prompt: string;
  code?: string;
  options: string[];
  answerIndex: number;
  explanation: string;
}

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export class BossChallengeModal {
  private root: HTMLElement;

  constructor(host: HTMLElement) {
    this.root = document.createElement('div');
    this.root.className = 'notebook-backdrop hidden';
    host.appendChild(this.root);
  }

  open(
    chapter: ChapterGroup,
    state: BookStorageState,
    mode: 'boss' | 'placement',
    onPassed: (chapterId: string, scorePct: number) => void
  ): void {
    const questions = this.collectQuestions(chapter, mode === 'boss' ? 10 : 5);
    const codeTasks = this.collectCodingTasks(chapter, mode === 'boss' ? 2 : 1);
    const answers = new Array<number>(questions.length).fill(-1);
    const codeSolved = new Set<string>();
    let quizScore = 0;
    let quizGraded = false;

    const title =
      mode === 'boss'
        ? `👑 Trùm cuối ${chapter.chapterTitle}`
        : `⚡ Thi vượt cấp mở nhanh ${chapter.chapterTitle}`;
    const ruleText =
      mode === 'boss'
        ? `Đạt từ 80% (${Math.ceil(questions.length * 0.8)}/${questions.length} câu) VÀ vượt qua cả ${codeTasks.length} bài code để nhận Giấy chứng nhận chương!`
        : `Dành cho bạn đã biết trước: đạt từ 80% (${Math.ceil(questions.length * 0.8)}/${questions.length} câu) và qua ${codeTasks.length} bài code để mở ngay chương kế tiếp!`;

    this.root.innerHTML = `
      <div class="notebook-modal boss-modal" role="dialog" aria-modal="true">
        <div class="notebook-header" style="background:linear-gradient(135deg,#451a03,#7c2d12);">
          <div class="notebook-title-wrap">
            <span class="notebook-badge">${mode === 'boss' ? 'TRÙM CUỐI CHƯƠNG' : 'VƯỢT CẤP'}</span>
            <div>
              <h3 class="notebook-title">${escapeHtml(title)}</h3>
              <p class="notebook-subtitle" style="color:#fde68a;">${escapeHtml(ruleText)}</p>
            </div>
          </div>
          <button type="button" class="btn-icon" id="boss-close">✕</button>
        </div>

        <div class="boss-body">
          <section class="boss-col">
            <div class="boss-sec-head">
              <h4>Phần 1: Trắc nghiệm tổng hợp (${questions.length} câu)</h4>
              <span class="best-pill" id="boss-quiz-status">Chưa chấm</span>
            </div>
            <div class="boss-q-list">
              ${questions
                .map(
                  (q, qi) => `
                <div class="sc-item">
                  <div class="sc-q"><strong>Câu ${qi + 1}:</strong> ${escapeHtml(q.prompt)}</div>
                  ${q.code ? `<pre class="book-code mini"><code>${escapeHtml(q.code)}</code></pre>` : ''}
                  <div class="sc-opts">
                    ${q.options
                      .map(
                        (opt, oi) => `
                      <button type="button" class="sc-opt-btn boss-opt" data-qi="${qi}" data-oi="${oi}">
                        ${String.fromCharCode(65 + oi)}. ${escapeHtml(opt)}
                      </button>
                    `
                      )
                      .join('')}
                  </div>
                </div>
              `
                )
                .join('')}
            </div>
            <button type="button" class="btn btn-primary" id="boss-grade-quiz" style="margin-top:8px;">✓ Chấm Phần 1 (${questions.length} câu)</button>
          </section>

          <section class="boss-col">
            <div class="boss-sec-head">
              <h4>Phần 2: Thực chiến viết code (${codeTasks.length} bài)</h4>
              <span class="best-pill" id="boss-code-status">0/${codeTasks.length} bài đạt</span>
            </div>
            <div class="boss-code-list">
              ${codeTasks
                .map(
                  (ex, idx) => `
                <div class="boss-code-card" data-cid="${ex.id}">
                  <div class="apply-head">
                    <strong>Bài code ${idx + 1}: ${escapeHtml(ex.title)}</strong>
                    <span class="solved-pill" id="boss-cst-${ex.id}">Chưa chấm</span>
                  </div>
                  <p class="book-para" style="font-size:0.84rem;">${escapeHtml(ex.prompt).replace(/\n/g, '<br/>')}</p>
                  <textarea class="boss-code-area" id="boss-ta-${ex.id}" rows="6">${escapeHtml(ex.starterCode)}</textarea>
                  <div style="display:flex;gap:8px;align-items:center;margin-top:6px;">
                    <button type="button" class="btn btn-success btn-sm boss-run-code" data-cid="${ex.id}">▶ Chạy &amp; Chấm bài ${idx + 1}</button>
                    <small class="nb-mini-tip" id="boss-msg-${ex.id}">${ex.tests.length} bộ test</small>
                  </div>
                </div>
              `
                )
                .join('')}
            </div>
            <div class="boss-final-box" id="boss-final-box">
              Hoàn thành cả Phần 1 (≥80%) và Phần 2 (${codeTasks.length}/${codeTasks.length} bài code) để chiến thắng!
            </div>
          </section>
        </div>
      </div>
    `;

    this.root.classList.remove('hidden');
    document.body.style.overflow = 'hidden';

    const close = () => {
      this.root.classList.add('hidden');
      document.body.style.overflow = '';
    };
    this.root.querySelector('#boss-close')?.addEventListener('click', close);

    const checkVictory = () => {
      const pct = questions.length > 0 ? Math.round((quizScore / questions.length) * 100) : 100;
      const quizOk = quizGraded && pct >= 80;
      const codeOk = codeSolved.size === codeTasks.length;
      const finalBox = this.root.querySelector<HTMLElement>('#boss-final-box')!;
      if (quizOk && codeOk) {
        if (!state.bossPassed.includes(chapter.chapterId)) {
          state.bossPassed.push(chapter.chapterId);
        }
        const xp = mode === 'boss' ? 80 : 40;
        awardXPAndTouchStreak(state, xp);
        saveBookState(state);
        playSuccessChime();
        finalBox.className = 'boss-final-box is-win';
        finalBox.innerHTML = `🏆 <strong>CHIẾN THẮNG!</strong> Đạt ${pct}% trắc nghiệm và ${codeTasks.length}/${codeTasks.length} bài code (+${xp} XP)! Em đã mở khóa Giấy chứng nhận cho <strong>${escapeHtml(chapter.chapterTitle)}</strong>!`;
        onPassed(chapter.chapterId, pct);
      } else {
        finalBox.innerHTML = `Tiến độ hiện tại: Trắc nghiệm <strong>${quizGraded ? `${pct}%` : 'chưa chấm'}</strong> (cần ≥80%) · Code <strong>${codeSolved.size}/${codeTasks.length}</strong> bài đạt.`;
      }
    };

    // Quiz selection
    this.root.querySelectorAll<HTMLButtonElement>('.boss-opt').forEach((btn) => {
      btn.addEventListener('click', () => {
        const qi = Number(btn.dataset.qi);
        const oi = Number(btn.dataset.oi);
        answers[qi] = oi;
        this.root.querySelectorAll<HTMLButtonElement>(`.boss-opt[data-qi="${qi}"]`).forEach((b) => {
          b.classList.toggle('is-selected', Number(b.dataset.oi) === oi);
        });
      });
    });

    this.root.querySelector('#boss-grade-quiz')?.addEventListener('click', () => {
      quizScore = 0;
      quizGraded = true;
      questions.forEach((q, qi) => {
        const chosen = answers[qi];
        const ok = chosen === q.answerIndex;
        if (ok) quizScore += 1;
        this.root.querySelectorAll<HTMLButtonElement>(`.boss-opt[data-qi="${qi}"]`).forEach((b) => {
          const oi = Number(b.dataset.oi);
          b.classList.remove('is-correct', 'is-wrong');
          if (oi === q.answerIndex) b.classList.add('is-correct');
          else if (oi === chosen && !ok) b.classList.add('is-wrong');
        });
      });
      const pct = Math.round((quizScore / Math.max(1, questions.length)) * 100);
      const st = this.root.querySelector<HTMLElement>('#boss-quiz-status')!;
      st.textContent = `${quizScore}/${questions.length} (${pct}%)`;
      if (pct >= 80) playSuccessChime();
      else playGentleHint();
      checkVictory();
    });

    // Coding tasks grading via Pyodide
    const taskMap = new Map(codeTasks.map((t) => [t.id, t]));
    this.root.querySelectorAll<HTMLButtonElement>('.boss-run-code').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const cid = btn.dataset.cid!;
        const task = taskMap.get(cid)!;
        const ta = this.root.querySelector<HTMLTextAreaElement>(`#boss-ta-${cid}`)!;
        const msg = this.root.querySelector<HTMLElement>(`#boss-msg-${cid}`)!;
        const cst = this.root.querySelector<HTMLElement>(`#boss-cst-${cid}`)!;
        btn.disabled = true;
        msg.textContent = 'Đang chạy Python chấm test...';

        const results = await pythonRunner.runTests(ta.value, task.tests, task.virtualFiles);
        const passCnt = results.filter((r) => r.passed).length;
        const allOk = passCnt === task.tests.length;
        btn.disabled = false;

        if (allOk) {
          codeSolved.add(cid);
          cst.textContent = `✅ ${passCnt}/${task.tests.length} đạt`;
          msg.textContent = 'Hoàn hảo — vượt qua toàn bộ test!';
          playSuccessChime();
        } else {
          const firstFail = results.find((r) => !r.passed);
          cst.textContent = `❌ ${passCnt}/${task.tests.length}`;
          msg.textContent = firstFail?.error
            ? firstFail.error
            : `Test ${firstFail?.index}: kỳ vọng "${firstFail?.expected}", nhận "${firstFail?.actual?.trim() || ''}"`;
          playGentleHint();
        }
        this.root.querySelector<HTMLElement>('#boss-code-status')!.textContent = `${codeSolved.size}/${codeTasks.length} bài đạt`;
        checkVictory();
      });
    });
  }

  private collectQuestions(chapter: ChapterGroup, count: number): BossQuestion[] {
    const pool: BossQuestion[] = [];
    for (const l of chapter.lessons) {
      if (l.warmup) {
        pool.push({
          prompt: `[${l.id}] ${l.warmup.question}`,
          code: l.warmup.code,
          options: l.warmup.options,
          answerIndex: l.warmup.answerIndex,
          explanation: l.warmup.explanation
        });
      }
      for (const q of l.summary?.selfCheck ?? []) {
        pool.push({
          prompt: `[${l.id}] ${q.question}`,
          options: q.options,
          answerIndex: q.answerIndex,
          explanation: q.explanation
        });
      }
      for (const ad of l.applyExercises) {
        if (ad.type === 'mcq' && ad.options && ad.answerIndex !== undefined) {
          pool.push({
            prompt: `[${l.id}] ${ad.prompt}`,
            code: ad.code,
            options: ad.options,
            answerIndex: ad.answerIndex,
            explanation: ad.explanation
          });
        }
      }
    }
    // For chapters with fewer than `count` questions (e.g. Chapter 9 projects), add review questions
    if (pool.length === 0) {
      pool.push(
        {
          prompt: 'Khi làm dự án Python nhiều chức năng, cách tổ chức tốt nhất là gì?',
          options: ['Viết tất cả trong 1 dòng', 'Chia nhỏ thành các hàm (def) rõ ràng và bắt lỗi bằng try–except', 'Dùng biến global cho mọi thứ', 'Không cần kiểm thử'],
          answerIndex: 1,
          explanation: 'Chia hàm giúp code dễ đọc, dễ kiểm thử và mở rộng.'
        },
        {
          prompt: 'Để lưu danh sách học sinh kèm điểm số và xếp hạng dễ dàng, nên dùng cấu trúc nào?',
          options: ['list các tuple/dict kết hợp sorted(key=...)', 'chỉ 1 số nguyên', 'chỉ 1 biến bool', 'không lưu được'],
          answerIndex: 0,
          explanation: 'list các dict/tuple kết hợp sorted() là chuẩn mực trong Python.'
        }
      );
    }
    return pool.slice(0, Math.min(count, pool.length));
  }

  private collectCodingTasks(chapter: ChapterGroup, count: number): CodingExercise[] {
    const lt: CodingExercise[] = [];
    const others: CodingExercise[] = [];
    for (const l of chapter.lessons) {
      for (const ex of l.codingExercises) {
        if (ex.level === 'luyen-tap' || ex.level === 'du-an') lt.push(ex);
        else others.push(ex);
      }
    }
    return [...lt, ...others].slice(0, count);
  }
}

