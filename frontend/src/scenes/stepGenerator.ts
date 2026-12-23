import type { SceneConfig, SimStep } from '../types';

function parseNumbers(raw: string, fallback: number[]): number[] {
  const nums = raw
    .split(/[\s,;]+/)
    .map((s) => Number(s.trim()))
    .filter((n) => Number.isFinite(n));
  return nums.length > 0 ? nums : fallback;
}

function clamp(v: number, min: number, max: number): number {
  return Math.max(min, Math.min(max, v));
}

export function generateSteps(config: SceneConfig, customRaw?: string): SimStep[] {
  const p = config.params ?? {};
  const input = (customRaw ?? config.customInput?.defaultValue ?? '').trim();

  switch (config.type) {
    case 'robotCards':
      return genRobotCards(config.variant, p, input);
    case 'typewriter':
      return genTypewriter(p, input);
    case 'variableBoxes':
      return genVariableBoxes(config.variant, p, input);
    case 'branchTrack':
      return genBranchTrack(config.variant, p, input);
    case 'numberLine':
      return genNumberLine(config.variant, p, input);
    case 'arrayTape':
      return genArrayTape(config.variant, p, input);
    case 'gridCubes':
      return genGridCubes(config.variant, p, input);
    case 'cabinetMachine':
      return genCabinetMachine(config.variant, p, input);
    case 'turtlePaper':
      return genTurtlePaper(config.variant, p, input);
    default:
      return [
        {
          line: 1,
          label: 'Sẵn sàng',
          detail: 'Bấm Chạy hoặc Từng bước để quan sát mô phỏng.',
          state: {}
        }
      ];
  }
}

