import crypto from 'node:crypto';
import type { FastifyReply, FastifyRequest } from 'fastify';

export const SESSION_COOKIE = 'pybook_sid';

function getSecret(): string {
  return process.env.SESSION_SECRET || 'dev-only-python-book-secret-change-me';
}

export function hashPassword(password: string): string {
  const salt = crypto.randomBytes(16).toString('hex');
  const derived = crypto.scryptSync(password, salt, 64).toString('hex');
  return `${salt}:${derived}`;
}

export function verifyPassword(password: string, stored: string): boolean {
  const [salt, expectedHex] = stored.split(':');
  if (!salt || !expectedHex) return false;
  const derived = crypto.scryptSync(password, salt, 64);
  const expected = Buffer.from(expectedHex, 'hex');
  if (derived.length !== expected.length) return false;
  return crypto.timingSafeEqual(derived, expected);
}

export function signSessionToken(userId: number): string {
  const payload = Buffer.from(JSON.stringify({ uid: userId, iat: Date.now() })).toString('base64url');
  const sig = crypto.createHmac('sha256', getSecret()).update(payload).digest('base64url');
  return `${payload}.${sig}`;
}

export function verifySessionToken(token?: string): number | null {
  if (!token) return null;
  const [payload, sig] = token.split('.');
  if (!payload || !sig) return null;
  const expected = crypto.createHmac('sha256', getSecret()).update(payload).digest('base64url');
  const a = Buffer.from(sig);
  const b = Buffer.from(expected);
  if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
  try {
    const parsed = JSON.parse(Buffer.from(payload, 'base64url').toString('utf-8')) as { uid?: number };
    return typeof parsed.uid === 'number' ? parsed.uid : null;
  } catch {
    return null;
  }
}

export function setSessionCookie(reply: FastifyReply, userId: number): void {
  const token = signSessionToken(userId);
  const isProd = process.env.NODE_ENV === 'production';
  reply.setCookie(SESSION_COOKIE, token, {
    httpOnly: true,
    secure: isProd,
    sameSite: isProd ? 'none' : 'lax',
    path: '/',
    maxAge: 60 * 60 * 24 * 30 // 30 days
  });
}

export function clearSessionCookie(reply: FastifyReply): void {
  reply.clearCookie(SESSION_COOKIE, { path: '/' });
}

export function getAuthUserId(req: FastifyRequest): number | null {
  const token = req.cookies?.[SESSION_COOKIE];
  return verifySessionToken(token);
}

export function updateStreakAndBadges(
  current: {
    xp: number;
    streakDays: number;
    lastStudyDate: string | null;
    badges: string[];
    bossPassed: string[];
    lessons: Record<string, unknown>;
  }
): void {
  const today = new Date().toISOString().slice(0, 10);
  if (!current.lastStudyDate) {
    current.streakDays = 1;
    current.lastStudyDate = today;
  } else if (current.lastStudyDate !== today) {
    const prev = new Date(current.lastStudyDate);
    const now = new Date(today);
    const diffDays = Math.round((now.getTime() - prev.getTime()) / (1000 * 60 * 60 * 24));
    current.streakDays = diffDays === 1 ? current.streakDays + 1 : 1;
    current.lastStudyDate = today;
  }

  const badgeSet = new Set(current.badges);
  if (current.xp >= 50) badgeSet.add('khoi-hanh');
  if (current.streakDays >= 3) badgeSet.add('chuoi-3-ngay');
  if (current.bossPassed.includes('chuong-03')) badgeSet.add('bac-thay-vong-lap');
  if (current.bossPassed.includes('chuong-07')) badgeSet.add('tho-san-loi');
  if (current.bossPassed.includes('chuong-08')) badgeSet.add('chien-binh-thuat-toan');
  if (current.bossPassed.length >= 10) badgeSet.add('tot-nghiep-toan-khoa');
  current.badges = Array.from(badgeSet);
}

