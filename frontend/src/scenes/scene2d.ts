import type { SceneType, SimStep } from '../types';
import type { SceneRenderer } from './scene3d';

// Lightweight 2D Canvas simulation renderer for mobile devices & low-end laptops
export class Scene2DController implements SceneRenderer {
  private container: HTMLElement;
  private canvas: HTMLCanvasElement;
  private ctx: CanvasRenderingContext2D;
  private lastType: SceneType = 'numberLine';
  private lastStep: SimStep | null = null;

  constructor(container: HTMLElement) {
    this.container = container;
    this.canvas = document.createElement('canvas');
    this.canvas.className = 'scene-2d-canvas';
    container.innerHTML = '';
    container.appendChild(this.canvas);
    this.ctx = this.canvas.getContext('2d')!;
    this.resize();
  }

  resize(): void {
    const w = Math.max(this.container.clientWidth, 300);
    const h = Math.max(this.container.clientHeight, 240);
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    this.canvas.width = Math.round(w * dpr);
    this.canvas.height = Math.round(h * dpr);
    this.canvas.style.width = `${w}px`;
    this.canvas.style.height = `${h}px`;
    this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (this.lastStep) this.renderStep(this.lastType, this.lastStep);
  }

  renderStep(sceneType: SceneType, step: SimStep): void {
    this.lastType = sceneType;
    this.lastStep = step;
    const ctx = this.ctx;
    const w = this.canvas.clientWidth || 440;
    const h = this.canvas.clientHeight || 280;

    ctx.clearRect(0, 0, w, h);
    ctx.fillStyle = '#fbf7ee';
    ctx.fillRect(0, 0, w, h);

    // Subtle notebook dot grid
    ctx.fillStyle = 'rgba(148, 163, 184, 0.25)';
    for (let x = 16; x < w; x += 24) {
      for (let y = 16; y < h; y += 24) {
        ctx.fillRect(x, y, 2, 2);
      }
    }

    const s = step.state ?? {};
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';

    if (sceneType === 'turtlePaper') {
      this.drawTurtle(w, h, s);
      return;
    }

    if (sceneType === 'numberLine' && s.mode === 'jump') {
      this.drawNumberLine(w, h, s);
      return;
    }

    if (sceneType === 'arrayTape' && (s.mode === 'sort' || s.mode === 'search' || s.mode === 'lockers' || s.mode === 'scan' || s.mode === 'slice')) {
      this.drawArray(w, h, s);
      return;
    }

    if (sceneType === 'gridCubes') {
      this.drawGrid(w, h, s);
      return;
    }

    // Generic clean 2D visual card representation for all other modes
    this.drawSmartCards(w, h, sceneType, step);
  }

