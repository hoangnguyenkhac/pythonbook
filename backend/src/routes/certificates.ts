import crypto from 'node:crypto';
import type { FastifyInstance } from 'fastify';
import type { DataStore } from '../db/store.js';
import { getAuthUserId } from '../services/authService.js';

const CHAPTER_TITLES: Record<string, string> = {
  'chuong-00': 'Chương 0. Làm quen với lập trình',
  'chuong-01': 'Chương 1. Biến, dữ liệu và phép toán',
  'chuong-02': 'Chương 2. Rẽ nhánh',
  'chuong-03': 'Chương 3. Vòng lặp',
  'chuong-04': 'Chương 4. Chuỗi',
  'chuong-05': 'Chương 5. Danh sách và các cấu trúc dữ liệu',
  'chuong-06': 'Chương 6. Hàm và thư viện',
  'chuong-07': 'Chương 7. Lỗi, gỡ lỗi và tệp',
  'chuong-08': 'Chương 8. Thuật toán cơ bản và ôn thi',
  'chuong-09': 'Chương 9. Dự án cuối sách',
  'toan-khoa': 'Toàn khóa Python THCS (Đủ 10 chương)'
};

function makeCertCode(chapterId: string): string {
  const tag = chapterId === 'toan-khoa' ? 'FULL' : chapterId.replace('chuong-', 'CH');
  const yr = new Date().getFullYear();
  const rnd = crypto.randomBytes(3).toString('hex').toUpperCase();
  return `PY-${tag}-${yr}-${rnd}`;
}

export function registerCertificateRoutes(app: FastifyInstance, store: DataStore): void {
  app.get('/certificates', async (req, reply) => {
    const uid = getAuthUserId(req);
    if (!uid) return reply.code(401).send({ error: 'Chưa đăng nhập.' });
    const list = await store.listUserCertificates(uid);
    return reply.send({ certificates: list });
  });

  app.post<{ Body: { chapterId?: string } }>('/certificates', async (req, reply) => {
    const uid = getAuthUserId(req);
    if (!uid) return reply.code(401).send({ error: 'Vui lòng đăng nhập để nhận giấy chứng nhận có mã tra cứu.' });

    const chapterId = String(req.body?.chapterId ?? '');
    const chapterTitle = CHAPTER_TITLES[chapterId];
    if (!chapterTitle) {
      return reply.code(400).send({ error: 'Mã chương không hợp lệ.' });
    }

    const user = await store.findUserById(uid);
    const prog = await store.getProgress(uid);
    if (!user) return reply.code(404).send({ error: 'Không tìm thấy tài khoản.' });

    if (chapterId === 'toan-khoa') {
      const allTen = Object.keys(CHAPTER_TITLES).filter((k) => k.startsWith('chuong-'));
      const missing = allTen.filter((k) => !prog.bossPassed.includes(k));
      if (missing.length > 0) {
        return reply.code(403).send({
          error: `Cần hoàn thành Trùm cuối của đủ 10 chương để nhận chứng nhận toàn khóa (còn thiếu ${missing.length} chương).`
        });
      }
    } else if (!prog.bossPassed.includes(chapterId)) {
      return reply.code(403).send({
        error: 'Em cần vượt qua Trùm cuối chương (đạt từ 80% và qua cả 2 bài code) trước khi nhận chứng nhận!'
      });
    }

    const cert = await store.issueCertificate({
      code: makeCertCode(chapterId),
      userId: user.id,
      username: user.username,
      displayName: user.displayName,
      chapterId,
      chapterTitle
    });
    return reply.code(201).send({ certificate: cert });
  });

  app.get<{ Params: { code: string } }>('/certificates/:code', async (req, reply) => {
    const cert = await store.findCertificateByCode(req.params.code);
    if (!cert) {
      return reply.code(404).send({ error: 'Không tìm thấy giấy chứng nhận với mã này.' });
    }
    return reply.send({
      valid: true,
      certificate: {
        code: cert.code,
        displayName: cert.displayName,
        username: cert.username,
        chapterId: cert.chapterId,
        chapterTitle: cert.chapterTitle,
        issuedAt: cert.issuedAt
      }
    });
  });
}