function genRobotCards(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'race') {
    const n = clamp(parseInt(input, 10) || Number(p.n ?? 8), 3, 20);
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Khởi động cuộc đua với n = ${n}`,
        detail: `Đội Xanh dùng 1 vòng lặp (${n} bước). Đội Đỏ dùng 2 vòng lồng nhau (${n * n} bước).`,
        state: { mode: 'race', n, fast: 0, slow: 0, fastMax: n, slowMax: n * n }
      }
    ];
    for (let i = 1; i <= n; i++) {
      steps.push({
        line: i <= Math.ceil(n / 2) ? 3 : 7,
        label: `Vòng ${i}/${n}: Xanh đi ${i} bước — Đỏ đã phải đi ${i * n} bước`,
        detail: `Khi n = ${n}, thuật toán O(n) chỉ cần ${n} bước còn O(n²) tốn tới ${n * n} bước!`,
        state: { mode: 'race', n, fast: i, slow: i * n, fastMax: n, slowMax: n * n }
      });
    }
    return steps;
  }

  const cards = (Array.isArray(p.cards) ? p.cards : [
    'Mở gói mì',
    'Cho mì & gia vị vào tô',
    'Rót nước sôi',
    'Đậy nắp chờ 3 phút',
    'Thưởng thức!'
  ]) as string[];

  const customCards = input
    ? input
        .split('|')
        .map((s) => s.trim())
        .filter(Boolean)
    : cards;

  const list = customCards.length >= 2 ? customCards.slice(0, 7) : cards;
  return list.map((card, idx) => ({
    line: idx + 1,
    label: `Thẻ lệnh ${idx + 1}: ${card}`,
    detail: `Robot thực hiện đúng theo thẻ số ${idx + 1} từ trên xuống dưới, không bỏ qua hay tự đoán.`,
    state: { mode: 'cards', cards: list, activeIndex: idx, doneCount: idx + 1 }
  }));
}

function genTypewriter(p: Record<string, unknown>, input: string): SimStep[] {
  const defaultLines = (Array.isArray(p.lines)
    ? p.lines
    : ['Xin chào Python!', 'Mình là học sinh THCS', 'Học lập trình thật vui!']) as string[];
  const lines = input
    ? input
        .split('|')
        .map((s) => s.trim())
        .filter(Boolean)
    : defaultLines;
  const list = lines.length > 0 ? lines.slice(0, 6) : defaultLines;

  const steps: SimStep[] = [
    {
      line: 1,
      label: 'Nạp giấy vào máy đánh chữ',
      detail: 'Chương trình bắt đầu từ dòng đầu tiên và in lần lượt từng lệnh print().',
      state: { lines: list, printed: [], activeLine: -1 }
    }
  ];
  list.forEach((txt, idx) => {
    steps.push({
      line: idx + 1,
      label: `In dòng ${idx + 1}: "${txt}"`,
      detail: `Hàm print() đưa chuỗi "${txt}" ra màn hình rồi tự động xuống dòng.`,
      state: { lines: list, printed: list.slice(0, idx + 1), activeLine: idx }
    });
  });
  return steps;
}

function genVariableBoxes(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'swap') {
    const nums = parseNumbers(input, [Number(p.a ?? 5), Number(p.b ?? 9)]);
    const a0 = nums[0] ?? 5;
    const b0 = nums[1] ?? 9;
    return [
      {
        line: 1,
        label: `Gán a = ${a0}`,
        detail: `Đặt giá trị ${a0} vào chiếc hộp mang nhãn "a".`,
        state: { mode: 'boxes', boxes: [{ name: 'a', value: String(a0), type: 'int', highlight: true }, { name: 'b', value: '?', type: 'empty' }], flying: { value: String(a0), to: 'a' } }
      },
      {
        line: 2,
        label: `Gán b = ${b0}`,
        detail: `Đặt giá trị ${b0} vào chiếc hộp mang nhãn "b".`,
        state: { mode: 'boxes', boxes: [{ name: 'a', value: String(a0), type: 'int' }, { name: 'b', value: String(b0), type: 'int', highlight: true }], flying: { value: String(b0), to: 'b' } }
      },
      {
        line: 3,
        label: `Hoán đổi đồng thời: a, b = b, a`,
        detail: `Python đọc vế phải (${b0}, ${a0}) trước rồi cùng lúc đặt vào hai hộp a và b!`,
        state: { mode: 'boxes', boxes: [{ name: 'a', value: String(b0), type: 'int', highlight: true }, { name: 'b', value: String(a0), type: 'int', highlight: true }], swapping: true }
      },
      {
        line: 4,
        label: `Kết quả: a = ${b0}, b = ${a0}`,
        detail: `Giá trị mới thay thế giá trị cũ trong từng hộp.`,
        state: { mode: 'boxes', boxes: [{ name: 'a', value: String(b0), type: 'int' }, { name: 'b', value: String(a0), type: 'int' }] }
      }
    ];
  }

  if (variant === 'types') {
    const items = [
      { raw: '12', type: 'int', desc: 'Số nguyên (int) — không có dấu chấm thập phân' },
      { raw: '3.14', type: 'float', desc: 'Số thực (float) — có dấu chấm thập phân' },
      { raw: '"5"', type: 'str', desc: 'Chuỗi ký tự (str) — nằm trong dấu nháy, khác với số 5!' },
      { raw: 'True', type: 'bool', desc: 'Kiểu logic (bool) — chỉ có True hoặc False' }
    ];
    if (input) {
      const custom = input.trim();
      let detected = 'str';
      if (custom === 'True' || custom === 'False') detected = 'bool';
      else if (/^-?\d+$/.test(custom)) detected = 'int';
      else if (/^-?\d+\.\d+$/.test(custom)) detected = 'float';
      items.push({ raw: detected === 'str' && !custom.startsWith('"') ? `"${custom}"` : custom, type: detected, desc: `Giá trị em nhập có kiểu ${detected}` });
    }
    return items.map((it, i) => ({
      line: Math.min(i + 1, 4),
      label: `Phân loại ${it.raw} → ngăn ${it.type}`,
      detail: it.desc,
      state: {
        mode: 'types',
        activeItem: it,
        bins: ['int', 'float', 'str', 'bool'],
        sorted: items.slice(0, i + 1)
      }
    }));
  }

  if (variant === 'vending') {
    const parts = input.split(/[,|]/).map((s) => s.trim()).filter(Boolean);
    const name = parts[0] || String(p.name ?? 'Minh');
    const age = parseInt(parts[1] || String(p.age ?? '12'), 10) || 12;
    return [
      {
        line: 1,
        label: `Nhập tên: "${name}"`,
        detail: `Hàm input() nhận chuỗi "${name}" từ người dùng và cất vào biến ten.`,
        state: { mode: 'vending', stage: 'input1', inputs: [`ten = "${name}"`], receipt: [] }
      },
      {
        line: 2,
        label: `Nhập tuổi: "${age}" → int(${age})`,
        detail: `input() luôn trả về chuỗi "${age}", dùng int() để đổi sang số nguyên ${age}.`,
        state: { mode: 'vending', stage: 'input2', inputs: [`ten = "${name}"`, `tuoi = ${age}`], receipt: [] }
      },
      {
        line: 3,
        label: `Ghép phiếu bằng f-string`,
        detail: `f"Chào {ten}, năm sau bạn {tuoi + 1} tuổi!" thay giá trị biến vào chỗ {}.`,
        state: { mode: 'vending', stage: 'format', inputs: [`ten = "${name}"`, `tuoi = ${age}`], receipt: [`Chào ${name}!`, `Năm sau bạn ${age + 1} tuổi!`] }
      },
      {
        line: 4,
        label: `In phiếu kết quả`,
        detail: `Máy bán hàng trả ra phiếu đã định dạng gọn gàng.`,
        state: { mode: 'vending', stage: 'done', inputs: [`ten = "${name}"`, `tuoi = ${age}`], receipt: [`Chào ${name}!`, `Năm sau bạn ${age + 1} tuổi!`] }
      }
    ];
  }

  if (variant === 'candy') {
    const nums = parseNumbers(input, [Number(p.total ?? 17), Number(p.plates ?? 5)]);
    const total = clamp(Math.round(nums[0] ?? 17), 1, 30);
    const plates = clamp(Math.round(nums[1] ?? 5), 1, 8);
    const quotient = Math.floor(total / plates);
    const remainder = total % plates;
    return [
      {
        line: 1,
        label: `Có ${total} viên kẹo và ${plates} cái đĩa`,
        detail: `Chuẩn bị chia đều ${total} viên kẹo vào ${plates} đĩa.`,
        state: { mode: 'candy', total, plates, perPlate: 0, remainder: total, stage: 'start' }
      },
      {
        line: 2,
        label: `Chia lấy nguyên: ${total} // ${plates} = ${quotient}`,
        detail: `Mỗi đĩa nhận được đúng ${quotient} viên kẹo.`,
        state: { mode: 'candy', total, plates, perPlate: quotient, remainder, stage: 'quotient' }
      },
      {
        line: 3,
        label: `Chia lấy dư: ${total} % ${plates} = ${remainder}`,
        detail: `Còn dư ${remainder} viên kẹo nằm ngoài đĩa (luôn nhỏ hơn ${plates}).`,
        state: { mode: 'candy', total, plates, perPlate: quotient, remainder, stage: 'remainder' }
      },
      {
        line: 4,
        label: `Chia thực: ${total} / ${plates} = ${(total / plates).toFixed(2)}`,
        detail: `Phép chia / trong Python luôn trả về số thực (float).`,
        state: { mode: 'candy', total, plates, perPlate: quotient, remainder, stage: 'float' }
      }
    ];
  }

  if (variant === 'scope') {
    const xVal = clamp(parseInt(input, 10) || 10, 1, 99);
    return [
      {
        line: 1,
        label: `Tạo biến toàn cục x = ${xVal}`,
        detail: `Phòng Toàn cục (Global) lưu biến x = ${xVal}. Mọi nơi đều đọc được.`,
        state: { mode: 'scope', globalVars: [{ name: 'x', value: String(xVal) }], localVars: [], activeRoom: 'global' }
      },
      {
        line: 2,
        label: `Gọi hàm doi_so() — mở phòng Cục bộ`,
        detail: `Khi hàm chạy, Python mở một phòng kính riêng (Local) cho các biến bên trong hàm.`,
        state: { mode: 'scope', globalVars: [{ name: 'x', value: String(xVal) }], localVars: [{ name: 'x', value: String(xVal + 5) }], activeRoom: 'local' }
      },
      {
        line: 4,
        label: `Trong hàm: x = ${xVal + 5} (chỉ đổi trong phòng Cục bộ)`,
        detail: `Biến x bên trong hàm là biến cục bộ riêng biệt, không làm thay đổi x bên ngoài!`,
        state: { mode: 'scope', globalVars: [{ name: 'x', value: String(xVal) }], localVars: [{ name: 'x', value: String(xVal + 5) }], activeRoom: 'local' }
      },
      {
        line: 6,
        label: `Hàm kết thúc — phòng Cục bộ biến mất, x toàn cục vẫn là ${xVal}`,
        detail: `Ngoài hàm in ra ${xVal}, không phải ${xVal + 5}!`,
        state: { mode: 'scope', globalVars: [{ name: 'x', value: String(xVal) }], localVars: [], activeRoom: 'global' }
      }
    ];
  }

  // Default: variable trace table (e.g. try-except / step trace 7.2)
  const rawVal = input || '0';
  const num = Number(rawVal);
  const isZero = Number.isFinite(num) && num === 0;
  const isValidNum = rawVal !== '' && Number.isFinite(num);
  if (!isValidNum) {
    return [
      { line: 1, label: `Thử chạy khối try với đầu vào "${rawVal}"`, detail: 'Python đi vào nhánh try trước.', state: { mode: 'trace', rows: [{ step: 1, var: 's', val: `"${rawVal}"`, status: 'ok' }], branch: 'try' } },
      { line: 2, label: `Lỗi ValueError khi gọi int("${rawVal}")`, detail: 'Không thể đổi chữ thành số nguyên! Python nhảy ngay sang except ValueError.', state: { mode: 'trace', rows: [{ step: 1, var: 's', val: `"${rawVal}"`, status: 'ok' }, { step: 2, var: 'Lỗi', val: 'ValueError', status: 'error' }], branch: 'except' } },
      { line: 5, label: 'Chạy nhánh except ValueError', detail: 'In thông báo thân thiện thay vì làm sập chương trình!', state: { mode: 'trace', rows: [{ step: 1, var: 's', val: `"${rawVal}"`, status: 'ok' }, { step: 2, var: 'Kết quả', val: 'Bắt lỗi an toàn', status: 'safe' }], branch: 'safe' } }
    ];
  }
  if (isZero) {
    return [
      { line: 1, label: 'Thử chạy khối try với x = 0', detail: 'Python đổi "0" thành số 0 thành công.', state: { mode: 'trace', rows: [{ step: 1, var: 'x', val: '0', status: 'ok' }], branch: 'try' } },
      { line: 3, label: 'Lỗi ZeroDivisionError khi tính 100 / 0', detail: 'Không thể chia cho 0! Python nhảy sang except ZeroDivisionError.', state: { mode: 'trace', rows: [{ step: 1, var: 'x', val: '0', status: 'ok' }, { step: 2, var: 'Lỗi', val: 'ZeroDivisionError', status: 'error' }], branch: 'except' } },
      { line: 7, label: 'Chạy nhánh except ZeroDivisionError', detail: 'Thông báo "Không thể chia cho 0!" và chương trình vẫn chạy tiếp bình thường.', state: { mode: 'trace', rows: [{ step: 1, var: 'x', val: '0', status: 'ok' }, { step: 2, var: 'Kết quả', val: 'Đã xử lý chia 0', status: 'safe' }], branch: 'safe' } }
    ];
  }
  return [
    { line: 1, label: `Thử chạy khối try với x = ${num}`, detail: `Đổi chuỗi thành số ${num} thành công.`, state: { mode: 'trace', rows: [{ step: 1, var: 'x', val: String(num), status: 'ok' }], branch: 'try' } },
    { line: 3, label: `Tính 100 / ${num} = ${(100 / num).toFixed(2)}`, detail: 'Không có lỗi nào xảy ra, bỏ qua toàn bộ các nhánh except.', state: { mode: 'trace', rows: [{ step: 1, var: 'x', val: String(num), status: 'ok' }, { step: 2, var: 'kq', val: (100 / num).toFixed(2), status: 'safe' }], branch: 'safe' } }
  ];
}

