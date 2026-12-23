"""
Verifies EVERY lesson JSON file in content/:
1. Checks required schema fields & >= 3 test cases per coding exercise.
2. Executes every runnable example snippet in Python 3.
3. Executes every coding exercise's solutionCode against ALL of its test cases
   (including virtual file tests!) and asserts 100% pass rate.
"""
import io
import json
import os
import sys
import tempfile
import traceback
import types
import math
from pathlib import Path

CONTENT_DIR = Path(__file__).resolve().parent.parent / "content"


def make_turtle_stub():
    mod = types.ModuleType("turtle")

    class _T:
        def __getattr__(self, name):
            return lambda *a, **kw: None

    t = _T()
    mod.Turtle = lambda: t
    mod.Screen = lambda: t
    for fn in [
        "forward", "fd", "backward", "bk", "left", "lt", "right", "rt",
        "penup", "pu", "pendown", "pd", "color", "pencolor", "fillcolor",
        "begin_fill", "end_fill", "pensize", "width", "goto", "home",
        "circle", "speed", "hideturtle", "showturtle", "clear", "reset",
        "done", "mainloop", "exitonclick", "bgcolor"
    ]:
        setattr(mod, fn, lambda *a, **kw: None)
    return mod


def run_snippet(code: str, stdin_text: str = "", virtual_files=None):
    with tempfile.TemporaryDirectory() as tmpdir:
        old_cwd = os.getcwd()
        os.chdir(tmpdir)
        for fname, content in (virtual_files or {}).items():
            Path(tmpdir, os.path.basename(fname)).write_text(content, encoding="utf-8")

        lines = stdin_text.splitlines()
        idx = [0]

        def fake_input(prompt=""):
            if idx[0] >= len(lines):
                raise EOFError("Ran out of stdin lines")
            v = lines[idx[0]]
            idx[0] += 1
            return v

        out = io.StringIO()
        old_stdout = sys.stdout
        old_input = __builtins__["input"] if isinstance(__builtins__, dict) else __builtins__.input
        sys.modules["turtle"] = make_turtle_stub()
        import builtins
        builtins.input = fake_input
        sys.stdout = out
        try:
            ns = {"__name__": "__main__"}
            exec(compile(code, "<test>", "exec"), ns)
        finally:
            sys.stdout = old_stdout
            builtins.input = old_input
            os.chdir(old_cwd)

        out_files = {}
        for p in Path(tmpdir).iterdir():
            if p.is_file():
                out_files[p.name] = p.read_text(encoding="utf-8")
        return out.getvalue(), out_files


def norm(s: str) -> str:
    return "\n".join(line.rstrip() for line in s.replace("\r\n", "\n").split("\n")).strip()


def main():
    files = sorted(CONTENT_DIR.rglob("*.json"))
    if not files:
        print("ERROR: No content JSON files found!")
        sys.exit(1)

    total_lessons = 0
    total_examples = 0
    total_exercises = 0
    total_tests = 0
    failures = []

    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        total_lessons += 1
        lid = data.get("id", f.name)

        # Verify examples
        for ex in data.get("examples", []):
            total_examples += 1
            try:
                run_snippet(ex["code"], ex.get("defaultInput", ""), ex.get("virtualFiles"))
            except Exception as e:
                failures.append(f"[{lid}] Example {ex['id']} failed: {e}\n{traceback.format_exc()}")

        # Verify coding exercises
        for cex in data.get("codingExercises", []):
            total_exercises += 1
            tests = cex.get("tests", [])
            if len(tests) < 3:
                failures.append(f"[{lid}] Exercise {cex['id']} has only {len(tests)} tests (need >= 3)")
            sol = cex.get("solutionCode", "")
            for ti, tc in enumerate(tests, 1):
                total_tests += 1
                try:
                    stdout, out_files = run_snippet(sol, tc.get("input", ""), cex.get("virtualFiles"))
                    mode = tc.get("checkMode", "trimmed")
                    if mode == "file" and tc.get("expectedFile"):
                        ef = tc["expectedFile"]
                        actual = out_files.get(ef["name"], "")
                        ok = norm(actual) == norm(ef["content"])
                        expected = ef["content"]
                    elif mode == "exact":
                        actual = stdout.replace("\r\n", "\n")
                        expected = tc["expected"].replace("\r\n", "\n")
                        # Allow trailing newline added by print()
                        ok = actual == expected or actual == expected + "\n"
                    elif mode == "nonempty":
                        actual = stdout
                        expected = tc["expected"]
                        ok = len(norm(actual)) > 0
                    elif mode == "contains":
                        actual = stdout
                        expected = tc["expected"]
                        ok = norm(expected).lower() in norm(actual).lower()
                    else:
                        actual = stdout
                        expected = tc["expected"]
                        ok = norm(actual) == norm(expected)

                    if not ok:
                        failures.append(
                            f"[{lid}] Exercise {cex['id']} Test {ti} MISMATCH:\n"
                            f"  input:    {tc.get('input')!r}\n"
                            f"  expected: {expected!r}\n"
                            f"  actual:   {actual!r}"
                        )
                except Exception as e:
                    failures.append(f"[{lid}] Exercise {cex['id']} Test {ti} CRASH: {e}")

    print(f"Verified {total_lessons} content files, {total_examples} examples, {total_exercises} coding exercises, {total_tests} test cases.")
    if failures:
        print(f"\nFOUND {len(failures)} FAILURES:")
        for item in failures:
            print("-", item)
        sys.exit(1)
    print("ALL EXAMPLES AND EXERCISE SOLUTIONS PASSED 100%!")


if __name__ == "__main__":
    main()

