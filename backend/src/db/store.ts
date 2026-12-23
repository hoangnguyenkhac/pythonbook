import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Pool } from 'pg';

export type UserRole = 'admin' | 'student';

export interface ClassRecord {
  id: number;
  code: string;
  name: string;
  description: string;
  createdAt: string;
}

export interface UserRecord {
  id: number;
  username: string;
  displayName: string;
  passwordHash: string;
  role: UserRole;
  classId: number | null;
  createdAt: string;
}

export interface ProgressRecord {
  userId: number;
  xp: number;
  streakDays: number;
  lastStudyDate: string | null;
  hearts: number;
  badges: string[];
  lessons: Record<string, unknown>;
  bossPassed: string[];
  wrongQueue: Array<{ id: string; lessonId: string; prompt: string; addedAt: string }>;
  updatedAt: string;
}

export interface AttemptRecord {
  id: number;
  userId: number;
  lessonId: string;
  kind: string;
  score: number;
  maxScore: number;
  passed: boolean;
  usedHint: boolean;
  createdAt: string;
}

export interface CertificateRecord {
  code: string;
  userId: number;
  username: string;
  displayName: string;
  chapterId: string;
  chapterTitle: string;
  issuedAt: string;
}

export interface DataStore {
  init(): Promise<void>;
  // Users
  findUserByUsername(username: string): Promise<UserRecord | null>;
  findUserById(id: number): Promise<UserRecord | null>;
  createUser(
    username: string,
    displayName: string,
    passwordHash: string,
    role?: UserRole,
    classId?: number | null
  ): Promise<UserRecord>;
  listUsers(roleFilter?: UserRole): Promise<UserRecord[]>;
  updateUserClass(userId: number, classId: number | null): Promise<UserRecord | null>;
  updateUserPassword(userId: number, passwordHash: string): Promise<boolean>;
  deleteUser(userId: number): Promise<boolean>;
  // Classes
  listClasses(): Promise<ClassRecord[]>;
  findClassByCode(code: string): Promise<ClassRecord | null>;
  findClassById(id: number): Promise<ClassRecord | null>;
  createClass(code: string, name: string, description?: string): Promise<ClassRecord>;
  deleteClass(id: number): Promise<boolean>;
  // Progress & Attempts
  getProgress(userId: number): Promise<ProgressRecord>;
  saveProgress(progress: ProgressRecord): Promise<ProgressRecord>;
  addAttempt(attempt: Omit<AttemptRecord, 'id' | 'createdAt'>): Promise<AttemptRecord>;
  listAttempts(userId: number, limit?: number): Promise<AttemptRecord[]>;
  // Certificates
  issueCertificate(cert: Omit<CertificateRecord, 'issuedAt'>): Promise<CertificateRecord>;
  listUserCertificates(userId: number): Promise<CertificateRecord[]>;
  findCertificateByCode(code: string): Promise<CertificateRecord | null>;
}

function defaultProgress(userId: number): ProgressRecord {
  return {
    userId,
    xp: 0,
    streakDays: 0,
    lastStudyDate: null,
    hearts: 5,
    badges: [],
    lessons: {},
    bossPassed: [],
    wrongQueue: [],
    updatedAt: new Date().toISOString()
  };
}

// ==================== LOCAL JSON STORE ====================
interface LocalDbShape {
  nextUserId: number;
  nextClassId: number;
  nextAttemptId: number;
  classes: ClassRecord[];
  users: UserRecord[];
  progress: Record<string, ProgressRecord>;
  attempts: AttemptRecord[];
  certificates: CertificateRecord[];
}

class LocalJsonStore implements DataStore {
  private filePath: string;
  private data: LocalDbShape;

  constructor(filePath: string) {
    this.filePath = filePath;
    this.data = {
      nextUserId: 1,
      nextClassId: 1,
      nextAttemptId: 1,
      classes: [],
      users: [],
      progress: {},
      attempts: [],
      certificates: []
    };
  }

