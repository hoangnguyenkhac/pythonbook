// Mẫu Giấy chứng nhận khổ A4 ngang (1600x1131 px) — Trung tâm AI Robotic
// Trang trọng, rõ ràng, không kèm từ ngữ thừa.

export interface CertificateRenderInput {
  studentName: string;
  chapterTitle: string;
  issuedDate: string;
  code: string;
  isFullCourse?: boolean;
}

let cachedLogo: HTMLImageElement | null = null;
let cachedStamp: HTMLImageElement | null = null;

function loadImageCached(
  src: string,
  getCache: () => HTMLImageElement | null,
  setCache: (img: HTMLImageElement) => void
): Promise<HTMLImageElement | null> {
  const existing = getCache();
  if (existing && existing.complete && existing.naturalWidth > 0) {
    return Promise.resolve(existing);
  }
  return new Promise((resolve) => {
    const img = new Image();
    img.crossOrigin = 'anonymous';
    img.onload = () => {
      setCache(img);
      resolve(img);
    };
    img.onerror = () => resolve(null);
    img.src = src;
  });
}

function loadBrandLogo(): Promise<HTMLImageElement | null> {
  return loadImageCached('./logo-ai-robotic.png', () => cachedLogo, (img) => {
    cachedLogo = img;
  });
}

function loadOfficialStamp(): Promise<HTMLImageElement | null> {
  return loadImageCached('./stamp-ai-robotic.png', () => cachedStamp, (img) => {
    cachedStamp = img;
  });
}

