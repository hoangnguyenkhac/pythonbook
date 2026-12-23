import { EditorView, basicSetup } from 'codemirror';
import { python } from '@codemirror/lang-python';
import { oneDark } from '@codemirror/theme-one-dark';
import { EditorState } from '@codemirror/state';
import { indentUnit } from '@codemirror/language';
import type { BookStorageState, CodingExercise, LessonData, TurtleCommand } from '../types';
import { awardXPAndTouchStreak, getLessonProgress, saveBookState } from '../book/storage';
import { pythonRunner } from './pythonRunner';
import { playGentleHint, playSuccessChime } from '../book/sound';

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export interface InlinePracticeCallbacks {
  onExpandFullNotebook: (exercise: CodingExercise) => void;
  onGraded: (exercise: CodingExercise, passedAll: boolean, score: number, usedHint: boolean) => void;
}

export interface InlinePracticeOptions {
  initialFilter?: string;
  initialExerciseId?: string;
}

/**
 * Studio Luyện tập & Chấm điểm TRỰC TIẾP NGAY TRÊN TRANG SÁCH:
 * Học sinh chọn bài, viết code Python ngay tại quyển sách, bấm Chạy thử hoặc Chấm điểm,
 * xem ngay điểm số (0..100), chi tiết từng bộ test và gợi ý 3 mức mà không cần rời khỏi trang sách!
 */
export class InlineBookPractice {
  private editorView: EditorView | null = null;

  dispose(): void {
    if (this.editorView) {
      this.editorView.destroy();
      this.editorView = null;
    }
  }

