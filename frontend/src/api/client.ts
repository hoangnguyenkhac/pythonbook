// Nơi DUY NHẤT ở frontend gọi đến Backend API

const API_BASE = (import.meta.env.VITE_API_URL as string | undefined)?.replace(/\/$/, '') || 'http://127.0.0.1:3001';

export type UserRole = 'admin' | 'student';

export interface AuthUser {
  id: number;
  username: string;
  displayName: string;
  role: UserRole;
  classId: number | null;
  classCode: string | null;
  className: string | null;
}

export interface ServerCertificate {
  code: string;
  username: string;
  displayName: string;
  chapterId: string;
  chapterTitle: string;
  issuedAt: string;
}

export interface ServerProgressPayload {
  xp: number;
  streakDays: number;
  lastStudyDate: string | null;
  hearts: number;
  badges: string[];
  lessons: Record<string, unknown>;
  bossPassed: string[];
  wrongQueue: Array<{ id: string; lessonId: string; prompt: string; addedAt: string }>;
}

export interface AdminClassRow {
  id: number;
  code: string;
  name: string;
  description: string;
  studentCount: number;
  createdAt: string;
}

export interface AdminStudentRow {
  id: number;
  username: string;
  displayName: string;
  classId: number | null;
  classCode: string | null;
  className: string | null;
  xp: number;
  streakDays: number;
  completedLessons: number;
  solvedCodeCount: number;
  bossPassedCount: number;
  certificatesCount: number;
  createdAt: string;
}

class BookApiClient {
  public online = false;

  private async request<T>(path: string, init?: RequestInit): Promise<{ ok: boolean; status: number; data?: T; error?: string }> {
    try {
      const controller = new AbortController();
      const timer = window.setTimeout(() => controller.abort(), 4500);
      const res = await fetch(`${API_BASE}${path}`, {
        credentials: 'include',
        headers: { 'Content-Type': 'application/json', ...(init?.headers ?? {}) },
        signal: controller.signal,
        ...init
      });
      window.clearTimeout(timer);
      this.online = true;
      const body = await res.json().catch(() => ({}));
      if (!res.ok) {
        return { ok: false, status: res.status, error: body.error || `Lỗi máy chủ (${res.status})` };
      }
      return { ok: true, status: res.status, data: body as T };
    } catch {
      this.online = false;
      return { ok: false, status: 0, error: 'Không kết nối được tới máy chủ. Vui lòng kiểm tra backend đã khởi động chưa.' };
    }
  }

  async checkMe(): Promise<AuthUser | null> {
    const res = await this.request<{ user: AuthUser | null }>('/auth/me');
    return res.ok ? res.data?.user ?? null : null;
  }

  async register(username: string, password: string, displayName: string, classCode?: string) {
    return this.request<{ user: AuthUser }>('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ username, password, displayName, classCode })
    });
  }

  async login(username: string, password: string) {
    return this.request<{ user: AuthUser }>('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ username, password })
    });
  }

  async logout() {
    return this.request<{ ok: boolean }>('/auth/logout', { method: 'POST' });
  }

  async fetchProgress() {
    return this.request<{ progress: ServerProgressPayload; certificates: ServerCertificate[] }>('/me/progress');
  }

  async syncProgress(payload: Partial<ServerProgressPayload>) {
    return this.request<{ progress: ServerProgressPayload }>('/me/progress', {
      method: 'PUT',
      body: JSON.stringify(payload)
    });
  }

  async submitQuiz(lessonId: string, answers: Array<{ questionKey: string; value: string | number }>, usedHint = false) {
    return this.request<{
      score: number;
      maxScore: number;
      passed: boolean;
      xpEarned: number;
      details: Array<{ questionKey: string; correct: boolean; explanation: string }>;
    }>('/quiz/submit', {
      method: 'POST',
      body: JSON.stringify({ lessonId, answers, usedHint })
    });
  }

  async completeLesson(
    lessonId: string,
    body: {
      kind: 'lesson' | 'game' | 'code' | 'boss' | 'placement';
      score: number;
      maxScore: number;
      passed: boolean;
      usedHint?: boolean;
      chapterBossId?: string;
    }
  ) {
    return this.request<{ ok: boolean; xpEarned: number; progress: ServerProgressPayload }>(
      `/lessons/${encodeURIComponent(lessonId)}/complete`,
      { method: 'POST', body: JSON.stringify(body) }
    );
  }

  async requestCertificate(chapterId: string) {
    return this.request<{ certificate: ServerCertificate }>('/certificates', {
      method: 'POST',
      body: JSON.stringify({ chapterId })
    });
  }

  async verifyCertificate(code: string) {
    return this.request<{ valid: boolean; certificate: ServerCertificate }>(
      `/certificates/${encodeURIComponent(code.trim())}`
    );
  }

  // ==================== ADMIN APIS ====================
  async getAdminOverview() {
    return this.request<{ classes: AdminClassRow[]; students: AdminStudentRow[] }>('/admin/overview');
  }

  async createClass(name: string, code?: string, description?: string) {
    return this.request<{ classRoom: AdminClassRow }>('/admin/classes', {
      method: 'POST',
      body: JSON.stringify({ name, code, description })
    });
  }

  async deleteClass(id: number) {
    return this.request<{ ok: boolean }>(`/admin/classes/${id}`, { method: 'DELETE' });
  }

  async createStudent(username: string, displayName: string, password: string, classId: number | null) {
    return this.request<{ student: AdminStudentRow }>('/admin/students', {
      method: 'POST',
      body: JSON.stringify({ username, displayName, password, classId })
    });
  }

  async assignStudentClass(studentId: number, classId: number | null) {
    return this.request<{ student: AdminStudentRow }>(`/admin/students/${studentId}/class`, {
      method: 'PATCH',
      body: JSON.stringify({ classId })
    });
  }

  async resetStudentPassword(studentId: number, password: string) {
    return this.request<{ ok: boolean }>(`/admin/students/${studentId}/password`, {
      method: 'PATCH',
      body: JSON.stringify({ password })
    });
  }

  async deleteStudent(studentId: number) {
    return this.request<{ ok: boolean }>(`/admin/students/${studentId}`, { method: 'DELETE' });
  }
}

export const bookApi = new BookApiClient();
