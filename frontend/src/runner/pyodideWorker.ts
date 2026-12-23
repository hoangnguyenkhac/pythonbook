/// <reference lib="webworker" />

interface WorkerRunRequest {
  type: 'run';
  id: number;
  code: string;
  stdin: string;
  virtualFiles?: Record<string, string>;
  silentInputPrompt?: boolean;
}

interface WorkerInitRequest {
  type: 'init';
  id: number;
}

type WorkerRequest = WorkerRunRequest | WorkerInitRequest;

const PYODIDE_INDEX_URL = 'https://cdn.jsdelivr.net/pyodide/v0.27.5/full/';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
let pyodideInstance: any = null;
// eslint-disable-next-line @typescript-eslint/no-explicit-any
let initPromise: Promise<any> | null = null;

const HARNESS_PYTHON = `
import builtins, io, sys, os, math, json, traceback, types

_TURTLE_CMDS = []

class _BookTurtle:
    def __init__(self):
        self.reset()

    def reset(self):
        self._x = 0.0
        self._y = 0.0
        self._angle = 0.0
        self._down = True
        self._color = "#1d4ed8"
        self._fillcolor = "#93c5fd"
        self._width = 2.5
        _TURTLE_CMDS.clear()
        _TURTLE_CMDS.append({"op": "clear"})

    def clear(self):
        _TURTLE_CMDS.clear()
        _TURTLE_CMDS.append({"op": "clear"})

    def speed(self, s=None):
        pass

    def hideturtle(self):
        pass
    ht = hideturtle

    def showturtle(self):
        pass
    st = showturtle

    def shape(self, name=None):
        pass

    def penup(self):
        self._down = False
        _TURTLE_CMDS.append({"op": "pen", "down": False})
    pu = penup
    up = penup

    def pendown(self):
        self._down = True
        _TURTLE_CMDS.append({"op": "pen", "down": True})
    pd = pendown
    down = pendown

    def pensize(self, w=None):
        if w is not None:
            self._width = float(w)
            _TURTLE_CMDS.append({"op": "width", "width": self._width})
        return self._width
    width = pensize

    def pencolor(self, c=None):
        if c is not None:
            self._color = str(c)
            _TURTLE_CMDS.append({"op": "color", "color": self._color})
        return self._color

    def fillcolor(self, c=None):
        if c is not None:
            self._fillcolor = str(c)
            _TURTLE_CMDS.append({"op": "fillcolor", "color": self._fillcolor})
        return self._fillcolor

    def color(self, *args):
        if len(args) == 1:
            self.pencolor(args[0])
            self.fillcolor(args[0])
        elif len(args) >= 2:
            self.pencolor(args[0])
            self.fillcolor(args[1])

    def begin_fill(self):
        _TURTLE_CMDS.append({"op": "begin_fill"})

    def end_fill(self):
        _TURTLE_CMDS.append({"op": "end_fill"})

    def forward(self, dist):
        d = float(dist)
        rad = math.radians(self._angle)
        self._x += d * math.cos(rad)
        self._y += d * math.sin(rad)
        _TURTLE_CMDS.append({"op": "move", "x": round(self._x, 2), "y": round(self._y, 2), "angle": round(self._angle, 2), "down": self._down})
    fd = forward

    def backward(self, dist):
        self.forward(-float(dist))
    bk = backward
    back = backward

    def left(self, deg):
        self._angle = (self._angle + float(deg)) % 360.0
        _TURTLE_CMDS.append({"op": "turn", "angle": round(self._angle, 2)})
    lt = left

    def right(self, deg):
        self._angle = (self._angle - float(deg)) % 360.0
        _TURTLE_CMDS.append({"op": "turn", "angle": round(self._angle, 2)})
    rt = right

    def setheading(self, deg):
        self._angle = float(deg) % 360.0
        _TURTLE_CMDS.append({"op": "turn", "angle": round(self._angle, 2)})
    seth = setheading

    def goto(self, x, y=None):
        if y is None and isinstance(x, (tuple, list)):
            x, y = x[0], x[1]
        self._x = float(x)
        self._y = float(y)
        _TURTLE_CMDS.append({"op": "goto", "x": round(self._x, 2), "y": round(self._y, 2), "angle": round(self._angle, 2), "down": self._down})
    setpos = goto
    setposition = goto

    def home(self):
        self.goto(0, 0)
        self.setheading(0)

    def circle(self, radius, extent=360, steps=36):
        r = float(radius)
        ext = float(extent)
        n = max(12, int(steps))
        step_angle = ext / n
        step_len = 2 * math.pi * abs(r) * (abs(ext) / 360.0) / n
        turn_dir = 1 if r >= 0 else -1
        for _ in range(n):
            self.left(step_angle * turn_dir * 0.5)
            self.forward(step_len)
            self.left(step_angle * turn_dir * 0.5)

    def position(self):
        return (round(self._x, 2), round(self._y, 2))
    pos = position

class _BookScreen:
    def bgcolor(self, c=None):
        pass
    def title(self, t=None):
        pass
    def exitonclick(self):
        pass
    def mainloop(self):
        pass

def _install_turtle_module():
    mod = types.ModuleType("turtle")
    default_t = _BookTurtle()
    default_s = _BookScreen()
    mod.Turtle = _BookTurtle
    mod.Screen = lambda: default_s
    mod._default_turtle = default_t
    for name in [
        "forward", "fd", "backward", "bk", "back",
        "left", "lt", "right", "rt", "setheading", "seth",
        "penup", "pu", "up", "pendown", "pd", "down",
        "pensize", "width", "pencolor", "fillcolor", "color",
        "begin_fill", "end_fill", "goto", "setpos", "setposition",
        "home", "circle", "speed", "hideturtle", "ht",
        "showturtle", "st", "shape", "clear", "reset", "position", "pos"
    ]:
        setattr(mod, name, getattr(default_t, name))
    mod.done = lambda: None
    mod.mainloop = lambda: None
    mod.exitonclick = lambda: None
    mod.bgcolor = default_s.bgcolor
    sys.modules["turtle"] = mod

def _run_user_code(code_str, stdin_str, vfiles_json, silent_prompt):
    os.makedirs("/work", exist_ok=True)
    # Clean /work before each run
    for fname in list(os.listdir("/work")):
        fpath = os.path.join("/work", fname)
        try:
            if os.path.isfile(fpath):
                os.remove(fpath)
        except Exception:
            pass

    vfiles = json.loads(vfiles_json) if vfiles_json else {}
    for fname, content in vfiles.items():
        safe_name = os.path.basename(fname)
        if safe_name:
            with open(os.path.join("/work", safe_name), "w", encoding="utf-8") as f:
                f.write(str(content))

    os.chdir("/work")
    _install_turtle_module()
    _TURTLE_CMDS.clear()

    stdin_lines = stdin_str.splitlines()
    stdin_idx = [0]
    out_buf = io.StringIO()
    err_buf = io.StringIO()

    def _custom_input(prompt=""):
        if prompt and not silent_prompt:
            out_buf.write(str(prompt))
        if stdin_idx[0] >= len(stdin_lines):
            raise EOFError("Hết dữ liệu ở ô Dữ liệu đầu vào (input). Hãy nhập thêm dòng dữ liệu rồi chạy lại!")
        val = stdin_lines[stdin_idx[0]]
        stdin_idx[0] += 1
        return val

    old_stdout, old_stderr, old_input = sys.stdout, sys.stderr, builtins.input
    sys.stdout = out_buf
    sys.stderr = err_buf
    builtins.input = _custom_input

    ok = True
    err_type = ""
    err_line = 0
    err_msg = ""

    try:
        compiled = compile(code_str, "<bai_lam.py>", "exec")
        ns = {"__name__": "__main__"}
        exec(compiled, ns)
    except SyntaxError as e:
        ok = False
        err_type = type(e).__name__
        err_line = e.lineno or 0
        err_msg = f"{err_type} tại dòng {err_line}: {e.msg}"
    except Exception as e:
        ok = False
        err_type = type(e).__name__
        tb = traceback.extract_tb(e.__traceback__)
        user_frames = [f for f in tb if f.filename == "<bai_lam.py>"]
        if user_frames:
            err_line = user_frames[-1].lineno or 0
        err_msg = f"{err_type}" + (f" tại dòng {err_line}" if err_line else "") + f": {e}"
    finally:
        sys.stdout = old_stdout
        sys.stderr = old_stderr
        builtins.input = old_input

    out_files = {}
    try:
        for fname in sorted(os.listdir("/work")):
            fpath = os.path.join("/work", fname)
            if os.path.isfile(fpath) and os.path.getsize(fpath) <= 100000:
                try:
                    with open(fpath, "r", encoding="utf-8") as f:
                        out_files[fname] = f.read()
                except Exception:
                    pass
    except Exception:
        pass

    return json.dumps({
        "ok": ok,
        "stdout": out_buf.getvalue(),
        "stderr": err_buf.getvalue() + (err_msg if not ok else ""),
        "errorType": err_type,
        "errorLine": err_line,
        "turtleCommands": _TURTLE_CMDS,
        "virtualFiles": out_files
    }, ensure_ascii=False)
`;

