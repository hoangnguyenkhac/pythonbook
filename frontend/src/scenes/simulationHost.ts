import type { SceneConfig, SimStep } from '../types';
import { generateSteps } from './stepGenerator';
import { Scene3DController, type SceneRenderer } from './scene3d';
import { Scene2DController } from './scene2d';
import { playStepTick } from '../book/sound';

export class SimulationHost {
  private container: HTMLElement;
  private viewportEl: HTMLElement;
  private stepCaptionEl: HTMLElement;
  private stepDetailEl: HTMLElement;
  private stepCounterEl: HTMLElement;
  private codeBoxEl: HTMLElement;
  private playBtn: HTMLButtonElement;
  private customInputWrap: HTMLElement;
  private customInputLabel: HTMLElement;
  private customInputEl: HTMLInputElement;
  private customHintEl: HTMLElement;
  private modeBadgeEl: HTMLElement;

  private renderer: SceneRenderer | null = null;
  private currentConfig: SceneConfig | null = null;
  private steps: SimStep[] = [];
  private stepIdx = 0;
  private playing = false;
  private speed = 1;
  private timerId: number | null = null;
  private mode2D = false;
  private resizeObserver: ResizeObserver;
  private onLineHighlight?: (line: number | undefined) => void;

  constructor(container: HTMLElement, mode2D: boolean, onLineHighlight?: (line: number | undefined) => void) {
    this.container = container;
    this.mode2D = mode2D;
    this.onLineHighlight = onLineHighlight;

    this.container.innerHTML = `
      <div class="sim-shell">
        <div class="sim-header">
          <div>
            <span class="sim-kicker" id="sim-mode-badge">${mode2D ? 'Chế độ 2D nhẹ' : 'Mô phỏng 3D tương tác'}</span>
            <h3 class="sim-title" id="sim-title">Mô phỏng trực quan</h3>
          </div>
          <span class="sim-step-pill" id="sim-counter">Bước 1/1</span>
        </div>

        <div class="sim-viewport" id="sim-viewport" aria-label="Khung mô phỏng trực quan"></div>

        <div class="sim-narration">
          <div class="sim-caption" id="sim-caption"></div>
          <div class="sim-detail" id="sim-detail"></div>
        </div>

        <div class="sim-controls">
          <div class="sim-btn-group">
            <button type="button" class="btn btn-primary btn-sm" id="sim-play">▶ Chạy</button>
            <button type="button" class="btn btn-ghost btn-sm" id="sim-prev" title="Lùi 1 bước">⏮</button>
            <button type="button" class="btn btn-ghost btn-sm" id="sim-next" title="Tiến 1 bước">⏭ Bước tiếp</button>
            <button type="button" class="btn btn-ghost btn-sm" id="sim-reset" title="Đặt lại từ đầu">↺</button>
          </div>
          <div class="sim-speed-group">
            <label for="sim-speed">Tốc độ</label>
            <select id="sim-speed" class="sim-select">
              <option value="0.5">0.5x</option>
              <option value="1" selected>1x</option>
              <option value="2">2x</option>
            </select>
          </div>
        </div>

        <div class="sim-custom-input hidden" id="sim-custom-wrap">
          <label for="sim-custom-field" id="sim-custom-label">Nhập dữ liệu mới:</label>
          <div class="sim-custom-row">
            <input type="text" id="sim-custom-field" class="sim-input" />
            <button type="button" class="btn btn-amber btn-sm" id="sim-custom-apply">Thử ngay</button>
          </div>
          <small class="sim-custom-hint" id="sim-custom-hint"></small>
        </div>

        <div class="sim-code-sync" id="sim-code-sync">
          <div class="sim-code-head">
            <span>Code đồng bộ (dòng đang chạy tô vàng)</span>
          </div>
          <div class="sim-code-lines" id="sim-code-lines"></div>
        </div>
      </div>
    `;

    this.viewportEl = this.container.querySelector('#sim-viewport')!;
    this.stepCaptionEl = this.container.querySelector('#sim-caption')!;
    this.stepDetailEl = this.container.querySelector('#sim-detail')!;
    this.stepCounterEl = this.container.querySelector('#sim-counter')!;
    this.codeBoxEl = this.container.querySelector('#sim-code-lines')!;
    this.playBtn = this.container.querySelector('#sim-play')!;
    this.customInputWrap = this.container.querySelector('#sim-custom-wrap')!;
    this.customInputLabel = this.container.querySelector('#sim-custom-label')!;
    this.customInputEl = this.container.querySelector('#sim-custom-field')!;
    this.customHintEl = this.container.querySelector('#sim-custom-hint')!;
    this.modeBadgeEl = this.container.querySelector('#sim-mode-badge')!;

    this.playBtn.addEventListener('click', () => this.togglePlay());
    this.container.querySelector('#sim-prev')?.addEventListener('click', () => {
      this.pause();
      this.goToStep(Math.max(0, this.stepIdx - 1));
    });
    this.container.querySelector('#sim-next')?.addEventListener('click', () => {
      this.pause();
      this.goToStep(Math.min(this.steps.length - 1, this.stepIdx + 1));
    });
    this.container.querySelector('#sim-reset')?.addEventListener('click', () => {
      this.pause();
      this.goToStep(0);
    });
    this.container.querySelector<HTMLSelectElement>('#sim-speed')?.addEventListener('change', (e) => {
      this.speed = Number((e.target as HTMLSelectElement).value) || 1;
      if (this.playing) {
        this.pause();
        this.play();
      }
    });
    const applyCustom = () => {
      if (!this.currentConfig) return;
      this.pause();
      this.steps = generateSteps(this.currentConfig, this.customInputEl.value);
      this.goToStep(0);
    };
    this.container.querySelector('#sim-custom-apply')?.addEventListener('click', applyCustom);
    this.customInputEl.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') applyCustom();
    });

    this.resizeObserver = new ResizeObserver(() => {
      this.renderer?.resize();
    });
    this.resizeObserver.observe(this.viewportEl);
  }

  private recreateRenderer(): void {
    // Always dispose old WebGL / 3D scene before creating a new one!
    if (this.renderer) {
      this.renderer.dispose();
      this.renderer = null;
    }
    this.modeBadgeEl.textContent = this.mode2D ? 'Chế độ 2D nhẹ' : 'Mô phỏng 3D · Kéo để xoay góc nhìn';
    try {
      this.renderer = this.mode2D ? new Scene2DController(this.viewportEl) : new Scene3DController(this.viewportEl);
    } catch {
      // Automatic fallback to 2D if WebGL is unavailable
      this.mode2D = true;
      this.modeBadgeEl.textContent = 'Chế độ 2D (tự động)';
      this.renderer = new Scene2DController(this.viewportEl);
    }
  }

  setMode2D(is2D: boolean): void {
    if (this.mode2D === is2D && this.renderer) return;
    this.mode2D = is2D;
    this.recreateRenderer();
    if (this.currentConfig && this.steps[this.stepIdx]) {
      this.renderer?.renderStep(this.currentConfig.type, this.steps[this.stepIdx]);
    }
  }

  loadScene(config: SceneConfig): void {
    this.pause();
    this.currentConfig = config;
    // Dispose and rebuild scene cleanly on page turn per architectural rule #4
    this.recreateRenderer();

    const titleEl = this.container.querySelector<HTMLElement>('#sim-title');
    if (titleEl) titleEl.textContent = config.title;

    if (config.customInput) {
      this.customInputWrap.classList.remove('hidden');
      this.customInputLabel.textContent = config.customInput.label;
      this.customInputEl.placeholder = config.customInput.placeholder;
      this.customInputEl.value = config.customInput.defaultValue;
      this.customHintEl.textContent = config.customInput.hint ?? '';
    } else {
      this.customInputWrap.classList.add('hidden');
    }

    this.renderSyncedCode(config.syncedCode ?? '');
    this.steps = generateSteps(config);
    this.goToStep(0, true);
  }

  private renderSyncedCode(code: string): void {
    const wrap = this.container.querySelector<HTMLElement>('#sim-code-sync')!;
    if (!code.trim()) {
      wrap.classList.add('hidden');
      return;
    }
    wrap.classList.remove('hidden');
    const lines = code.split('\n');
    this.codeBoxEl.innerHTML = lines
      .map(
        (line, idx) => `
      <div class="sync-code-line" data-line="${idx + 1}">
        <span class="sync-ln">${idx + 1}</span>
        <code>${escapeHtml(line || ' ')}</code>
      </div>
    `
      )
      .join('');
  }

  private goToStep(index: number, silent = false): void {
    if (!this.currentConfig || this.steps.length === 0) return;
    this.stepIdx = Math.max(0, Math.min(this.steps.length - 1, index));
    const step = this.steps[this.stepIdx];

    this.stepCaptionEl.textContent = step.label;
    this.stepDetailEl.textContent = step.detail;
    this.stepCounterEl.textContent = `Bước ${this.stepIdx + 1}/${this.steps.length}`;

    this.codeBoxEl.querySelectorAll<HTMLElement>('.sync-code-line').forEach((el) => {
      const ln = Number(el.dataset.line);
      el.classList.toggle('is-active', step.line === ln);
    });
    this.onLineHighlight?.(step.line);

    this.renderer?.renderStep(this.currentConfig.type, step);
    if (!silent) playStepTick();
  }

  togglePlay(): void {
    if (this.playing) this.pause();
    else this.play();
  }

  play(): void {
    if (this.steps.length <= 1) return;
    if (this.stepIdx >= this.steps.length - 1) {
      this.goToStep(0, true);
    }
    this.playing = true;
    this.playBtn.textContent = '⏸ Dừng';
    const intervalMs = Math.round(1350 / this.speed);
    this.timerId = window.setInterval(() => {
      if (this.stepIdx >= this.steps.length - 1) {
        this.pause();
      } else {
        this.goToStep(this.stepIdx + 1);
      }
    }, intervalMs);
  }

  pause(): void {
    this.playing = false;
    this.playBtn.textContent = '▶ Chạy';
    if (this.timerId !== null) {
      window.clearInterval(this.timerId);
      this.timerId = null;
    }
  }

  releaseRenderer(): void {
    this.pause();
    if (this.renderer) {
      this.renderer.dispose();
      this.renderer = null;
    }
  }

  dispose(): void {
    this.releaseRenderer();
    this.resizeObserver.disconnect();
  }
}

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