  async init(): Promise<void> {
    fs.mkdirSync(path.dirname(this.filePath), { recursive: true });
    if (fs.existsSync(this.filePath)) {
      try {
        const parsed = JSON.parse(fs.readFileSync(this.filePath, 'utf-8')) as Partial<LocalDbShape>;
        this.data = {
          nextUserId: parsed.nextUserId ?? 1,
          nextClassId: parsed.nextClassId ?? 1,
          nextAttemptId: parsed.nextAttemptId ?? 1,
          classes: parsed.classes ?? [],
          users: (parsed.users ?? []).map((u) => ({
            ...u,
            role: u.role ?? 'student',
            classId: u.classId ?? null
          })),
          progress: parsed.progress ?? {},
          attempts: parsed.attempts ?? [],
          certificates: parsed.certificates ?? []
        };
      } catch {
        this.persist();
      }
    } else {
      this.persist();
    }
  }

  private persist(): void {
    fs.writeFileSync(this.filePath, JSON.stringify(this.data, null, 2), 'utf-8');
  }

  async findUserByUsername(username: string): Promise<UserRecord | null> {
    const clean = username.trim().toLowerCase();
    return this.data.users.find((u) => u.username.toLowerCase() === clean) ?? null;
  }

  async findUserById(id: number): Promise<UserRecord | null> {
    return this.data.users.find((u) => u.id === id) ?? null;
  }

  async createUser(
    username: string,
    displayName: string,
    passwordHash: string,
    role: UserRole = 'student',
    classId: number | null = null
  ): Promise<UserRecord> {
    const user: UserRecord = {
      id: this.data.nextUserId++,
      username: username.trim().toLowerCase(),
      displayName: displayName.trim() || username.trim(),
      passwordHash,
      role,
      classId,
      createdAt: new Date().toISOString()
    };
    this.data.users.push(user);
    this.data.progress[String(user.id)] = defaultProgress(user.id);
    this.persist();
    return user;
  }

  async listUsers(roleFilter?: UserRole): Promise<UserRecord[]> {
    return roleFilter ? this.data.users.filter((u) => u.role === roleFilter) : [...this.data.users];
  }

  async updateUserClass(userId: number, classId: number | null): Promise<UserRecord | null> {
    const u = this.data.users.find((x) => x.id === userId);
    if (!u) return null;
    u.classId = classId;
    this.persist();
    return u;
  }

  async updateUserPassword(userId: number, passwordHash: string): Promise<boolean> {
    const u = this.data.users.find((x) => x.id === userId);
    if (!u) return false;
    u.passwordHash = passwordHash;
    this.persist();
    return true;
  }

  async deleteUser(userId: number): Promise<boolean> {
    const before = this.data.users.length;
    this.data.users = this.data.users.filter((u) => u.id !== userId);
    delete this.data.progress[String(userId)];
    this.data.attempts = this.data.attempts.filter((a) => a.userId !== userId);
    this.data.certificates = this.data.certificates.filter((c) => c.userId !== userId);
    this.persist();
    return this.data.users.length < before;
  }

  async listClasses(): Promise<ClassRecord[]> {
    return [...this.data.classes];
  }

  async findClassByCode(code: string): Promise<ClassRecord | null> {
    const clean = code.trim().toUpperCase();
    return this.data.classes.find((c) => c.code.toUpperCase() === clean) ?? null;
  }

  async findClassById(id: number): Promise<ClassRecord | null> {
    return this.data.classes.find((c) => c.id === id) ?? null;
  }

  async createClass(code: string, name: string, description = ''): Promise<ClassRecord> {
    const rec: ClassRecord = {
      id: this.data.nextClassId++,
      code: code.trim().toUpperCase(),
      name: name.trim(),
      description: description.trim(),
      createdAt: new Date().toISOString()
    };
    this.data.classes.push(rec);
    this.persist();
    return rec;
  }

  async deleteClass(id: number): Promise<boolean> {
    const before = this.data.classes.length;
    this.data.classes = this.data.classes.filter((c) => c.id !== id);
    this.data.users.forEach((u) => {
      if (u.classId === id) u.classId = null;
    });
    this.persist();
    return this.data.classes.length < before;
  }

  async getProgress(userId: number): Promise<ProgressRecord> {
    const existing = this.data.progress[String(userId)];
    if (existing) return existing;
    const fresh = defaultProgress(userId);
    this.data.progress[String(userId)] = fresh;
    this.persist();
    return fresh;
  }