async function ensurePyodide() {
  if (pyodideInstance) return pyodideInstance;
  if (!initPromise) {
    initPromise = (async () => {
      self.postMessage({ type: 'status', message: 'Đang tải trình chạy Python (Pyodide)...' });
      // Dynamic ESM import of Pyodide in module Web Worker
      const mod = await import(/* @vite-ignore */ `${PYODIDE_INDEX_URL}pyodide.mjs`);
      const pyodide = await mod.loadPyodide({ indexURL: PYODIDE_INDEX_URL });
      pyodide.runPython(HARNESS_PYTHON);
      pyodideInstance = pyodide;
      self.postMessage({ type: 'status', message: 'Trình chạy Python đã sẵn sàng!' });
      return pyodide;
    })();
  }
  return initPromise;
}

self.onmessage = async (event: MessageEvent<WorkerRequest>) => {
  const msg = event.data;
  try {
    const pyodide = await ensurePyodide();
    if (msg.type === 'init') {
      self.postMessage({ type: 'initDone', id: msg.id, ok: true });
      return;
    }

    const runFn = pyodide.globals.get('_run_user_code');
    const resultJson: string = runFn(
      msg.code,
      msg.stdin ?? '',
      JSON.stringify(msg.virtualFiles ?? {}),
      Boolean(msg.silentInputPrompt)
    );
    const parsed = JSON.parse(resultJson);
    self.postMessage({
      type: 'result',
      id: msg.id,
      result: parsed
    });
  } catch (err) {
    self.postMessage({
      type: 'result',
      id: msg.id,
      result: {
        ok: false,
        stdout: '',
        stderr: err instanceof Error ? err.message : String(err),
        errorType: 'RuntimeError',
        errorLine: 0,
        turtleCommands: [],
        virtualFiles: {}
      }
    });
  }
};

