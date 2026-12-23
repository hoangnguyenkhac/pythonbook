import { bookApi, type AdminClassRow, type AdminStudentRow, type AuthUser } from '../api/client';

function escapeHtml(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export class AdminDashboardView {
  private host: HTMLElement;
  private adminUser: AuthUser;
  private onOpenBookPreview: () => void;
  private onLogout: () => void;

  private classes: AdminClassRow[] = [];
  private students: AdminStudentRow[] = [];
  private activeTab: 'classes' | 'students' = 'classes';
  private filterClassId: string = 'all';
  private searchQuery = '';

  constructor(
    host: HTMLElement,
    adminUser: AuthUser,
    callbacks: { onOpenBookPreview: () => void; onLogout: () => void }
  ) {
    this.host = host;
    this.adminUser = adminUser;
    this.onOpenBookPreview = callbacks.onOpenBookPreview;
    this.onLogout = callbacks.onLogout;
    void this.refresh();
  }

  async refresh(): Promise<void> {
    this.renderShell(true);
    const res = await bookApi.getAdminOverview();
    if (res.ok && res.data) {
      this.classes = res.data.classes;
      this.students = res.data.students;
    }
    this.renderShell(false);
  }

  private renderShell(loading: boolean): void {
    const totalCodeSolved = this.students.reduce((acc, s) => acc + s.solvedCodeCount, 0);
    const totalCerts = this.students.reduce((acc, s) => acc + s.certificatesCount, 0);

    this.host.innerHTML = `
      <div class="admin-stage">
        <header class="top-bar">
          <div class="top-left">
            <div class="brand-lockup">
              <div class="brand-logo-badge">
                <img src="./logo-ai-robotic.png" alt="Logo AI Robotic" class="brand-logo-img" />
              </div>
              <div class="brand-text">
                <div class="brand-title">Quản trị Sách Python</div>
                <div class="brand-org">Trung tâm AI Robotic · Admin</div>
              </div>
            </div>
          </div>

          <nav class="top-nav-seg">
            <button type="button" class="seg-btn ${this.activeTab === 'classes' ? 'is-active' : ''}" data-atab="classes">🏫 Lớp học &amp; Mã lớp (${this.classes.length})</button>
            <button type="button" class="seg-btn ${this.activeTab === 'students' ? 'is-active' : ''}" data-atab="students">👨‍🎓 Học sinh &amp; Tiến độ (${this.students.length})</button>
          </nav>

          <div class="top-right">
            <button type="button" class="icon-nav-btn toc-trigger" id="adm-preview-book">📖 <span>Xem Sách Python</span></button>
            <button type="button" class="icon-nav-btn" id="adm-logout" title="Đăng xuất">Đăng xuất</button>
          </div>
        </header>

        <main class="admin-main">
          <div class="admin-header-row">
            <div>
              <h1 class="lesson-title" style="margin:0;">Xin chào, ${escapeHtml(this.adminUser.displayName)}</h1>
              <p class="book-para" style="margin:4px 0 0;">Quản lý mã lớp học, thêm học sinh vào lớp và theo dõi kết quả học tập Python tại Trung tâm AI Robotic.</p>
            </div>
            <button type="button" class="btn btn-ghost btn-sm" id="adm-refresh">🔄 Tải lại dữ liệu</button>
          </div>

          <div class="admin-kpi-grid">
            <div class="kpi-card">
              <span class="kpi-label">Lớp học đang mở</span>
              <strong class="kpi-val">${this.classes.length}</strong>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Tổng số học sinh</span>
              <strong class="kpi-val">${this.students.length}</strong>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Lượt bài code đạt 100%</span>
              <strong class="kpi-val">${totalCodeSolved}</strong>
            </div>
            <div class="kpi-card">
              <span class="kpi-label">Chứng nhận đã cấp</span>
              <strong class="kpi-val">${totalCerts}</strong>
            </div>
          </div>

          <div id="adm-toast" class="fb-good hidden" style="margin:0 0 12px;"></div>
          <div id="adm-err" class="nb-error-box hidden" style="margin:0 0 12px;"></div>

          ${
            loading
              ? '<div class="admin-panel"><p class="muted-note">Đang tải dữ liệu từ máy chủ...</p></div>'
              : this.activeTab === 'classes'
                ? this.renderClassesPanelHtml()
                : this.renderStudentsPanelHtml()
          }
        </main>

        <footer class="brand-footer">
          <div class="brand-footer-left">
            <img src="./logo-ai-robotic.png" alt="AI Robotic" class="footer-logo" />
            <span><strong>Sách Python</strong> · Trung tâm AI Robotic · Cổng Quản trị viên</span>
          </div>
          <span class="sync-badge is-online">● Vai trò: Quản trị viên (Admin)</span>
        </footer>
      </div>
    `;

    this.bindEvents();
  }

  private renderClassesPanelHtml(): string {
    return `
      <div class="admin-two-col">
        <section class="admin-panel">
          <h3>➕ Tạo lớp học &amp; Mã lớp mới</h3>
          <form id="adm-create-class-form" class="admin-form">
            <div class="form-field">
              <label for="cls-name">Tên lớp học</label>
              <input type="text" id="cls-name" class="fill-input" placeholder="Ví dụ: Python THCS 7B - Khóa K12" required />
            </div>
            <div class="form-field">
              <label for="cls-code">Mã lớp học <span class="opt-hint">(bỏ trống để tự sinh mã)</span></label>
              <input type="text" id="cls-code" class="fill-input" placeholder="Ví dụ: PY7B-2026" style="text-transform:uppercase;" />
            </div>
            <div class="form-field">
              <label for="cls-desc">Ghi chú / Lịch học</label>
              <input type="text" id="cls-desc" class="fill-input" placeholder="Ví dụ: Thứ 3 & Thứ 5 - 18h00" />
            </div>
            <button type="submit" class="btn btn-primary">Tạo lớp học mới</button>
          </form>
        </section>

        <section class="admin-panel">
          <h3>🏫 Danh sách lớp học (${this.classes.length})</h3>
          ${
            this.classes.length === 0
              ? '<p class="muted-note">Chưa có lớp học nào. Hãy tạo lớp đầu tiên bên trái!</p>'
              : `<div class="class-cards-grid">
                  ${this.classes
                    .map(
                      (c) => `
                    <div class="class-card">
                      <div class="class-card-top">
                        <span class="class-code-badge">${escapeHtml(c.code)}</span>
                        <button type="button" class="btn-xs copy-code-btn" data-code="${escapeHtml(c.code)}">📋 Chép mã</button>
                      </div>
                      <h4>${escapeHtml(c.name)}</h4>
                      ${c.description ? `<p class="class-desc">${escapeHtml(c.description)}</p>` : ''}
                      <div class="class-card-foot">
                        <span class="class-count">👨‍🎓 <strong>${c.studentCount}</strong> học sinh</span>
                        <div style="display:flex;gap:6px;">
                          <button type="button" class="btn-xs view-cls-students" data-cid="${c.id}">Xem học sinh</button>
                          <button type="button" class="btn-xs del-cls-btn" data-cid="${c.id}" style="color:#b91c1c;">Xóa</button>
                        </div>
                      </div>
                    </div>
                  `
                    )
                    .join('')}
                </div>`
          }
        </section>
      </div>
    `;
  }

  private renderStudentsPanelHtml(): string {
    const filtered = this.students.filter((s) => {
      const matchClass =
        this.filterClassId === 'all'
          ? true
          : this.filterClassId === 'none'
            ? s.classId === null
            : String(s.classId) === this.filterClassId;
      const q = this.searchQuery.trim().toLowerCase();
      const matchSearch =
        !q ||
        s.displayName.toLowerCase().includes(q) ||
        s.username.toLowerCase().includes(q) ||
        (s.classCode || '').toLowerCase().includes(q);
      return matchClass && matchSearch;
    });

    const classOptions = (selectedId: number | null) =>
      `<option value="">— Chưa xếp lớp —</option>` +
      this.classes
        .map(
          (c) =>
            `<option value="${c.id}" ${c.id === selectedId ? 'selected' : ''}>${escapeHtml(c.code)} · ${escapeHtml(c.name)}</option>`
        )
        .join('');

    return `
      <div class="admin-stack">
        <section class="admin-panel">
          <h3>➕ Thêm học sinh mới vào lớp</h3>
          <form id="adm-create-student-form" class="student-create-grid">
            <input type="text" id="st-name" class="fill-input" placeholder="Họ và tên học sinh" required />
            <input type="text" id="st-user" class="fill-input" placeholder="Tên tài khoản (vd: an_6a)" required />
            <input type="text" id="st-pass" class="fill-input" placeholder="Mật khẩu (mặc định 123456)" value="123456" required />
            <select id="st-class" class="sim-select" style="min-height:40px;">${classOptions(this.classes[0]?.id ?? null)}</select>
            <button type="submit" class="btn btn-success">Thêm học sinh</button>
          </form>
        </section>

        <section class="admin-panel">
          <div class="admin-table-bar">
            <h3 style="margin:0;">👨‍🎓 Danh sách học sinh (${filtered.length}/${this.students.length})</h3>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <select id="adm-filter-class" class="sim-select">
                <option value="all" ${this.filterClassId === 'all' ? 'selected' : ''}>Tất cả lớp</option>
                <option value="none" ${this.filterClassId === 'none' ? 'selected' : ''}>Chưa xếp lớp</option>
                ${this.classes
                  .map(
                    (c) =>
                      `<option value="${c.id}" ${this.filterClassId === String(c.id) ? 'selected' : ''}>${escapeHtml(c.code)} — ${escapeHtml(c.name)}</option>`
                  )
                  .join('')}
              </select>
              <input type="search" id="adm-search-st" class="fill-input" style="max-width:220px;min-height:36px;" placeholder="Tìm tên hoặc tài khoản..." value="${escapeHtml(this.searchQuery)}" />
            </div>
          </div>

          ${
            filtered.length === 0
              ? '<p class="muted-note">Chưa có học sinh nào khớp bộ lọc. Hãy thêm học sinh ở khung phía trên!</p>'
              : `<div class="admin-table-wrap">
                  <table class="appendix-table admin-table">
                    <thead>
                      <tr>
                        <th>Học sinh</th>
                        <th>Lớp học &amp; Mã lớp</th>
                        <th>Tiến độ học</th>
                        <th>Thao tác</th>
                      </tr>
                    </thead>
                    <tbody>
                      ${filtered
                        .map(
                          (s) => `
                        <tr>
                          <td>
                            <strong>${escapeHtml(s.displayName)}</strong>
                            <div class="muted-note" style="padding:0;font-size:0.76rem;">@${escapeHtml(s.username)}</div>
                          </td>
                          <td>
                            <select class="sim-select assign-cls-select" data-sid="${s.id}">
                              ${classOptions(s.classId)}
                            </select>
                          </td>
                          <td>
                            <div class="st-metrics">
                              <span class="m-chip">⚡ ${s.xp} XP</span>
                              <span class="m-chip">📖 ${s.completedLessons} bài</span>
                              <span class="m-chip">💻 ${s.solvedCodeCount} code</span>
                              <span class="m-chip">🎓 ${s.certificatesCount} CN</span>
                            </div>
                          </td>
                          <td>
                            <div style="display:flex;gap:5px;flex-wrap:wrap;">
                              <button type="button" class="btn-xs reset-pw-btn" data-sid="${s.id}" data-uname="${escapeHtml(s.username)}">🔑 Đổi MK</button>
                              <button type="button" class="btn-xs del-st-btn" data-sid="${s.id}" data-uname="${escapeHtml(s.username)}" style="color:#b91c1c;">Xóa</button>
                            </div>
                          </td>
                        </tr>
                      `
                        )
                        .join('')}
                    </tbody>
                  </table>
                </div>`
          }
        </section>
      </div>
    `;
  }

  private showMsg(msg: string, isError = false): void {
    const okEl = this.host.querySelector<HTMLElement>('#adm-toast');
    const errEl = this.host.querySelector<HTMLElement>('#adm-err');
    if (isError) {
      okEl?.classList.add('hidden');
      if (errEl) {
        errEl.textContent = msg;
        errEl.classList.remove('hidden');
      }
    } else {
      errEl?.classList.add('hidden');
      if (okEl) {
        okEl.textContent = msg;
        okEl.classList.remove('hidden');
      }
    }
  }

  private bindEvents(): void {
    this.host.querySelectorAll<HTMLButtonElement>('[data-atab]').forEach((b) => {
      b.addEventListener('click', () => {
        this.activeTab = (b.dataset.atab as 'classes' | 'students') || 'classes';
        this.renderShell(false);
      });
    });

    this.host.querySelector('#adm-preview-book')?.addEventListener('click', () => this.onOpenBookPreview());
    this.host.querySelector('#adm-logout')?.addEventListener('click', () => this.onLogout());
    this.host.querySelector('#adm-refresh')?.addEventListener('click', () => void this.refresh());

    // Create Class
    this.host.querySelector<HTMLFormElement>('#adm-create-class-form')?.addEventListener('submit', async (e) => {
      e.preventDefault();
      const name = this.host.querySelector<HTMLInputElement>('#cls-name')!.value.trim();
      const code = this.host.querySelector<HTMLInputElement>('#cls-code')!.value.trim().toUpperCase();
      const desc = this.host.querySelector<HTMLInputElement>('#cls-desc')!.value.trim();
      const res = await bookApi.createClass(name, code || undefined, desc);
      if (res.ok && res.data?.classRoom) {
        await this.refresh();
        this.showMsg(`✅ Đã tạo lớp "${res.data.classRoom.name}" với mã lớp ${res.data.classRoom.code}!`);
      } else {
        this.showMsg(res.error || 'Không thể tạo lớp.', true);
      }
    });

    // Copy Class Code
    this.host.querySelectorAll<HTMLButtonElement>('.copy-code-btn').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const code = btn.dataset.code || '';
        try {
          await navigator.clipboard.writeText(code);
          this.showMsg(`📋 Đã sao chép mã lớp "${code}" — gửi cho học sinh để tham gia lớp!`);
        } catch {
          this.showMsg(`Mã lớp: ${code}`);
        }
      });
    });

    // View students of a specific class
    this.host.querySelectorAll<HTMLButtonElement>('.view-cls-students').forEach((btn) => {
      btn.addEventListener('click', () => {
        this.filterClassId = btn.dataset.cid || 'all';
        this.activeTab = 'students';
        this.renderShell(false);
      });
    });

    // Delete class
    this.host.querySelectorAll<HTMLButtonElement>('.del-cls-btn').forEach((btn) => {
      btn.addEventListener('click', async () => {
        if (!window.confirm('Xóa lớp học này? Học sinh trong lớp sẽ chuyển về trạng thái "Chưa xếp lớp".')) return;
        const res = await bookApi.deleteClass(Number(btn.dataset.cid));
        if (res.ok) {
          await this.refresh();
          this.showMsg('✅ Đã xóa lớp học.');
        } else {
          this.showMsg(res.error || 'Lỗi xóa lớp.', true);
        }
      });
    });

    // Create Student
    this.host.querySelector<HTMLFormElement>('#adm-create-student-form')?.addEventListener('submit', async (e) => {
      e.preventDefault();
      const displayName = this.host.querySelector<HTMLInputElement>('#st-name')!.value.trim();
      const username = this.host.querySelector<HTMLInputElement>('#st-user')!.value.trim();
      const password = this.host.querySelector<HTMLInputElement>('#st-pass')!.value;
      const clsRaw = this.host.querySelector<HTMLSelectElement>('#st-class')!.value;
      const classId = clsRaw ? Number(clsRaw) : null;
      const res = await bookApi.createStudent(username, displayName, password, classId);
      if (res.ok && res.data?.student) {
        await this.refresh();
        this.showMsg(
          `✅ Đã thêm học sinh "${res.data.student.displayName}" (@${res.data.student.username})${res.data.student.classCode ? ` vào lớp ${res.data.student.classCode}` : ''}!`
        );
      } else {
        this.showMsg(res.error || 'Không thể thêm học sinh.', true);
      }
    });

    // Filter & search students
    this.host.querySelector<HTMLSelectElement>('#adm-filter-class')?.addEventListener('change', (e) => {
      this.filterClassId = (e.target as HTMLSelectElement).value;
      this.renderShell(false);
    });
    this.host.querySelector<HTMLInputElement>('#adm-search-st')?.addEventListener('input', (e) => {
      this.searchQuery = (e.target as HTMLInputElement).value;
      this.renderShell(false);
      const inp = this.host.querySelector<HTMLInputElement>('#adm-search-st');
      if (inp) {
        inp.focus();
        inp.setSelectionRange(inp.value.length, inp.value.length);
      }
    });

    // Assign / change student class
    this.host.querySelectorAll<HTMLSelectElement>('.assign-cls-select').forEach((sel) => {
      sel.addEventListener('change', async () => {
        const sid = Number(sel.dataset.sid);
        const classId = sel.value ? Number(sel.value) : null;
        const res = await bookApi.assignStudentClass(sid, classId);
        if (res.ok && res.data?.student) {
          await this.refresh();
          this.showMsg(
            `✅ Đã cập nhật lớp cho ${res.data.student.displayName}: ${res.data.student.classCode || 'Chưa xếp lớp'}.`
          );
        } else {
          this.showMsg(res.error || 'Không thể cập nhật lớp.', true);
        }
      });
    });

    // Reset student password
    this.host.querySelectorAll<HTMLButtonElement>('.reset-pw-btn').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const uname = btn.dataset.uname || '';
        const newPw = window.prompt(`Nhập mật khẩu mới cho học sinh @${uname} (tối thiểu 4 ký tự):`, '123456');
        if (!newPw) return;
        const res = await bookApi.resetStudentPassword(Number(btn.dataset.sid), newPw);
        if (res.ok) this.showMsg(`✅ Đã đổi mật khẩu cho @${uname}.`);
        else this.showMsg(res.error || 'Lỗi đổi mật khẩu.', true);
      });
    });

    // Delete student
    this.host.querySelectorAll<HTMLButtonElement>('.del-st-btn').forEach((btn) => {
      btn.addEventListener('click', async () => {
        const uname = btn.dataset.uname || '';
        if (!window.confirm(`Xóa tài khoản học sinh @${uname} và toàn bộ dữ liệu học của em này?`)) return;
        const res = await bookApi.deleteStudent(Number(btn.dataset.sid));
        if (res.ok) {
          await this.refresh();
          this.showMsg(`✅ Đã xóa tài khoản @${uname}.`);
        } else {
          this.showMsg(res.error || 'Lỗi xóa học sinh.', true);
        }
      });
    });
  }
}