  async saveProgress(progress: ProgressRecord): Promise<ProgressRecord> {
    progress.updatedAt = new Date().toISOString();
    this.data.progress[String(progress.userId)] = progress;
    this.persist();
    return progress;
  }

  async addAttempt(attempt: Omit<AttemptRecord, 'id' | 'createdAt'>): Promise<AttemptRecord> {
    const rec: AttemptRecord = {
      ...attempt,
      id: this.data.nextAttemptId++,
      createdAt: new Date().toISOString()
    };
    this.data.attempts.push(rec);
    if (this.data.attempts.length > 2000) this.data.attempts = this.data.attempts.slice(-2000);
    this.persist();
    return rec;
  }

  async listAttempts(userId: number, limit = 30): Promise<AttemptRecord[]> {
    return this.data.attempts.filter((a) => a.userId === userId).slice(-limit).reverse();
  }

  async issueCertificate(cert: Omit<CertificateRecord, 'issuedAt'>): Promise<CertificateRecord> {
    const existing = this.data.certificates.find((c) => c.userId === cert.userId && c.chapterId === cert.chapterId);
    if (existing) return existing;
    const rec: CertificateRecord = { ...cert, issuedAt: new Date().toISOString() };
    this.data.certificates.push(rec);
    this.persist();
    return rec;
  }

  async listUserCertificates(userId: number): Promise<CertificateRecord[]> {
    return this.data.certificates.filter((c) => c.userId === userId);
  }

  async findCertificateByCode(code: string): Promise<CertificateRecord | null> {
    const clean = code.trim().toUpperCase();
    return this.data.certificates.find((c) => c.code.toUpperCase() === clean) ?? null;
  }
}

// ==================== POSTGRESQL STORE ====================
class PostgresStore implements DataStore {
  private pool: Pool;

  constructor(connectionString: string) {
    this.pool = new Pool({ connectionString });
  }

  async init(): Promise<void> {
    const dir = path.dirname(fileURLToPath(import.meta.url));
    const sql = fs.readFileSync(path.join(dir, 'schema.sql'), 'utf-8');
    await this.pool.query(sql);
  }

  private mapUser(row: Record<string, unknown>): UserRecord {
    return {
      id: Number(row.id),
      username: String(row.username),
      displayName: String(row.display_name),
      passwordHash: String(row.password_hash),
      role: (row.role === 'admin' ? 'admin' : 'student') as UserRole,
      classId: row.class_id != null ? Number(row.class_id) : null,
      createdAt: new Date(String(row.created_at)).toISOString()
    };
  }

  private mapClass(row: Record<string, unknown>): ClassRecord {
    return {
      id: Number(row.id),
      code: String(row.code),
      name: String(row.name),
      description: String(row.description ?? ''),
      createdAt: new Date(String(row.created_at)).toISOString()
    };
  }

  async findUserByUsername(username: string): Promise<UserRecord | null> {
    const res = await this.pool.query('SELECT * FROM users WHERE LOWER(username) = LOWER($1)', [username.trim()]);
    return res.rows[0] ? this.mapUser(res.rows[0]) : null;
  }

  async findUserById(id: number): Promise<UserRecord | null> {
    const res = await this.pool.query('SELECT * FROM users WHERE id = $1', [id]);
    return res.rows[0] ? this.mapUser(res.rows[0]) : null;
  }

  async createUser(
    username: string,
    displayName: string,
    passwordHash: string,
    role: UserRole = 'student',
    classId: number | null = null
  ): Promise<UserRecord> {
    const res = await this.pool.query(
      'INSERT INTO users (username, display_name, password_hash, role, class_id) VALUES ($1,$2,$3,$4,$5) RETURNING *',
      [username.trim().toLowerCase(), displayName.trim() || username.trim(), passwordHash, role, classId]
    );
    const user = this.mapUser(res.rows[0]);
    await this.pool.query('INSERT INTO user_progress (user_id) VALUES ($1) ON CONFLICT DO NOTHING', [user.id]);
    return user;
  }