export async function drawCertificateCanvas(
  canvas: HTMLCanvasElement,
  data: CertificateRenderInput
): Promise<void> {
  const [logo, stamp] = await Promise.all([loadBrandLogo(), loadOfficialStamp()]);
  const W = 1600;
  const H = 1131;
  canvas.width = W;
  canvas.height = H;
  const ctx = canvas.getContext('2d')!;

  const bg = ctx.createLinearGradient(0, 0, W, H);
  bg.addColorStop(0, '#ffffff');
  bg.addColorStop(0.55, '#fbf9f2');
  bg.addColorStop(1, '#f1f5fb');
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, W, H);

  // Corner ribbons in AI Robotic Navy & Cyan
  ctx.fillStyle = data.isFullCourse ? '#7c2d12' : '#082454';
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(240, 0);
  ctx.lineTo(0, 240);
  ctx.closePath();
  ctx.fill();

  ctx.fillStyle = '#00aeef';
  ctx.beginPath();
  ctx.moveTo(0, 240);
  ctx.lineTo(240, 0);
  ctx.lineTo(264, 0);
  ctx.lineTo(0, 264);
  ctx.closePath();
  ctx.fill();

  ctx.fillStyle = data.isFullCourse ? '#7c2d12' : '#082454';
  ctx.beginPath();
  ctx.moveTo(W, H);
  ctx.lineTo(W - 240, H);
  ctx.lineTo(W, H - 240);
  ctx.closePath();
  ctx.fill();

  // Double frames
  ctx.strokeStyle = '#d4a024';
  ctx.lineWidth = 9;
  ctx.strokeRect(42, 42, W - 84, H - 84);

  ctx.strokeStyle = data.isFullCourse ? '#9a3412' : '#082454';
  ctx.lineWidth = 3;
  ctx.strokeRect(62, 62, W - 124, H - 124);

  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  // Official AI Robotic Logo
  if (logo) {
    const logoH = 128;
    const logoW = (logo.naturalWidth / logo.naturalHeight) * logoH;
    ctx.drawImage(logo, (W - logoW) / 2, 86, logoW, logoH);
  }

  ctx.fillStyle = '#0072ce';
  ctx.font = '700 22px "Be Vietnam Pro", sans-serif';
  ctx.fillText('TRUNG TÂM AI ROBOTIC', W / 2, 238);

  // Main Title
  ctx.fillStyle = data.isFullCourse ? '#7c2d12' : '#082454';
  ctx.font = '700 52px "Crimson Pro", Georgia, serif';
  ctx.fillText('GIẤY CHỨNG NHẬN HOÀN THÀNH KHÓA HỌC', W / 2, 304);

  const lineGrad = ctx.createLinearGradient(W / 2 - 340, 0, W / 2 + 340, 0);
  lineGrad.addColorStop(0, '#00aeef');
  lineGrad.addColorStop(0.5, '#d4a024');
  lineGrad.addColorStop(1, '#082454');
  ctx.strokeStyle = lineGrad;
  ctx.lineWidth = 3.5;
  ctx.beginPath();
  ctx.moveTo(W / 2 - 340, 348);
  ctx.lineTo(W / 2 + 340, 348);
  ctx.stroke();

  ctx.fillStyle = '#475569';
  ctx.font = '500 30px "Be Vietnam Pro", sans-serif';
  ctx.fillText('Chứng nhận học viên', W / 2, 412);

  // Student Name
  const cleanName = (data.studentName || 'Học viên').trim().toUpperCase();
  let nameSize = 72;
  ctx.font = `800 ${nameSize}px "Be Vietnam Pro", sans-serif`;
  while (ctx.measureText(cleanName).width > W - 260 && nameSize > 32) {
    nameSize -= 4;
    ctx.font = `800 ${nameSize}px "Be Vietnam Pro", sans-serif`;
  }
  ctx.fillStyle = '#0f172a';
  ctx.fillText(cleanName, W / 2, 502);

  ctx.strokeStyle = 'rgba(212, 160, 36, 0.55)';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(W / 2 - 360, 554);
  ctx.lineTo(W / 2 + 360, 554);
  ctx.stroke();

  ctx.fillStyle = '#475569';
  ctx.font = '500 28px "Be Vietnam Pro", sans-serif';
  ctx.fillText('đã hoàn thành khóa học lập trình Python', W / 2, 616);

  // Course / Chapter title
  let chSize = 46;
  ctx.font = `700 ${chSize}px "Crimson Pro", Georgia, serif`;
  while (ctx.measureText(data.chapterTitle).width > W - 240 && chSize > 26) {
    chSize -= 2;
    ctx.font = `700 ${chSize}px "Crimson Pro", Georgia, serif`;
  }
  ctx.fillStyle = data.isFullCourse ? '#b45309' : '#0072ce';
  ctx.fillText(data.chapterTitle, W / 2, 694);

  // Official Red Stamp & Director Block (Right)
  const sigX = W - 380;
  ctx.save();
  ctx.textAlign = 'center';
  ctx.fillStyle = '#082454';
  ctx.font = '800 22px "Be Vietnam Pro", sans-serif';
  ctx.fillText('GIÁM ĐỐC TRUNG TÂM', sigX, 776);

  if (stamp) {
    const stampSize = 186;
    ctx.globalAlpha = 0.94;
    ctx.drawImage(stamp, sigX - stampSize / 2, 798, stampSize, stampSize);
    ctx.globalAlpha = 1;
  } else {
    ctx.strokeStyle = '#c91d23';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.arc(sigX, 891, 82, 0, Math.PI * 2);
    ctx.stroke();
    ctx.fillStyle = '#c91d23';
    ctx.font = '800 18px "Be Vietnam Pro", sans-serif';
    ctx.fillText('AI ROBOTIC', sigX, 891);
  }

  ctx.fillStyle = '#0f172a';
  ctx.font = '700 28px "Be Vietnam Pro", sans-serif';
  ctx.fillText('Nguyễn Minh Sơn', sigX, 1014);
  ctx.restore();

  // Footer Metadata (Left)
  ctx.textAlign = 'left';
  ctx.fillStyle = '#334155';
  ctx.font = '600 25px "Be Vietnam Pro", sans-serif';
  ctx.fillText(`Ngày cấp: ${data.issuedDate}`, 135, 862);
  ctx.font = '600 25px "JetBrains Mono", monospace';
  ctx.fillStyle = '#082454';
  ctx.fillText(`Mã chứng nhận: ${data.code}`, 135, 914);
  ctx.font = '500 21px "Be Vietnam Pro", sans-serif';
  ctx.fillStyle = '#64748b';
  ctx.fillText('Trung tâm AI Robotic', 135, 964);
}

export function downloadCertificatePNG(canvas: HTMLCanvasElement, filename: string): void {
  const url = canvas.toDataURL('image/png');
  const a = document.createElement('a');
  a.href = url;
  a.download = `${filename}.png`;
  a.click();
}

export function printCertificatePDF(canvas: HTMLCanvasElement, title: string): void {
  const dataUrl = canvas.toDataURL('image/png');
  const win = window.open('', '_blank', 'width=1100,height=780');
  if (!win) {
    window.alert('Trình duyệt đang chặn cửa sổ in. Hãy cho phép pop-up hoặc tải ảnh PNG nhé!');
    return;
  }
  win.document.write(`
    <!DOCTYPE html>
    <html lang="vi">
      <head>
        <meta charset="UTF-8" />
        <title>${title}</title>
        <style>
          @page { size: A4 landscape; margin: 0; }
          html, body { margin: 0; padding: 0; background: #fff; display: flex; align-items: center; justify-content: center; height: 100vh; }
          img { max-width: 100%; max-height: 100%; object-fit: contain; }
        </style>
      </head>
      <body>
        <img src="${dataUrl}" alt="${title}" onload="window.print();" />
      </body>
    </html>
  `);
  win.document.close();
}
