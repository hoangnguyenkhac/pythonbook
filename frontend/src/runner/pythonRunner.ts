import type { PythonRunResult, TestCase, TestCaseResult } from '../types';

const FRIENDLY_ERRORS: Record<string, string> = {
  SyntaxError:
    'Lỗi cú pháp (SyntaxError): Kiểm tra lại dấu hai chấm (:), ngoặc tròn (), dấu nháy "" hoặc tên từ khóa Python.',
  IndentationError:
    'Lỗi thụt lề (IndentationError): Các lệnh trong cùng một khối (sau if, for, while, def) cần thụt vào đúng 4 dấu cách.',
  NameError:
    'Lỗi tên biến (NameError): Biến hoặc hàm này chưa được tạo, hoặc em gõ sai chữ hoa/chữ thường.',
  TypeError:
    'Lỗi kiểu dữ liệu (TypeError): Hai kiểu dữ liệu không thực hiện được phép toán này (ví dụ: không thể cộng chuỗi "5" với số 3).',
  ValueError:
    'Lỗi giá trị (ValueError): Giá trị truyền vào không đúng dạng (ví dụ: int("abc") hoặc int("3.5") sẽ lỗi).',
  IndexError:
    'Lỗi chỉ số (IndexError): Chỉ số em truy cập nằm ngoài độ dài của danh sách hoặc chuỗi (nhớ là chỉ số bắt đầu từ 0!).',
  KeyError:
    'Lỗi khóa (KeyError): Khóa này không tồn tại trong từ điển (dict). Hãy kiểm tra bằng từ khóa "in" hoặc dùng .get().',
  ZeroDivisionError:
    'Lỗi chia cho 0 (ZeroDivisionError): Không thể chia một số cho 0!',
  RecursionError:
    'Lỗi đệ quy quá sâu (RecursionError): Hàm gọi lại chính nó quá nhiều lần — kiểm tra lại điều kiện dừng (base case).',
  FileNotFoundError:
    'Không tìm thấy tệp (FileNotFoundError): Kiểm tra đúng tên tệp trong mục Tệp ảo và chữ hoa/thường.',
  EOFError:
    'Thiếu dữ liệu đầu vào (EOFError): Code gọi input() nhưng ô "Dữ liệu đầu vào" chưa có đủ dòng.'
};

export function explainPythonError(errorType?: string, stderr?: string): string | undefined {
  if (!errorType) return undefined;
  const base = FRIENDLY_ERRORS[errorType];
  if (base) return base;
  if (stderr && stderr.trim()) return `Lỗi ${errorType}: Hãy đọc kỹ dòng thông báo phía trên và kiểm tra lại số dòng báo lỗi.`;
  return undefined;
}

class PythonRunnerService {
  private worker: Worker | null = null;
  private reqId = 0;
  private ready = false;
  private statusListeners = new Set<(status: string, ready: boolean) => void>();

  onStatus(fn: (status: string, ready: boolean) => void): () => void {
    this.statusListeners.add(fn);
    return () => this.statusListeners.delete(fn);
  }

  private emitStatus(status: string, ready: boolean): void {
    this.ready = ready;
    for (const fn of this.statusListeners) fn(status, ready);
  }

  private ensureWorker(): Worker {
    if (!this.worker) {
      this.worker = new Worker(new URL('./pyodideWorker.ts', import.meta.url), {
        type: 'module'
      });
    }
    return this.worker;
  }

  private terminateAndReset(): void {
    if (this.worker) {
      this.worker.terminate();
      this.worker = null;
      this.ready = false;
    }
  }

