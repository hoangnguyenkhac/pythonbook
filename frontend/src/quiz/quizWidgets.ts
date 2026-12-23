import type { ApplyExercise, SelfCheckQuestion, WarmupBlock } from '../types';
import { playGentleHint, playSuccessChime } from '../book/sound';

function escapeHtml(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

export function renderWarmupWidget(
  host: HTMLElement,
  warmup: WarmupBlock,
  alreadyDone: boolean,
  onComplete: () => void
): void {
  host.innerHTML = `
    <div class="warmup-card">
      <div class="section-eyebrow">🔍 Dự đoán trước khi xem</div>
      <p class="warmup-story">${escapeHtml(warmup.story)}</p>
      ${warmup.code ? `<pre class="book-code"><code>${escapeHtml(warmup.code)}</code></pre>` : ''}
      <div class="warmup-question">${escapeHtml(warmup.question)}</div>
      <div class="quiz-options" id="wu-options">
        ${warmup.options
          .map(
            (opt, idx) => `
          <button type="button" class="quiz-opt-btn" data-idx="${idx}">
            <span class="opt-letter">${String.fromCharCode(65 + idx)}</span>
            <span>${escapeHtml(opt)}</span>
          </button>
        `
          )
          .join('')}
      </div>
      <div class="quiz-feedback ${alreadyDone ? '' : 'hidden'}" id="wu-feedback">
        ${alreadyDone ? `<div class="fb-good">✅ <strong>Giải thích:</strong> ${escapeHtml(warmup.explanation)}</div>` : ''}
      </div>
    </div>
  `;

  const optionsEl = host.querySelector('#wu-options')!;
  const fbEl = host.querySelector<HTMLElement>('#wu-feedback')!;

  optionsEl.querySelectorAll<HTMLButtonElement>('.quiz-opt-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const idx = Number(btn.dataset.idx);
      const isRight = idx === warmup.answerIndex;
      optionsEl.querySelectorAll<HTMLButtonElement>('.quiz-opt-btn').forEach((b) => {
        const bIdx = Number(b.dataset.idx);
        b.classList.remove('is-selected', 'is-correct', 'is-wrong');
        if (bIdx === warmup.answerIndex) b.classList.add('is-correct');
        else if (bIdx === idx && !isRight) b.classList.add('is-wrong');
      });
      fbEl.classList.remove('hidden');
      if (isRight) {
        playSuccessChime();
        fbEl.innerHTML = `<div class="fb-good">🎉 <strong>Chính xác!</strong> ${escapeHtml(warmup.explanation)}</div>`;
      } else {
        playGentleHint();
        fbEl.innerHTML = `<div class="fb-gentle">💡 <strong>Không sao cả — dự đoán sai giúp nhớ lâu hơn!</strong> ${escapeHtml(warmup.explanation)}</div>`;
      }
      onComplete();
    });
  });
}