function genBranchTrack(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'circuit') {
    const tokens = input.split(/[\s,]+/).filter(Boolean);
    const a = tokens[0] ? tokens[0].toLowerCase() !== 'false' && tokens[0] !== '0' : true;
    const b = tokens[1] ? tokens[1].toLowerCase() !== 'false' && tokens[1] !== '0' : false;
    const andRes = a && b;
    const orRes = a || b;
    return [
      {
        line: 1,
        label: `Công tắc A = ${a ? 'True' : 'False'}, Công tắc B = ${b ? 'True' : 'False'}`,
        detail: 'Quan sát hai công tắc: đóng (True) cho dòng điện đi qua, mở (False) ngắt dòng điện.',
        state: { mode: 'circuit', a, b, op: 'init', lampOn: false }
      },
      {
        line: 3,
        label: `Phép AND (nối tiếp): ${a ? 'True' : 'False'} and ${b ? 'True' : 'False'} → ${andRes ? 'True' : 'False'}`,
        detail: 'Phép and chỉ True khi CẢ HAI công tắc cùng đóng (True).',
        state: { mode: 'circuit', a, b, op: 'and', lampOn: andRes }
      },
      {
        line: 4,
        label: `Phép OR (song song): ${a ? 'True' : 'False'} or ${b ? 'True' : 'False'} → ${orRes ? 'True' : 'False'}`,
        detail: 'Phép or chỉ cần ÍT NHẤT MỘT công tắc đóng là đèn sáng!',
        state: { mode: 'circuit', a, b, op: 'or', lampOn: orRes }
      },
      {
        line: 5,
        label: `Phép NOT: not ${a ? 'True' : 'False'} → ${!a ? 'True' : 'False'}`,
        detail: 'Phép not đảo ngược True thành False và ngược lại.',
        state: { mode: 'circuit', a, b, op: 'not', lampOn: !a }
      }
    ];
  }

  if (variant === 'chute') {
    const score = clamp(parseFloat(input) || Number(p.score ?? 7.5), 0, 10);
    const tiers = [
      { label: 'Giỏi (>= 8)', cond: score >= 8, line: 2 },
      { label: 'Khá (>= 6.5)', cond: score >= 6.5, line: 4 },
      { label: 'Trung bình (>= 5)', cond: score >= 5, line: 6 },
      { label: 'Chưa đạt (else)', cond: true, line: 8 }
    ];
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Thả quả bóng điểm = ${score}`,
        detail: 'Bóng đi qua các cửa điều kiện từ trên xuống dưới.',
        state: { mode: 'chute', score, checkedTier: -1, matchedTier: -1, tiers: tiers.map((t) => t.label) }
      }
    ];
    for (let i = 0; i < tiers.length; i++) {
      if (tiers[i].cond) {
        steps.push({
          line: tiers[i].line,
          label: `Khớp cửa ${i + 1}: ${tiers[i].label} → ĐÚNG!`,
          detail: `Gặp điều kiện đúng đầu tiên, bóng rơi ngay vào ngăn "${tiers[i].label}" và DỪNG xét các cửa dưới!`,
          state: { mode: 'chute', score, checkedTier: i, matchedTier: i, tiers: tiers.map((t) => t.label) }
        });
        break;
      } else {
        steps.push({
          line: tiers[i].line,
          label: `Kiểm tra cửa ${i + 1}: ${tiers[i].label} → Sai`,
          detail: `Điểm ${score} chưa thỏa cửa này, bóng lăn xuống cửa tiếp theo.`,
          state: { mode: 'chute', score, checkedTier: i, matchedTier: -1, tiers: tiers.map((t) => t.label) }
        });
      }
    }
    return steps;
  }

  // Default: train on diverging railway track (if / else)
  const score = clamp(parseFloat(input) || Number(p.score ?? 7), 0, 10);
  const pass = score >= 5;
  return [
    {
      line: 1,
      label: `Đọc giá trị diem = ${score}`,
      detail: 'Đoàn tàu tiến đến ngã ba ghi đường ray.',
      state: { mode: 'train', score, progress: 0.15, branch: 'none' }
    },
    {
      line: 2,
      label: `Kiểm tra điều kiện: diem >= 5 (${score} >= 5 là ${pass ? 'True' : 'False'})`,
      detail: pass ? 'Điều kiện ĐÚNG — gạt cần đường ray sang nhánh trái (if).' : 'Điều kiện SAI — gạt cần đường ray sang nhánh phải (else).',
      state: { mode: 'train', score, progress: 0.5, branch: pass ? 'left' : 'right' }
    },
    {
      line: pass ? 3 : 5,
      label: pass ? 'Chạy nhánh if: In "Đỗ!"' : 'Chạy nhánh else: In "Cần cố gắng thêm!"',
      detail: 'Chỉ duy nhất MỘT nhánh được thực hiện trong câu lệnh if–else.',
      state: { mode: 'train', score, progress: 1.0, branch: pass ? 'left' : 'right' }
    }
  ];
}

function genNumberLine(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'marbles') {
    const n = clamp(parseInt(input, 10) || Number(p.n ?? 5), 1, 10);
    const steps: SimStep[] = [
      {
        line: 1,
        label: 'Khởi tạo tong = 0 (ống bi rỗng)',
        detail: 'Luôn phải đặt biến tích lũy tong = 0 TRƯỚC khi vào vòng lặp.',
        state: { mode: 'marbles', n, i: 0, total: 0, maxTotal: (n * (n + 1)) / 2 }
      }
    ];
    let total = 0;
    for (let i = 1; i <= n; i++) {
      total += i;
      steps.push({
        line: 3,
        label: `Lượt i = ${i}: thả thêm ${i} viên bi → tong = ${total}`,
        detail: `tong = tong + ${i} làm mức bi trong ống tăng lên ${total}.`,
        state: { mode: 'marbles', n, i, total, maxTotal: (n * (n + 1)) / 2 }
      });
    }
    steps.push({
      line: 4,
      label: `Kết thúc vòng lặp — In tong = ${total}`,
      detail: `Tổng 1 + 2 + ... + ${n} = ${total}.`,
      state: { mode: 'marbles', n, i: n, total, maxTotal: (n * (n + 1)) / 2, done: true }
    });
    return steps;
  }

  if (variant === 'wheel') {
    const start = clamp(parseInt(input, 10) || Number(p.start ?? 4), 1, 8);
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Khởi tạo dem = ${start}`,
        detail: 'Đèn xanh bật khi điều kiện dem > 0 còn Đúng.',
        state: { mode: 'wheel', dem: start, start, angle: 0, greenLight: true, printed: [] }
      }
    ];
    const printed: number[] = [];
    for (let d = start; d > 0; d--) {
      printed.push(d);
      steps.push({
        line: 3,
        label: `dem = ${d} > 0 (Đúng) → In ${d}, giảm dem còn ${d - 1}`,
        detail: 'Bánh xe quay thêm 1 vòng và nhớ giảm biến dem để không lặp vô hạn!',
        state: { mode: 'wheel', dem: d - 1, start, angle: (start - d + 1) * 72, greenLight: d - 1 > 0, printed: [...printed] }
      });
    }
    steps.push({
      line: 2,
      label: 'dem = 0 → Điều kiện dem > 0 SAI! Đèn đỏ bật — Dừng vòng while.',
      detail: 'Vòng lặp while kết thúc an toàn và in "Phóng tên lửa!".',
      state: { mode: 'wheel', dem: 0, start, angle: start * 72, greenLight: false, printed: [...printed], done: true }
    });
    return steps;
  }

  if (variant === 'clock') {
    const nums = parseNumbers(input, [Number(p.rows ?? 3), Number(p.cols ?? 4)]);
    const rows = clamp(Math.round(nums[0] ?? 3), 2, 4);
    const cols = clamp(Math.round(nums[1] ?? 4), 2, 5);
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Vòng lặp lồng: ${rows} hàng × ${cols} cột`,
        detail: 'Kim giờ (vòng ngoài) nhích 1 nấc thì kim phút (vòng trong) chạy đủ 1 vòng!',
        state: { mode: 'clock', rows, cols, r: 0, c: 0, grid: [] }
      }
    ];
    const grid: string[] = [];
    for (let r = 1; r <= rows; r++) {
      let rowStr = '';
      for (let c = 1; c <= cols; c++) {
        rowStr += '* ';
        const copy = [...grid, rowStr.trim()];
        steps.push({
          line: 3,
          label: `Hàng ${r}/${rows} (kim giờ), Cột ${c}/${cols} (kim phút)`,
          detail: `Vẽ dấu * tại vị trí (${r}, ${c}).`,
          state: { mode: 'clock', rows, cols, r, c, grid: copy }
        });
      }
      grid.push(rowStr.trim());
    }
    return steps;
  }

  // Default: numberLine (Bài 3.1 for và range)
  const nums = parseNumbers(input, [Number(p.start ?? 1), Number(p.stop ?? 6), Number(p.step ?? 1)]);
  const start = clamp(Math.round(nums[0] ?? 1), -5, 15);
  const stop = clamp(Math.round(nums[1] ?? 6), -5, 18);
  let step = Math.round(nums[2] ?? (start <= stop ? 1 : -1));
  if (step === 0) step = 1;
  if (start < stop && step < 0) step = Math.abs(step);
  if (start > stop && step > 0) step = -Math.abs(step);

  const values: number[] = [];
  if (step > 0) {
    for (let v = start; v < stop && values.length < 12; v += step) values.push(v);
  } else {
    for (let v = start; v > stop && values.length < 12; v += step) values.push(v);
  }

  const minTick = Math.min(start, stop, ...values);
  const maxTick = Math.max(start, stop, ...values);

  const steps: SimStep[] = [
    {
      line: 1,
      label: `Chuẩn bị range(${start}, ${stop}${step !== 1 ? `, ${step}` : ''})`,
      detail: `Nhân vật bắt đầu tại ${start}, mỗi bước nhảy ${step > 0 ? `+${step}` : step}, dừng TRƯỚC ${stop} (không lấy ${stop}!).`,
      state: { mode: 'jump', start, stop, step, minTick, maxTick, current: null, visited: [] }
    }
  ];

  values.forEach((v, idx) => {
    steps.push({
      line: 2,
      label: `Lượt ${idx + 1}: biến i = ${v} → print(${v})`,
      detail: `Nhân vật nhảy tới ô ${v} trên trục số và in ra ${v}.`,
      state: { mode: 'jump', start, stop, step, minTick, maxTick, current: v, visited: values.slice(0, idx + 1) }
    });
  });

  steps.push({
    line: 1,
    label: `Chạm ngưỡng dừng ${stop} (không lấy ${stop}) — Kết thúc vòng for!`,
    detail: `Tổng cộng đã chạy ${values.length} lượt: [${values.join(', ')}].`,
    state: { mode: 'jump', start, stop, step, minTick, maxTick, current: null, visited: values, done: true }
  });
  return steps;
}

function genArrayTape(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'slice') {
    const raw = (input || String(p.text ?? 'PYTHON')).slice(0, 10);
    const chars = raw.split('');
    const a = Number(p.start ?? 1);
    const b = Math.min(Number(p.stop ?? 4), chars.length);
    return [
      {
        line: 1,
        label: `Chuỗi s = "${raw}" (độ dài len(s) = ${chars.length})`,
        detail: 'Mỗi ký tự là một hạt được đánh chỉ số từ 0 đến len(s)-1 (và chỉ số âm từ -1 ở cuối).',
        state: { mode: 'slice', chars, highlightRange: [-1, -1], result: '' }
      },
      {
        line: 2,
        label: `Truy cập s[0] = "${chars[0]}" và s[-1] = "${chars[chars.length - 1]}"`,
        detail: 'Chỉ số 0 là ký tự đầu tiên, chỉ số -1 là ký tự cuối cùng.',
        state: { mode: 'slice', chars, highlightIndices: [0, chars.length - 1], result: `${chars[0]} và ${chars[chars.length - 1]}` }
      },
      {
        line: 3,
        label: `Cắt chuỗi s[${a}:${b}] = "${raw.slice(a, b)}"`,
        detail: `Dao cắt lấy từ vị trí ${a} đến trước vị trí ${b} (không gồm ${b}).`,
        state: { mode: 'slice', chars, highlightRange: [a, b], result: raw.slice(a, b) }
      },
      {
        line: 4,
        label: `Đảo chuỗi s[::-1] = "${chars.slice().reverse().join('')}"`,
        detail: 'Bước nhảy -1 đi ngược từ cuối về đầu tạo ra chuỗi đảo ngược!',
        state: { mode: 'slice', chars: chars.slice().reverse(), highlightRange: [0, chars.length], result: chars.slice().reverse().join('') }
      }
    ];
  }

  if (variant === 'caesar') {
    const parts = input.split(/[,|]/).map((s) => s.trim());
    const text = ((parts[0] || String(p.text ?? 'HELLO')).toUpperCase().replace(/[^A-Z]/g, '') || 'HELLO').slice(0, 8);
    const shift = clamp(parseInt(parts[1] || String(p.shift ?? '3'), 10) || 3, 1, 25);
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Vòng mã Caesar: dịch sang phải k = ${shift} chữ`,
        detail: `Mỗi chữ cái trong "${text}" sẽ xoay tiến thêm ${shift} vị trí trong bảng chữ cái.`,
        state: { mode: 'caesar', text, shift, index: -1, encoded: '' }
      }
    ];
    let encoded = '';
    for (let i = 0; i < text.length; i++) {
      const code = text.charCodeAt(i) - 65;
      const nc = String.fromCharCode(((code + shift) % 26) + 65);
      encoded += nc;
      steps.push({
        line: 3,
        label: `'${text[i]}' + ${shift} → '${nc}'`,
        detail: `Xoay vòng mã từ '${text[i]}' sang '${nc}'. Chuỗi mã hóa hiện tại: "${encoded}".`,
        state: { mode: 'caesar', text, shift, index: i, fromChar: text[i], toChar: nc, encoded }
      });
    }
    return steps;
  }

  if (variant === 'listOps') {
    const base = input ? input.split(/[\s,]+/).filter(Boolean).slice(0, 6) : ['Bút', 'Vở', 'Thước'];
    const s1 = [...base];
    const s2 = [...s1, 'Tẩy'];
    const s3 = [...s2];
    s3[0] = 'Bút chì';
    const popped = s3[s3.length - 1];
    const s4 = s3.slice(0, -1);
    return [
      { line: 1, label: `Tạo danh sách a = [${s1.map((x) => `"${x}"`).join(', ')}]`, detail: 'Mỗi phần tử nằm trong một ngăn tủ có đánh số từ 0.', state: { mode: 'lockers', items: s1, active: -1 } },
      { line: 2, label: `a.append("Tẩy") — Thêm vào cuối`, detail: 'Phương thức append() mở thêm 1 ngăn mới ở cuối dãy.', state: { mode: 'lockers', items: s2, active: s2.length - 1 } },
      { line: 3, label: `a[0] = "Bút chì" — Sửa phần tử đầu`, detail: 'Khác với chuỗi, danh sách (list) cho phép thay đổi trực tiếp phần tử bên trong!', state: { mode: 'lockers', items: s3, active: 0 } },
      { line: 4, label: `a.pop() — Lấy và xóa phần tử cuối ("${popped}")`, detail: `pop() gỡ ngăn cuối cùng ra khỏi danh sách, còn ${s4.length} phần tử.`, state: { mode: 'lockers', items: s4, active: s4.length - 1 } }
    ];
  }

  if (variant === 'scanAlias') {
    const nums = parseNumbers(input, [4, 9, 2, 7, 5]).slice(0, 8);
    const steps: SimStep[] = [
      { line: 1, label: `Khởi tạo danh sách a = [${nums.join(', ')}]`, detail: 'Chuẩn bị tia quét đi qua từng phần tử để tìm số lớn nhất.', state: { mode: 'scan', items: nums, scanIdx: -1, bestIdx: 0, alias: false } }
    ];
    let bestIdx = 0;
    nums.forEach((v, i) => {
      if (v > nums[bestIdx]) bestIdx = i;
      steps.push({
        line: 3,
        label: `Quét a[${i}] = ${v} — Lớn nhất hiện tại: ${nums[bestIdx]}`,
        detail: v === nums[bestIdx] ? `Cập nhật số lớn nhất mới là ${v}!` : `${v} không lớn hơn ${nums[bestIdx]}, giữ nguyên.`,
        state: { mode: 'scan', items: nums, scanIdx: i, bestIdx, alias: false }
      });
    });
    steps.push({
      line: 5,
      label: 'Cảnh báo: b = a khiến hai nhãn a và b CÙNG TRỎ một hộp!',
      detail: 'Muốn tạo bản sao độc lập, hãy dùng b = a.copy() hoặc b = a[:].',
      state: { mode: 'scan', items: nums, scanIdx: -1, bestIdx, alias: true }
    });
    return steps;
  }

  if (variant === 'binarySearch') {
    const parts = input.split('|');
    const arr = parseNumbers(parts[0] || '2 5 8 12 16 23 38 56', [2, 5, 8, 12, 16, 23, 38, 56])
      .slice(0, 10)
      .sort((a, b) => a - b);
    const target = Number(parts[1]?.trim() ?? p.target ?? 23);
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Tìm kiếm nhị phân số x = ${target} trong dãy đã sắp xếp`,
        detail: 'Mỗi bước chỉ cần lật thẻ ở chính giữa (mid) rồi loại bỏ hẳn một nửa dãy!',
        state: { mode: 'search', items: arr, low: 0, high: arr.length - 1, mid: -1, target, found: -1 }
      }
    ];
    let low = 0;
    let high = arr.length - 1;
    while (low <= high) {
      const mid = Math.floor((low + high) / 2);
      if (arr[mid] === target) {
        steps.push({
          line: 5,
          label: `Lật thẻ giữa mid = ${mid}: thấy ${arr[mid]} == ${target} → TÌM THẤY!`,
          detail: `Chỉ mất vài bước đã tìm ra ${target} tại chỉ số ${mid}!`,
          state: { mode: 'search', items: arr, low, high, mid, target, found: mid }
        });
        return steps;
      } else if (arr[mid] < target) {
        steps.push({
          line: 7,
          label: `mid = ${mid} (${arr[mid]} < ${target}) → Loại bỏ nửa trái!`,
          detail: `Vì dãy đã tăng dần, ${target} chỉ có thể nằm bên phải (${mid + 1}..${high}).`,
          state: { mode: 'search', items: arr, low, high, mid, target, found: -1 }
        });
        low = mid + 1;
      } else {
        steps.push({
          line: 9,
          label: `mid = ${mid} (${arr[mid]} > ${target}) → Loại bỏ nửa phải!`,
          detail: `${target} nhỏ hơn ${arr[mid]}, nên thu hẹp về nửa trái (${low}..${mid - 1}).`,
          state: { mode: 'search', items: arr, low, high, mid, target, found: -1 }
        });
        high = mid - 1;
      }
    }
    steps.push({
      line: 10,
      label: `Không tìm thấy ${target} trong dãy`,
      detail: 'Khi low > high nghĩa là không còn thẻ nào để xét.',
      state: { mode: 'search', items: arr, low, high, mid: -1, target, found: -2 }
    });
    return steps;
  }

  // Default: bubble sort with test tubes & laser (Bài 8.2)
  const arr = parseNumbers(input, [5, 1, 4, 2, 8]).slice(0, 7);
  const a = [...arr];
  const n = a.length;
  const steps: SimStep[] = [
    {
      line: 1,
      label: `Dãy ban đầu: [${a.join(', ')}]`,
      detail: 'Tia laser sẽ so sánh từng cặp ống nghiệm kề nhau và đổi chỗ nếu ống trái cao hơn ống phải.',
      state: { mode: 'sort', items: [...a], compare: [-1, -1], swapped: false, sortedFrom: n }
    }
  ];
  for (let i = 0; i < n - 1; i++) {
    let swappedAny = false;
    for (let j = 0; j < n - 1 - i; j++) {
      const needSwap = a[j] > a[j + 1];
      steps.push({
        line: 3,
        label: `Lượt ${i + 1}: So sánh a[${j}] = ${a[j]} và a[${j + 1}] = ${a[j + 1]}`,
        detail: needSwap ? `${a[j]} > ${a[j + 1]} → Đổi chỗ hai ống nghiệm!` : `${a[j]} <= ${a[j + 1]} → Đúng thứ tự, giữ nguyên.`,
        state: { mode: 'sort', items: [...a], compare: [j, j + 1], swapped: false, sortedFrom: n - i }
      });
      if (needSwap) {
        [a[j], a[j + 1]] = [a[j + 1], a[j]];
        swappedAny = true;
        steps.push({
          line: 4,
          label: `Đã đổi chỗ → [${a.join(', ')}]`,
          detail: `Ống nghiệm lớn hơn (${a[j + 1]}) đang nổi dần về cuối dãy như bọt khí!`,
          state: { mode: 'sort', items: [...a], compare: [j, j + 1], swapped: true, sortedFrom: n - i }
        });
      }
    }
    if (!swappedAny) break;
  }
  steps.push({
    line: 5,
    label: `Hoàn tất sắp xếp: [${a.join(', ')}]`,
    detail: 'Mọi ống nghiệm đã xếp tăng dần từ thấp đến cao!',
    state: { mode: 'sort', items: [...a], compare: [-1, -1], swapped: false, sortedFrom: 0 }
  });
  return steps;
}

function genGridCubes(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'sieve') {
    const limit = clamp(parseInt(input, 10) || Number(p.limit ?? 30), 10, 36);
    const nums = Array.from({ length: limit }, (_, i) => i + 1);
    const crossed = new Set<number>([1]);
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Sàng Eratosthenes từ 1 đến ${limit}`,
        detail: 'Số 1 không phải số nguyên tố nên chìm xuống trước. Bắt đầu từ p = 2.',
        state: { mode: 'sieve', limit, nums, crossed: Array.from(crossed), prime: -1, marking: [] }
      }
    ];
    for (let pNum = 2; pNum * pNum <= limit; pNum++) {
      if (!crossed.has(pNum)) {
        const marking: number[] = [];
        for (let m = pNum * pNum; m <= limit; m += pNum) {
          if (!crossed.has(m)) {
            crossed.add(m);
            marking.push(m);
          }
        }
        steps.push({
          line: 4,
          label: `Chọn số nguyên tố p = ${pNum} → Đánh chìm bội số: ${marking.join(', ') || 'không còn'}`,
          detail: `Các bội của ${pNum} (từ ${pNum}×${pNum} = ${pNum * pNum}) là hợp số nên bị gạch bỏ.`,
          state: { mode: 'sieve', limit, nums, crossed: Array.from(crossed), prime: pNum, marking }
        });
      }
    }
    const primes = nums.filter((x) => !crossed.has(x));
    steps.push({
      line: 6,
      label: `Xong! Có ${primes.length} số nguyên tố nổi trên bảng`,
      detail: `Các số nguyên tố ≤ ${limit}: ${primes.join(', ')}.`,
      state: { mode: 'sieve', limit, nums, crossed: Array.from(crossed), prime: -1, marking: [], done: true }
    });
    return steps;
  }

  // Default: 2D matrix traversal (Bài 5.3)
  const matrix = [
    [8, 9, 7],
    [10, 8, 9],
    [7, 6, 8]
  ];
  const nums = parseNumbers(input, []);
  if (nums.length >= 4) {
    const size = nums.length >= 9 ? 3 : 2;
    matrix.length = 0;
    for (let r = 0; r < size; r++) {
      matrix.push(nums.slice(r * size, (r + 1) * size));
    }
  }
  const steps: SimStep[] = [
    {
      line: 1,
      label: `Bảng 2 chiều ${matrix.length}×${matrix[0].length}`,
      detail: 'Truy cập mỗi ô bằng a[hàng][cột] (cả hàng và cột đều đếm từ 0).',
      state: { mode: 'matrix', matrix, active: [-1, -1], rowSums: [] }
    }
  ];
  const rowSums: number[] = [];
  for (let r = 0; r < matrix.length; r++) {
    let s = 0;
    for (let c = 0; c < matrix[r].length; c++) {
      s += matrix[r][c];
      steps.push({
        line: 4,
        label: `Đọc a[${r}][${c}] = ${matrix[r][c]} (tổng hàng ${r}: ${s})`,
        detail: `Vòng ngoài đang ở hàng ${r}, vòng trong đi qua cột ${c}.`,
        state: { mode: 'matrix', matrix, active: [r, c], rowSums: [...rowSums, s] }
      });
    }
    rowSums.push(s);
  }
  return steps;
}