  async listUsers(roleFilter?: UserRole): Promise<UserRecord[]> {
    const res = roleFilter
      ? await this.pool.query('SELECT * FROM users WHERE role = $1 ORDER BY id ASC', [roleFilter])
      : await this.pool.query('SELECT * FROM users ORDER BY id ASC');
    return res.rows.map((r) => this.mapUser(r));
  }

  async updateUserClass(userId: number, classId: number | null): Promise<UserRecord | null> {
    const res = await this.pool.query('UPDATE users SET class_id = $1 WHERE id = $2 RETURNING *', [classId, userId]);
    return res.rows[0] ? this.mapUser(res.rows[0]) : null;
  }

  async updateUserPassword(userId: number, passwordHash: string): Promise<boolean> {
    const res = await this.pool.query('UPDATE users SET password_hash = $1 WHERE id = $2', [passwordHash, userId]);
    return (res.rowCount ?? 0) > 0;
  }

  async deleteUser(userId: number): Promise<boolean> {
    const res = await this.pool.query('DELETE FROM users WHERE id = $1', [userId]);
    return (res.rowCount ?? 0) > 0;
  }

  async listClasses(): Promise<ClassRecord[]> {
    const res = await this.pool.query('SELECT * FROM classes ORDER BY id ASC');
    return res.rows.map((r) => this.mapClass(r));
  }

  async findClassByCode(code: string): Promise<ClassRecord | null> {
    const res = await this.pool.query('SELECT * FROM classes WHERE UPPER(code) = UPPER($1)', [code.trim()]);
    return res.rows[0] ? this.mapClass(res.rows[0]) : null;
  }

  async findClassById(id: number): Promise<ClassRecord | null> {
    const res = await this.pool.query('SELECT * FROM classes WHERE id = $1', [id]);
    return res.rows[0] ? this.mapClass(res.rows[0]) : null;
  }

  async createClass(code: string, name: string, description = ''): Promise<ClassRecord> {
    const res = await this.pool.query(
      'INSERT INTO classes (code, name, description) VALUES ($1,$2,$3) RETURNING *',
      [code.trim().toUpperCase(), name.trim(), description.trim()]
    );
    return this.mapClass(res.rows[0]);
  }

  async deleteClass(id: number): Promise<boolean> {
    const res = await this.pool.query('DELETE FROM classes WHERE id = $1', [id]);
    return (res.rowCount ?? 0) > 0;
  }

  async getProgress(userId: number): Promise<ProgressRecord> {
    const res = await this.pool.query('SELECT * FROM user_progress WHERE user_id = $1', [userId]);
    const row = res.rows[0];
    if (!row) {
      const fresh = defaultProgress(userId);
      await this.saveProgress(fresh);
      return fresh;
    }
    return {
      userId: row.user_id,
      xp: row.xp,
      streakDays: row.streak_days,
      lastStudyDate: row.last_study_date,
      hearts: row.hearts,
      badges: row.badges_json ?? [],
      lessons: row.lessons_json ?? {},
      bossPassed: row.boss_passed_json ?? [],
      wrongQueue: row.wrong_queue_json ?? [],
      updatedAt: new Date(row.updated_at).toISOString()
    };
  }

  async saveProgress(p: ProgressRecord): Promise<ProgressRecord> {
    await this.pool.query(
      `INSERT INTO user_progress (user_id, xp, streak_days, last_study_date, hearts, badges_json, lessons_json, boss_passed_json, wrong_queue_json, updated_at)
       VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,NOW())
       ON CONFLICT (user_id) DO UPDATE SET
         xp = EXCLUDED.xp,
         streak_days = EXCLUDED.streak_days,
         last_study_date = EXCLUDED.last_study_date,
         hearts = EXCLUDED.hearts,
         badges_json = EXCLUDED.badges_json,
         lessons_json = EXCLUDED.lessons_json,
         boss_passed_json = EXCLUDED.boss_passed_json,
         wrong_queue_json = EXCLUDED.wrong_queue_json,
         updated_at = NOW()`,
      [
        p.userId, p.xp, p.streakDays, p.lastStudyDate, p.hearts,
        JSON.stringify(p.badges), JSON.stringify(p.lessons),
        JSON.stringify(p.bossPassed), JSON.stringify(p.wrongQueue)
      ]
    );
    return { ...p, updatedAt: new Date().toISOString() };
  }

