import { EditorView, basicSetup } from 'codemirror';
import { python } from '@codemirror/lang-python';
import { oneDark } from '@codemirror/theme-one-dark';
import { EditorState } from '@codemirror/state';
import { indentUnit } from '@codemirror/language';
import type { CodingExercise, TurtleCommand } from '../types';
import { pythonRunner } from './pythonRunner';
import { playGentleHint, playSuccessChime } from '../book/sound';

export interface NotebookOpenOptions {
  title: string;
  subtitle?: string;
  code: string;
  starterCode: string;
  sampleInput?: string;
  virtualFiles?: Record<string, string>;
  useTurtle?: boolean;
  exercise?: CodingExercise;
  onCodeChange?: (code: string) => void;
  onExercisePassed?: (exerciseId: string) => void;
}

export class CodeNotebookOverlay {
  private root: HTMLElement;
  private editorView: EditorView | null = null;
  private currentOptions: NotebookOpenOptions | null = null;
  private virtualFiles: Record<string, string> = {};
  private revealedHintLevel = 0;
  private isRunning = false;

  constructor(host: HTMLElement) {
    this.root = document.createElement('div');
    this.root.className = 'notebook-backdrop hidden';
    this.root.innerHTML = `
      <div class="notebook-modal" role="dialog" aria-modal="true" aria-label="Sổ tay code Python">
        <div class="notebook-header">
          <div class="notebook-title-wrap">
            <span class="notebook-badge">Sổ tay code</span>
            <div>
              <h3 class="notebook-title"></h3>
              <p class="notebook-subtitle"></p>
            </div>
          </div>
          <div class="notebook-header-actions">
            <span class="runner-status-pill" id="nb-status">Python (Pyodide) sẵn sàng tải khi chạy</span>
            <button type="button" class="btn-icon" id="nb-close" title="Đóng sổ tay (Esc)">✕</button>
          </div>
        </div>

        <div class="notebook-body">
          <div class="notebook-left">
            <div class="notebook-prompt-box hidden" id="nb-prompt-box"></div>
            <div class="notebook-editor-toolbar">
              <div class="toolbar-left-group">
                <button type="button" class="btn btn-primary" id="nb-run">▶ Chạy code</button>
                <button type="button" class="btn btn-success hidden" id="nb-grade">✓ Chấm bài</button>
                <button type="button" class="btn btn-ghost" id="nb-reset">↺ Khôi phục mẫu</button>
              </div>
              <div class="toolbar-right-group hidden" id="nb-hint-controls">
                <button type="button" class="btn btn-amber" id="nb-hint-btn">💡 Gợi ý (0/3)</button>
              </div>
            </div>
            <div class="notebook-editor-host" id="nb-editor"></div>
            <div class="notebook-hints-panel hidden" id="nb-hints-panel"></div>
          </div>

          <div class="notebook-right">
            <div class="nb-card">
              <div class="nb-card-head">
                <label for="nb-stdin"><strong>Dữ liệu đầu vào (input)</strong></label>
                <span class="nb-mini-tip">Mỗi lần gọi <code>input()</code> đọc 1 dòng</span>
              </div>
              <textarea id="nb-stdin" class="nb-stdin" rows="3" placeholder="Nhập từng dòng dữ liệu trước khi bấm Chạy..."></textarea>
            </div>

            <div class="nb-card hidden" id="nb-vfiles-card">
              <div class="nb-card-head">
                <strong>Tệp ảo trong trình duyệt</strong>
                <button type="button" class="btn-xs" id="nb-add-file">+ Thêm tệp</button>
              </div>
              <div id="nb-vfiles-list" class="nb-vfiles-list"></div>
            </div>

            <div class="nb-card hidden" id="nb-turtle-card">
              <div class="nb-card-head">
                <strong>Bàn vẽ Rùa (Turtle Canvas)</strong>
                <span class="nb-mini-tip" id="nb-turtle-info">0 bước vẽ</span>
              </div>
              <canvas id="nb-turtle-canvas" width="420" height="240" class="nb-turtle-canvas"></canvas>
            </div>

            <div class="nb-card nb-output-card">
              <div class="nb-card-head">
                <strong>Kết quả chạy &amp; Chấm test</strong>
                <span class="nb-mini-tip" id="nb-duration"></span>
              </div>
              <pre id="nb-stdout" class="nb-output">Bấm "▶ Chạy code" để xem kết quả.</pre>
              <div id="nb-friendly-error" class="nb-error-box hidden"></div>
              <div id="nb-test-results" class="nb-test-results hidden"></div>
            </div>
          </div>
        </div>
      </div>
    `;
    host.appendChild(this.root);

    this.bindEvents();
    pythonRunner.onStatus((msg) => {
      const pill = this.root.querySelector<HTMLElement>('#nb-status');
      if (pill) pill.textContent = msg;
    });
  }