function genCabinetMachine(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  if (variant === 'function') {
    const r = clamp(parseFloat(input) || Number(p.r ?? 5), 1, 20);
    const area = Number((3.14 * r * r).toFixed(2));
    return [
      { line: 1, label: `Định nghĩa hàm dien_tich(r)`, detail: 'Cỗ máy chờ nguyên liệu đầu vào là tham số r.', state: { mode: 'machine', input: '', output: '', stage: 'idle' } },
      { line: 4, label: `Gọi hàm dien_tich(${r}) — Đưa nguyên liệu r = ${r} vào phễu`, detail: `Đối số ${r} được truyền vào tham số r của hàm.`, state: { mode: 'machine', input: `r = ${r}`, output: '', stage: 'in' } },
      { line: 2, label: `Bên trong cỗ máy: 3.14 * ${r} * ${r} = ${area}`, detail: 'Hàm thực hiện phép tính theo công thức đã lập trình.', state: { mode: 'machine', input: `r = ${r}`, output: '...', stage: 'process' } },
      { line: 3, label: `return ${area} — Trả sản phẩm ra ngoài!`, detail: `return trả về giá trị ${area} để ta có thể lưu vào biến hoặc tính tiếp (khác với print chỉ in ra màn hình).`, state: { mode: 'machine', input: `r = ${r}`, output: String(area), stage: 'out' } }
    ];
  }

  if (variant === 'dice') {
    const rolls = clamp(parseInt(input, 10) || Number(p.rolls ?? 5), 1, 8);
    // Deterministic seeded-like sequence so stepping is smooth & predictable
    const faces = [4, 6, 2, 5, 1, 6, 3, 4];
    const counts = [0, 0, 0, 0, 0, 0];
    const steps: SimStep[] = [
      { line: 1, label: 'import random — Nạp thư viện ngẫu nhiên', detail: 'Thư viện random có sẵn trong Python, không cần cài thêm.', state: { mode: 'dice', face: 1, roll: 0, rolls, counts: [...counts] } }
    ];
    for (let i = 0; i < rolls; i++) {
      const f = faces[i % faces.length];
      counts[f - 1] += 1;
      steps.push({
        line: 3,
        label: `Lần gieo ${i + 1}: random.randint(1, 6) → ra mặt ${f}`,
        detail: `randint(1, 6) lấy ngẫu nhiên một số nguyên từ 1 đến 6 (gồm cả 1 và 6).`,
        state: { mode: 'dice', face: f, roll: i + 1, rolls, counts: [...counts] }
      });
    }
    return steps;
  }

  if (variant === 'hanoi') {
    const n = clamp(parseInt(input, 10) || Number(p.n ?? 3), 2, 4);
    const pegs: number[][] = [Array.from({ length: n }, (_, i) => n - i), [], []];
    const steps: SimStep[] = [
      {
        line: 1,
        label: `Tháp Hà Nội với ${n} đĩa — Chuyển từ cọc A sang cọc C`,
        detail: 'Quy tắc: mỗi lần chuyển 1 đĩa, không đặt đĩa lớn lên trên đĩa nhỏ.',
        state: { mode: 'hanoi', n, pegs: pegs.map((x) => [...x]), moveText: 'Ban đầu' }
      }
    ];
    const names = ['A', 'B', 'C'];
    const solve = (k: number, from: number, to: number, aux: number) => {
      if (k === 0) return;
      solve(k - 1, from, aux, to);
      const disk = pegs[from].pop()!;
      pegs[to].push(disk);
      steps.push({
        line: k === 1 ? 2 : 5,
        label: `Chuyển đĩa ${disk}: cọc ${names[from]} → cọc ${names[to]}`,
        detail: `Đệ quy tự chia nhỏ bài toán ${k} đĩa thành bài toán ${k - 1} đĩa đến khi chạm điểm dừng!`,
        state: { mode: 'hanoi', n, pegs: pegs.map((x) => [...x]), moveText: `Đĩa ${disk}: ${names[from]} → ${names[to]}` }
      });
      solve(k - 1, aux, to, from);
    };
    solve(n, 0, 2, 1);
    return steps;
  }

  if (variant === 'errorLens') {
    const samples = [
      { code: 'print("Xin chào"', err: 'SyntaxError', line: 1, fix: 'print("Xin chào")', desc: 'Thiếu ngoặc tròn đóng ) ở cuối lệnh.' },
      { code: 'if x > 5:\nprint(x)', err: 'IndentationError', line: 2, fix: 'if x > 5:\n    print(x)', desc: 'Dòng trong khối if chưa thụt vào 4 dấu cách.' },
      { code: 'print(diem_toan)', err: 'NameError', line: 1, fix: 'diem_toan = 9\nprint(diem_toan)', desc: 'Biến diem_toan chưa được gán giá trị trước khi dùng.' },
      { code: 'kq = 10 / 0', err: 'ZeroDivisionError', line: 1, fix: 'kq = 10 / 2', desc: 'Phép chia cho số 0 không xác định.' }
    ];
    return samples.map((s, idx) => ({
      line: idx + 1,
      label: `Soi lỗi ${s.err} ở dòng ${s.line}`,
      detail: `${s.desc} Sửa thành: ${s.fix.replace('\n', ' ↵ ')}`,
      state: { mode: 'lens', sample: s, index: idx }
    }));
  }

  if (variant === 'fileDrawer') {
    const content = input || 'An: 9.5\nBinh: 8.0';
    const lines = content.split(/\\n|\n/).filter(Boolean);
    return [
      { line: 1, label: 'Mở tệp "diem.txt" chế độ "w" (ghi mới)', detail: 'Chế độ "w" tạo tệp mới (hoặc xóa sạch nội dung cũ nếu tệp đã có!).', state: { mode: 'drawer', open: true, fileName: 'diem.txt', modeFlag: 'w', lines: [] } },
      { line: 2, label: `Ghi ${lines.length} dòng dữ liệu vào tệp`, detail: 'Mỗi dòng được lưu gọn vào ngăn kéo hồ sơ (tệp ảo trong trình duyệt).', state: { mode: 'drawer', open: true, fileName: 'diem.txt', modeFlag: 'w', lines } },
      { line: 4, label: 'Mở lại chế độ "r" (đọc) bằng with open(...)', detail: 'Dùng with giúp Python tự động đóng tệp an toàn sau khi đọc xong.', state: { mode: 'drawer', open: true, fileName: 'diem.txt', modeFlag: 'r', lines, reading: true } },
      { line: 5, label: 'Đóng ngăn kéo — Hoàn tất!', detail: `Đã đọc thành công ${lines.length} dòng với encoding="utf-8" (không lỗi tiếng Việt).`, state: { mode: 'drawer', open: false, fileName: 'diem.txt', modeFlag: 'closed', lines } }
    ];
  }

  // Default: dict/set/tuple library cabinet (Bài 5.4)
  const searchKey = input || 'Lan';
  const cards = [
    { key: 'An', value: '0901-234' },
    { key: 'Bình', value: '0912-567' },
    { key: 'Lan', value: '0988-999' },
    { key: 'Minh', value: '0977-111' }
  ];
  const foundIdx = cards.findIndex((c) => c.key.toLowerCase() === searchKey.toLowerCase());
  return [
    { line: 1, label: 'Tạo từ điển danh_ba = {"An": ..., "Lan": ...}', detail: 'Mỗi ngăn tủ thẻ có một Khóa (key) duy nhất gắn với một Giá trị (value).', state: { mode: 'cabinet', cards, activeKey: '', result: '' } },
    { line: 2, label: `Tra khóa "${searchKey}" trong danh_ba`, detail: 'Dict tra cứu thẳng theo tên khóa rất nhanh, không cần dò theo số thứ tự 0, 1, 2.', state: { mode: 'cabinet', cards, activeKey: searchKey, result: foundIdx >= 0 ? cards[foundIdx].value : 'Không có (dùng .get())' } },
    { line: 3, label: foundIdx >= 0 ? `Tìm thấy: danh_ba["${cards[foundIdx].key}"] = "${cards[foundIdx].value}"` : `Khóa "${searchKey}" chưa có — thêm mới hoặc dùng .get()`, detail: 'Từ điển rất hợp để làm danh bạ, đếm tần suất hoặc từ điển Anh–Việt!', state: { mode: 'cabinet', cards, activeKey: searchKey, result: foundIdx >= 0 ? cards[foundIdx].value : 'Chưa có' } }
  ];
}

