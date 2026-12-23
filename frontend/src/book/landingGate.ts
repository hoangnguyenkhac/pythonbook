import { bookApi, type AuthUser } from '../api/client';

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export function renderLandingGate(host: HTMLElement, onAuthenticated: (user: AuthUser) => void): void {
  let mode: 'login' | 'register' = 'login';

  const draw = () => {
    host.innerHTML = `
      <div class="landing-screen">
        <div class="landing-shell">
          <!-- LEFT: INTRO & BRANDING -->
          <section class="landing-hero">
            <div class="landing-brand-row">
              <div class="landing-logo-wrap">
                <img src="./logo-ai-robotic.png" alt="Trung tâm AI Robotic" class="landing-logo" />
              </div>
              <div>
                <div class="landing-org-pill">TRUNG TÂM AI ROBOTIC</div>
                <div class="landing-sub-tag">Chương trình Tin học THCS</div>
              </div>
            </div>

            <h1 class="landing-title">Sách Python</h1>
            <p class="landing-lead">
              Nền tảng học lập trình Python trực quan dành cho học sinh lớp 6–9. Đọc lý thuyết, quan sát mô phỏng sinh động, viết code và nhận điểm chấm trực tiếp ngay trên trang sách.
            </p>

            <div class="landing-features">
              <div class="lf-item">
                <span class="lf-icon">📖</span>
                <div>
                  <strong>Học trực quan theo từng bước</strong>
                  <small>Lý thuyết ngắn gọn, ví dụ chạy được đồng bộ với mô phỏng trực quan.</small>
                </div>
              </div>
              <div class="lf-item">
                <span class="lf-icon">✍️</span>
                <div>
                  <strong>Luyện tập &amp; Chấm điểm ngay trên sách</strong>
                  <small>Hơn 110 bài tập lập trình với 340+ bộ test tự động và gợi ý 3 mức.</small>
                </div>
              </div>
              <div class="lf-item">
                <span class="lf-icon">🗺️</span>
                <div>
                  <strong>Lộ trình 10 chương &amp; Giấy chứng nhận</strong>
                  <small>Chinh phục trò chơi, Trùm cuối chương và nhận chứng nhận từ AI Robotic.</small>
                </div>
              </div>
              <div class="lf-item">
                <span class="lf-icon">🏫</span>
                <div>
                  <strong>Quản lý lớp học theo mã lớp</strong>
                  <small>Giáo viên tạo lớp, thêm học sinh và theo dõi tiến độ từng buổi học.</small>
                </div>
              </div>
            </div>

            <div class="landing-footer-note">
              © ${new Date().getFullYear()} Trung tâm AI Robotic · Hỗ trợ tối ưu trên Máy tính và Máy tính bảng
            </div>
          </section>

          <!-- RIGHT: AUTH GATE CARD -->
          <section class="landing-auth-card">
            <div class="auth-card-head">
              <h2>${mode === 'login' ? 'Đăng nhập vào Sách Python' : 'Đăng ký tài khoản Học sinh'}</h2>
              <p>${mode === 'login' ? 'Hệ thống tự động mở đúng giao diện theo vai trò Học sinh hoặc Quản trị viên.' : 'Nhập mã lớp học do giáo viên Trung tâm AI Robotic cung cấp (nếu có).'}</p>
            </div>

            <div class="auth-mode-tabs">
              <button type="button" class="auth-tab ${mode === 'login' ? 'is-active' : ''}" data-m="login">Đăng nhập</button>
              <button type="button" class="auth-tab ${mode === 'register' ? 'is-active' : ''}" data-m="register">Đăng ký học sinh</button>
            </div>

            <form class="landing-form" id="landing-form">
              <div class="form-field">
                <label for="lf-user">Tên tài khoản</label>
                <input type="text" id="lf-user" class="fill-input" autocomplete="username" placeholder="Ví dụ: minh_6a hoặc admin" required />
              </div>

              ${
                mode === 'register'
                  ? `
                <div class="form-field">
                  <label for="lf-name">Họ và tên học sinh</label>
                  <input type="text" id="lf-name" class="fill-input" placeholder="Ví dụ: Nguyễn Minh An" required />
                </div>
                <div class="form-field">
                  <label for="lf-class">Mã lớp học <span class="opt-hint">(tùy chọn)</span></label>
                  <input type="text" id="lf-class" class="fill-input" placeholder="Ví dụ: PY6A-2026" style="text-transform:uppercase;" />
                </div>
              `
                  : ''
              }

              <div class="form-field">
                <label for="lf-pass">Mật khẩu</label>
                <input type="password" id="lf-pass" class="fill-input" autocomplete="${mode === 'login' ? 'current-password' : 'new-password'}" placeholder="Nhập mật khẩu..." required />
              </div>

              <div id="lf-error" class="nb-error-box hidden" style="margin-top:0;"></div>

              <button type="submit" class="btn btn-primary landing-submit-btn" id="lf-submit">
                ${mode === 'login' ? 'Đăng nhập ngay →' : 'Tạo tài khoản & Bắt đầu học →'}
              </button>
            </form>

            <div class="auth-helper-box">
              <strong>Lưu ý dành cho lớp học:</strong>
              <ul>
                <li>Học sinh chưa có tài khoản có thể tự đăng ký kèm <strong>Mã lớp</strong> hoặc nhận tài khoản từ giáo viên.</li>
                <li>Tài khoản Quản trị viên (Admin) mặc định dùng thử: <code>admin</code> / <code>admin123</code>.</li>
              </ul>
            </div>
          </section>
        </div>
      </div>
    `;

    host.querySelectorAll<HTMLButtonElement>('.auth-tab').forEach((btn) => {
      btn.addEventListener('click', () => {
        mode = (btn.dataset.m as 'login' | 'register') || 'login';
        draw();
      });
    });

    const form = host.querySelector<HTMLFormElement>('#landing-form')!;
    const errEl = host.querySelector<HTMLElement>('#lf-error')!;
    const submitBtn = host.querySelector<HTMLButtonElement>('#lf-submit')!;

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      errEl.classList.add('hidden');
      const username = host.querySelector<HTMLInputElement>('#lf-user')!.value.trim();
      const password = host.querySelector<HTMLInputElement>('#lf-pass')!.value;

      submitBtn.disabled = true;
      submitBtn.textContent = 'Đang xác thực...';

      const res =
        mode === 'login'
          ? await bookApi.login(username, password)
          : await bookApi.register(
              username,
              password,
              host.querySelector<HTMLInputElement>('#lf-name')!.value.trim(),
              host.querySelector<HTMLInputElement>('#lf-class')!.value.trim().toUpperCase()
            );

      submitBtn.disabled = false;
      submitBtn.textContent = mode === 'login' ? 'Đăng nhập ngay →' : 'Tạo tài khoản & Bắt đầu học →';

      if (res.ok && res.data?.user) {
        onAuthenticated(res.data.user);
      } else {
        errEl.classList.remove('hidden');
        errEl.innerHTML = escapeHtml(res.error || 'Không thể đăng nhập. Vui lòng thử lại.');
      }
    });
  };

  draw();
}