  private bindEvents(): void {
    this.root.querySelector('#nb-close')?.addEventListener('click', () => this.close());
    this.root.addEventListener('click', (e) => {
      if (e.target === this.root) this.close();
    });
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !this.root.classList.contains('hidden')) {
        this.close();
      }
    });

    this.root.querySelector('#nb-run')?.addEventListener('click', () => this.handleRun());
    this.root.querySelector('#nb-grade')?.addEventListener('click', () => this.handleGrade());
    this.root.querySelector('#nb-reset')?.addEventListener('click', () => this.handleReset());
    this.root.querySelector('#nb-hint-btn')?.addEventListener('click', () => this.handleRevealHint());
    this.root.querySelector('#nb-add-file')?.addEventListener('click', () => this.handleAddVirtualFile());
  }

  open(options: NotebookOpenOptions): void {
    this.currentOptions = options;
    this.revealedHintLevel = 0;
    this.virtualFiles = { ...(options.virtualFiles ?? {}) };

    const titleEl = this.root.querySelector<HTMLElement>('.notebook-title')!;
    const subEl = this.root.querySelector<HTMLElement>('.notebook-subtitle')!;
    titleEl.textContent = options.title;
    subEl.textContent = options.subtitle ?? 'Viết code Python và chạy ngay trong trình duyệt';

    const promptBox = this.root.querySelector<HTMLElement>('#nb-prompt-box')!;
    const gradeBtn = this.root.querySelector<HTMLElement>('#nb-grade')!;
    const hintControls = this.root.querySelector<HTMLElement>('#nb-hint-controls')!;
    const hintsPanel = this.root.querySelector<HTMLElement>('#nb-hints-panel')!;
    const hintBtn = this.root.querySelector<HTMLButtonElement>('#nb-hint-btn')!;

    hintsPanel.innerHTML = '';
    hintsPanel.classList.add('hidden');

    if (options.exercise) {
      promptBox.classList.remove('hidden');
      const levelLabel =
        options.exercise.level === 'luyen-tap'
          ? 'Luyện tập'
          : options.exercise.level === 'nang-cao'
            ? 'Nâng cao'
            : options.exercise.level === 'du-an'
              ? 'Dự án'
              : 'Đề tổng hợp';
      promptBox.innerHTML = `<span class="level-tag level-${options.exercise.level}">${levelLabel}</span> <span>${escapeHtml(options.exercise.prompt)}</span>`;
      gradeBtn.classList.remove('hidden');
      hintControls.classList.remove('hidden');
      hintBtn.textContent = '💡 Gợi ý (0/3)';
      hintBtn.disabled = false;
    } else {
      promptBox.classList.add('hidden');
      gradeBtn.classList.add('hidden');
      hintControls.classList.add('hidden');
    }

    const stdinEl = this.root.querySelector<HTMLTextAreaElement>('#nb-stdin')!;
    stdinEl.value = options.sampleInput ?? options.exercise?.sampleInput ?? '';

    const vfilesCard = this.root.querySelector<HTMLElement>('#nb-vfiles-card')!;
    const hasVFiles = Object.keys(this.virtualFiles).length > 0;
    vfilesCard.classList.toggle('hidden', !hasVFiles);
    if (hasVFiles) this.renderVirtualFiles();

    const turtleCard = this.root.querySelector<HTMLElement>('#nb-turtle-card')!;
    const useTurtle = Boolean(options.useTurtle || options.exercise?.useTurtle);
    turtleCard.classList.toggle('hidden', !useTurtle);
    if (useTurtle) this.drawTurtleCommands([]);

    const stdoutEl = this.root.querySelector<HTMLElement>('#nb-stdout')!;
    stdoutEl.textContent = 'Bấm "▶ Chạy code" để chạy thử hoặc "✓ Chấm bài" để kiểm tra với bộ test.';
    this.root.querySelector<HTMLElement>('#nb-friendly-error')?.classList.add('hidden');
    this.root.querySelector<HTMLElement>('#nb-test-results')?.classList.add('hidden');
    const durEl = this.root.querySelector<HTMLElement>('#nb-duration');
    if (durEl) durEl.textContent = '';

    this.mountEditor(options.code);
    this.root.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
  }

  close(): void {
    this.root.classList.add('hidden');
    document.body.style.overflow = '';
  }

  private mountEditor(initialCode: string): void {
    const host = this.root.querySelector<HTMLElement>('#nb-editor')!;
    if (this.editorView) {
      this.editorView.destroy();
      this.editorView = null;
    }
    host.innerHTML = '';

    const updateListener = EditorView.updateListener.of((update) => {
      if (update.docChanged && this.currentOptions?.onCodeChange) {
        this.currentOptions.onCodeChange(update.state.doc.toString());
      }
    });

    const state = EditorState.create({
      doc: initialCode,
      extensions: [
        basicSetup,
        python(),
        oneDark,
        indentUnit.of('    '),
        EditorView.lineWrapping,
        updateListener
      ]
    });

    this.editorView = new EditorView({
      state,
      parent: host
    });
  }

  private getCode(): string {
    return this.editorView ? this.editorView.state.doc.toString() : '';
  }

  private setCode(code: string): void {
    if (!this.editorView) return;
    this.editorView.dispatch({
      changes: { from: 0, to: this.editorView.state.doc.length, insert: code }
    });
  }

  private handleReset(): void {
    if (!this.currentOptions) return;
    this.setCode(this.currentOptions.starterCode);
  }

  private handleRevealHint(): void {
    const ex = this.currentOptions?.exercise;
    if (!ex) return;
    const panel = this.root.querySelector<HTMLElement>('#nb-hints-panel')!;
    const btn = this.root.querySelector<HTMLButtonElement>('#nb-hint-btn')!;
    if (this.revealedHintLevel >= 3) return;
    this.revealedHintLevel += 1;
    playGentleHint();
    panel.classList.remove('hidden');

    const labels = ['Mức 1 — Nhắc ý tưởng', 'Mức 2 — Khung code gợi ý', 'Mức 3 — Lời giải & giải thích'];
    let html = '';
    for (let i = 0; i < this.revealedHintLevel; i++) {
      if (i < 2) {
        html += `<div class="hint-card"><strong>${labels[i]}</strong><pre class="hint-body">${escapeHtml(ex.hints[i])}</pre></div>`;
      } else {
        html += `
          <div class="hint-card hint-solution">
            <div class="hint-sol-head">
              <strong>${labels[2]}</strong>
              <button type="button" class="btn-xs" id="nb-apply-solution">Chép vào khung code</button>
            </div>
            <p class="hint-explain">${escapeHtml(ex.solutionExplanation)}</p>
            <pre class="hint-code">${escapeHtml(ex.solutionCode)}</pre>
          </div>
        `;
      }
    }
    panel.innerHTML = html;
    btn.textContent = this.revealedHintLevel >= 3 ? '💡 Đã mở hết gợi ý (3/3)' : `💡 Gợi ý (${this.revealedHintLevel}/3)`;
    btn.disabled = this.revealedHintLevel >= 3;

    panel.querySelector('#nb-apply-solution')?.addEventListener('click', () => {
      this.setCode(ex.solutionCode);
    });
  }

  private renderVirtualFiles(): void {
    const list = this.root.querySelector<HTMLElement>('#nb-vfiles-list')!;
    const names = Object.keys(this.virtualFiles);
    if (names.length === 0) {
      list.innerHTML = '<div class="nb-mini-tip">Chưa có tệp nào.</div>';
      return;
    }
    list.innerHTML = names
      .map(
        (name) => `
      <div class="vfile-item">
        <div class="vfile-name">📄 ${escapeHtml(name)}</div>
        <textarea class="vfile-content" data-vfile="${escapeHtml(name)}" rows="2">${escapeHtml(this.virtualFiles[name])}</textarea>
      </div>
    `
      )
      .join('');
    list.querySelectorAll<HTMLTextAreaElement>('.vfile-content').forEach((ta) => {
      ta.addEventListener('input', () => {
        const key = ta.dataset.vfile;
        if (key) this.virtualFiles[key] = ta.value;
      });
    });
  }

  private handleAddVirtualFile(): void {
    const name = window.prompt('Nhập tên tệp mới (ví dụ: DATA.INP hoặc ghichu.txt):', 'DATA.INP');
    if (!name || !name.trim()) return;
    const clean = name.trim().replace(/[\\/]/g, '');
    if (!clean) return;
    this.virtualFiles[clean] = this.virtualFiles[clean] ?? '';
    this.root.querySelector('#nb-vfiles-card')?.classList.remove('hidden');
    this.renderVirtualFiles();
  }

  private setBusy(busy: boolean): void {
    this.isRunning = busy;
    const runBtn = this.root.querySelector<HTMLButtonElement>('#nb-run')!;
    const gradeBtn = this.root.querySelector<HTMLButtonElement>('#nb-grade')!;
    runBtn.disabled = busy;
    gradeBtn.disabled = busy;
    runBtn.textContent = busy ? '⏳ Đang chạy...' : '▶ Chạy code';
  }

  private async handleRun(): Promise<void> {
    if (this.isRunning) return;
    this.setBusy(true);
    const code = this.getCode();
    const stdin = this.root.querySelector<HTMLTextAreaElement>('#nb-stdin')!.value;
    const stdoutEl = this.root.querySelector<HTMLElement>('#nb-stdout')!;
    const errEl = this.root.querySelector<HTMLElement>('#nb-friendly-error')!;
    const testEl = this.root.querySelector<HTMLElement>('#nb-test-results')!;
    const durEl = this.root.querySelector<HTMLElement>('#nb-duration')!;

    errEl.classList.add('hidden');
    testEl.classList.add('hidden');
    stdoutEl.textContent = 'Đang thực thi chương trình Python...';

    const res = await pythonRunner.runCode(code, {
      stdin,
      virtualFiles: this.virtualFiles,
      silentInputPrompt: false
    });

    this.setBusy(false);
    durEl.textContent = `${res.durationMs} ms`;

    if (res.virtualFiles && Object.keys(res.virtualFiles).length > 0) {
      this.virtualFiles = { ...res.virtualFiles };
      this.root.querySelector('#nb-vfiles-card')?.classList.remove('hidden');
      this.renderVirtualFiles();
    }

    if (res.turtleCommands && res.turtleCommands.length > 0) {
      this.root.querySelector('#nb-turtle-card')?.classList.remove('hidden');
      this.drawTurtleCommands(res.turtleCommands);
    }

    if (res.ok) {
      stdoutEl.textContent = res.stdout.length > 0 ? res.stdout : '(Chương trình chạy thành công, không có nội dung in ra màn hình)';
      playSuccessChime();
    } else {
      stdoutEl.textContent = (res.stdout ? res.stdout + '\n' : '') + res.stderr;
      errEl.classList.remove('hidden');
      errEl.innerHTML = `<strong>Gợi ý sửa lỗi:</strong> ${escapeHtml(res.friendlyError || res.stderr)}`;
      playGentleHint();
    }
  }

  private async handleGrade(): Promise<void> {
    const ex = this.currentOptions?.exercise;
    if (!ex || this.isRunning) return;
    this.setBusy(true);

    const code = this.getCode();
    const stdoutEl = this.root.querySelector<HTMLElement>('#nb-stdout')!;
    const errEl = this.root.querySelector<HTMLElement>('#nb-friendly-error')!;
    const testEl = this.root.querySelector<HTMLElement>('#nb-test-results')!;
    const durEl = this.root.querySelector<HTMLElement>('#nb-duration')!;

    errEl.classList.add('hidden');
    testEl.classList.remove('hidden');
    testEl.innerHTML = '<div class="nb-mini-tip">Đang chấm từng bộ test...</div>';
    stdoutEl.textContent = 'Đang chạy bộ kiểm thử tự động...';

    const t0 = performance.now();
    const results = await pythonRunner.runTests(code, ex.tests, this.virtualFiles);
    const elapsed = Math.round(performance.now() - t0);
    this.setBusy(false);
    durEl.textContent = `${elapsed} ms`;

    const passedCount = results.filter((r) => r.passed).length;
    const allPassed = passedCount === ex.tests.length && results.length === ex.tests.length;

    if (allPassed) {
      stdoutEl.textContent = `🎉 Tuyệt vời! Vượt qua ${passedCount}/${ex.tests.length} bộ test!`;
      playSuccessChime();
      this.currentOptions?.onExercisePassed?.(ex.id);
    } else {
      stdoutEl.textContent = `Đạt ${passedCount}/${ex.tests.length} test. Em xem chi tiết bên dưới và dùng nút Gợi ý nếu cần nhé!`;
      playGentleHint();
    }

    testEl.innerHTML = results
      .map(
        (r) => `
      <div class="test-row ${r.passed ? 'test-pass' : 'test-fail'}">
        <div class="test-row-head">
          <span>${r.passed ? '✅' : '❌'} Test ${r.index}: ${escapeHtml(r.description)}</span>
          <span class="test-badge">${r.passed ? 'Đạt' : r.timedOut ? 'Quá giờ' : 'Chưa khớp'}</span>
        </div>
        <div class="test-io">
          <div><small>Vào:</small> <code>${escapeHtml(r.input || '(trống)')}</code></div>
          <div><small>Đáp án:</small> <code>${escapeHtml(r.expected)}</code></div>
          <div><small>Của em:</small> <code>${escapeHtml(r.actual || '(trống)')}</code></div>
        </div>
        ${r.error ? `<div class="test-err">${escapeHtml(r.error)}</div>` : ''}
      </div>
    `
      )
      .join('');
  }

  private drawTurtleCommands(commands: TurtleCommand[]): void {
    const canvas = this.root.querySelector<HTMLCanvasElement>('#nb-turtle-canvas');
    const info = this.root.querySelector<HTMLElement>('#nb-turtle-info');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const w = canvas.width;
    const h = canvas.height;
    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = '#fffdf7';
    ctx.fillRect(0, 0, w, h);

    // Subtle paper grid
    ctx.strokeStyle = 'rgba(148,163,184,0.18)';
    ctx.lineWidth = 1;
    for (let x = 0; x < w; x += 20) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, h);
      ctx.stroke();
    }
    for (let y = 0; y < h; y += 20) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }

    const cx = w / 2;
    const cy = h / 2;
    let x = 0;
    let y = 0;
    let angle = 0;
    let penDown = true;
    let strokeColor = '#1d4ed8';
    let fillColor = '#93c5fd';
    let lineWidth = 2.5;
    let filling = false;
    let fillPoints: Array<{ x: number; y: number }> = [];

    for (const cmd of commands) {
      if (cmd.op === 'clear') {
        x = 0;
        y = 0;
        angle = 0;
      } else if (cmd.op === 'pen') {
        penDown = Boolean(cmd.down);
      } else if (cmd.op === 'color' && cmd.color) {
        strokeColor = cmd.color;
      } else if (cmd.op === 'fillcolor' && cmd.color) {
        fillColor = cmd.color;
      } else if (cmd.op === 'width' && cmd.width) {
        lineWidth = cmd.width;
      } else if (cmd.op === 'turn' && cmd.angle !== undefined) {
        angle = cmd.angle;
      } else if (cmd.op === 'begin_fill') {
        filling = true;
        fillPoints = [{ x: cx + x, y: cy - y }];
      } else if (cmd.op === 'end_fill') {
        if (filling && fillPoints.length > 2) {
          ctx.fillStyle = fillColor;
          ctx.beginPath();
          ctx.moveTo(fillPoints[0].x, fillPoints[0].y);
          for (let i = 1; i < fillPoints.length; i++) ctx.lineTo(fillPoints[i].x, fillPoints[i].y);
          ctx.closePath();
          ctx.fill();
        }
        filling = false;
        fillPoints = [];
      } else if (cmd.op === 'move' || cmd.op === 'goto') {
        const nx = cmd.x ?? x;
        const ny = cmd.y ?? y;
        if (cmd.angle !== undefined) angle = cmd.angle;
        const draw = cmd.down !== undefined ? cmd.down : penDown;
        if (draw) {
          ctx.strokeStyle = strokeColor;
          ctx.lineWidth = lineWidth;
          ctx.lineCap = 'round';
          ctx.beginPath();
          ctx.moveTo(cx + x, cy - y);
          ctx.lineTo(cx + nx, cy - ny);
          ctx.stroke();
        }
        x = nx;
        y = ny;
        if (filling) fillPoints.push({ x: cx + x, y: cy - y });
      }
    }

    // Draw turtle icon at final position
    ctx.save();
    ctx.translate(cx + x, cy - y);
    ctx.rotate((-angle * Math.PI) / 180);
    ctx.fillStyle = '#059669';
    ctx.beginPath();
    ctx.moveTo(10, 0);
    ctx.lineTo(-7, -6);
    ctx.lineTo(-4, 0);
    ctx.lineTo(-7, 6);
    ctx.closePath();
    ctx.fill();
    ctx.restore();

    if (info) info.textContent = `${commands.length} lệnh vẽ`;
  }
}

function escapeHtml(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