function genTurtlePaper(variant: string, p: Record<string, unknown>, input: string): SimStep[] {
  const sides = clamp(parseInt(input, 10) || Number(p.sides ?? 4), 3, 12);
  const petals = variant === 'flower' ? 6 : 1;
  const sideLen = variant === 'flower' ? 42 : Math.round(240 / sides);
  const turnAngle = 360 / sides;

  let x = 0;
  let y = 0;
  let angle = 0;
  const segments: Array<{ x1: number; y1: number; x2: number; y2: number; color: string }> = [];
  const palette = ['#2563eb', '#0d9488', '#d97706', '#dc2626', '#7c3aed', '#059669'];

  const steps: SimStep[] = [
    {
      line: 1,
      label: variant === 'flower' ? `Vẽ bông hoa ${petals} cánh (${sides} cạnh/cánh)` : `Vẽ đa giác đều ${sides} cạnh (góc rẽ ngoài ${turnAngle.toFixed(1)}°)`,
      detail: `Tổng góc rẽ ngoài của mọi đa giác lồi luôn là 360°, nên mỗi góc rẽ là 360 / ${sides} = ${turnAngle.toFixed(1)}°!`,
      state: { x: 0, y: 0, angle: 0, segments: [] }
    }
  ];

  for (let pt = 0; pt < petals; pt++) {
    const color = palette[pt % palette.length];
    for (let s = 0; s < sides; s++) {
      const rad = (angle * Math.PI) / 180;
      const nx = Number((x + sideLen * Math.cos(rad)).toFixed(2));
      const ny = Number((y + sideLen * Math.sin(rad)).toFixed(2));
      segments.push({ x1: x, y1: y, x2: nx, y2: ny, color });
      x = nx;
      y = ny;
      angle = (angle + turnAngle) % 360;
      if (variant !== 'flower' || s === sides - 1) {
        steps.push({
          line: 3,
          label: variant === 'flower' ? `Hoàn thành cánh hoa ${pt + 1}/${petals}, xoay thêm ${Math.round(360 / petals)}°` : `Cạnh ${s + 1}/${sides}: đi thẳng ${sideLen}, rẽ trái ${turnAngle.toFixed(1)}°`,
          detail: `Rùa đang ở tọa độ (${x.toFixed(0)}, ${y.toFixed(0)}), hướng ${angle.toFixed(0)}°.`,
          state: { x, y, angle, segments: [...segments] }
        });
      }
    }
    if (variant === 'flower') {
      angle = (angle + 360 / petals) % 360;
    }
  }
  return steps;
}