  private drawNumberLine(w: number, h: number, s: Record<string, unknown>): void {
    const ctx = this.ctx;
    const minTick = Number(s.minTick ?? 0);
    const maxTick = Number(s.maxTick ?? 6);
    const stop = Number(s.stop ?? 6);
    const current = s.current as number | null;
    const visited = (Array.isArray(s.visited) ? s.visited : []) as number[];

    const count = Math.max(2, maxTick - minTick + 1);
    const pad = 42;
    const stepX = (w - pad * 2) / Math.max(1, count - 1);
    const cy = h * 0.62;

    ctx.strokeStyle = '#334155';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(pad - 12, cy);
    ctx.lineTo(w - pad + 12, cy);
    ctx.stroke();

    for (let v = minTick; v <= maxTick; v++) {
      const x = pad + (v - minTick) * stepX;
      const isCur = v === current;
      const isStop = v === stop;
      const isVis = visited.includes(v);

      ctx.fillStyle = isCur ? '#f59e0b' : isStop ? '#ef4444' : isVis ? '#10b981' : '#cbd5e1';
      ctx.beginPath();
      ctx.arc(x, cy, isCur ? 16 : 12, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = '#0f172a';
      ctx.font = '700 13px "Be Vietnam Pro", sans-serif';
      ctx.fillText(String(v), x, cy + 30);
      if (isStop) {
        ctx.fillStyle = '#b91c1c';
        ctx.font = '600 11px "Be Vietnam Pro", sans-serif';
        ctx.fillText('dừng', x, cy + 46);
      }
      if (isCur) {
        ctx.fillStyle = '#2563eb';
        ctx.beginPath();
        ctx.arc(x, cy - 36, 15, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = '#ffffff';
        ctx.font = '700 13px "Be Vietnam Pro", sans-serif';
        ctx.fillText('i', x, cy - 36);
      }
    }
  }

  private drawArray(w: number, h: number, s: Record<string, unknown>): void {
    const ctx = this.ctx;
    const mode = String(s.mode);
    const rawItems = (Array.isArray(s.items) ? s.items : Array.isArray(s.chars) ? s.chars : []) as unknown[];
    const n = Math.max(1, rawItems.length);
    const boxW = Math.min(54, (w - 50) / n - 8);
    const startX = (w - (boxW + 8) * n) / 2;

    if (mode === 'sort') {
      const nums = rawItems.map(Number);
      const maxVal = Math.max(1, ...nums);
      const compare = (Array.isArray(s.compare) ? s.compare : [-1, -1]) as number[];
      const sortedFrom = Number(s.sortedFrom ?? n);
      nums.forEach((v, i) => {
        const x = startX + i * (boxW + 8);
        const bh = 28 + (v / maxVal) * (h - 110);
        const y = h - 42 - bh;
        const isCmp = i === compare[0] || i === compare[1];
        ctx.fillStyle = isCmp ? (s.swapped ? '#ef4444' : '#f59e0b') : i >= sortedFrom ? '#10b981' : '#38bdf8';
        ctx.fillRect(x, y, boxW, bh);
        ctx.fillStyle = '#0f172a';
        ctx.font = '700 14px "Be Vietnam Pro", sans-serif';
        ctx.fillText(String(v), x + boxW / 2, y - 12);
      });
      return;
    }

    const low = Number(s.low ?? 0);
    const high = Number(s.high ?? n - 1);
    const mid = Number(s.mid ?? -1);
    const found = Number(s.found ?? -1);
    const range = (Array.isArray(s.highlightRange) ? s.highlightRange : [-1, -1]) as number[];
    const active = Number(s.active ?? s.scanIdx ?? -1);

    rawItems.forEach((v, i) => {
      const x = startX + i * (boxW + 8);
      const y = h / 2 - 26;
      const elim = mode === 'search' && (i < low || i > high);
      const hi = i === found || i === mid || i === active || (i >= range[0] && i < range[1]);
      ctx.globalAlpha = elim ? 0.3 : 1;
      ctx.fillStyle = i === found ? '#dcfce7' : hi ? '#fef08a' : '#ffffff';
      ctx.strokeStyle = i === found ? '#16a34a' : hi ? '#d97706' : '#64748b';
      ctx.lineWidth = hi ? 3 : 1.5;
      ctx.fillRect(x, y, boxW, 50);
      ctx.strokeRect(x, y, boxW, 50);

      ctx.fillStyle = '#0f172a';
      ctx.font = '700 14px "Be Vietnam Pro", sans-serif';
      ctx.fillText(String(v), x + boxW / 2, y + 25);
      ctx.font = '600 11px "JetBrains Mono", monospace';
      ctx.fillStyle = '#64748b';
      ctx.fillText(`[${i}]`, x + boxW / 2, y + 66);
      ctx.globalAlpha = 1;
    });
  }

  private drawGrid(w: number, h: number, s: Record<string, unknown>): void {
    const ctx = this.ctx;
    if (s.mode === 'sieve') {
      const nums = (Array.isArray(s.nums) ? s.nums : []) as number[];
      const crossed = new Set<number>((Array.isArray(s.crossed) ? s.crossed : []) as number[]);
      const prime = Number(s.prime ?? -1);
      const cols = 6;
      const rows = Math.ceil(nums.length / cols);
      const cell = Math.min(36, Math.floor((h - 32) / rows), Math.floor((w - 40) / cols));
      const sx = (w - cols * cell) / 2;
      const sy = (h - rows * cell) / 2;
      nums.forEach((num, idx) => {
        const r = Math.floor(idx / cols);
        const c = idx % cols;
        const x = sx + c * cell;
        const y = sy + r * cell;
        const isCr = crossed.has(num);
        ctx.fillStyle = num === prime ? '#fef08a' : isCr ? '#e2e8f0' : '#dcfce7';
        ctx.strokeStyle = '#94a3b8';
        ctx.fillRect(x + 2, y + 2, cell - 4, cell - 4);
        ctx.strokeRect(x + 2, y + 2, cell - 4, cell - 4);
        ctx.fillStyle = isCr ? '#94a3b8' : '#0f172a';
        ctx.font = '700 12px "Be Vietnam Pro", sans-serif';
        ctx.fillText(String(num), x + cell / 2, y + cell / 2);
      });
      return;
    }

    const matrix = (Array.isArray(s.matrix) ? s.matrix : []) as number[][];
    const active = (Array.isArray(s.active) ? s.active : [-1, -1]) as number[];
    const rows = matrix.length;
    const cols = matrix[0]?.length ?? 1;
    const cell = 52;
    const sx = (w - cols * cell) / 2;
    const sy = (h - rows * cell) / 2;
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const isAct = r === active[0] && c === active[1];
        ctx.fillStyle = isAct ? '#fef08a' : '#dbeafe';
        ctx.strokeStyle = isAct ? '#d97706' : '#3b82f6';
        ctx.lineWidth = isAct ? 3 : 1.5;
        ctx.fillRect(sx + c * cell + 3, sy + r * cell + 3, cell - 6, cell - 6);
        ctx.strokeRect(sx + c * cell + 3, sy + r * cell + 3, cell - 6, cell - 6);
        ctx.fillStyle = '#0f172a';
        ctx.font = '700 16px "Be Vietnam Pro", sans-serif';
        ctx.fillText(String(matrix[r][c]), sx + c * cell + cell / 2, sy + r * cell + cell / 2);
      }
    }
  }