  async addAttempt(attempt: Omit<AttemptRecord, 'id' | 'createdAt'>): Promise<AttemptRecord> {
    const res = await this.pool.query(
      `INSERT INTO attempts (user_id, lesson_id, kind, score, max_score, passed, used_hint)
       VALUES ($1,$2,$3,$4,$5,$6,$7) RETURNING *`,
      [attempt.userId, attempt.lessonId, attempt.kind, attempt.score, attempt.maxScore, attempt.passed, attempt.usedHint]
    );
    const r = res.rows[0];
    return {
      id: r.id, userId: r.user_id, lessonId: r.lesson_id, kind: r.kind,
      score: r.score, maxScore: r.max_score, passed: r.passed, usedHint: r.used_hint,
      createdAt: new Date(r.created_at).toISOString()
    };
  }

  async listAttempts(userId: number, limit = 30): Promise<AttemptRecord[]> {
    const res = await this.pool.query('SELECT * FROM attempts WHERE user_id = $1 ORDER BY created_at DESC LIMIT $2', [userId, limit]);
    return res.rows.map((r) => ({
      id: r.id, userId: r.user_id, lessonId: r.lesson_id, kind: r.kind,
      score: r.score, maxScore: r.max_score, passed: r.passed, usedHint: r.used_hint,
      createdAt: new Date(r.created_at).toISOString()
    }));
  }

  async issueCertificate(cert: Omit<CertificateRecord, 'issuedAt'>): Promise<CertificateRecord> {
    const existing = await this.pool.query('SELECT * FROM certificates WHERE user_id = $1 AND chapter_id = $2', [cert.userId, cert.chapterId]);
    if (existing.rows[0]) {
      const r = existing.rows[0];
      return {
        code: r.code, userId: r.user_id, username: r.username, displayName: r.display_name,
        chapterId: r.chapter_id, chapterTitle: r.chapter_title, issuedAt: new Date(r.issued_at).toISOString()
      };
    }
    const res = await this.pool.query(
      `INSERT INTO certificates (code, user_id, username, display_name, chapter_id, chapter_title)
       VALUES ($1,$2,$3,$4,$5,$6) RETURNING *`,
      [cert.code, cert.userId, cert.username, cert.displayName, cert.chapterId, cert.chapterTitle]
    );
    const r = res.rows[0];
    return {
      code: r.code, userId: r.user_id, username: r.username, displayName: r.display_name,
      chapterId: r.chapter_id, chapterTitle: r.chapter_title, issuedAt: new Date(r.issued_at).toISOString()
    };
  }

  async listUserCertificates(userId: number): Promise<CertificateRecord[]> {
    const res = await this.pool.query('SELECT * FROM certificates WHERE user_id = $1 ORDER BY issued_at DESC', [userId]);
    return res.rows.map((r) => ({
      code: r.code, userId: r.user_id, username: r.username, displayName: r.display_name,
      chapterId: r.chapter_id, chapterTitle: r.chapter_title, issuedAt: new Date(r.issued_at).toISOString()
    }));
  }

  async findCertificateByCode(code: string): Promise<CertificateRecord | null> {
    const res = await this.pool.query('SELECT * FROM certificates WHERE UPPER(code) = UPPER($1)', [code.trim()]);
    const r = res.rows[0];
    if (!r) return null;
    return {
      code: r.code, userId: r.user_id, username: r.username, displayName: r.display_name,
      chapterId: r.chapter_id, chapterTitle: r.chapter_title, issuedAt: new Date(r.issued_at).toISOString()
    };
  }
}

export function createStore(): DataStore {
  const dbUrl = process.env.DATABASE_URL?.trim();
  if (dbUrl) {
    console.log('[DB] Using PostgreSQL from DATABASE_URL');
    return new PostgresStore(dbUrl);
  }
  const dir = path.dirname(fileURLToPath(import.meta.url));
  const localPath = path.resolve(dir, '../../data/db.json');
  console.log(`[DB] DATABASE_URL not set -> using local JSON store at ${localPath}`);
  return new LocalJsonStore(localPath);
}