export function renderApplyExercises(
  host: HTMLElement,
  exercises: ApplyExercise[],
  solvedIds: string[],
  onSolved: (exId: string) => void
): void {
  if (exercises.length === 0) {
    host.innerHTML = '<p class="muted-note">Bài này không có phần Áp dụng riêng — em chuyển sang Luyện tập để thực hành ngay nhé!</p>';
    return;
  }

  host.innerHTML = exercises
    .map((ex, i) => {
      const solved = solvedIds.includes(ex.id);
      const badge =
        ex.type === 'mcq' ? 'Trắc nghiệm' : ex.type === 'fill' ? 'Điền chỗ trống' : 'Đoán kết quả';

      let inputUi = '';
      if (ex.type === 'mcq' && ex.options) {
        inputUi = `<div class="quiz-options">
          ${ex.options
            .map(
              (opt, idx) => `
            <button type="button" class="quiz-opt-btn apply-mcq-btn" data-ex="${ex.id}" data-idx="${idx}">
              <span class="opt-letter">${String.fromCharCode(65 + idx)}</span>
              <span>${escapeHtml(opt)}</span>
            </button>
          `
            )
            .join('')}
        </div>`;
      } else {
        inputUi = `
          <div class="fill-row">
            <input type="text" class="fill-input" data-fill="${ex.id}" placeholder="${escapeHtml(ex.placeholder || 'Nhập câu trả lời...')}" />
            <button type="button" class="btn btn-primary btn-sm apply-check-btn" data-ex="${ex.id}">Kiểm tra</button>
          </div>
        `;
      }

      return `
        <div class="apply-card ${solved ? 'is-solved' : ''}" data-card="${ex.id}">
          <div class="apply-head">
            <span class="apply-num">Câu ${i + 1} · ${badge}</span>
            <span class="apply-status" data-status="${ex.id}">${solved ? '✅ Đã đúng' : 'Chưa làm'}</span>
          </div>
          <p class="apply-prompt">${escapeHtml(ex.prompt).replace(/\n/g, '<br/>')}</p>
          ${ex.code ? `<pre class="book-code"><code>${escapeHtml(ex.code)}</code></pre>` : ''}
          ${inputUi}
          <div class="apply-actions-row">
            <button type="button" class="btn-xs apply-hint-btn" data-ex="${ex.id}" data-hidx="0">💡 Xem gợi ý</button>
            <button type="button" class="btn-xs apply-reveal-btn" data-ex="${ex.id}">👁 Xem lời giải</button>
          </div>
          <div class="apply-hints hidden" data-hints="${ex.id}"></div>
          <div class="apply-feedback hidden" data-fb="${ex.id}"></div>
        </div>
      `;
    })
    .join('');

  const exMap = new Map(exercises.map((e) => [e.id, e]));

  const markSolved = (exId: string, msg: string) => {
    const card = host.querySelector<HTMLElement>(`[data-card="${exId}"]`);
    const st = host.querySelector<HTMLElement>(`[data-status="${exId}"]`);
    const fb = host.querySelector<HTMLElement>(`[data-fb="${exId}"]`);
    card?.classList.add('is-solved');
    if (st) st.textContent = '✅ Đã đúng';
    if (fb) {
      fb.classList.remove('hidden');
      fb.innerHTML = `<div class="fb-good">🎉 ${escapeHtml(msg)}</div>`;
    }
    playSuccessChime();
    onSolved(exId);
  };

  const showTryAgain = (exId: string, hintText: string) => {
    const fb = host.querySelector<HTMLElement>(`[data-fb="${exId}"]`);
    if (fb) {
      fb.classList.remove('hidden');
      fb.innerHTML = `<div class="fb-gentle">🤔 Chưa khớp lắm — em thử lại nhé (không bị trừ điểm!). Gợi ý: ${escapeHtml(hintText)}</div>`;
    }
    playGentleHint();
  };

  // MCQ clicks
  host.querySelectorAll<HTMLButtonElement>('.apply-mcq-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const exId = btn.dataset.ex!;
      const idx = Number(btn.dataset.idx);
      const ex = exMap.get(exId)!;
      const siblings = host.querySelectorAll<HTMLButtonElement>(`.apply-mcq-btn[data-ex="${exId}"]`);
      siblings.forEach((b) => b.classList.remove('is-wrong', 'is-correct'));
      if (idx === ex.answerIndex) {
        btn.classList.add('is-correct');
        markSolved(exId, `Đúng rồi! ${ex.explanation}`);
      } else {
        btn.classList.add('is-wrong');
        showTryAgain(exId, ex.hints[0] || 'Đọc kỹ lại lý thuyết trang trước nhé.');
      }
    });
  });

  // Fill / Predict checks
  const checkTextAnswer = (exId: string) => {
    const ex = exMap.get(exId)!;
    const inp = host.querySelector<HTMLInputElement>(`input[data-fill="${exId}"]`);
    const raw = (inp?.value ?? '').trim();
    if (!raw) return;
    const norm = (s: string) => s.trim().toLowerCase().replace(/\s+/g, ' ');
    const accepted = (ex.acceptedAnswers ?? []).map(norm);
    if (accepted.includes(norm(raw))) {
      markSolved(exId, `Chính xác! ${ex.explanation}`);
    } else {
      showTryAgain(exId, ex.hints[0] || 'Kiểm tra lại cú pháp hoặc giá trị biên.');
    }
  };

  host.querySelectorAll<HTMLButtonElement>('.apply-check-btn').forEach((btn) => {
    btn.addEventListener('click', () => checkTextAnswer(btn.dataset.ex!));
  });
  host.querySelectorAll<HTMLInputElement>('.fill-input').forEach((inp) => {
    inp.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') checkTextAnswer(inp.dataset.fill!);
    });
  });

  // Progressive hints
  host.querySelectorAll<HTMLButtonElement>('.apply-hint-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const exId = btn.dataset.ex!;
      const ex = exMap.get(exId)!;
      const box = host.querySelector<HTMLElement>(`[data-hints="${exId}"]`)!;
      let hidx = Number(btn.dataset.hidx || '0');
      if (hidx >= ex.hints.length) return;
      hidx += 1;
      btn.dataset.hidx = String(hidx);
      box.classList.remove('hidden');
      box.innerHTML = ex.hints
        .slice(0, hidx)
        .map((h, i) => `<div class="mini-hint">💡 Gợi ý ${i + 1}: ${escapeHtml(h)}</div>`)
        .join('');
      if (hidx >= ex.hints.length) {
        btn.textContent = '💡 Đã mở hết gợi ý';
        btn.disabled = true;
      } else {
        btn.textContent = `💡 Gợi ý tiếp (${hidx}/${ex.hints.length})`;
      }
      playGentleHint();
    });
  });

  // Reveal explanation
  host.querySelectorAll<HTMLButtonElement>('.apply-reveal-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const exId = btn.dataset.ex!;
      const ex = exMap.get(exId)!;
      const fb = host.querySelector<HTMLElement>(`[data-fb="${exId}"]`)!;
      fb.classList.remove('hidden');
      const ans =
        ex.type === 'mcq' && ex.options && ex.answerIndex !== undefined
          ? `${String.fromCharCode(65 + ex.answerIndex)}. ${ex.options[ex.answerIndex]}`
          : (ex.acceptedAnswers ?? []).join(' hoặc ');
      fb.innerHTML = `<div class="fb-info">📖 <strong>Đáp án:</strong> ${escapeHtml(ans)}<br/>${escapeHtml(ex.explanation)}</div>`;
    });
  });
}