  private drawTurtle(w: number, h: number, s: Record<string, unknown>): void {
    const ctx = this.ctx;
    const segments = (Array.isArray(s.segments) ? s.segments : []) as Array<{ x1: number; y1: number; x2: number; y2: number; color: string }>;
    const tx = Number(s.x ?? 0);
    const ty = Number(s.y ?? 0);
    const angle = Number(s.angle ?? 0);
    const cx = w * 0.42;
    const cy = h * 0.65;

    for (const seg of segments) {
      ctx.strokeStyle = seg.color || '#2563eb';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(cx + seg.x1, cy - seg.y1);
      ctx.lineTo(cx + seg.x2, cy - seg.y2);
      ctx.stroke();
    }

    ctx.save();
    ctx.translate(cx + tx, cy - ty);
    ctx.rotate((-angle * Math.PI) / 180);
    ctx.fillStyle = '#15803d';
    ctx.beginPath();
    ctx.moveTo(12, 0);
    ctx.lineTo(-8, -7);
    ctx.lineTo(-4, 0);
    ctx.lineTo(-8, 7);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  private drawSmartCards(w: number, h: number, sceneType: SceneType, step: SimStep): void {
    const ctx = this.ctx;
    ctx.fillStyle = '#ffffff';
    ctx.strokeStyle = '#d97706';
    ctx.lineWidth = 2;
    const cardW = Math.min(w - 40, 420);
    const cardH = Math.min(h - 40, 175);
    const x = (w - cardW) / 2;
    const y = (h - cardH) / 2;
    ctx.fillRect(x, y, cardW, cardH);
    ctx.strokeRect(x, y, cardW, cardH);

    ctx.fillStyle = '#0f766e';
    ctx.font = '700 12px "Be Vietnam Pro", sans-serif';
    ctx.fillText(`MÔ PHỎNG 2D · ${sceneType.toUpperCase()}`, w / 2, y + 24);

    ctx.fillStyle = '#0f172a';
    ctx.font = '700 16px "Be Vietnam Pro", sans-serif';
    this.wrapText(step.label, w / 2, y + 66, cardW - 36, 22);

    ctx.fillStyle = '#475569';
    ctx.font = '400 13px "Be Vietnam Pro", sans-serif';
    this.wrapText(step.detail, w / 2, y + 118, cardW - 36, 19);
  }

  private wrapText(text: string, x: number, y: number, maxWidth: number, lineHeight: number): void {
    const words = text.split(' ');
    let line = '';
    let cy = y;
    for (const word of words) {
      const test = line ? `${line} ${word}` : word;
      if (this.ctx.measureText(test).width > maxWidth && line) {
        this.ctx.fillText(line, x, cy);
        line = word;
        cy += lineHeight;
      } else {
        line = test;
      }
    }
    if (line) this.ctx.fillText(line, x, cy);
  }

  dispose(): void {
    this.container.innerHTML = '';
  }
}