  mount(
    host: HTMLElement,
    lesson: LessonData,
    state: BookStorageState,
    callbacks: InlinePracticeCallbacks,
    options?: InlinePracticeOptions
  ): void {
    this.dispose();
    const exercises = lesson.codingExercises;
    if (exercises.length === 0) {
      host.innerHTML = '<p class="muted-note">Bài này không có bài tập viết code.</p>';
      return;
    }

    let levelFilter: string = options?.initialFilter ?? 'all';
    if (levelFilter !== 'all' && !exercises.some((e) => e.level === levelFilter)) {
      levelFilter = 'all';
    }
    let selectedIdx = 0;
    if (options?.initialExerciseId) {
      const idx = exercises.findIndex((e) => e.id === options.initialExerciseId);
      if (idx >= 0) selectedIdx = idx;
    } else if (levelFilter !== 'all') {
      const progInit = getLessonProgress(state, lesson.id);
      const firstUnsolved = exercises.findIndex((e) => e.level === levelFilter && !progInit.codingSolved.includes(e.id));
      const firstMatch = exercises.findIndex((e) => e.level === levelFilter);
      selectedIdx = firstUnsolved >= 0 ? firstUnsolved : Math.max(0, firstMatch);
    }
    let hintLevel = 0;
    let busy = false;
    let vfiles: Record<string, string> = {};

    const levelLabels: Record<string, string> = {
      'luyen-tap': 'Luyện tập',
      'sua-loi': '🐞 Sửa lỗi',
      'hoan-thien': '🧩 Hoàn thiện',
      'nang-cao': '🏆 Nâng cao',
      'du-an': 'Dự án',
      'de-thi': 'Đề tổng hợp'
    };

    const presentLevels = Array.from(new Set(exercises.map((e) => e.level)));

    const renderAll = () => {
      this.dispose();
      const filteredIndices = exercises
        .map((e, i) => ({ e, i }))
        .filter(({ e }) => levelFilter === 'all' || e.level === levelFilter);
      if (!filteredIndices.some((x) => x.i === selectedIdx) && filteredIndices.length > 0) {
        selectedIdx = filteredIndices[0].i;
      }
      const ex = exercises[selectedIdx];
      hintLevel = 0;
      vfiles = { ...(ex.virtualFiles ?? {}) };
      const prog = getLessonProgress(state, lesson.id);
      const savedKey = `${lesson.id}:${ex.id}`;
      const codeVal = state.savedCode[savedKey] ?? ex.starterCode;
      const grade = prog.exerciseGrades?.[ex.id];
      const solvedCount = exercises.filter((e) => prog.codingSolved.includes(e.id)).length;
      const avgScore = Math.round(
        exercises.reduce((acc, e) => acc + (prog.exerciseGrades?.[e.id]?.score ?? (prog.codingSolved.includes(e.id) ? 100 : 0)), 0) /
          exercises.length
      );

      host.innerHTML = `
        <div class="inline-studio">
          <div class="studio-scorebar">
            <div>
              <strong>✍️ Khu luyện tập &amp; thử thách ngay trên sách (${exercises.length} bài)</strong>
              <div class="studio-sub">Đã vượt qua <strong>${solvedCount}/${exercises.length}</strong> thử thách · Điểm trung bình bài này: <strong>${avgScore}/100</strong></div>
            </div>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              <button type="button" class="btn-xs" id="in-random" title="Chọn ngẫu nhiên 1 thử thách chưa làm">🎲 Thử thách ngẫu nhiên</button>
              <button type="button" class="btn-xs" id="in-expand" title="Mở Sổ tay code toàn màn hình">⛶ Mở rộng</button>
            </div>
          </div>

          ${
            presentLevels.length > 1
              ? `
            <div class="studio-filter-row">
              <button type="button" class="filter-chip ${levelFilter === 'all' ? 'is-active' : ''}" data-lf="all">Tất cả (${exercises.length})</button>
              ${presentLevels
                .map((lv) => {
                  const cnt = exercises.filter((e) => e.level === lv).length;
                  return `<button type="button" class="filter-chip ${levelFilter === lv ? 'is-active' : ''}" data-lf="${lv}">${levelLabels[lv] || lv} (${cnt})</button>`;
                })
                .join('')}
            </div>
          `
              : ''
          }

          <div class="studio-ex-pills">
            ${filteredIndices
              .map(({ e: item, i }) => {
                const isSolved = prog.codingSolved.includes(item.id);
                const g = prog.exerciseGrades?.[item.id];
                const badge = isSolved ? '✅' : g ? `${g.score}đ` : '';
                const icon = item.level === 'sua-loi' ? '🐞' : item.level === 'hoan-thien' ? '🧩' : item.level === 'nang-cao' ? '🏆' : '📘';
                return `
                  <button type="button" class="ex-pill ${i === selectedIdx ? 'is-active' : ''} ${isSolved ? 'is-done' : ''}" data-i="${i}">
                    <span>${icon} ${i + 1}. ${escapeHtml(item.title.slice(0, 24))}${item.title.length > 24 ? '…' : ''}</span>
                    ${badge ? `<span class="ex-pill-badge">${badge}</span>` : ''}
                  </button>
                `;
              })
              .join('')}
          </div>

          <div class="studio-problem-card">
            <div class="practice-head" style="margin-bottom:4px;">
              <div>
                <span class="level-tag level-${ex.level}">${levelLabels[ex.level] || ex.level}</span>
                <span class="test-count-tag">${ex.tests.length} bộ test</span>
              </div>
              <span class="grade-pill ${grade?.score === 100 ? 'is-perfect' : ''}" id="in-grade-pill">
                ${grade ? `Điểm gần nhất: ${grade.score}/100 (${grade.passedCount}/${grade.totalTests} test)` : 'Chưa chấm điểm'}
              </span>
            </div>
            <h3 class="practice-title">${selectedIdx + 1}. ${escapeHtml(ex.title)}</h3>
            <p class="book-para" style="margin-bottom:6px;">${escapeHtml(ex.prompt).replace(/\n/g, '<br/>')}</p>
            ${
              ex.tests[0]
                ? `<div class="sample-io-box" style="margin-bottom:0;">
                    <div><small>Mẫu vào:</small> <code>${escapeHtml(ex.tests[0].input || '(không có)')}</code></div>
                    <div><small>Mẫu ra:</small> <code>${escapeHtml(ex.tests[0].expected)}</code></div>
                  </div>`
                : ''
            }
          </div>

          <div class="studio-toolbar">
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              <button type="button" class="btn btn-primary btn-sm" id="in-run">▶ Chạy thử</button>
              <button type="button" class="btn btn-success btn-sm" id="in-grade">🏆 Chấm điểm ngay</button>
              <button type="button" class="btn btn-ghost btn-sm" id="in-reset">↺ Code mẫu</button>
            </div>
            <button type="button" class="btn btn-amber btn-sm" id="in-hint">💡 Gợi ý (0/3)</button>
          </div>

          <div class="inline-cm-host" id="in-editor"></div>

          <div class="inline-io-grid">
            <div>
              <label for="in-stdin" class="mini-label">Dữ liệu đầu vào (input) khi Chạy thử:</label>
              <textarea id="in-stdin" class="nb-stdin" rows="2">${escapeHtml(ex.sampleInput ?? ex.tests[0]?.input ?? '')}</textarea>
            </div>
            <div>
              <div class="mini-label">Kết quả chạy thử:</div>
              <pre id="in-stdout" class="nb-output inline-out">Viết code rồi bấm "▶ Chạy thử" hoặc "🏆 Chấm điểm ngay".</pre>
            </div>
          </div>

          ${
            ex.useTurtle
              ? `<div class="nb-card" style="padding:8px;">
                  <div class="mini-label">Bàn vẽ Rùa (Turtle Canvas):</div>
                  <canvas id="in-turtle" width="420" height="200" class="nb-turtle-canvas"></canvas>
                </div>`
              : ''
          }

          <div id="in-hints-box" class="notebook-hints-panel hidden"></div>
          <div id="in-err-box" class="nb-error-box hidden"></div>
          <div id="in-grade-report" class="inline-grade-report hidden"></div>
        </div>
      `;

      // Mount compact CodeMirror 6 editor right on the book page!
      const cmHost = host.querySelector<HTMLElement>('#in-editor')!;
      const cmState = EditorState.create({
        doc: codeVal,
        extensions: [
          basicSetup,
          python(),
          oneDark,
          indentUnit.of('    '),
          EditorView.lineWrapping,
          EditorView.updateListener.of((u) => {
            if (u.docChanged) {
              state.savedCode[savedKey] = u.state.doc.toString();
              saveBookState(state);
            }
          })
        ]
      });
      this.editorView = new EditorView({ state: cmState, parent: cmHost });

      const getCode = () => (this.editorView ? this.editorView.state.doc.toString() : '');
      const setCode = (c: string) => {
        if (!this.editorView) return;
        this.editorView.dispatch({ changes: { from: 0, to: this.editorView.state.doc.length, insert: c } });
      };

      // Filter by challenge type
      host.querySelectorAll<HTMLButtonElement>('.filter-chip').forEach((btn) => {
        btn.addEventListener('click', () => {
          levelFilter = btn.dataset.lf || 'all';
          renderAll();
        });
      });

      // Random unsolved challenge
      host.querySelector('#in-random')?.addEventListener('click', () => {
        const unsolved = exercises
          .map((e, i) => ({ e, i }))
          .filter(({ e, i }) => !prog.codingSolved.includes(e.id) && i !== selectedIdx);
        const pool = unsolved.length > 0 ? unsolved : exercises.map((e, i) => ({ e, i })).filter(({ i }) => i !== selectedIdx);
        if (pool.length > 0) {
          levelFilter = 'all';
          selectedIdx = pool[Math.floor(Math.random() * pool.length)].i;
          renderAll();
        }
      });

      // Switch exercises
      host.querySelectorAll<HTMLButtonElement>('.ex-pill').forEach((btn) => {
        btn.addEventListener('click', () => {
          selectedIdx = Number(btn.dataset.i);
          renderAll();
        });
      });

      // Expand to full-screen overlay
      host.querySelector('#in-expand')?.addEventListener('click', () => {
        callbacks.onExpandFullNotebook(ex);
      });

      // Reset starter code
      host.querySelector('#in-reset')?.addEventListener('click', () => setCode(ex.starterCode));

      // Hints 3 levels
      host.querySelector('#in-hint')?.addEventListener('click', () => {
        if (hintLevel >= 3) return;
        hintLevel += 1;
        playGentleHint();
        const hBtn = host.querySelector<HTMLButtonElement>('#in-hint')!;
        hBtn.textContent = hintLevel >= 3 ? '💡 Đã mở hết (3/3)' : `💡 Gợi ý (${hintLevel}/3)`;
        hBtn.disabled = hintLevel >= 3;
        const box = host.querySelector<HTMLElement>('#in-hints-box')!;
        box.classList.remove('hidden');
        const names = ['Mức 1 — Nhắc ý tưởng', 'Mức 2 — Khung code', 'Mức 3 — Lời giải & giải thích'];
        let html = '';
        for (let i = 0; i < hintLevel; i++) {
          if (i < 2) {
            html += `<div class="hint-card"><strong>${names[i]}</strong><pre class="hint-body">${escapeHtml(ex.hints[i])}</pre></div>`;
          } else {
            html += `<div class="hint-card hint-solution"><div class="hint-sol-head"><strong>${names[2]}</strong><button type="button" class="btn-xs" id="in-copy-sol">Chép vào khung</button></div><p class="hint-explain">${escapeHtml(ex.solutionExplanation)}</p><pre class="hint-code">${escapeHtml(ex.solutionCode)}</pre></div>`;
          }
        }
        box.innerHTML = html;
        box.querySelector('#in-copy-sol')?.addEventListener('click', () => setCode(ex.solutionCode));
      });

      // Run code inline
      host.querySelector('#in-run')?.addEventListener('click', async () => {
        if (busy) return;
        busy = true;
        const runBtn = host.querySelector<HTMLButtonElement>('#in-run')!;
        const outEl = host.querySelector<HTMLElement>('#in-stdout')!;
        const errEl = host.querySelector<HTMLElement>('#in-err-box')!;
        runBtn.disabled = true;
        runBtn.textContent = '⏳ Đang chạy...';
        errEl.classList.add('hidden');
        outEl.textContent = 'Đang chạy Python (lần đầu tải Pyodide mất vài giây)...';

        const stdin = host.querySelector<HTMLTextAreaElement>('#in-stdin')!.value;
        const res = await pythonRunner.runCode(getCode(), { stdin, virtualFiles: vfiles, silentInputPrompt: false });
        busy = false;
        runBtn.disabled = false;
        runBtn.textContent = '▶ Chạy thử';

        if (ex.useTurtle && res.turtleCommands && res.turtleCommands.length > 0) {
          drawMiniTurtle(host.querySelector<HTMLCanvasElement>('#in-turtle'), res.turtleCommands);
        }

        if (res.ok) {
          outEl.textContent = res.stdout || '(Chạy thành công, không có nội dung in ra)';
          playSuccessChime();
        } else {
          outEl.textContent = (res.stdout ? res.stdout + '\n' : '') + res.stderr;
          errEl.classList.remove('hidden');
          errEl.innerHTML = `<strong>Gợi ý sửa lỗi:</strong> ${escapeHtml(res.friendlyError || res.stderr)}`;
          playGentleHint();
        }
      });

      // Grade code RIGHT ON THE BOOK PAGE!
      host.querySelector('#in-grade')?.addEventListener('click', async () => {
        if (busy) return;
        busy = true;
        const gBtn = host.querySelector<HTMLButtonElement>('#in-grade')!;
        const report = host.querySelector<HTMLElement>('#in-grade-report')!;
        const errEl = host.querySelector<HTMLElement>('#in-err-box')!;
        gBtn.disabled = true;
        gBtn.textContent = '⏳ Đang chấm...';
        errEl.classList.add('hidden');
        report.classList.remove('hidden');
        report.innerHTML = '<div class="muted-note">Đang chấm từng bộ test tự động bằng Python...</div>';

        const results = await pythonRunner.runTests(getCode(), ex.tests, vfiles);
        busy = false;
        gBtn.disabled = false;
        gBtn.textContent = '🏆 Chấm điểm ngay';

        const passedCount = results.filter((r) => r.passed).length;
        const score = Math.round((passedCount / Math.max(1, ex.tests.length)) * 100);
        const passedAll = passedCount === ex.tests.length && results.length === ex.tests.length;
        const usedHint = hintLevel > 0;

        // Persist grade right on the book!
        const p = getLessonProgress(state, lesson.id);
        p.exerciseGrades = p.exerciseGrades ?? {};
        const prevBest = p.exerciseGrades[ex.id]?.score ?? 0;
        p.exerciseGrades[ex.id] = {
          passedCount,
          totalTests: ex.tests.length,
          score: Math.max(prevBest, score),
          usedHint,
          gradedAt: new Date().toISOString()
        };
        if (passedAll && !p.codingSolved.includes(ex.id)) {
          p.codingSolved.push(ex.id);
          const xpReward = usedHint ? 25 : 35;
          awardXPAndTouchStreak(state, xpReward, 'cham-code-chuan');
        }
        state.progress[lesson.id] = p;
        saveBookState(state);

        if (passedAll) playSuccessChime();
        else playGentleHint();

        const pill = host.querySelector<HTMLElement>('#in-grade-pill')!;
        pill.textContent = `Điểm: ${score}/100 (${passedCount}/${ex.tests.length} test)`;
        pill.classList.toggle('is-perfect', passedAll);

        report.innerHTML = `
          <div class="grade-summary-banner ${passedAll ? 'is-pass' : 'is-partial'}">
            <div>
              <div class="grade-score-num">${score}/100 điểm</div>
              <div class="grade-score-sub">
                ${
                  passedAll
                    ? `🎉 Xuất sắc! Đạt toàn bộ ${passedCount}/${ex.tests.length} bộ test${usedHint ? '' : ' (+10 XP thưởng không dùng gợi ý!)'}`
                    : `Đạt ${passedCount}/${ex.tests.length} test — Xem chi tiết lỗi bên dưới rồi sửa lại để đạt 100 điểm nhé!`
                }
              </div>
            </div>
          </div>
          <div class="nb-test-results" style="margin-top:8px;">
            ${results
              .map(
                (r) => `
              <div class="test-row ${r.passed ? 'test-pass' : 'test-fail'}">
                <div class="test-row-head">
                  <span>${r.passed ? '✅' : '❌'} Test ${r.index}: ${escapeHtml(r.description)}</span>
                  <span>${r.passed ? 'Đạt' : r.timedOut ? 'Quá giờ' : 'Chưa khớp'}</span>
                </div>
                <div class="test-io">
                  <div><small>Vào:</small> <code>${escapeHtml(r.input || '(trống)')}</code></div>
                  <div><small>Đáp án:</small> <code>${escapeHtml(r.expected)}</code></div>
                  <div><small>Bài em:</small> <code>${escapeHtml(r.actual || '(trống)')}</code></div>
                </div>
                ${r.error ? `<div class="test-err">${escapeHtml(r.error)}</div>` : ''}
              </div>
            `
              )
              .join('')}
          </div>
        `;

        callbacks.onGraded(ex, passedAll, score, usedHint);
      });
    };

    renderAll();
  }
}

function drawMiniTurtle(canvas: HTMLCanvasElement | null, commands: TurtleCommand[]): void {
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);
  ctx.fillStyle = '#fffdf7';
  ctx.fillRect(0, 0, w, h);

  const cx = w / 2;
  const cy = h / 2;
  let x = 0;
  let y = 0;
  let penDown = true;
  let color = '#1d4ed8';
  let width = 2.5;

  for (const c of commands) {
    if (c.op === 'clear') { x = 0; y = 0; }
    else if (c.op === 'pen') penDown = Boolean(c.down);
    else if (c.op === 'color' && c.color) color = c.color;
    else if (c.op === 'width' && c.width) width = c.width;
    else if (c.op === 'move' || c.op === 'goto') {
      const nx = c.x ?? x;
      const ny = c.y ?? y;
      if (c.down ?? penDown) {
        ctx.strokeStyle = color;
        ctx.lineWidth = width;
        ctx.beginPath();
        ctx.moveTo(cx + x, cy - y);
        ctx.lineTo(cx + nx, cy - ny);
        ctx.stroke();
      }
      x = nx;
      y = ny;
    }
  }
}

