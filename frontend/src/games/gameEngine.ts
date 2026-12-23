import type { BookStorageState, LessonData } from '../types';
import { awardXPAndTouchStreak, enqueueWrongQuestion, removeWrongQuestion, saveBookState } from '../book/storage';
import { playGentleHint, playSuccessChime } from '../book/sound';

export type MiniGameKind = 'blocks' | 'predict' | 'blank' | 'bughunter' | 'truefalse' | 'match';

interface McqRoundItem {
  id: string;
  kind: 'predict' | 'blank' | 'bughunter' | 'truefalse';
  title: string;
  prompt: string;
  code?: string;
  options: string[];
  answerIndex: number;
  explanation: string;
}

interface BlockPuzzleItem {
  id: string;
  kind: 'blocks';
  title: string;
  prompt: string;
  correctLines: string[];
  shuffledLines: string[];
  explanation: string;
}

interface MatchPair {
  left: string;
  right: string;
}

type RoundItem = McqRoundItem | BlockPuzzleItem;

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function deterministicShuffle<T>(arr: T[], seedStr: string): T[] {
  const copy = [...arr];
  let seed = 0;
  for (let i = 0; i < seedStr.length; i++) seed = (seed * 31 + seedStr.charCodeAt(i)) >>> 0;
  for (let i = copy.length - 1; i > 0; i--) {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    const j = seed % (i + 1);
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  if (copy.length > 1 && copy.every((v, idx) => v === arr[idx])) {
    [copy[0], copy[1]] = [copy[1], copy[0]];
  }
  return copy;
}

const KEY_TOKENS = [
  'print', 'input', 'range', 'while', 'elif', 'else', 'break', 'continue',
  'return', 'def', 'import', 'append', 'strip', 'split', 'sorted', 'open', 'try', 'except', 'len'
];

function buildBlankItem(lesson: LessonData, code: string, idx: number): McqRoundItem | null {
  const lines = code.split('\n').filter((l) => l.trim() && !l.trim().startsWith('#'));
  for (const ln of lines) {
    for (const tok of KEY_TOKENS) {
      const re = new RegExp(`\\b${tok}\\b`);
      if (re.test(ln)) {
        const masked = lines
          .map((l) => (l === ln ? l.replace(re, '______') : l))
          .slice(0, 6)
          .join('\n');
        const distractors = KEY_TOKENS.filter((k) => k !== tok).slice((idx * 3) % 12, ((idx * 3) % 12) + 3);
        const opts = deterministicShuffle([tok, ...distractors], `${lesson.id}-blank-${idx}`);
        return {
          id: `${lesson.id}:game-blank-${idx}`,
          kind: 'blank',
          title: 'Điền mảnh code còn thiếu',
          prompt: `Chọn mảnh code đúng để điền vào chỗ trống ______ trong bài "${lesson.title}":`,
          code: masked,
          options: opts,
          answerIndex: opts.indexOf(tok),
          explanation: `Mảnh code đúng là "${tok}" — đây là từ khóa/hàm trọng tâm của bài học.`
        };
      }
    }
  }
  return null;
}

function buildBlockItem(lesson: LessonData, code: string, title: string, idx: number): BlockPuzzleItem | null {
  const lines = code
    .split('\n')
    .map((l) => l.replace(/\s+$/, ''))
    .filter((l) => l.trim() && !l.trim().startsWith('#'));
  if (lines.length < 3 || lines.length > 7) return null;
  return {
    id: `${lesson.id}:game-blocks-${idx}`,
    kind: 'blocks',
    title: `Xếp khối code: ${title}`,
    prompt: 'Sắp xếp các dòng code dưới đây theo đúng thứ tự chạy và thụt lề:',
    correctLines: lines,
    shuffledLines: deterministicShuffle(lines, `${lesson.id}-blk-${idx}`),
    explanation: 'Thứ tự chạy từ trên xuống và khối thụt lề 4 dấu cách quyết định kết quả chương trình.'
  };
}

function buildBugHunterItems(lesson: LessonData): McqRoundItem[] {
  const items: McqRoundItem[] = [];
  for (const sec of lesson.theory) {
    (sec.commonMistakes ?? []).forEach((m, i) => {
      const opts = deterministicShuffle(
        [m.right, m.wrong, `# Xóa dòng: ${m.wrong.split('\n')[0]}`, 'Thêm dấu chấm phẩy ; ở cuối'],
        `${lesson.id}-bug-${i}`
      );
      items.push({
        id: `${lesson.id}:game-bug-${i}`,
        kind: 'bughunter',
        title: '🐞 Thợ săn lỗi',
        prompt: 'Đoạn code dưới đây đang có lỗi! Hãy chọn cách sửa ĐÚNG nhất:',
        code: m.wrong,
        options: opts,
        answerIndex: opts.indexOf(m.right),
        explanation: `${m.reason} Cách sửa chuẩn: ${m.right}`
      });
    });
  }
  // Also include debug coding exercises as quick bug-spotting cards!
  lesson.codingExercises
    .filter((e) => e.level === 'sua-loi')
    .forEach((e, idx) => {
      const opts = deterministicShuffle(
        [e.solutionCode.split('\n').slice(0, 4).join('\n'), e.starterCode.split('\n').slice(0, 4).join('\n'), 'Không có lỗi nào', 'Đổi tất cả biến thành chuỗi'],
        `${lesson.id}-debug-ex-${idx}`
      );
      items.push({
        id: `${lesson.id}:game-bug-ex-${idx}`,
        kind: 'bughunter',
        title: `🐞 Thợ săn lỗi: ${e.title}`,
        prompt: 'Đoạn code dưới đây đang gặp lỗi khi chạy. Đoạn nào đã sửa ĐÚNG?',
        code: e.starterCode,
        options: opts,
        answerIndex: opts.indexOf(e.solutionCode.split('\n').slice(0, 4).join('\n')),
        explanation: e.solutionExplanation
      });
    });
  return items;
}

function buildTrueFalseItems(lesson: LessonData): McqRoundItem[] {
  const items: McqRoundItem[] = [];
  let idx = 0;
  for (const sec of lesson.theory) {
    for (const r of sec.remember ?? []) {
      items.push({
        id: `${lesson.id}:tf-rem-${idx++}`,
        kind: 'truefalse',
        title: '⚡ Đúng hay Sai siêu tốc',
        prompt: `Nhận định sau ĐÚNG hay SAI?\n"${r}"`,
        options: ['ĐÚNG', 'SAI'],
        answerIndex: 0,
        explanation: `ĐÚNG! Đây là kiến thức Cần nhớ của ${lesson.title}.`
      });
    }
    for (const m of sec.commonMistakes ?? []) {
      items.push({
        id: `${lesson.id}:tf-mis-${idx++}`,
        kind: 'truefalse',
        title: '⚡ Đúng hay Sai siêu tốc',
        prompt: 'Đoạn code sau viết ĐÚNG chuẩn Python không?',
        code: m.wrong,
        options: ['ĐÚNG', 'SAI'],
        answerIndex: 1,
        explanation: `SAI! ${m.reason} Phải sửa thành: ${m.right}`
      });
    }
  }
  for (const q of lesson.summary?.selfCheck ?? []) {
    const rightOpt = q.options[q.answerIndex];
    const wrongOpt = q.options[(q.answerIndex + 1) % q.options.length];
    const showRight = idx % 2 === 0;
    items.push({
      id: `${lesson.id}:tf-sc-${idx++}`,
      kind: 'truefalse',
      title: '⚡ Đúng hay Sai siêu tốc',
      prompt: `Với câu hỏi "${q.question}", đáp án là "${showRight ? rightOpt : wrongOpt}" — ĐÚNG hay SAI?`,
      options: ['ĐÚNG', 'SAI'],
      answerIndex: showRight ? 0 : 1,
      explanation: `${showRight ? 'ĐÚNG!' : `SAI! Đáp án đúng là "${rightOpt}".`} ${q.explanation}`
    });
  }
  return deterministicShuffle(items, `${lesson.id}-tf`).slice(0, 8);
}

function buildMatchPairs(lesson: LessonData): MatchPair[] {
  const pairs: MatchPair[] = [];
  for (const sec of lesson.theory) {
    for (const g of sec.glossary ?? []) {
      pairs.push({ left: g.term, right: g.vietnamese });
    }
    for (const m of sec.commonMistakes ?? []) {
      if (pairs.length < 5) {
        pairs.push({ left: m.right.split('\n')[0].slice(0, 28), right: `Sửa lỗi: ${m.reason.slice(0, 42)}` });
      }
    }
  }
  for (const kc of lesson.summary?.keyCards ?? []) {
    if (pairs.length < 5 && !pairs.some((p) => p.left === kc.title)) {
      pairs.push({ left: kc.title, right: kc.content.slice(0, 56) });
    }
  }
  for (const ex of lesson.examples) {
    if (pairs.length < 5) {
      pairs.push({ left: ex.title.slice(0, 32), right: ex.description.slice(0, 56) });
    }
  }
  return pairs.slice(0, 5);
}

export function buildLessonGamePool(lesson: LessonData, filterKind: MiniGameKind | 'mix'): RoundItem[] {
  const blocks: RoundItem[] = [];
  const predicts: RoundItem[] = [];
  const blanks: RoundItem[] = [];
  const bugs: RoundItem[] = buildBugHunterItems(lesson);
  const tfs: RoundItem[] = buildTrueFalseItems(lesson);

  lesson.examples.forEach((ex, i) => {
    const blk = buildBlockItem(lesson, ex.code, ex.title, i);
    if (blk) blocks.push(blk);
    const bl = buildBlankItem(lesson, ex.code, i);
    if (bl) blanks.push(bl);
  });
  lesson.codingExercises.slice(0, 4).forEach((cex, i) => {
    const blk = buildBlockItem(lesson, cex.solutionCode, cex.title, 10 + i);
    if (blk) blocks.push(blk);
    const bl = buildBlankItem(lesson, cex.solutionCode, 10 + i);
    if (bl) blanks.push(bl);
  });

  if (lesson.warmup) {
    predicts.push({
      id: `${lesson.id}:game-wu`,
      kind: 'predict',
      title: 'Đoán kết quả (Khởi động)',
      prompt: lesson.warmup.question,
      code: lesson.warmup.code,
      options: lesson.warmup.options,
      answerIndex: lesson.warmup.answerIndex,
      explanation: lesson.warmup.explanation
    });
  }
  lesson.applyExercises.forEach((ex) => {
    if (ex.type === 'mcq' && ex.options && ex.answerIndex !== undefined) {
      predicts.push({
        id: `${lesson.id}:game-ad-${ex.id}`,
        kind: 'predict',
        title: 'Đoán kết quả & Áp dụng',
        prompt: ex.prompt,
        code: ex.code,
        options: ex.options,
        answerIndex: ex.answerIndex,
        explanation: ex.explanation
      });
    }
  });
  (lesson.summary?.selfCheck ?? []).forEach((q, idx) => {
    predicts.push({
      id: `${lesson.id}:game-sc-${idx}`,
      kind: 'predict',
      title: 'Thử thách nhanh',
      prompt: q.question,
      options: q.options,
      answerIndex: q.answerIndex,
      explanation: q.explanation
    });
  });

  if (filterKind === 'blocks') return (blocks.length > 0 ? blocks : predicts).slice(0, 6);
  if (filterKind === 'predict') return predicts.slice(0, 7);
  if (filterKind === 'blank') return (blanks.length > 0 ? blanks : predicts).slice(0, 6);
  if (filterKind === 'bughunter') return (bugs.length > 0 ? bugs : predicts).slice(0, 6);
  if (filterKind === 'truefalse') return (tfs.length > 0 ? tfs : predicts).slice(0, 8);

  const mix: RoundItem[] = [];
  if (blocks[0]) mix.push(blocks[0]);
  if (blanks[0]) mix.push(blanks[0]);
  if (bugs[0]) mix.push(bugs[0]);
  if (tfs[0]) mix.push(tfs[0]);
  for (const p of predicts) {
    if (mix.length >= 7) break;
    mix.push(p);
  }
  if (blocks[1] && mix.length < 8) mix.push(blocks[1]);
  return mix.slice(0, 8);
}

export function renderMiniGamesTab(
  host: HTMLElement,
  lesson: LessonData,
  state: BookStorageState,
  onStateUpdated: (xpAwarded: number, bestPct?: number) => void,
  initialMode?: MiniGameKind | 'mix'
): void {
  let activeKind: MiniGameKind | 'mix' = 'mix';
  let items: RoundItem[] = [];
  let cursor = 0;
  let correctCount = 0;
  let combo = 0;
  let maxCombo = 0;
  let answered = false;

  const renderMenu = () => {
    const bestPct = state.progress[lesson.id]?.gameBestPct ?? 0;
    const pairs = buildMatchPairs(lesson);

    host.innerHTML = `
      <div class="game-hub">
        <div class="game-hub-banner">
          <div>
            <div class="section-eyebrow">🎮 Thử thách trí nhớ · 6 chế độ đa dạng</div>
            <h3 style="margin:2px 0 4px;">Trò chơi luyện nhớ bài ${escapeHtml(lesson.id)}</h3>
            <p class="book-para" style="margin:0;">Đạt từ <strong>70% trở lên</strong> để mở khóa bậc kế tiếp và nhận thưởng XP! Hết tim có thể ôn lại câu sai để hồi đầy tim ngay.</p>
          </div>
          <div class="game-stats-col">
            <span class="game-stat-chip">❤️ ${state.hearts}/5 tim</span>
            <span class="game-stat-chip">🏆 Kỷ lục: ${bestPct}%</span>
          </div>
        </div>

        <div class="game-cards-grid">
          <button type="button" class="game-pick-card primary" data-gkind="mix">
            <div class="g-icon">🎯</div>
            <strong>Thử thách tổng hợp (8 câu)</strong>
            <small>Trộn đủ Xếp khối, Điền khuyết, Săn lỗi &amp; Đoán kết quả</small>
          </button>
          <button type="button" class="game-pick-card" data-gkind="truefalse">
            <div class="g-icon">⚡</div>
            <strong>Đúng hay Sai siêu tốc</strong>
            <small>Phản xạ nhanh 8 câu kèm chuỗi Combo nhân điểm nhớ sâu</small>
          </button>
          ${
            pairs.length >= 3
              ? `
            <button type="button" class="game-pick-card" data-gkind="match">
              <div class="g-icon">🔗</div>
              <strong>Ghép cặp Kiến thức</strong>
              <small>Nối ${pairs.length} cặp thuật ngữ &amp; cú pháp trọng tâm</small>
            </button>
          `
              : ''
          }
          <button type="button" class="game-pick-card" data-gkind="blocks">
            <div class="g-icon">🧩</div>
            <strong>Xếp khối code</strong>
            <small>Sắp xếp các dòng đúng thứ tự chạy &amp; thụt lề</small>
          </button>
          <button type="button" class="game-pick-card" data-gkind="predict">
            <div class="g-icon">🔮</div>
            <strong>Đoán kết quả</strong>
            <small>Đọc code và chọn đầu ra chính xác</small>
          </button>
          <button type="button" class="game-pick-card" data-gkind="blank">
            <div class="g-icon">✏️</div>
            <strong>Điền chỗ trống</strong>
            <small>Chọn mảnh từ khóa/hàm còn thiếu lắp vào code</small>
          </button>
          <button type="button" class="game-pick-card" data-gkind="bughunter">
            <div class="g-icon">🐞</div>
            <strong>Thợ săn lỗi</strong>
            <small>Phát hiện lỗi sai hay gặp và chọn bản sửa chuẩn</small>
          </button>
        </div>

        ${
          state.wrongQueue.length > 0
            ? `
          <div class="review-callout">
            <div>
              <strong>🔁 Kho ôn tập (${state.wrongQueue.length} câu từng làm sai)</strong>
              <div class="muted-note" style="padding:2px 0 0;">Ôn lại câu sai giúp nhớ lâu và hồi đầy 5/5 tim ngay lập tức!</div>
            </div>
            <button type="button" class="btn btn-amber btn-sm" id="btn-start-review">❤️ Ôn lại &amp; Hồi tim</button>
          </div>
        `
            : ''
        }
      </div>
    `;

    host.querySelectorAll<HTMLButtonElement>('.game-pick-card').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (state.hearts <= 0) {
          startHeartRecovery();
          return;
        }
        activeKind = (btn.dataset.gkind as MiniGameKind | 'mix') || 'mix';
        if (activeKind === 'match') {
          startMatchGame(pairs);
          return;
        }
        items = buildLessonGamePool(lesson, activeKind);
        cursor = 0;
        correctCount = 0;
        combo = 0;
        maxCombo = 0;
        renderRoundQuestion();
      });
    });

    host.querySelector('#btn-start-review')?.addEventListener('click', () => startHeartRecovery());
  };

  // ==================== NEW GAME: MATCH PAIRS ====================
  const startMatchGame = (pairs: MatchPair[]) => {
    const lefts = pairs.map((p, i) => ({ id: i, text: p.left }));
    const rights = deterministicShuffle(
      pairs.map((p, i) => ({ id: i, text: p.right })),
      `${lesson.id}-match-r`
    );
    const matchedIds = new Set<number>();
    let pickedLeft: number | null = null;
    let mistakes = 0;

    const drawMatch = (flashMsg?: string) => {
      if (matchedIds.size === pairs.length) {
        const pct = Math.max(60, 100 - mistakes * 12);
        const xpGain = mistakes === 0 ? 35 : 20;
        const prog = state.progress[lesson.id] ?? {
          visited: true, warmupDone: false, applySolved: [], codingSolved: [],
          exerciseGrades: {}, gameBestPct: 0, selfCheckBest: 0, completed: false
        };
        prog.gameBestPct = Math.max(prog.gameBestPct ?? 0, pct);
        state.progress[lesson.id] = prog;
        awardXPAndTouchStreak(state, xpGain);
        onStateUpdated(xpGain, prog.gameBestPct);
        playSuccessChime();

        host.innerHTML = `
          <div class="game-stage-card" style="text-align:center;">
            <div style="font-size:2.3rem;">🎉</div>
            <h3>Hoàn thành Ghép cặp Kiến thức!</h3>
            <div class="grade-big-score">${pct}% (${pairs.length}/${pairs.length} cặp · ${mistakes} lần nhầm)</div>
            <p class="book-para">Thưởng: <strong>+${xpGain} XP</strong></p>
            <button type="button" class="btn btn-primary" id="m-back">Chơi chế độ khác</button>
          </div>
        `;
        host.querySelector('#m-back')?.addEventListener('click', renderMenu);
        return;
      }

      host.innerHTML = `
        <div class="game-stage-card">
          <div class="game-stage-head">
            <span class="apply-num">🔗 Ghép cặp Kiến thức (${matchedIds.size}/${pairs.length} cặp)</span>
            <button type="button" class="btn-xs" id="m-quit">Thoát</button>
          </div>
          <p class="book-para" style="margin:6px 0 10px;">Chọn 1 thẻ bên trái rồi chọn thẻ ý nghĩa tương ứng bên phải:</p>
          <div class="match-grid">
            <div class="match-col">
              ${lefts
                .map(
                  (l) => `
                <button type="button" class="match-card ${matchedIds.has(l.id) ? 'is-matched' : ''} ${pickedLeft === l.id ? 'is-picked' : ''}" data-ml="${l.id}" ${matchedIds.has(l.id) ? 'disabled' : ''}>
                  <code>${escapeHtml(l.text)}</code>
                </button>
              `
                )
                .join('')}
            </div>
            <div class="match-col">
              ${rights
                .map(
                  (r) => `
                <button type="button" class="match-card ${matchedIds.has(r.id) ? 'is-matched' : ''}" data-mr="${r.id}" ${matchedIds.has(r.id) ? 'disabled' : ''}>
                  <span>${escapeHtml(r.text)}</span>
                </button>
              `
                )
                .join('')}
            </div>
          </div>
          ${flashMsg ? `<div class="fb-gentle" style="margin-top:8px;">${escapeHtml(flashMsg)}</div>` : ''}
        </div>
      `;

      host.querySelector('#m-quit')?.addEventListener('click', renderMenu);
      host.querySelectorAll<HTMLButtonElement>('[data-ml]').forEach((b) => {
        b.addEventListener('click', () => {
          pickedLeft = Number(b.dataset.ml);
          drawMatch();
        });
      });
      host.querySelectorAll<HTMLButtonElement>('[data-mr]').forEach((b) => {
        b.addEventListener('click', () => {
          if (pickedLeft === null) {
            drawMatch('Hãy bấm chọn 1 thẻ bên cột TRÁI trước nhé!');
            return;
          }
          const rId = Number(b.dataset.mr);
          if (rId === pickedLeft) {
            matchedIds.add(rId);
            pickedLeft = null;
            playSuccessChime();
            drawMatch();
          } else {
            mistakes += 1;
            playGentleHint();
            drawMatch('Chưa khớp cặp này — thử chọn thẻ bên phải khác nhé!');
          }
        });
      });
    };

    drawMatch();
  };

  const startHeartRecovery = () => {
    if (state.wrongQueue.length === 0) {
      state.hearts = 5;
      saveBookState(state);
      playSuccessChime();
      onStateUpdated(5);
      renderMenu();
      return;
    }
    const q = state.wrongQueue[0];
    host.innerHTML = `
      <div class="game-stage-card">
        <div class="game-stage-head">
          <span class="apply-num">🔁 Ôn lại câu từng sai để hồi tim</span>
          <button type="button" class="btn-xs" id="g-back">← Quay lại</button>
        </div>
        <p class="warmup-question">${escapeHtml(q.prompt)}</p>
        <div class="quiz-options">
          ${q.options
            .map(
              (o, i) => `
            <button type="button" class="quiz-opt-btn rev-opt" data-idx="${i}">
              <span class="opt-letter">${String.fromCharCode(65 + i)}</span>
              <span>${escapeHtml(o)}</span>
            </button>
          `
            )
            .join('')}
        </div>
        <div id="rev-fb" class="hidden"></div>
      </div>
    `;
    host.querySelector('#g-back')?.addEventListener('click', renderMenu);
    host.querySelectorAll<HTMLButtonElement>('.rev-opt').forEach((btn) => {
      btn.addEventListener('click', () => {
        const idx = Number(btn.dataset.idx);
        const fb = host.querySelector<HTMLElement>('#rev-fb')!;
        fb.classList.remove('hidden');
        if (idx === q.answerIndex) {
          playSuccessChime();
          removeWrongQuestion(state, q.id);
          state.hearts = 5;
          awardXPAndTouchStreak(state, 10);
          fb.innerHTML = `<div class="fb-good">❤️ Tuyệt vời! Em đã sửa đúng và hồi đầy <strong>5/5 tim</strong> (+10 XP)! <button type="button" class="btn btn-primary btn-sm" id="rev-done" style="margin-left:8px;">Chơi tiếp</button></div>`;
          onStateUpdated(10);
          fb.querySelector('#rev-done')?.addEventListener('click', renderMenu);
        } else {
          playGentleHint();
          fb.innerHTML = `<div class="fb-gentle">💡 Gợi ý: ${escapeHtml(q.explanation)} — Chọn lại đáp án đúng nhé!</div>`;
        }
      });
    });
  };

  const renderRoundQuestion = () => {
    if (cursor >= items.length) {
      renderSummary();
      return;
    }
    if (state.hearts <= 0) {
      host.innerHTML = `
        <div class="game-stage-card">
          <h3>💔 Hết tim ở lượt này rồi!</h3>
          <p class="book-para">Đừng lo — ôn lại nhanh 1 câu để hồi đầy 5/5 tim và chơi tiếp ngay nhé.</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button type="button" class="btn btn-amber" id="g-recover">❤️ Ôn lại để hồi tim ngay</button>
            <button type="button" class="btn btn-ghost" id="g-menu">Quay lại chọn trò chơi</button>
          </div>
        </div>
      `;
      host.querySelector('#g-recover')?.addEventListener('click', startHeartRecovery);
      host.querySelector('#g-menu')?.addEventListener('click', renderMenu);
      return;
    }

    const item = items[cursor];
    answered = false;

    const progressPct = Math.round((cursor / items.length) * 100);
    const comboBadge = combo >= 2 ? `<span class="combo-pill">🔥 Combo x${combo}</span>` : '';
    const headerHtml = `
      <div class="game-stage-head">
        <span class="apply-num">${escapeHtml(item.title)} · Câu ${cursor + 1}/${items.length} ${comboBadge}</span>
        <div style="display:flex;align-items:center;gap:8px;">
          <span class="heart-pill">${'❤️'.repeat(state.hearts)}${'🤍'.repeat(5 - state.hearts)}</span>
          <button type="button" class="btn-xs" id="g-quit">Thoát</button>
        </div>
      </div>
      <div class="toc-progress-bar" style="margin:6px 0 12px;"><div class="toc-progress-fill" style="width:${progressPct}%"></div></div>
    `;

    if (item.kind === 'blocks') {
      const order = [...item.shuffledLines];
      const renderBlocksUI = () => {
        host.innerHTML = `
          <div class="game-stage-card">
            ${headerHtml}
            <p class="warmup-question">${escapeHtml(item.prompt)}</p>
            <div class="block-list">
              ${order
                .map(
                  (line, i) => `
                <div class="code-block-row">
                  <span class="block-num">${i + 1}</span>
                  <code class="block-code">${escapeHtml(line)}</code>
                  <div class="block-btns">
                    <button type="button" class="btn-xs blk-up" data-i="${i}" ${i === 0 || answered ? 'disabled' : ''}>▲</button>
                    <button type="button" class="btn-xs blk-dn" data-i="${i}" ${i === order.length - 1 || answered ? 'disabled' : ''}>▼</button>
                  </div>
                </div>
              `
                )
                .join('')}
            </div>
            <div style="margin-top:10px;display:flex;gap:8px;">
              <button type="button" class="btn btn-primary" id="blk-check" ${answered ? 'disabled' : ''}>✓ Kiểm tra thứ tự</button>
              <button type="button" class="btn btn-success hidden" id="g-next">Câu tiếp theo →</button>
            </div>
            <div id="g-fb" class="hidden"></div>
          </div>
        `;
        host.querySelector('#g-quit')?.addEventListener('click', renderMenu);
        host.querySelectorAll<HTMLButtonElement>('.blk-up').forEach((b) => {
          b.addEventListener('click', () => {
            const i = Number(b.dataset.i);
            if (i > 0) {
              [order[i - 1], order[i]] = [order[i], order[i - 1]];
              renderBlocksUI();
            }
          });
        });
        host.querySelectorAll<HTMLButtonElement>('.blk-dn').forEach((b) => {
          b.addEventListener('click', () => {
            const i = Number(b.dataset.i);
            if (i < order.length - 1) {
              [order[i + 1], order[i]] = [order[i], order[i + 1]];
              renderBlocksUI();
            }
          });
        });
        host.querySelector('#blk-check')?.addEventListener('click', () => {
          if (answered) return;
          answered = true;
          const ok = order.every((l, idx) => l === item.correctLines[idx]);
          const fb = host.querySelector<HTMLElement>('#g-fb')!;
          fb.classList.remove('hidden');
          host.querySelector('#g-next')?.classList.remove('hidden');
          if (ok) {
            correctCount += 1;
            combo += 1;
            maxCombo = Math.max(maxCombo, combo);
            playSuccessChime();
            fb.innerHTML = `<div class="fb-good">🎉 Chính xác! ${escapeHtml(item.explanation)}</div>`;
          } else {
            combo = 0;
            state.hearts = Math.max(0, state.hearts - 1);
            saveBookState(state);
            playGentleHint();
            fb.innerHTML = `<div class="fb-gentle">🤔 Thứ tự chuẩn là:<pre class="book-code mini"><code>${escapeHtml(item.correctLines.join('\n'))}</code></pre></div>`;
          }
          onStateUpdated(0);
        });
        host.querySelector('#g-next')?.addEventListener('click', () => {
          cursor += 1;
          renderRoundQuestion();
        });
      };
      renderBlocksUI();
      return;
    }

    const isTF = item.kind === 'truefalse';
    host.innerHTML = `
      <div class="game-stage-card">
        ${headerHtml}
        <p class="warmup-question">${escapeHtml(item.prompt).replace(/\n/g, '<br/>')}</p>
        ${item.code ? `<pre class="book-code"><code>${escapeHtml(item.code)}</code></pre>` : ''}
        <div class="${item.kind === 'blank' ? 'chip-options' : isTF ? 'tf-options' : 'quiz-options'}">
          ${item.options
            .map(
              (opt, idx) => `
            <button type="button" class="${item.kind === 'blank' ? 'code-chip-btn' : isTF ? 'tf-btn' : 'quiz-opt-btn'} g-opt-btn" data-idx="${idx}">
              ${
                item.kind === 'blank'
                  ? `<code>${escapeHtml(opt)}</code>`
                  : isTF
                    ? `<span>${idx === 0 ? '✅ ĐÚNG' : '❌ SAI'}</span>`
                    : `<span class="opt-letter">${String.fromCharCode(65 + idx)}</span><span>${escapeHtml(opt)}</span>`
              }
            </button>
          `
            )
            .join('')}
        </div>
        <div id="g-fb" class="hidden"></div>
        <div style="margin-top:10px;">
          <button type="button" class="btn btn-primary hidden" id="g-next">Câu tiếp theo →</button>
        </div>
      </div>
    `;
    host.querySelector('#g-quit')?.addEventListener('click', renderMenu);
    host.querySelectorAll<HTMLButtonElement>('.g-opt-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (answered) return;
        answered = true;
        const idx = Number(btn.dataset.idx);
        const ok = idx === item.answerIndex;
        host.querySelectorAll<HTMLButtonElement>('.g-opt-btn').forEach((b) => {
          const bi = Number(b.dataset.idx);
          if (bi === item.answerIndex) b.classList.add('is-correct');
          else if (bi === idx && !ok) b.classList.add('is-wrong');
        });
        const fb = host.querySelector<HTMLElement>('#g-fb')!;
        fb.classList.remove('hidden');
        host.querySelector('#g-next')?.classList.remove('hidden');
        if (ok) {
          correctCount += 1;
          combo += 1;
          maxCombo = Math.max(maxCombo, combo);
          playSuccessChime();
          fb.innerHTML = `<div class="fb-good">🎉 Chuẩn xác!${combo >= 3 ? ` (🔥 Combo x${combo}!)` : ''} ${escapeHtml(item.explanation)}</div>`;
        } else {
          combo = 0;
          state.hearts = Math.max(0, state.hearts - 1);
          enqueueWrongQuestion(state, {
            id: item.id,
            lessonId: lesson.id,
            prompt: item.prompt,
            options: item.options,
            answerIndex: item.answerIndex,
            explanation: item.explanation
          });
          playGentleHint();
          fb.innerHTML = `<div class="fb-gentle">💡 ${escapeHtml(item.explanation)} (Đã lưu vào Kho ôn tập để nhắc lại!)</div>`;
        }
        onStateUpdated(0);
      });
    });
    host.querySelector('#g-next')?.addEventListener('click', () => {
      cursor += 1;
      renderRoundQuestion();
    });
  };

  const renderSummary = () => {
    const pct = Math.round((correctCount / Math.max(1, items.length)) * 100);
    const passed = pct >= 70;
    const comboBonus = maxCombo >= 4 ? 10 : 0;
    const xpGain = (passed ? 25 + (pct === 100 ? 15 : 0) : 5) + comboBonus;
    const prog = state.progress[lesson.id] ?? {
      visited: true, warmupDone: false, applySolved: [], codingSolved: [],
      exerciseGrades: {}, gameBestPct: 0, selfCheckBest: 0, completed: false
    };
    prog.gameBestPct = Math.max(prog.gameBestPct ?? 0, pct);
    state.progress[lesson.id] = prog;
    const extraBadge = passed && activeKind === 'bughunter' ? 'tho-san-loi' : undefined;
    awardXPAndTouchStreak(state, xpGain, extraBadge);
    onStateUpdated(xpGain, prog.gameBestPct);

    if (passed) playSuccessChime();
    else playGentleHint();

    host.innerHTML = `
      <div class="game-stage-card" style="text-align:center;">
        <div style="font-size:2.4rem;">${passed ? '🏆' : '💪'}</div>
        <h3>${passed ? 'Chúc mừng! Em đã vượt qua thử thách!' : 'Cố thêm chút nữa là đạt 70% nhé!'}</h3>
        <div class="grade-big-score">${pct}% (${correctCount}/${items.length} câu đúng · Combo tối đa x${maxCombo})</div>
        <p class="book-para">Phần thưởng: <strong>+${xpGain} XP</strong>${comboBonus ? ' (Gồm +10 XP thưởng Combo!)' : ''}</p>
        <div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:12px;">
          <button type="button" class="btn btn-primary" id="g-replay">🔄 Chơi lại</button>
          <button type="button" class="btn btn-ghost" id="g-menu">Chọn chế độ khác</button>
        </div>
      </div>
    `;
    host.querySelector('#g-replay')?.addEventListener('click', () => {
      cursor = 0;
      correctCount = 0;
      combo = 0;
      maxCombo = 0;
      renderRoundQuestion();
    });
    host.querySelector('#g-menu')?.addEventListener('click', renderMenu);
  };

  if (initialMode) {
    if (state.hearts <= 0) {
      startHeartRecovery();
    } else if (initialMode === 'match') {
      const pairs = buildMatchPairs(lesson);
      if (pairs.length >= 3) startMatchGame(pairs);
      else renderMenu();
    } else {
      activeKind = initialMode;
      items = buildLessonGamePool(lesson, activeKind);
      cursor = 0;
      correctCount = 0;
      combo = 0;
      maxCombo = 0;
      renderRoundQuestion();
    }
  } else {
    renderMenu();
  }
}