  async runCode(
    code: string,
    options: {
      stdin?: string;
      virtualFiles?: Record<string, string>;
      timeoutMs?: number;
      silentInputPrompt?: boolean;
    } = {}
  ): Promise<PythonRunResult> {
    const startTime = performance.now();
    // Allow extra time on first cold boot while Pyodide loads from CDN
    const effectiveTimeout = this.ready ? options.timeoutMs ?? 4500 : Math.max(options.timeoutMs ?? 4500, 30000);
    const worker = this.ensureWorker();
    const id = ++this.reqId;

    return new Promise<PythonRunResult>((resolve) => {
      let settled = false;
      let execTimer: number | null = null;

      const startExecTimer = (ms: number) => {
        if (execTimer !== null) window.clearTimeout(execTimer);
        execTimer = window.setTimeout(() => {
          if (settled) return;
          settled = true;
          worker.removeEventListener('message', onMsg);
          worker.removeEventListener('error', onErr);
          this.terminateAndReset();
          this.emitStatus('Đã khởi động lại trình chạy Python sau khi ngắt vòng lặp dài.', false);
          resolve({
            ok: false,
            stdout: '',
            stderr: 'TimeoutError: Chương trình chạy quá thời gian cho phép.',
            errorType: 'TimeoutError',
            friendlyError:
              'Chương trình chạy quá lâu (có thể bị lặp vô hạn, ví dụ vòng while không cập nhật biến điều kiện!). Sách đã tự động dừng an toàn để không làm treo trang.',
            timedOut: true,
            durationMs: Math.round(performance.now() - startTime)
          });
        }, ms);
      };

      const onMsg = (ev: MessageEvent) => {
        const data = ev.data;
        if (data?.type === 'status') {
          const isReady = String(data.message).includes('sẵn sàng');
          this.emitStatus(data.message, isReady);
          if (isReady && !settled) {
            // Once Pyodide finished loading, tighten execution timer to catch infinite loops quickly
            startExecTimer(options.timeoutMs ?? 4500);
          }
          return;
        }
        if (data?.type === 'result' && data.id === id) {
          if (settled) return;
          settled = true;
          if (execTimer !== null) window.clearTimeout(execTimer);
          worker.removeEventListener('message', onMsg);
          worker.removeEventListener('error', onErr);
          this.ready = true;

          const res = data.result;
          resolve({
            ok: Boolean(res.ok),
            stdout: String(res.stdout ?? ''),
            stderr: String(res.stderr ?? ''),
            errorType: res.errorType || undefined,
            errorLine: res.errorLine || undefined,
            friendlyError: res.ok ? undefined : explainPythonError(res.errorType, res.stderr),
            durationMs: Math.round(performance.now() - startTime),
            turtleCommands: Array.isArray(res.turtleCommands) ? res.turtleCommands : [],
            virtualFiles: res.virtualFiles ?? {}
          });
        }
      };

      const onErr = (err: ErrorEvent) => {
        if (settled) return;
        settled = true;
        if (execTimer !== null) window.clearTimeout(execTimer);
        worker.removeEventListener('message', onMsg);
        worker.removeEventListener('error', onErr);
        this.terminateAndReset();
        resolve({
          ok: false,
          stdout: '',
          stderr: err.message || 'Không thể khởi chạy trình biên dịch Python trong trình duyệt.',
          errorType: 'WorkerError',
          friendlyError:
            'Không thể tải Pyodide (cần kết nối mạng lần đầu để tải trình chạy Python). Hãy kiểm tra kết nối mạng rồi bấm Chạy lại.',
          durationMs: Math.round(performance.now() - startTime)
        });
      };

      worker.addEventListener('message', onMsg);
      worker.addEventListener('error', onErr);
      startExecTimer(effectiveTimeout);

      worker.postMessage({
        type: 'run',
        id,
        code,
        stdin: options.stdin ?? '',
        virtualFiles: options.virtualFiles ?? {},
        silentInputPrompt: Boolean(options.silentInputPrompt)
      });
    });
  }

  async runTests(
    code: string,
    tests: TestCase[],
    virtualFiles?: Record<string, string>
  ): Promise<TestCaseResult[]> {
    const results: TestCaseResult[] = [];
    for (let i = 0; i < tests.length; i++) {
      const tc = tests[i];
      const run = await this.runCode(code, {
        stdin: tc.input,
        virtualFiles,
        timeoutMs: 4000,
        silentInputPrompt: true
      });

      const norm = (s: string) =>
        s
          .replace(/\r\n/g, '\n')
          .split('\n')
          .map((l) => l.trimEnd())
          .join('\n')
          .trim();

      let actual = run.stdout;
      let expected = tc.expected;
      let passed = false;

      if (run.ok) {
        if (tc.checkMode === 'file' && tc.expectedFile) {
          actual = run.virtualFiles?.[tc.expectedFile.name] ?? '';
          expected = tc.expectedFile.content;
          passed = norm(actual) === norm(expected);
        } else if (tc.checkMode === 'exact') {
          passed = run.stdout.replace(/\r\n/g, '\n') === tc.expected.replace(/\r\n/g, '\n');
        } else if (tc.checkMode === 'nonempty') {
          passed = norm(actual).length > 0;
        } else if (tc.checkMode === 'contains') {
          passed = norm(actual).toLowerCase().includes(norm(expected).toLowerCase());
        } else {
          passed = norm(actual) === norm(expected);
        }
      }

      results.push({
        index: i + 1,
        description: tc.description || `Test ${i + 1}`,
        input: tc.input,
        expected,
        actual: run.ok ? actual : run.stderr,
        passed,
        error: run.ok ? undefined : run.friendlyError || run.stderr,
        timedOut: run.timedOut
      });

      // If timed out once, stop remaining tests so student gets immediate feedback
      if (run.timedOut) break;
    }
    return results;
  }
}

export const pythonRunner = new PythonRunnerService();