export function renderSelfCheckQuiz(
  host: HTMLElement,
  questions: SelfCheckQuestion[],
  bestScore: number,
  onScore: (score: number) => void
): void {
  const answers = new Array<number>(questions.length).fill(-1);

  host.innerHTML = `
    <div class="selfcheck-wrap">
      <div class="selfcheck-head">
        <h4>📝 Tự kiểm tra nhanh (${questions.length} câu)</h4>
        <span class="best-pill" id="sc-best">Điểm cao nhất: ${bestScore}/${questions.length}</span>
      </div>
      ${questions
        .map(
          (q, qi) => `
        <div class="sc-item" data-qi="${qi}">
          <div class="sc-q"><strong>Câu ${qi + 1}:</strong> ${escapeHtml(q.question)}</div>
          <div class="sc-opts">
            ${q.options
              .map(
                (opt, oi) => `
              <button type="button" class="sc-opt-btn" data-qi="${qi}" data-oi="${oi}">
                ${String.fromCharCode(65 + oi)}. ${escapeHtml(opt)}
              </button>
            `
              )
              .join('')}
          </div>
          <div class="sc-exp hidden" data-exp="${qi}"></div>
        </div>
      `
        )
        .join('')}
      <div class="sc-footer">
        <button type="button" class="btn btn-primary" id="sc-submit">Chấm điểm tự kiểm tra</button>
        <div class="sc-result hidden" id="sc-result"></div>
      </div>
    </div>
  `;

  host.querySelectorAll<HTMLButtonElement>('.sc-opt-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      const qi = Number(btn.dataset.qi);
      const oi = Number(btn.dataset.oi);
      answers[qi] = oi;
      host.querySelectorAll<HTMLButtonElement>(`.sc-opt-btn[data-qi="${qi}"]`).forEach((b) => {
        b.classList.toggle('is-selected', Number(b.dataset.oi) === oi);
      });
    });
  });

  host.querySelector('#sc-submit')?.addEventListener('click', () => {
    let correct = 0;
    questions.forEach((q, qi) => {
      const chosen = answers[qi];
      const isRight = chosen === q.answerIndex;
      if (isRight) correct += 1;
      host.querySelectorAll<HTMLButtonElement>(`.sc-opt-btn[data-qi="${qi}"]`).forEach((b) => {
        const oi = Number(b.dataset.oi);
        b.classList.remove('is-correct', 'is-wrong');
        if (oi === q.answerIndex) b.classList.add('is-correct');
        else if (oi === chosen && !isRight) b.classList.add('is-wrong');
      });
      const expEl = host.querySelector<HTMLElement>(`[data-exp="${qi}"]`)!;
      expEl.classList.remove('hidden');
      expEl.innerHTML = `${isRight ? '✅' : '💡'} ${escapeHtml(q.explanation)}`;
    });

    const resEl = host.querySelector<HTMLElement>('#sc-result')!;
    resEl.classList.remove('hidden');
    resEl.innerHTML =
      correct >= 4
        ? `<span class="fb-good">🌟 Xuất sắc! Em đạt ${correct}/${questions.length} câu!</span>`
        : `<span class="fb-gentle">👍 Em đạt ${correct}/${questions.length} câu. Xem lại phần giải thích rồi thử lại nhé!</span>`;

    if (correct >= 4) playSuccessChime();
    else playGentleHint();

    const bestEl = host.querySelector<HTMLElement>('#sc-best');
    const nextBest = Math.max(bestScore, correct);
    if (bestEl) bestEl.textContent = `Điểm cao nhất: ${nextBest}/${questions.length}`;
    onScore(correct);
  });
}

