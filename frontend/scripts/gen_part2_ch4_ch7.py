import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"


def write_lesson(rel_path: str, data: dict):
    target = ROOT / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


LESSONS = [
    # ==================== CHƯƠNG 4 ====================
    ("chuong-04/bai-01.json", {
        "id": "4.1",
        "chapterId": "chuong-04",
        "chapterTitle": "Chương 4. Chuỗi",
        "order": 14,
        "kind": "lesson",
        "title": "Bài 4.1. Chỉ số và cắt chuỗi",
        "subtitle": "Chỉ số từ 0, chỉ số âm, s[a:b:k], len() và chuỗi bất biến",
        "estimatedMinutes": 20,
        "warmup": {
            "story": 'Cho chuỗi s = "PYTHON". Bạn nhớ chỉ số trong Python đếm từ 0.',
            "code": 's = "PYTHON"\nprint(s[0], s[-1], s[::-1])',
            "question": "Màn hình sẽ in ra kết quả nào?",
            "options": ["P N NOHTYP", "Y N NOHTYP", "P O PYTHON", "Báo lỗi chỉ số âm"],
            "answerIndex": 0,
            "explanation": "s[0] là ký tự đầu 'P', s[-1] là ký tự cuối 'N', còn s[::-1] đảo ngược chuỗi thành 'NOHTYP'!"
        },
        "theory": [
            {
                "heading": "Đánh chỉ số và cắt lát chuỗi (Slicing)",
                "paragraphs": [
                    "Chuỗi là một dãy các ký tự đánh chỉ số (index) từ 0 đến len(s) - 1. Python còn hỗ trợ chỉ số âm đếm ngược từ cuối: -1 là ký tự cuối cùng, -2 là ký tự áp chót.",
                    "Cú pháp cắt chuỗi s[a:b:k] lấy từ vị trí a đến TRƯỚC b (không gồm b) với bước nhảy k. Đặc biệt, s[::-1] đảo ngược toàn bộ chuỗi trong 1 nốt nhạc!"
                ],
                "syntax": {
                    "title": "Chỉ số, độ dài và cắt chuỗi",
                    "code": 's = "PYTHON"\nprint(len(s))    # 6\nprint(s[1:4])    # "YTH" (lấy 1, 2, 3)\nprint(s[::-1])   # "NOHTYP"',
                    "caption": "Chuỗi trong Python KHÔNG sửa trực tiếp được (immutable): s[0] = 'J' sẽ báo lỗi!"
                },
                "remember": [
                    "Chỉ số bắt đầu từ 0; chỉ số cuối là len(s) - 1 hoặc -1.",
                    "s[a:b:k] lấy từ a đến trước b (giống hệt quy tắc của range!).",
                    "Chuỗi bất biến (immutable): muốn đổi phải tạo chuỗi mới."
                ],
                "understand": [
                    "Kiểm tra chuỗi đối xứng (palindrome) như 'radar' hay 'abba' chỉ cần so sánh s == s[::-1]."
                ],
                "commonMistakes": [
                    {"wrong": 's = "cat"\ns[0] = "b"', "right": 's = "b" + s[1:]', "reason": "Chuỗi không thể sửa từng ký tự trực tiếp (TypeError)."}
                ],
                "glossary": [
                    {"term": "Index", "vietnamese": "Chỉ số", "note": "Vị trí của ký tự trong chuỗi, bắt đầu từ 0."},
                    {"term": "Slicing", "vietnamese": "Cắt chuỗi", "note": "Trích ra một đoạn con s[a:b:k]."},
                    {"term": "Immutable", "vietnamese": "Bất biến", "note": "Không thể sửa trực tiếp nội dung bên trong."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-41-1",
                "title": "Đảo ngược chuỗi bằng s[::-1]",
                "description": "Minh họa truy cập ký tự và cắt chuỗi.",
                "code": 's = "TINHOC"\nprint("Dau:", s[0], "Cuoi:", s[-1])\nprint("Cat 0..3:", s[0:3])\nprint("Dao:", s[::-1])',
                "lineExplanations": [
                    {"line": 2, "text": "Lấy ký tự đầu T và ký tự cuối C."},
                    {"line": 3, "text": "Lấy các chỉ số 0, 1, 2 → TIN."},
                    {"line": 4, "text": "Bước nhảy -1 đảo ngược chuỗi → COHNIT."}
                ]
            },
            {
                "id": "ex-41-2",
                "title": "Kiểm tra chuỗi đối xứng",
                "description": "So sánh chuỗi gốc với chuỗi đảo ngược.",
                "code": 's = input()\nif s == s[::-1]:\n    print("DOI XUNG")\nelse:\n    print("KHONG")',
                "defaultInput": "radar",
                "lineExplanations": [
                    {"line": 2, "text": "Nếu đọc xuôi giống đọc ngược thì là chuỗi đối xứng."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "slice",
            "title": "Chuỗi hạt có đánh số & dao cắt đoạn",
            "description": "Quan sát chỉ số từng ký tự, đoạn cắt s[1:4] và phép đảo chuỗi s[::-1].",
            "syncedCode": 's = "PYTHON"\nprint(s[0], s[-1])\nprint(s[1:4])\nprint(s[::-1])',
            "customInput": {
                "label": "Thử nhập một từ khác (tối đa 10 ký tự):",
                "placeholder": "PYTHON",
                "defaultValue": "PYTHON",
                "hint": "Ví dụ: TINHOC hoặc RADAR."
            },
            "params": {"text": "PYTHON", "start": 1, "stop": 4}
        },
        "applyExercises": [
            {
                "id": "ad-41-1",
                "type": "predict",
                "prompt": 'Cho s = "ABCDEF". Kết quả của s[1:4] là gì?',
                "code": 's = "ABCDEF"\nprint(s[1:4])',
                "acceptedAnswers": ["BCD"],
                "placeholder": "Nhập chuỗi kết quả...",
                "hints": ["Chỉ số 1 là B, 2 là C, 3 là D; không lấy chỉ số 4."],
                "explanation": "s[1:4] lấy các ký tự tại vị trí 1, 2, 3 là BCD."
            },
            {
                "id": "ad-41-2",
                "type": "predict",
                "prompt": 'Cho s = "HELLO". Kết quả của s[-2] là ký tự nào?',
                "acceptedAnswers": ["L"],
                "placeholder": "Nhập 1 ký tự...",
                "hints": ["-1 là 'O', vậy -2 là ký tự đứng ngay trước 'O'."],
                "explanation": "s[-2] là ký tự 'L'."
            },
            {
                "id": "ad-41-3",
                "type": "mcq",
                "prompt": 'Lệnh nào bị báo lỗi với s = "abc"?',
                "options": ["len(s)", "s[0]", 's[0] = "A"', "s[::-1]"],
                "answerIndex": 2,
                "hints": ["Chuỗi có sửa trực tiếp được không?"],
                "explanation": "Chuỗi bất biến nên s[0] = 'A' gây TypeError."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-41-1",
                "level": "luyen-tap",
                "title": "Kiểm tra chuỗi đối xứng",
                "prompt": "Nhập một chuỗi s (không dấu cách). In CO nếu s là chuỗi đối xứng (đọc xuôi ngược giống nhau), ngược lại in KHONG.",
                "starterCode": "s = input()\n",
                "sampleInput": "abba",
                "tests": [
                    {"input": "abba", "expected": "CO", "description": "Đối xứng độ dài chẵn"},
                    {"input": "radar", "expected": "CO", "description": "Đối xứng độ dài lẻ"},
                    {"input": "python", "expected": "KHONG", "description": "Không đối xứng"},
                    {"input": "a", "expected": "CO", "description": "Biên: 1 ký tự luôn đối xứng"}
                ],
                "hints": [
                    "So sánh s với s[::-1].",
                    'if s == s[::-1]:\n    print("CO")\nelse:\n    print("KHONG")',
                    "s[::-1] tạo ra chuỗi đảo ngược của s."
                ],
                "solutionCode": 's = input()\nif s == s[::-1]:\n    print("CO")\nelse:\n    print("KHONG")',
                "solutionExplanation": "Chuỗi đối xứng khi và chỉ khi bằng chính chuỗi đảo của nó."
            },
            {
                "id": "lt-41-2",
                "level": "luyen-tap",
                "title": "Ký tự đầu, cuối và độ dài",
                "prompt": "Nhập một chuỗi s khác rỗng. In trên 1 dòng gồm: độ dài chuỗi, ký tự đầu tiên và ký tự cuối cùng (cách nhau bởi 1 dấu cách).",
                "starterCode": "s = input()\n",
                "sampleInput": "Python",
                "tests": [
                    {"input": "Python", "expected": "6 P n", "description": "Chuỗi 6 ký tự"},
                    {"input": "A", "expected": "1 A A", "description": "Biên: 1 ký tự"},
                    {"input": "Tin hoc", "expected": "7 T c", "description": "Chuỗi có khoảng trắng"}
                ],
                "hints": [
                    "Dùng len(s), s[0], s[-1].",
                    "print(len(s), s[0], s[-1])",
                    "Với chuỗi 1 ký tự, s[0] và s[-1] đều là ký tự duy nhất đó."
                ],
                "solutionCode": "s = input()\nprint(len(s), s[0], s[-1])",
                "solutionExplanation": "Chỉ số 0 lấy đầu, -1 lấy cuối, len() lấy độ dài."
            },
            {
                "id": "nc-41-1",
                "level": "nang-cao",
                "title": "Chuỗi đối xứng bỏ qua hoa–thường và dấu cách",
                "prompt": 'Nhập một câu s (có thể chứa chữ hoa, chữ thường và dấu cách, ví dụ "A man a plan a canal Panama"). Bỏ hết dấu cách và không phân biệt hoa–thường rồi kiểm tra có đối xứng không (in CO hoặc KHONG).',
                "starterCode": "s = input()\n# Bỏ dấu cách bằng .replace(' ', '') và đổi thường bằng .lower()\n",
                "sampleInput": "A man a plan a canal Panama",
                "tests": [
                    {"input": "A man a plan a canal Panama", "expected": "CO", "description": "Câu kinh điển đối xứng"},
                    {"input": "Never odd or even", "expected": "CO", "description": "Đối xứng có chữ hoa và dấu cách"},
                    {"input": "Xin chao cac ban", "expected": "KHONG", "description": "Không đối xứng"}
                ],
                "hints": [
                    "Chuẩn hóa: t = s.replace(' ', '').lower().",
                    't = s.replace(" ", "").lower()\nprint("CO" if t == t[::-1] else "KHONG")',
                    "Sau khi làm sạch, chỉ cần kiểm tra t == t[::-1]."
                ],
                "solutionCode": 's = input()\nt = s.replace(" ", "").lower()\nif t == t[::-1]:\n    print("CO")\nelse:\n    print("KHONG")',
                "solutionExplanation": "Loại bỏ dấu cách và đưa về chữ thường trước khi kiểm tra đối xứng."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Chỉ số", "content": "Đầu là 0, cuối là -1, độ dài là len(s)."},
                {"title": "Cắt lát", "content": "s[a:b:k] lấy từ a đến trước b; s[::-1] đảo chuỗi."},
                {"title": "Bất biến", "content": "Không gán trực tiếp s[i] = ... được."}
            ],
            "selfCheck": [
                {"question": 'len("Python") bằng mấy?', "options": ["5", "6", "7", "0"], "answerIndex": 1, "explanation": "Python có 6 chữ cái."},
                {"question": '"abcdef"[::2] cho chuỗi nào?', "options": ["ace", "bdf", "ab", "fedcba"], "answerIndex": 0, "explanation": "Bước nhảy 2 lấy vị trí 0, 2, 4 → ace."},
                {"question": "Chỉ số của ký tự đầu tiên trong chuỗi luôn là?", "options": ["1", "0", "-1", "len(s)"], "answerIndex": 1, "explanation": "Python đánh số từ 0."},
                {"question": '"abc"[10] gây lỗi gì?', "options": ["IndexError", "TypeError", "ValueError", "KeyError"], "answerIndex": 0, "explanation": "Truy cập vượt quá độ dài gây IndexError."},
                {"question": '"hello"[-1] là ký tự nào?', "options": ["h", "e", "o", "l"], "answerIndex": 2, "explanation": "Chỉ số -1 là ký tự cuối cùng."}
            ]
        }
    }),

    ("chuong-04/bai-02.json", {
        "id": "4.2",
        "chapterId": "chuong-04",
        "chapterTitle": "Chương 4. Chuỗi",
        "order": 15,
        "kind": "lesson",
        "title": "Bài 4.2. Phương thức chuỗi",
        "subtitle": "upper, lower, strip, split, join, find, replace, count, isdigit và mật mã Caesar",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn An muốn đổi tên sang chữ in hoa nên viết:",
            "code": 'ten = "an"\nten.upper()\nprint(ten)',
            "question": "Màn hình in ra chữ gì?",
            "options": ["AN", "an", "An", "Báo lỗi"],
            "answerIndex": 1,
            "explanation": "Chuỗi bất biến! ten.upper() TRẢ VỀ một chuỗi mới 'AN' nhưng KHÔNG tự sửa biến ten. Muốn lưu lại phải viết: ten = ten.upper()!"
        },
        "theory": [
            {
                "heading": "Các phương thức chuỗi hay dùng nhất",
                "paragraphs": [
                    "Python cung cấp sẵn rất nhiều phương thức (method) gắn sau dấu chấm để xử lý văn bản cực tiện: đổi hoa/thường (upper, lower), cắt khoảng trắng thừa hai đầu (strip), tách từ (split), ghép từ (join), tìm vị trí (find), thay thế (replace), đếm (count), kiểm tra toàn chữ số (isdigit).",
                    "Nhớ nguyên tắc vàng: mọi phương thức chuỗi đều TRẢ VỀ chuỗi mới chứ không sửa trực tiếp chuỗi gốc!"
                ],
                "syntax": {
                    "title": "Bộ công cụ xử lý chuỗi",
                    "code": 's = "  hoc python vui  "\ns = s.strip()             # "hoc python vui"\ntu = s.split()            # ["hoc", "python", "vui"]\nprint("-".join(tu))       # "hoc-python-vui"\nprint(s.count("o"))       # 2\nprint("123".isdigit())    # True',
                    "caption": "split() không đối số sẽ tự bỏ mọi dấu cách thừa và tách thành danh sách từ."
                },
                "remember": [
                    "Phương thức chuỗi luôn trả về chuỗi mới (phải gán lại nếu muốn lưu).",
                    "strip() xóa dấu cách/xuống dòng thừa ở đầu và cuối.",
                    "split() tách chuỗi thành danh sách từ; ' '.join(ds) ghép lại.",
                    "find(x) trả về vị trí đầu tiên của x, hoặc -1 nếu không thấy."
                ],
                "understand": [
                    "Hàm ord('A') đổi ký tự sang mã số (65) và chr(65) đổi ngược lại thành 'A' — đó là chìa khóa viết mật mã Caesar!"
                ],
                "commonMistakes": [
                    {"wrong": "s.strip()  # quên gán lại", "right": "s = s.strip()", "reason": "Không gán lại thì s vẫn còn nguyên dấu cách thừa."}
                ],
                "glossary": [
                    {"term": "Method", "vietnamese": "Phương thức", "note": "Hàm gắn liền với đối tượng, gọi qua dấu chấm (.)."},
                    {"term": "Caesar cipher", "vietnamese": "Mật mã Caesar", "note": "Dịch chuyển mỗi chữ cái tiến k vị trí trong bảng chữ cái."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-42-1",
                "title": "Làm sạch và đếm số từ",
                "description": "Dùng strip() và split() để chuẩn hóa câu nhập vào.",
                "code": 'cau = "   Chao   mung   den   voi   Python   "\ntu = cau.split()\nprint("So tu:", len(tu))\nprint("Chuan hoa:", " ".join(tu))',
                "lineExplanations": [
                    {"line": 2, "text": "split() tự tách tất cả các từ bất kể nhiều dấu cách."},
                    {"line": 3, "text": "Đếm số từ là 6."},
                    {"line": 4, "text": "Ghép lại bằng đúng 1 dấu cách giữa các từ."}
                ]
            },
            {
                "id": "ex-42-2",
                "title": "Mã hóa Caesar cho chữ in hoa",
                "description": "Dịch mỗi chữ cái A–Z thêm k bước vòng tròn 26 chữ cái.",
                "code": 's = "HELLO"\nk = 3\nkq = ""\nfor ch in s:\n    if "A" <= ch <= "Z":\n        kq += chr((ord(ch) - 65 + k) % 26 + 65)\n    else:\n        kq += ch\nprint(kq)',
                "lineExplanations": [
                    {"line": 6, "text": "Trừ 65 về 0..25, cộng k, lấy % 26 để vòng lại sau Z, rồi cộng 65."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "caesar",
            "title": "Vòng mã Caesar xoay được",
            "description": "Quan sát từng chữ cái xoay tiến thêm k vị trí trên vòng tròn bảng chữ cái!",
            "syncedCode": 's = "HELLO"\nk = 3\nfor ch in s:\n    ma = chr((ord(ch) - 65 + k) % 26 + 65)\n    print(ch, "->", ma)',
            "customInput": {
                "label": "Thử nhập: TỪ_KHÓA, bước_dịch_k:",
                "placeholder": "HELLO, 3",
                "defaultValue": "HELLO, 3",
                "hint": "Ví dụ: PYTHON, 5 hoặc XYZ, 3."
            },
            "params": {"text": "HELLO", "shift": 3}
        },
        "applyExercises": [
            {
                "id": "ad-42-1",
                "type": "mcq",
                "prompt": 'Muốn bỏ dấu cách thừa ở đầu và cuối chuỗi "  An  ", dùng phương thức nào?',
                "options": ["split()", "strip()", "find()", "isdigit()"],
                "answerIndex": 1,
                "hints": ["strip nghĩa là 'tỉa gọn hai đầu'."],
                "explanation": '"  An  ".strip() trả về "An".'
            },
            {
                "id": "ad-42-2",
                "type": "predict",
                "prompt": 'Kết quả của "banana".count("a") là bao nhiêu?',
                "acceptedAnswers": ["3"],
                "placeholder": "Nhập số...",
                "hints": ["Đếm số chữ 'a' trong từ banana."],
                "explanation": "Có 3 chữ 'a' trong 'banana'."
            },
            {
                "id": "ad-42-3",
                "type": "predict",
                "prompt": 'Kết quả của "python".find("z") là bao nhiêu?',
                "acceptedAnswers": ["-1"],
                "placeholder": "Nhập số...",
                "hints": ["Khi không tìm thấy, find() trả về một số âm đặc biệt."],
                "explanation": "find() trả về -1 khi không tìm thấy chuỗi con."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-42-1",
                "level": "luyen-tap",
                "title": "Đếm số nguyên âm (a, e, i, o, u)",
                "prompt": "Nhập một chuỗi tiếng Anh s (có thể lẫn chữ hoa và thường). Đếm và in số ký tự nguyên âm a, e, i, o, u (không phân biệt hoa thường).",
                "starterCode": "s = input()\n",
                "sampleInput": "Hello Python",
                "tests": [
                    {"input": "Hello Python", "expected": "3", "description": "e, o, o → 3"},
                    {"input": "AEIOU", "expected": "5", "description": "Tất cả chữ hoa"},
                    {"input": "rhythm", "expected": "0", "description": "Biên: không có nguyên âm nào"}
                ],
                "hints": [
                    "Đổi s = s.lower(), duyệt từng ký tự ch trong s và kiểm tra ch in 'aeiou'.",
                    'dem = 0\nfor ch in s.lower():\n    if ch in "aeiou":\n        dem += 1\nprint(dem)',
                    "Toán tử in giúp kiểm tra nhanh ký tự có thuộc tập nguyên âm không."
                ],
                "solutionCode": 's = input()\ndem = 0\nfor ch in s.lower():\n    if ch in "aeiou":\n        dem += 1\nprint(dem)',
                "solutionExplanation": "Đưa về chữ thường rồi đếm các ký tự thuộc 'aeiou'."
            },
            {
                "id": "lt-42-2",
                "level": "luyen-tap",
                "title": "Đếm số từ trong câu",
                "prompt": "Nhập một dòng văn bản (có thể có nhiều dấu cách thừa ở đầu, giữa, cuối). In ra số từ trong câu.",
                "starterCode": "s = input()\n",
                "sampleInput": "  Hoc   Python   that vui  ",
                "tests": [
                    {"input": "  Hoc   Python   that vui  ", "expected": "4", "description": "Nhiều dấu cách thừa"},
                    {"input": "Xin chao", "expected": "2", "description": "Câu bình thường"},
                    {"input": "     ", "expected": "0", "description": "Biên: chỉ có dấu cách"}
                ],
                "hints": [
                    "s.split() không đối số tự tách chuẩn mọi khoảng trắng.",
                    "print(len(s.split()))",
                    "len(s.split()) trả về đúng 0 nếu câu chỉ toàn dấu cách!"
                ],
                "solutionCode": "s = input()\nprint(len(s.split()))",
                "solutionExplanation": "split() bỏ mọi khoảng trắng thừa và trả về danh sách các từ."
            },
            {
                "id": "nc-42-1",
                "level": "nang-cao",
                "title": "Mã hóa Caesar",
                "prompt": "Dòng 1 nhập chuỗi s (gồm chữ in hoa A-Z và có thể có dấu cách). Dòng 2 nhập bước dịch nguyên k (0 <= k <= 25). Dịch mỗi chữ cái A-Z tiến k vị trí vòng tròn (giữ nguyên dấu cách) rồi in kết quả.",
                "starterCode": "s = input()\nk = int(input())\n",
                "sampleInput": "HELLO WORLD\n3",
                "tests": [
                    {"input": "HELLO WORLD\n3", "expected": "KHOOR ZRUOG", "description": "HELLO WORLD dịch 3"},
                    {"input": "XYZ\n3", "expected": "ABC", "description": "Biên: vòng tròn từ Z quay lại A"},
                    {"input": "PYTHON\n0", "expected": "PYTHON", "description": "Biên: k = 0 giữ nguyên"}
                ],
                "hints": [
                    "Với mỗi ký tự ch: nếu 'A' <= ch <= 'Z' thì đổi thành chr((ord(ch) - 65 + k) % 26 + 65).",
                    'kq = ""\nfor ch in s:\n    if "A" <= ch <= "Z":\n        kq += chr((ord(ch) - 65 + k) % 26 + 65)\n    else:\n        kq += ch\nprint(kq)',
                    "Phép % 26 đảm bảo sau chữ Z (25) sẽ quay vòng về A (0)."
                ],
                "solutionCode": 's = input()\nk = int(input())\nkq = ""\nfor ch in s:\n    if "A" <= ch <= "Z":\n        kq += chr((ord(ch) - 65 + k) % 26 + 65)\n    else:\n        kq += ch\nprint(kq)',
                "solutionExplanation": "Dùng ord(), chr() và phép chia dư % 26 để xoay vòng bảng chữ cái."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Đổi chữ & Cắt thừa", "content": "upper(), lower(), strip() luôn trả về chuỗi mới."},
                {"title": "Tách & Ghép", "content": "split() tách thành list; sep.join(list) ghép thành chuỗi."},
                {"title": "Tìm & Thay", "content": "find(), replace(), count(), isdigit()."}
            ],
            "selfCheck": [
                {"question": '"2026".isdigit() trả về gì?', "options": ["True", "False", "2026", "4"], "answerIndex": 0, "explanation": "Tất cả ký tự đều là chữ số nên trả về True."},
                {"question": '"a-b-c".split("-") cho kết quả nào?', "options": ['["a", "b", "c"]', '"abc"', '["a-b-c"]', "3"], "answerIndex": 0, "explanation": "Tách tại mỗi dấu gạch ngang."},
                {"question": '",".join(["1", "2", "3"]) cho gì?', "options": ['"1,2,3"', '["1,2,3"]', '"123"', "Lỗi"], "answerIndex": 0, "explanation": "Nối các phần tử chuỗi bằng dấu phẩy."},
                {"question": 'Sau s = "abc"; s.replace("a", "z"), giá trị của s là?', "options": ['"zbc"', '"abc"', '"z"', "Lỗi"], "answerIndex": 1, "explanation": "Vì không gán s = s.replace(...) nên s vẫn là 'abc'."},
                {"question": "ord('A') bằng bao nhiêu trong bảng mã ASCII?", "options": ["0", "1", "65", "97"], "answerIndex": 2, "explanation": "Mã ASCII của 'A' là 65 (còn 'a' là 97)."}
            ]
        }
    }),

    # ==================== CHƯƠNG 5 ====================
    ("chuong-05/bai-01.json", {
        "id": "5.1",
        "chapterId": "chuong-05",
        "chapterTitle": "Chương 5. Danh sách và các cấu trúc dữ liệu",
        "order": 16,
        "kind": "lesson",
        "title": "Bài 5.1. Danh sách (list)",
        "subtitle": "Tạo, truy cập, sửa phần tử, cắt và các thao tác append, insert, remove, pop",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Cho danh sách ban đầu ds = [10, 20, 30]. Ta thực hiện 2 thao tác:",
            "code": "ds = [10, 20, 30]\nds.append(40)\nds.pop(1)\nprint(ds)",
            "question": "Danh sách ds sau cùng là gì?",
            "options": ["[10, 20, 40]", "[10, 30, 40]", "[20, 30, 40]", "[10, 20, 30]"],
            "answerIndex": 1,
            "explanation": "append(40) thêm 40 vào cuối thành [10, 20, 30, 40]. pop(1) xóa phần tử ở chỉ số 1 (là số 20) nên còn [10, 30, 40]!"
        },
        "theory": [
            {
                "heading": "Danh sách (list) — dãy ngăn tủ linh hoạt",
                "paragraphs": [
                    "Danh sách (list) đặt trong cặp ngoặc vuông [...], chứa được nhiều phần tử theo thứ tự và đánh chỉ số từ 0. Khác với chuỗi, danh sách CÓ THỂ thay đổi trực tiếp (mutable)!",
                    "Bốn thao tác thêm/xóa quan trọng: append(x) thêm vào cuối, insert(i, x) chèn vào vị trí i, remove(x) xóa phần tử đầu tiên có giá trị x, pop(i) xóa và trả về phần tử ở chỉ số i (không ghi i thì xóa phần tử cuối)."
                ],
                "syntax": {
                    "title": "Tạo và chỉnh sửa list",
                    "code": 'gio = ["Bút", "Vở", "Thước"]\ngio.append("Tẩy")     # Thêm vào cuối\ngio[0] = "Bút chì"    # Sửa trực tiếp vị trí 0\ngio.insert(1, "Compa")# Chèn vào vị trí 1\ngio.remove("Vở")      # Xóa theo giá trị\ncuoi = gio.pop()      # Xóa và lấy phần tử cuối',
                    "caption": "Phân biệt rõ: remove(giá_trị) còn pop(chỉ_số)!"
                },
                "remember": [
                    "List dùng ngoặc vuông [], đánh chỉ số từ 0, hỗ trợ chỉ số âm và cắt lát [a:b].",
                    "append(x) thêm cuối; insert(i, x) chèn đúng vị trí i.",
                    "remove(x) xóa theo GIÁ TRỊ; pop(i) xóa theo CHỈ SỐ."
                ],
                "understand": [
                    "Khác với chuỗi, các phương thức như append(), pop(), remove() thay đổi TRỰC TIẾP danh sách gốc (không cần viết ds = ds.append(x) — viết thế sẽ ra None!)."
                ],
                "commonMistakes": [
                    {"wrong": "a = a.append(5)", "right": "a.append(5)", "reason": "append() sửa trực tiếp a và trả về None!"}
                ],
                "glossary": [
                    {"term": "List", "vietnamese": "Danh sách", "note": "Cấu trúc lưu dãy phần tử có thứ tự, thay đổi được."},
                    {"term": "Mutable", "vietnamese": "Có thể thay đổi", "note": "Cho phép sửa, thêm, xóa phần tử trực tiếp."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-51-1",
                "title": "Giỏ hàng đi chợ",
                "description": "Thêm, sửa, xóa phần tử trong danh sách.",
                "code": 'mon = ["Cam", "Tao", "Xoai"]\nmon.append("Chuoi")\nmon[1] = "Le"\nmon.remove("Cam")\nprint(mon)',
                "lineExplanations": [
                    {"line": 2, "text": "Thêm Chuoi vào cuối."},
                    {"line": 3, "text": "Đổi Tao (vị trí 1) thành Le."},
                    {"line": 4, "text": "Xóa Cam theo tên."}
                ]
            },
            {
                "id": "ex-51-2",
                "title": "Xóa phần tử trùng nhưng giữ nguyên thứ tự",
                "description": "Tạo danh sách mới kq, chỉ append khi phần tử chưa có trong kq.",
                "code": "a = [3, 1, 3, 2, 1, 4]\nkq = []\nfor x in a:\n    if x not in kq:\n        kq.append(x)\nprint(kq)",
                "lineExplanations": [
                    {"line": 4, "text": "Kiểm tra x đã xuất hiện trước đó chưa."},
                    {"line": 5, "text": "Nếu chưa có mới thêm vào kq → [3, 1, 2, 4]."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "listOps",
            "title": "Dãy ngăn tủ list có đánh số",
            "description": "Theo dõi danh sách biến đổi qua từng thao tác append, sửa a[0] và pop().",
            "syncedCode": 'a = ["Bút", "Vở", "Thước"]\na.append("Tẩy")\na[0] = "Bút chì"\na.pop()',
            "customInput": {
                "label": "Thử nhập danh sách ban đầu (cách nhau bởi dấu cách):",
                "placeholder": "Bút Vở Thước",
                "defaultValue": "Bút Vở Thước",
                "hint": "Nhập 2–5 món đồ bất kỳ."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-51-1",
                "type": "predict",
                "prompt": "Sau 3 thao tác dưới đây, len(a) bằng mấy?",
                "code": "a = [1, 2]\na.append(3)\na.insert(0, 9)\na.pop()\nprint(len(a))",
                "acceptedAnswers": ["3"],
                "placeholder": "Nhập độ dài...",
                "hints": ["2 → thêm 1 (3) → chèn 1 (4) → pop 1 (3)."],
                "explanation": "Danh sách cuối là [9, 1, 2], độ dài 3."
            },
            {
                "id": "ad-51-2",
                "type": "mcq",
                "prompt": "Phương thức nào xóa phần tử theo GIÁ TRỊ thay vì chỉ số?",
                "options": ["pop()", "remove()", "append()", "insert()"],
                "answerIndex": 1,
                "hints": ["pop dùng chỉ số, phương thức kia dùng giá trị."],
                "explanation": "remove(x) tìm và xóa phần tử đầu tiên bằng x."
            },
            {
                "id": "ad-51-3",
                "type": "mcq",
                "prompt": "Chạy a = [1, 2]; a = a.append(3); print(a) sẽ in ra gì?",
                "options": ["[1, 2, 3]", "None", "[3, 1, 2]", "Lỗi"],
                "answerIndex": 1,
                "hints": ["append() trả về giá trị gì?"],
                "explanation": "append() trả về None nên tuyệt đối không viết a = a.append(3)."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-51-1",
                "level": "luyen-tap",
                "title": "Quản lý danh sách lớp",
                "prompt": "Nhập n là số học sinh (dòng 1), tiếp theo là n dòng tên học sinh. Thêm bạn 'Minh' vào cuối danh sách, rồi in từng tên trên một dòng theo thứ tự đảo ngược từ cuối lên đầu.",
                "starterCode": "n = int(input())\nds = []\nfor _ in range(n):\n    ds.append(input())\n# Thêm 'Minh' vào cuối và in ngược lại\n",
                "sampleInput": "2\nAn\nBinh",
                "tests": [
                    {"input": "2\nAn\nBinh", "expected": "Minh\nBinh\nAn", "description": "2 bạn + Minh"},
                    {"input": "0", "expected": "Minh", "description": "Biên: danh sách rỗng + Minh"},
                    {"input": "3\nLan\nHoa\nNam", "expected": "Minh\nNam\nHoa\nLan", "description": "3 bạn + Minh"}
                ],
                "hints": [
                    "Gọi ds.append('Minh'), sau đó duyệt ds[::-1].",
                    'ds.append("Minh")\nfor ten in ds[::-1]:\n    print(ten)',
                    "ds[::-1] đảo ngược danh sách giống hệt chuỗi!"
                ],
                "solutionCode": 'n = int(input())\nds = []\nfor _ in range(n):\n    ds.append(input())\nds.append("Minh")\nfor ten in ds[::-1]:\n    print(ten)',
                "solutionExplanation": "Thêm vào cuối bằng append rồi dùng lát cắt [::-1] để duyệt ngược."
            },
            {
                "id": "lt-51-2",
                "level": "luyen-tap",
                "title": "Xóa tất cả số 0 khỏi danh sách",
                "prompt": "Nhập 1 dòng gồm các số nguyên cách nhau bởi dấu cách. Tạo danh sách mới chỉ giữ các số KHÁC 0 và in chúng cách nhau bởi 1 dấu cách (nếu không còn số nào in 'RONG').",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "0 5 0 3 2 0",
                "tests": [
                    {"input": "0 5 0 3 2 0", "expected": "5 3 2", "description": "Bỏ các số 0"},
                    {"input": "0 0 0", "expected": "RONG", "description": "Biên: toàn số 0"},
                    {"input": "1 -2 4", "expected": "1 -2 4", "description": "Không có số 0"}
                ],
                "hints": [
                    "Tạo list kq = [], duyệt x trong a, nếu x != 0 thì kq.append(str(x)).",
                    'kq = [str(x) for x in a if x != 0]\nprint(" ".join(kq) if kq else "RONG")',
                    "Không nên vừa duyệt a vừa remove trên chính a vì dễ bỏ sót phần tử!"
                ],
                "solutionCode": 'a = list(map(int, input().split()))\nkq = []\nfor x in a:\n    if x != 0:\n        kq.append(str(x))\nif len(kq) == 0:\n    print("RONG")\nelse:\n    print(" ".join(kq))',
                "solutionExplanation": "Lọc sang danh sách mới an toàn và sạch sẽ hơn nhiều."
            },
            {
                "id": "nc-51-1",
                "level": "nang-cao",
                "title": "Xóa phần tử trùng, giữ nguyên thứ tự",
                "prompt": "Nhập 1 dòng các số nguyên cách nhau bởi dấu cách. Loại bỏ các số xuất hiện trùng lặp nhưng vẫn GIỮ NGUYÊN thứ tự xuất hiện đầu tiên, in cách nhau bởi dấu cách.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "4 2 4 5 2 1 5",
                "tests": [
                    {"input": "4 2 4 5 2 1 5", "expected": "4 2 5 1", "description": "Nhiều phần tử trùng"},
                    {"input": "7 7 7", "expected": "7", "description": "Biên: tất cả giống nhau"},
                    {"input": "1 2 3", "expected": "1 2 3", "description": "Không có phần tử trùng"}
                ],
                "hints": [
                    "Tạo kq = [], duyệt từng x trong a: nếu x not in kq thì thêm vào kq.",
                    'kq = []\nfor x in a:\n    if x not in kq:\n        kq.append(x)\nprint(*kq)',
                    "print(*kq) in tất cả phần tử của kq cách nhau bởi dấu cách!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nkq = []\nfor x in a:\n    if x not in kq:\n        kq.append(x)\nprint(*kq)",
                "solutionExplanation": "Chỉ thêm vào kq khi phần tử chưa tồn tại giúp giữ nguyên thứ tự ban đầu."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Thêm phần tử", "content": "append(x) cuối dãy; insert(i, x) tại vị trí i."},
                {"title": "Xóa phần tử", "content": "remove(x) theo giá trị; pop(i) theo chỉ số."},
                {"title": "In đẹp", "content": "print(*a) in các phần tử cách nhau bởi dấu cách."}
            ],
            "selfCheck": [
                {"question": "Cho a = [10, 20, 30]. a.pop() trả về giá trị nào?", "options": ["10", "20", "30", "None"], "answerIndex": 2, "explanation": "pop() không truyền chỉ số sẽ xóa và trả về phần tử cuối."},
                {"question": "a.insert(0, 5) đưa số 5 vào vị trí nào?", "options": ["Đầu danh sách", "Cuối danh sách", "Giữa danh sách", "Báo lỗi"], "answerIndex": 0, "explanation": "Chỉ số 0 là đầu danh sách."},
                {"question": "List khác chuỗi ở điểm quan trọng nào?", "options": ["List sửa trực tiếp phần tử được, chuỗi thì không", "List không có len()", "List đánh số từ 1", "Không khác gì"], "answerIndex": 0, "explanation": "List là mutable, str là immutable."},
                {"question": "[1, 2] + [3, 4] cho kết quả gì?", "options": ["[4, 6]", "[1, 2, 3, 4]", "10", "Lỗi"], "answerIndex": 1, "explanation": "Phép + nối hai danh sách."},
                {"question": "Lệnh nào xóa số 5 đầu tiên trong list a?", "options": ["a.remove(5)", "a.pop(5)", "a.delete(5)", "a.cut(5)"], "answerIndex": 0, "explanation": "remove(5) xóa theo giá trị 5."}
            ]
        }
    }),

    ("chuong-05/bai-02.json", {
        "id": "5.2",
        "chapterId": "chuong-05",
        "chapterTitle": "Chương 5. Danh sách và các cấu trúc dữ liệu",
        "order": 17,
        "kind": "lesson",
        "title": "Bài 5.2. Duyệt và xử lý danh sách",
        "subtitle": "sum, max, min, sorted vs sort, bẫy b = a và list comprehension cơ bản",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn Lan muốn tạo bản sao b của danh sách a rồi sửa b[0]:",
            "code": "a = [1, 2, 3]\nb = a\nb[0] = 99\nprint(a)",
            "question": "Màn hình in ra danh sách a như thế nào?",
            "options": ["[1, 2, 3]", "[99, 2, 3]", "[99, 99, 99]", "Báo lỗi"],
            "answerIndex": 1,
            "explanation": "Cẩn thận cái bẫy kinh điển! b = a KHÔNG tạo bản sao mới mà chỉ dán thêm nhãn b vào CÙNG chiếc hộp a! Muốn sao chép độc lập phải viết b = a.copy() hoặc b = a[:]!"
        },
        "theory": [
            {
                "heading": "Nhập dãy số, hàm thống kê và List Comprehension",
                "paragraphs": [
                    "Cách nhập nhanh 1 dòng số nguyên cực phổ biến khi đi thi: a = list(map(int, input().split())).",
                    "Python có sẵn sum(a), max(a), min(a). Để sắp xếp: a.sort() sửa trực tiếp list a, còn b = sorted(a) tạo ra list mới đã sắp xếp mà giữ nguyên a.",
                    "List comprehension giúp tạo hoặc lọc list cực gọn trên 1 dòng: chan = [x for x in a if x % 2 == 0]."
                ],
                "syntax": {
                    "title": "Duyệt, sao chép đúng và list comprehension",
                    "code": "a = list(map(int, input().split()))\nb = a.copy()                    # Bản sao độc lập!\nprint(sum(a), max(a), min(a))\nbinh_phuong = [x * x for x in a]\nso_chan = [x for x in a if x % 2 == 0]",
                    "caption": "Phân biệt: for x in a (duyệt theo giá trị) và for i in range(len(a)) (duyệt theo chỉ số)."
                },
                "remember": [
                    "b = a không tạo bản sao; hãy dùng b = a.copy() hoặc b = a[:].",
                    "sorted(a) trả về list mới; a.sort() sửa trực tiếp a và trả về None.",
                    "sum(), max(), min() dùng trực tiếp cho danh sách số."
                ],
                "understand": [
                    "Muốn tìm số lớn thứ hai (khác số lớn nhất): tìm m1 = max(a), lọc các số < m1 rồi lấy max lần nữa!"
                ],
                "commonMistakes": [
                    {"wrong": "b = a.sort()", "right": "b = sorted(a)", "reason": "a.sort() trả về None!"}
                ],
                "glossary": [
                    {"term": "Alias / Reference", "vietnamese": "Cùng tham chiếu", "note": "Hai biến cùng trỏ tới một danh sách trong bộ nhớ."},
                    {"term": "List comprehension", "vietnamese": "Biểu thức tạo danh sách", "note": "Cú pháp [biểu_thức for x in dãy if điều_kiện]."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-52-1",
                "title": "Nhập dãy số và tính thống kê",
                "description": "Tính tổng, lớn nhất, trung bình và đếm số chẵn.",
                "code": "a = list(map(int, input().split()))\nprint('Max:', max(a))\nprint(f'TB: {sum(a)/len(a):.2f}')\nchan = [x for x in a if x % 2 == 0]\nprint('So chan:', len(chan))",
                "defaultInput": "4 9 2 7 6",
                "lineExplanations": [
                    {"line": 1, "text": "Tách dòng nhập và đổi từng từ thành int."},
                    {"line": 4, "text": "List comprehension lọc tất cả các số chẵn."}
                ]
            },
            {
                "id": "ex-52-2",
                "title": "So sánh b = a và b = a.copy()",
                "description": "Thấy rõ sự khác nhau giữa cùng trỏ và bản sao thật.",
                "code": "a = [1, 2, 3]\nc = a.copy()\nc[0] = 99\nprint('a van la:', a)\nprint('c thanh:', c)",
                "lineExplanations": [
                    {"line": 2, "text": "copy() tạo vùng nhớ mới hoàn toàn độc lập."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "scanAlias",
            "title": "Tia quét qua từng phần tử & hai nhãn cùng trỏ một hộp",
            "description": "Xem tia quét tìm phần tử lớn nhất, sau đó quan sát hiện tượng b = a cùng trỏ một danh sách.",
            "syncedCode": "a = [4, 9, 2, 7, 5]\nbest = a[0]\nfor x in a:\n    if x > best: best = x\nb = a   # Hai nhãn cùng trỏ!",
            "customInput": {
                "label": "Thử nhập dãy số (tối đa 8 số):",
                "placeholder": "4 9 2 7 5",
                "defaultValue": "4 9 2 7 5",
                "hint": "Ví dụ: 3 12 6 15 8."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-52-1",
                "type": "mcq",
                "prompt": "Cách nào tạo bản sao ĐỘC LẬP của danh sách a?",
                "options": ["b = a", "b = a.copy()", "b = a.sort()", "b = print(a)"],
                "answerIndex": 1,
                "hints": ["Cần phương thức sao chép hoặc lát cắt a[:]."],
                "explanation": "a.copy() (hoặc a[:]) tạo một danh sách mới độc lập."
            },
            {
                "id": "ad-52-2",
                "type": "predict",
                "prompt": "Kết quả của [x * 2 for x in [1, 2, 3]] là gì?",
                "acceptedAnswers": ["[2, 4, 6]"],
                "placeholder": "[...]",
                "hints": ["Nhân đôi từng phần tử 1, 2, 3."],
                "explanation": "List comprehension tạo ra [2, 4, 6]."
            },
            {
                "id": "ad-52-3",
                "type": "fill",
                "prompt": "Điền hàm để lấy danh sách đã sắp xếp MÀ KHÔNG làm thay đổi danh sách a gốc: b = ______(a)",
                "acceptedAnswers": ["sorted"],
                "placeholder": "Tên hàm...",
                "hints": ["Giống sort nhưng thêm đuôi -ed."],
                "explanation": "sorted(a) trả về bản sao đã sắp xếp."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-52-1",
                "level": "luyen-tap",
                "title": "Max, trung bình và đếm số chẵn",
                "prompt": "Nhập 1 dòng gồm các số nguyên (ít nhất 1 số). In ra 3 dòng:\nDòng 1: số lớn nhất\nDòng 2: trung bình cộng (làm tròn 2 chữ số thập phân)\nDòng 3: số lượng số chẵn",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "4 9 2 7 6",
                "tests": [
                    {"input": "4 9 2 7 6", "expected": "9\n5.60\n3", "description": "5 số hỗn hợp"},
                    {"input": "5", "expected": "5\n5.00\n0", "description": "Biên: 1 số lẻ"},
                    {"input": "-4 -2 -6", "expected": "-2\n-4.00\n3", "description": "Toàn số âm chẵn"}
                ],
                "hints": [
                    "Dùng max(a), sum(a) / len(a) và list comprehension đếm số chẵn.",
                    'print(max(a))\nprint(f"{sum(a)/len(a):.2f}")\nprint(len([x for x in a if x % 2 == 0]))',
                    "Làm tròn trung bình bằng :.2f."
                ],
                "solutionCode": 'a = list(map(int, input().split()))\nprint(max(a))\nprint(f"{sum(a) / len(a):.2f}")\nprint(len([x for x in a if x % 2 == 0]))',
                "solutionExplanation": "Kết hợp các hàm tích hợp sẵn của Python rất ngắn gọn và chính xác."
            },
            {
                "id": "lt-52-2",
                "level": "luyen-tap",
                "title": "Lọc bình phương các số dương",
                "prompt": "Nhập 1 dòng các số nguyên. In ra bình phương của các số LỚN HƠN 0 (theo thứ tự xuất hiện, cách nhau bởi dấu cách). Nếu không có số dương nào, in KHONG.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "-3 0 2 5 -1",
                "tests": [
                    {"input": "-3 0 2 5 -1", "expected": "4 25", "description": "2^2=4, 5^2=25"},
                    {"input": "-5 0 -2", "expected": "KHONG", "description": "Biên: không có số dương"},
                    {"input": "1 3 4", "expected": "1 9 16", "description": "Toàn số dương"}
                ],
                "hints": [
                    "Dùng list comprehension: kq = [x * x for x in a if x > 0].",
                    'kq = [x * x for x in a if x > 0]\nif kq:\n    print(*kq)\nelse:\n    print("KHONG")',
                    "Kiểm tra if kq để xử lý trường hợp rỗng."
                ],
                "solutionCode": 'a = list(map(int, input().split()))\nkq = [x * x for x in a if x > 0]\nif kq:\n    print(*kq)\nelse:\n    print("KHONG")',
                "solutionExplanation": "List comprehension lọc và biến đổi cùng lúc chỉ trong 1 dòng."
            },
            {
                "id": "nc-52-1",
                "level": "nang-cao",
                "title": "Tìm số lớn thứ hai (nghiêm ngặt)",
                "prompt": "Nhập 1 dòng các số nguyên. Tìm số lớn thứ hai (phải NHỎ HƠN số lớn nhất). Nếu mọi số đều bằng nhau (không tồn tại số lớn thứ hai), in KHONG.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "5 9 3 9 7",
                "tests": [
                    {"input": "5 9 3 9 7", "expected": "7", "description": "Số lớn nhất 9 lặp 2 lần → lớn nhì là 7"},
                    {"input": "4 4 4", "expected": "KHONG", "description": "Biên: tất cả bằng nhau"},
                    {"input": "-10 -2 -5", "expected": "-5", "description": "Toàn số âm"}
                ],
                "hints": [
                    "Tìm m = max(a), tạo danh sách nho_hon = [x for x in a if x < m].",
                    'm = max(a)\ncon_lai = [x for x in a if x < m]\nif con_lai:\n    print(max(con_lai))\nelse:\n    print("KHONG")',
                    "Cách này đúng kể cả khi số lớn nhất xuất hiện nhiều lần hoặc có số âm!"
                ],
                "solutionCode": 'a = list(map(int, input().split()))\nm = max(a)\ncon_lai = [x for x in a if x < m]\nif con_lai:\n    print(max(con_lai))\nelse:\n    print("KHONG")',
                "solutionExplanation": "Loại bỏ tất cả các phần tử bằng max rồi lấy max của phần còn lại."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Nhập nhanh", "content": "list(map(int, input().split())) đọc cả dòng số nguyên."},
                {"title": "Bản sao thật", "content": "Dùng a.copy() hoặc a[:], tránh b = a."},
                {"title": "List comprehension", "content": "[x*2 for x in a if x > 0] tạo list gọn và nhanh."}
            ],
            "selfCheck": [
                {"question": "sorted([3, 1, 2]) trả về gì?", "options": ["[1, 2, 3]", "None", "[3, 2, 1]", "3"], "answerIndex": 0, "explanation": "sorted() trả về danh sách mới đã tăng dần."},
                {"question": "sum([2, 4, 6]) bằng mấy?", "options": ["3", "6", "12", "24"], "answerIndex": 2, "explanation": "2 + 4 + 6 = 12."},
                {"question": "Để sắp xếp giảm dần với sorted(a), thêm tham số nào?", "options": ["reverse=True", "desc=True", "down=True", "minus=True"], "answerIndex": 0, "explanation": "sorted(a, reverse=True) sắp giảm dần."},
                {"question": "b = a[:]; b.append(9) có làm thay đổi a không?", "options": ["Có", "Không", "Chỉ khi a rỗng", "Báo lỗi"], "answerIndex": 1, "explanation": "a[:] tạo bản sao độc lập nên a giữ nguyên."},
                {"question": "for i in range(len(a)): thích hợp khi nào?", "options": ["Khi cần biết cả chỉ số i lẫn giá trị a[i]", "Khi muốn xóa hết list", "Khi a không phải list", "Không bao giờ"], "answerIndex": 0, "explanation": "Duyệt theo chỉ số giúp đọc hoặc sửa trực tiếp a[i]."}
            ]
        }
    }),

    ("chuong-05/bai-03.json", {
        "id": "5.3",
        "chapterId": "chuong-05",
        "chapterTitle": "Chương 5. Danh sách và các cấu trúc dữ liệu",
        "order": 18,
        "kind": "lesson",
        "title": "Bài 5.3. Danh sách hai chiều",
        "subtitle": "Bảng a[hàng][cột], duyệt hai vòng lặp, cách tạo bảng đúng và ma phương",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn Khôi tạo một bảng 2×2 toàn số 0 bằng lệnh a = [[0]*2]*2 rồi gán a[0][0] = 9:",
            "code": "a = [[0] * 2] * 2\na[0][0] = 9\nprint(a)",
            "question": "Kết quả in ra là gì?",
            "options": ["[[9, 0], [0, 0]]", "[[9, 0], [9, 0]]", "[[9, 9], [9, 9]]", "Báo lỗi"],
            "answerIndex": 1,
            "explanation": "Bẫy cực hay! [[0]*2]*2 nhân bản CÙNG 1 tham chiếu hàng, nên sửa hàng 0 làm hàng 1 đổi theo! Cách tạo bảng ĐÚNG là: a = [[0]*2 for _ in range(2)]!"
        },
        "theory": [
            {
                "heading": "Bảng dữ liệu 2 chiều — Danh sách của các danh sách",
                "paragraphs": [
                    "Danh sách hai chiều là một list mà mỗi phần tử lại là một list (một hàng). Để lấy ô ở hàng r, cột c ta viết a[r][c] (đều đánh số từ 0).",
                    "Dùng hai vòng lặp lồng nhau để duyệt toàn bộ bảng: vòng ngoài duyệt hàng r, vòng trong duyệt cột c."
                ],
                "syntax": {
                    "title": "Tạo và duyệt bảng 2 chiều đúng cách",
                    "code": "bang = [\n    [8, 9, 7],\n    [10, 8, 9]\n]\nprint(bang[1][0])                    # 10 (hàng 1, cột 0)\nluoi = [[0] * 3 for _ in range(2)]   # Cách tạo bảng 2×3 ĐÚNG!",
                    "caption": "Luôn đọc chỉ số HÀNG trước, CỘT sau: a[hàng][cột]."
                },
                "remember": [
                    "a[r][c] là phần tử ở hàng r, cột c (tính từ 0).",
                    "Tạo bảng m×n toàn số 0 ĐÚNG: [[0] * n for _ in range(m)].",
                    "Tránh dùng [[0] * n] * m vì các hàng bị dính chung!"
                ],
                "understand": [
                    "Ma phương (magic square) cấp n là bảng vuông n×n có tổng mọi hàng, mọi cột và hai đường chéo chính/phụ đều bằng nhau!"
                ],
                "commonMistakes": [
                    {"wrong": "a = [[0] * 3] * 3", "right": "a = [[0] * 3 for _ in range(3)]", "reason": "Nhân list tạo các hàng trỏ cùng vùng nhớ."}
                ],
                "glossary": [
                    {"term": "2D List / Matrix", "vietnamese": "Danh sách hai chiều / Ma trận", "note": "Bảng dữ liệu gồm các hàng và cột."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-53-1",
                "title": "Tính tổng từng hàng của bảng điểm",
                "description": "Mỗi hàng là 1 list nên có thể gọi trực tiếp sum(hang).",
                "code": "bang = [[8, 9, 7], [10, 8, 9], [7, 6, 8]]\nfor i in range(len(bang)):\n    print(f'Hang {i}: {sum(bang[i])}')",
                "lineExplanations": [
                    {"line": 2, "text": "Duyệt từng hàng i từ 0 đến 2."},
                    {"line": 3, "text": "sum(bang[i]) tính tổng nhanh hàng thứ i."}
                ]
            },
            {
                "id": "ex-53-2",
                "title": "Tính tổng đường chéo chính",
                "description": "Trên đường chéo chính, chỉ số hàng luôn bằng chỉ số cột (a[i][i]).",
                "code": "a = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]\ncheo = 0\nfor i in range(3):\n    cheo += a[i][i]\nprint(cheo)",
                "lineExplanations": [
                    {"line": 4, "text": "Cộng a[0][0] + a[1][1] + a[2][2] = 2 + 5 + 8 = 15."}
                ]
            }
        ],
        "scene": {
            "type": "gridCubes",
            "variant": "matrix",
            "title": "Lưới khối lập phương 2 chiều a[hàng][cột]",
            "description": "Quan sát hai vòng lặp quét qua từng ô [r][c] của bảng điểm 3×3.",
            "syncedCode": "a = [[8, 9, 7], [10, 8, 9], [7, 6, 8]]\nfor r in range(3):\n    for c in range(3):\n        tong += a[r][c]",
            "customInput": {
                "label": "Thử nhập 9 số cho bảng 3×3 (cách nhau dấu cách):",
                "placeholder": "8 9 7 10 8 9 7 6 8",
                "defaultValue": "8 9 7 10 8 9 7 6 8",
                "hint": "Nhập 4 số cho bảng 2×2 hoặc 9 số cho bảng 3×3."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-53-1",
                "type": "predict",
                "prompt": "Cho a = [[1, 2, 3], [4, 5, 6]]. Giá trị của a[1][2] là mấy?",
                "acceptedAnswers": ["6"],
                "placeholder": "Nhập giá trị...",
                "hints": ["Hàng 1 là [4, 5, 6], phần tử vị trí 2 trong đó là..."],
                "explanation": "a[1][2] là 6."
            },
            {
                "id": "ad-53-2",
                "type": "mcq",
                "prompt": "Cách nào tạo bảng 3 hàng × 4 cột toàn số 0 ĐÚNG chuẩn?",
                "options": ["[[0]*4]*3", "[[0]*4 for _ in range(3)]", "[0]*12", "[[0]*3]*4"],
                "answerIndex": 1,
                "hints": ["Dùng list comprehension để mỗi hàng là một list riêng biệt."],
                "explanation": "[[0]*4 for _ in range(3)] tạo 3 hàng độc lập, mỗi hàng 4 số 0."
            },
            {
                "id": "ad-53-3",
                "type": "fill",
                "prompt": "Trong bảng vuông kích thước n×n, phần tử trên đường chéo phụ ở hàng i có chỉ số cột là: n - 1 - ___",
                "acceptedAnswers": ["i"],
                "placeholder": "Điền tên biến...",
                "hints": ["Khi i = 0 cột là n - 1; khi i = 1 cột là n - 2."],
                "explanation": "Đường chéo phụ gồm các ô a[i][n - 1 - i]."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-53-1",
                "level": "luyen-tap",
                "title": "Tính tổng từng hàng của bảng",
                "prompt": "Dòng 1 nhập 2 số nguyên dương m, n (số hàng, số cột). Tiếp theo m dòng, mỗi dòng n số nguyên. In ra m dòng, dòng thứ i là tổng của hàng đó.",
                "starterCode": "m, n = map(int, input().split())\n# Đọc m hàng và in tổng từng hàng\n",
                "sampleInput": "2 3\n1 2 3\n4 5 6",
                "tests": [
                    {"input": "2 3\n1 2 3\n4 5 6", "expected": "6\n15", "description": "Bảng 2×3"},
                    {"input": "1 1\n42", "expected": "42", "description": "Biên: bảng 1×1"},
                    {"input": "3 2\n-1 1\n0 5\n2 3", "expected": "0\n5\n5", "description": "Có số âm và 0"}
                ],
                "hints": [
                    "Đọc từng hàng bằng list(map(int, input().split())) rồi in sum(hang).",
                    "for _ in range(m):\n    hang = list(map(int, input().split()))\n    print(sum(hang))",
                    "Có thể lưu cả bảng a rồi duyệt từng hàng để in tổng."
                ],
                "solutionCode": "m, n = map(int, input().split())\nfor _ in range(m):\n    hang = list(map(int, input().split()))\n    print(sum(hang))",
                "solutionExplanation": "Mỗi hàng là một list số nguyên nên sum(hang) cho ngay kết quả."
            },
            {
                "id": "lt-53-2",
                "level": "luyen-tap",
                "title": "Tìm giá trị lớn nhất trong bảng 2 chiều",
                "prompt": "Dòng 1 nhập m, n. Tiếp theo m dòng, mỗi dòng n số nguyên. In ra giá trị lớn nhất trong toàn bộ bảng.",
                "starterCode": "m, n = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(m)]\n",
                "sampleInput": "2 3\n3 8 1\n4 9 2",
                "tests": [
                    {"input": "2 3\n3 8 1\n4 9 2", "expected": "9", "description": "Bảng 2×3"},
                    {"input": "2 2\n-5 -2\n-8 -1", "expected": "-1", "description": "Biên: toàn số âm"},
                    {"input": "1 3\n7 7 7", "expected": "7", "description": "Tất cả bằng nhau"}
                ],
                "hints": [
                    "Khởi tạo best = a[0][0], duyệt 2 vòng lặp cập nhật best.",
                    "best = a[0][0]\nfor hang in a:\n    for x in hang:\n        if x > best:\n            best = x\nprint(best)",
                    "Khởi tạo từ a[0][0] giúp đúng cả khi bảng toàn số âm!"
                ],
                "solutionCode": "m, n = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(m)]\nbest = a[0][0]\nfor hang in a:\n    for x in hang:\n        if x > best:\n            best = x\nprint(best)",
                "solutionExplanation": "Duyệt qua mọi phần tử trong bảng 2 chiều và cập nhật giá trị lớn nhất."
            },
            {
                "id": "nc-53-1",
                "level": "nang-cao",
                "title": "Kiểm tra ma phương (Magic Square)",
                "prompt": "Dòng 1 nhập n (n >= 1). Tiếp theo n dòng, mỗi dòng n số nguyên. Bảng là ma phương nếu tổng mọi hàng, mọi cột và hai đường chéo đều bằng nhau. In CO nếu là ma phương, ngược lại in KHONG.",
                "starterCode": "n = int(input())\na = [list(map(int, input().split())) for _ in range(n)]\n",
                "sampleInput": "3\n2 7 6\n9 5 1\n4 3 8",
                "tests": [
                    {"input": "3\n2 7 6\n9 5 1\n4 3 8", "expected": "CO", "description": "Ma phương 3×3 kinh điển (tổng 15)"},
                    {"input": "3\n1 2 3\n4 5 6\n7 8 9", "expected": "KHONG", "description": "Không phải ma phương"},
                    {"input": "1\n5", "expected": "CO", "description": "Biên: bảng 1×1 luôn là ma phương"}
                ],
                "hints": [
                    "Lấy s = sum(a[0]) làm tổng chuẩn, rồi kiểm tra mọi hàng, mọi cột, đường chéo chính và đường chéo phụ.",
                    "s = sum(a[0])\nok = True\nfor i in range(n):\n    if sum(a[i]) != s or sum(a[r][i] for r in range(n)) != s:\n        ok = False\nif sum(a[i][i] for i in range(n)) != s or sum(a[i][n-1-i] for i in range(n)) != s:\n    ok = False",
                    "In CO nếu ok là True, ngược lại in KHONG."
                ],
                "solutionCode": 'n = int(input())\na = [list(map(int, input().split())) for _ in range(n)]\ns = sum(a[0])\nok = True\nfor i in range(n):\n    if sum(a[i]) != s:\n        ok = False\n    if sum(a[r][i] for r in range(n)) != s:\n        ok = False\nif sum(a[i][i] for i in range(n)) != s:\n    ok = False\nif sum(a[i][n - 1 - i] for i in range(n)) != s:\n    ok = False\nprint("CO" if ok else "KHONG")',
                "solutionExplanation": "So sánh tổng từng hàng, cột và hai đường chéo với tổng chuẩn của hàng 0."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Truy cập ô", "content": "a[hàng][cột], cả hai đều bắt đầu từ 0."},
                {"title": "Tạo bảng chuẩn", "content": "[[0] * n for _ in range(m)] giúp các hàng độc lập."},
                {"title": "Hai đường chéo", "content": "Chính: a[i][i]; Phụ: a[i][n - 1 - i]."}
            ],
            "selfCheck": [
                {"question": "Cho a = [[5, 6], [7, 8]]. a[0][1] là số nào?", "options": ["5", "6", "7", "8"], "answerIndex": 1, "explanation": "Hàng 0 cột 1 là 6."},
                {"question": "Trong bảng a 3×4, len(a) bằng mấy?", "options": ["3", "4", "12", "7"], "answerIndex": 0, "explanation": "len(a) là số hàng (3), len(a[0]) là số cột (4)."},
                {"question": "Vì sao không nên dùng [[0]*3]*3?", "options": ["Báo lỗi cú pháp", "Các hàng dùng chung một list nên sửa 1 hàng làm các hàng khác đổi theo", "Tốn nhiều chữ hơn", "Không chạy trên Python 3"], "answerIndex": 1, "explanation": "Phép nhân list chỉ sao chép tham chiếu."},
                {"question": "Ma phương 3×3 gồm các số 1..9 có tổng mỗi hàng bằng mấy?", "options": ["9", "12", "15", "18"], "answerIndex": 2, "explanation": "(1+...+9)/3 = 45/3 = 15."},
                {"question": "Để duyệt toàn bộ bảng 2 chiều thường cần mấy vòng lặp lồng nhau?", "options": ["1", "2", "3", "4"], "answerIndex": 1, "explanation": "Vòng ngoài duyệt hàng, vòng trong duyệt cột."}
            ]
        }
    }),

    ("chuong-05/bai-04.json", {
        "id": "5.4",
        "chapterId": "chuong-05",
        "chapterTitle": "Chương 5. Danh sách và các cấu trúc dữ liệu",
        "order": 19,
        "kind": "lesson",
        "title": "Bài 5.4. Tuple, set và dictionary",
        "subtitle": "Tuple bất biến, set không trùng, dict khóa–giá trị và khi nào dùng loại nào",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Cho một tập hợp (set) các số: s = {1, 2, 2, 3, 3, 3}.",
            "code": "s = {1, 2, 2, 3, 3, 3}\nprint(len(s))",
            "question": "Màn hình in ra số nào?",
            "options": ["6", "3", "2", "Báo lỗi"],
            "answerIndex": 1,
            "explanation": "Set (tập hợp) TỰ ĐỘNG loại bỏ mọi phần tử trùng lặp, nên s chỉ còn {1, 2, 3} có độ dài là 3!"
        },
        "theory": [
            {
                "heading": "Chọn đúng cấu trúc dữ liệu cho từng bài toán",
                "paragraphs": [
                    "Tuple (bộ) dùng ngoặc tròn (...): giống list nhưng KHÔNG sửa đổi được — rất hợp lưu tọa độ (x, y) hay ngày tháng cố định.",
                    "Set (tập hợp) dùng ngoặc nhọn {...}: KHÔNG chứa phần tử trùng lặp và kiểm tra x in s cực nhanh! (Tập rỗng viết set(), KHÔNG viết {} vì {} là dict rỗng!).",
                    "Dictionary (từ điển, dict) dùng cặp khóa: giá trị {key: value}: giống tủ thẻ thư viện, tra cứu cực nhanh theo tên khóa!"
                ],
                "syntax": {
                    "title": "Tuple, Set và Dictionary trong Python",
                    "code": 'toa_do = (10, 20)                  # tuple (bất biến)\nso_khac_nhau = {1, 2, 3}           # set (không trùng)\ndanh_ba = {"An": "0901", "Lan": "0988"}\nprint(danh_ba.get("Minh", "Chua co"))',
                    "caption": "Dùng .get(key, mac_dinh) để tra từ điển an toàn không bị KeyError!"
                },
                "remember": [
                    "tuple (): có thứ tự, không đổi. set {}: không trùng, không thứ tự.",
                    "dict {k: v}: lưu cặp khóa–giá trị, khóa không trùng.",
                    "set rỗng là set(), còn {} là dict rỗng."
                ],
                "understand": [
                    "Đếm tần suất ký tự/từ bằng dict: dem[ch] = dem.get(ch, 0) + 1 cực kỳ gọn và nhanh!"
                ],
                "commonMistakes": [
                    {"wrong": "s = {} # tưởng là set rỗng", "right": "s = set()", "reason": "{} luôn tạo dict rỗng, gọi s.add() sẽ báo lỗi!"}
                ],
                "glossary": [
                    {"term": "Tuple", "vietnamese": "Bộ giá trị", "note": "Dãy phần tử bất biến đặt trong ()."},
                    {"term": "Set", "vietnamese": "Tập hợp", "note": "Tập các phần tử duy nhất (không trùng)."},
                    {"term": "Dictionary (dict)", "vietnamese": "Từ điển", "note": "Lưu dữ liệu dạng khóa : giá trị."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-54-1",
                "title": "Danh bạ điện thoại bằng dict",
                "description": "Thêm, tra cứu an toàn và duyệt cặp khóa–giá trị.",
                "code": 'db = {"An": "0901", "Lan": "0988"}\ndb["Minh"] = "0977"\nfor ten, sdt in db.items():\n    print(ten, "->", sdt)',
                "lineExplanations": [
                    {"line": 2, "text": "Thêm khóa mới 'Minh' vào từ điển."},
                    {"line": 3, "text": ".items() duyệt đồng thời cả khóa và giá trị."}
                ]
            },
            {
                "id": "ex-54-2",
                "title": "Đếm số lần xuất hiện của từng ký tự",
                "description": "Mẫu lập trình cực hay dùng dict.get().",
                "code": 's = "banana"\ndem = {}\nfor ch in s:\n    dem[ch] = dem.get(ch, 0) + 1\nprint(dem)',
                "lineExplanations": [
                    {"line": 4, "text": "Nếu ch chưa có trong dem thì lấy 0 rồi cộng 1."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "cabinet",
            "title": "Tủ thẻ thư viện (Dictionary)",
            "description": "Nhập tên khóa để xem ngăn tủ tương ứng mở ngay ra giá trị của khóa đó!",
            "syncedCode": 'danh_ba = {"An": "0901-234", "Bình": "0912-567", "Lan": "0988-999"}\nprint(danh_ba.get("Lan"))',
            "customInput": {
                "label": "Thử tra tên trong danh bạ (An, Bình, Lan, Minh hoặc tên khác):",
                "placeholder": "Lan",
                "defaultValue": "Lan",
                "hint": "Thử nhập 'An' hoặc 'Nam' để xem .get() phản hồi ra sao."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-54-1",
                "type": "mcq",
                "prompt": "Để lưu danh bạ gồm Tên → Số điện thoại, cấu trúc nào phù hợp NHẤT?",
                "options": ["tuple", "set", "dict", "int"],
                "answerIndex": 2,
                "hints": ["Cần tra cứu giá trị theo tên khóa."],
                "explanation": "dict lưu trực tiếp cặp khóa (tên) → giá trị (số điện thoại)."
            },
            {
                "id": "ad-54-2",
                "type": "mcq",
                "prompt": "Để tạo một tập hợp (set) rỗng, viết thế nào?",
                "options": ["{}", "[]", "set()", "()"],
                "answerIndex": 2,
                "hints": ["{} là dict rỗng rồi!"],
                "explanation": "Phải dùng set() để tạo tập hợp rỗng."
            },
            {
                "id": "ad-54-3",
                "type": "predict",
                "prompt": "len(set([1, 2, 1, 3, 2])) bằng mấy?",
                "acceptedAnswers": ["3"],
                "placeholder": "Nhập số...",
                "hints": ["set bỏ hết phần tử lặp nên chỉ còn 1, 2, 3."],
                "explanation": "Có 3 giá trị khác nhau."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-54-1",
                "level": "luyen-tap",
                "title": "Đếm số lần xuất hiện của từng ký tự",
                "prompt": "Nhập một chuỗi s (không dấu cách). Dùng dict đếm số lần xuất hiện của mỗi ký tự, rồi in theo thứ tự bảng chữ cái của ký tự, mỗi dòng: <ky_tu> <so_lan>.",
                "starterCode": "s = input()\ndem = {}\n",
                "sampleInput": "banana",
                "tests": [
                    {"input": "banana", "expected": "a 3\nb 1\nn 2", "description": "Chuỗi banana"},
                    {"input": "zzz", "expected": "z 3", "description": "Biên: 1 ký tự lặp"},
                    {"input": "cab", "expected": "a 1\nb 1\nc 1", "description": "Sắp đúng thứ tự a, b, c"}
                ],
                "hints": [
                    "Đếm bằng dem[ch] = dem.get(ch, 0) + 1, sau đó duyệt sorted(dem.keys()).",
                    "for ch in s:\n    dem[ch] = dem.get(ch, 0) + 1\nfor k in sorted(dem):\n    print(k, dem[k])",
                    "sorted(dem) trả về danh sách các khóa đã sắp theo bảng chữ cái."
                ],
                "solutionCode": "s = input()\ndem = {}\nfor ch in s:\n    dem[ch] = dem.get(ch, 0) + 1\nfor k in sorted(dem):\n    print(k, dem[k])",
                "solutionExplanation": "Dùng dict đếm tần suất và sorted() để in kết quả gọn theo thứ tự."
            },
            {
                "id": "lt-54-2",
                "level": "luyen-tap",
                "title": "Đếm số giá trị khác nhau bằng set",
                "prompt": "Nhập 1 dòng các số nguyên cách nhau bởi dấu cách. Dùng set để in ra có bao nhiêu số khác nhau.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "5 2 5 8 2 1",
                "tests": [
                    {"input": "5 2 5 8 2 1", "expected": "4", "description": "4 số khác nhau: 1,2,5,8"},
                    {"input": "9 9 9 9", "expected": "1", "description": "Biên: tất cả giống nhau"},
                    {"input": "-1 0 1", "expected": "3", "description": "3 số khác nhau"}
                ],
                "hints": [
                    "Chuyển list a thành set(a) rồi lấy len().",
                    "print(len(set(a)))",
                    "Chỉ đúng 1 dòng nhờ sức mạnh của set!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nprint(len(set(a)))",
                "solutionExplanation": "set(a) loại bỏ mọi phần tử trùng, len() đếm số lượng còn lại."
            },
            {
                "id": "nc-54-1",
                "level": "nang-cao",
                "title": "Từ điển Anh – Việt mini (Thêm, Xóa, Tra)",
                "prompt": "Dòng 1 nhập số lệnh q. Tiếp theo q dòng, mỗi dòng là một lệnh:\n- ADD <anh> <viet>: thêm/cập nhật từ\n- DEL <anh>: xóa từ nếu có\n- FIND <anh>: in nghĩa tiếng Việt, nếu chưa có in 'KHONG THAY'",
                "starterCode": "q = int(input())\ntd = {}\n# Xử lý lần lượt q lệnh\n",
                "sampleInput": "4\nADD cat meo\nADD dog cho\nFIND cat\nDEL cat",
                "tests": [
                    {"input": "5\nADD cat meo\nFIND cat\nDEL cat\nFIND cat\nADD book sach", "expected": "meo\nKHONG THAY", "description": "Thêm, tra, xóa, tra lại"},
                    {"input": "3\nADD sun mat_troi\nADD sun ong_troi\nFIND sun", "expected": "ong_troi", "description": "Cập nhật nghĩa mới"},
                    {"input": "2\nDEL ghost\nFIND ghost", "expected": "KHONG THAY", "description": "Biên: xóa từ chưa có không bị lỗi"}
                ],
                "hints": [
                    "Tách mỗi dòng bằng parts = input().split().",
                    'if parts[0] == "ADD": td[parts[1]] = parts[2]\nelif parts[0] == "DEL": td.pop(parts[1], None)\nelif parts[0] == "FIND": print(td.get(parts[1], "KHONG THAY"))',
                    "td.pop(key, None) giúp xóa an toàn kể cả khi khóa không tồn tại!"
                ],
                "solutionCode": 'q = int(input())\ntd = {}\nfor _ in range(q):\n    parts = input().split()\n    cmd = parts[0]\n    if cmd == "ADD":\n        td[parts[1]] = parts[2]\n    elif cmd == "DEL":\n        td.pop(parts[1], None)\n    elif cmd == "FIND":\n        print(td.get(parts[1], "KHONG THAY"))',
                "solutionExplanation": "Dùng dict kết hợp .pop(k, None) và .get(k, default) để không bao giờ bị KeyError."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Tuple ()", "content": "Cố định, bất biến — dùng cho bộ giá trị không đổi."},
                {"title": "Set {}", "content": "Không trùng lặp, kiểm tra phần tử cực nhanh."},
                {"title": "Dict {k: v}", "content": "Lưu khóa–giá trị; dùng .get() để tra an toàn."}
            ],
            "selfCheck": [
                {"question": "Cấu trúc nào KHÔNG cho sửa phần tử bên trong?", "options": ["list", "dict", "tuple", "set"], "answerIndex": 2, "explanation": "tuple là bất biến."},
                {"question": "Tra khóa không tồn tại bằng d[k] gây lỗi gì?", "options": ["IndexError", "KeyError", "NameError", "ValueError"], "answerIndex": 1, "explanation": "Truy cập khóa thiếu gây KeyError (dùng d.get(k) sẽ không lỗi)."},
                {"question": "d = {'a': 1}; d['b'] = 2 thì len(d) bằng mấy?", "options": ["1", "2", "3", "Lỗi"], "answerIndex": 1, "explanation": "d có 2 cặp khóa–giá trị."},
                {"question": "Phép giao của hai tập hợp {1, 2, 3} & {2, 3, 4} là?", "options": ["{2, 3}", "{1, 4}", "{1, 2, 3, 4}", "{}"], "answerIndex": 0, "explanation": "Giao & lấy các phần tử chung."},
                {"question": "Kiểu của x = {} là gì?", "options": ["set", "dict", "list", "tuple"], "answerIndex": 1, "explanation": "{} là dictionary rỗng."}
            ]
        }
    }),

    # ==================== CHƯƠNG 6 ====================
    ("chuong-06/bai-01.json", {
        "id": "6.1",
        "chapterId": "chuong-06",
        "chapterTitle": "Chương 6. Hàm và thư viện",
        "order": 20,
        "kind": "lesson",
        "title": "Bài 6.1. Định nghĩa và gọi hàm",
        "subtitle": "Từ khóa def, tham số, đối số và sự khác nhau giữa return và print",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "So sánh hai hàm tính gấp đôi một số sau:",
            "code": "def f(x):\n    print(x * 2)\n\nkq = f(5)\nprint('kq =', kq)",
            "question": "Dòng cuối cùng sẽ in ra 'kq = ...' bằng gì?",
            "options": ["kq = 10", "kq = None", "kq = 5", "Báo lỗi"],
            "answerIndex": 1,
            "explanation": "Hàm f chỉ gọi print() chứ KHÔNG có lệnh return! Hàm không có return luôn trả về None. Muốn dùng kết quả để tính tiếp phải dùng return x * 2!"
        },
        "theory": [
            {
                "heading": "Hàm (Function) — Cỗ máy tái sử dụng",
                "paragraphs": [
                    "Hàm giúp đóng gói một công việc lặp lại nhiều lần thành một khối có tên gọi (định nghĩa bằng def). Nhờ hàm, chương trình gọn gàng, dễ đọc và dễ sửa lỗi.",
                    "Biến khai báo ở dòng def là tham số (parameter); giá trị thật truyền vào khi gọi hàm là đối số (argument). Lệnh return trả kết quả ra ngoài và kết thúc hàm ngay lập tức."
                ],
                "syntax": {
                    "title": "Định nghĩa và gọi hàm có return",
                    "code": "def dien_tich_tron(r):\n    return 3.14 * r * r\n\ns = dien_tich_tron(5)   # r là tham số, 5 là đối số\nprint(s)                # 78.5",
                    "caption": "return giao sản phẩm cho nơi gọi dùng tiếp; print chỉ hiển thị lên màn hình!"
                },
                "remember": [
                    "Định nghĩa hàm bằng def ten_ham(tham_so): (nhớ dấu : và thụt lề 4 dấu cách).",
                    "return trả giá trị về nơi gọi và thoát hàm ngay.",
                    "print chỉ in ra màn hình, không trả giá trị (hàm thiếu return trả về None)."
                ],
                "understand": [
                    "Ta có thể viết 1 hàm con la_nguyen_to(x) rồi gọi lại hàng trăm lần trong vòng lặp — đó là tư duy chia nhỏ bài toán!"
                ],
                "commonMistakes": [
                    {"wrong": "Dùng print trong hàm khi cần lấy giá trị cộng trừ tiếp", "right": "Dùng return trong hàm rồi print ở ngoài", "reason": "Giá trị trả về từ hàm không return là None nên cộng số sẽ lỗi TypeError."}
                ],
                "glossary": [
                    {"term": "Function", "vietnamese": "Hàm", "note": "Khối lệnh đặt tên có thể gọi lại nhiều lần."},
                    {"term": "Parameter / Argument", "vietnamese": "Tham số / Đối số", "note": "Tên nhận đầu vào khi định nghĩa / Giá trị truyền khi gọi."},
                    {"term": "return", "vietnamese": "Trả về", "note": "Đưa kết quả hàm ra ngoài."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-61-1",
                "title": "Hàm tính diện tích hình tròn",
                "description": "Gọi cùng một hàm cho nhiều bán kính khác nhau.",
                "code": "def dien_tich(r):\n    return 3.14 * r * r\n\nprint(dien_tich(2))\nprint(dien_tich(5))",
                "lineExplanations": [
                    {"line": 1, "text": "Định nghĩa hàm nhận tham số r."},
                    {"line": 2, "text": "Trả về diện tích 3.14 * r * r."},
                    {"line": 4, "text": "Gọi hàm với r = 2 → 12.56."}
                ]
            },
            {
                "id": "ex-61-2",
                "title": "Hàm kiểm tra số nguyên tố",
                "description": "Hàm trả về True hoặc False để tái sử dụng dễ dàng.",
                "code": "def la_nt(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n ** 0.5) + 1):\n        if n % i == 0:\n            return False\n    return True\n\nprint(la_nt(13), la_nt(15))",
                "lineExplanations": [
                    {"line": 3, "text": "Gặp return False là dừng hàm ngay!"},
                    {"line": 4, "text": "Chỉ cần kiểm tra đến căn bậc hai của n."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "function",
            "title": "Cỗ máy hàm nhận nguyên liệu và trả sản phẩm",
            "description": "Đưa bán kính r vào phễu, cỗ máy tính 3.14 * r * r và trả kết quả qua lệnh return.",
            "syncedCode": "def dien_tich(r):\n    kq = 3.14 * r * r\n    return kq\ns = dien_tich(5)",
            "customInput": {
                "label": "Thử nhập bán kính r khác (1–20):",
                "placeholder": "5",
                "defaultValue": "5",
                "hint": "Ví dụ: 3 hoặc 10."
            },
            "params": {"r": 5}
        },
        "applyExercises": [
            {
                "id": "ad-61-1",
                "type": "predict",
                "prompt": "Đoạn code dưới đây in ra số nào?",
                "code": "def cong(a, b):\n    return a + b\nprint(cong(3, 4) * 2)",
                "acceptedAnswers": ["14"],
                "placeholder": "Nhập kết quả...",
                "hints": ["cong(3, 4) trả về 7, sau đó nhân 2."],
                "explanation": "7 * 2 = 14."
            },
            {
                "id": "ad-61-2",
                "type": "mcq",
                "prompt": "Từ khóa nào dùng để định nghĩa hàm trong Python?",
                "options": ["func", "function", "def", "define"],
                "answerIndex": 2,
                "hints": ["Gồm 3 chữ cái viết tắt của define."],
                "explanation": "Python dùng def để định nghĩa hàm."
            },
            {
                "id": "ad-61-3",
                "type": "mcq",
                "prompt": "Khi gặp lệnh return bên trong hàm, điều gì xảy ra?",
                "options": ["Hàm chạy tiếp các dòng dưới return", "Hàm trả kết quả và dừng ngay lập tức", "Chương trình bị lỗi", "Hàm lặp lại từ đầu"],
                "answerIndex": 1,
                "hints": ["return là lối ra của hàm."],
                "explanation": "Các dòng sau return trong cùng nhánh sẽ không chạy nữa."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-61-1",
                "level": "luyen-tap",
                "title": "Viết hàm kiểm tra số chẵn",
                "prompt": "Viết hàm la_chan(n) trả về True nếu n chẵn, False nếu n lẻ. Sau đó nhập 1 dòng các số nguyên và dùng hàm vừa viết để đếm có bao nhiêu số chẵn.",
                "starterCode": "def la_chan(n):\n    # Trả về True/False\n    pass\n\na = list(map(int, input().split()))\n",
                "sampleInput": "1 2 3 4 6",
                "tests": [
                    {"input": "1 2 3 4 6", "expected": "3", "description": "3 số chẵn"},
                    {"input": "1 3 5", "expected": "0", "description": "Biên: không có số chẵn"},
                    {"input": "0 -2 4", "expected": "3", "description": "Số 0 và số âm chẵn"}
                ],
                "hints": [
                    "def la_chan(n): return n % 2 == 0.",
                    "dem = 0\nfor x in a:\n    if la_chan(x): dem += 1\nprint(dem)",
                    "Tách logic kiểm tra vào hàm giúp code chính rất dễ đọc."
                ],
                "solutionCode": "def la_chan(n):\n    return n % 2 == 0\n\na = list(map(int, input().split()))\ndem = 0\nfor x in a:\n    if la_chan(x):\n        dem += 1\nprint(dem)",
                "solutionExplanation": "Hàm la_chan trả về bool để dùng trực tiếp trong lệnh if."
            },
            {
                "id": "lt-61-2",
                "level": "luyen-tap",
                "title": "Hàm tính tổng các chữ số",
                "prompt": "Viết hàm tong_chu_so(n) trả về tổng các chữ số của số nguyên không âm n. Nhập 2 số a và b (2 dòng), in ra tổng chữ số của a cộng với tổng chữ số của b.",
                "starterCode": "def tong_chu_so(n):\n    pass\n\na = int(input())\nb = int(input())\nprint(tong_chu_so(a) + tong_chu_so(b))\n",
                "sampleInput": "123\n45",
                "tests": [
                    {"input": "123\n45", "expected": "15", "description": "(1+2+3) + (4+5) = 15"},
                    {"input": "0\n0", "expected": "0", "description": "Biên: 0 và 0"},
                    {"input": "99\n10", "expected": "19", "description": "18 + 1 = 19"}
                ],
                "hints": [
                    "Trong hàm dùng vòng while n > 0: s += n % 10; n //= 10 rồi return s.",
                    "def tong_chu_so(n):\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    return s",
                    "Nhờ hàm, ta gọi lại logic cho cả a và b mà không phải chép code 2 lần!"
                ],
                "solutionCode": "def tong_chu_so(n):\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    return s\n\na = int(input())\nb = int(input())\nprint(tong_chu_so(a) + tong_chu_so(b))",
                "solutionExplanation": "Đóng gói thuật toán tách chữ số vào hàm giúp tái sử dụng ngay."
            },
            {
                "id": "nc-61-1",
                "level": "nang-cao",
                "title": "In tất cả số nguyên tố đến n bằng hàm",
                "prompt": "Viết hàm la_nguyen_to(k). Nhập số nguyên n (n >= 1), dùng hàm đó để in tất cả các số nguyên tố <= n trên 1 dòng cách nhau bởi dấu cách (nếu không có, in KHONG).",
                "starterCode": "def la_nguyen_to(k):\n    pass\n\nn = int(input())\n",
                "sampleInput": "15",
                "tests": [
                    {"input": "15", "expected": "2 3 5 7 11 13", "description": "Các số nguyên tố <= 15"},
                    {"input": "1", "expected": "KHONG", "description": "Biên: n = 1 không có số nguyên tố"},
                    {"input": "2", "expected": "2", "description": "Biên: n = 2"}
                ],
                "hints": [
                    "Trong la_nguyen_to(k): nếu k < 2 return False; duyệt i từ 2 đến int(k**0.5) kiểm tra k % i == 0.",
                    'kq = [i for i in range(2, n + 1) if la_nguyen_to(i)]\nprint(*kq) if kq else print("KHONG")',
                    "Kiểm tra đến căn bậc hai của k giúp chạy rất nhanh."
                ],
                "solutionCode": 'def la_nguyen_to(k):\n    if k < 2:\n        return False\n    for i in range(2, int(k ** 0.5) + 1):\n        if k % i == 0:\n            return False\n    return True\n\nn = int(input())\nkq = [i for i in range(2, n + 1) if la_nguyen_to(i)]\nif kq:\n    print(*kq)\nelse:\n    print("KHONG")',
                "solutionExplanation": "Tách riêng hàm kiểm tra số nguyên tố giúp vòng lặp chính siêu rõ ràng."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Định nghĩa", "content": "def ten(tham_so): ... return ket_qua."},
                {"title": "return vs print", "content": "return trả giá trị dùng tiếp; print chỉ hiển thị."},
                {"title": "Lợi ích", "content": "Chia nhỏ bài toán, tái sử dụng, dễ sửa lỗi."}
            ],
            "selfCheck": [
                {"question": "Hàm không có lệnh return sẽ trả về gì?", "options": ["0", '""', "None", "False"], "answerIndex": 2, "explanation": "Mặc định Python trả về None."},
                {"question": "Trong def f(x): ... và lời gọi f(7), số 7 gọi là gì?", "options": ["Tham số", "Đối số", "Từ khóa", "Vòng lặp"], "answerIndex": 1, "explanation": "7 là đối số (argument), x là tham số (parameter)."},
                {"question": "Một hàm có thể trả về nhiều giá trị không (ví dụ return a, b)?", "options": ["Có, dưới dạng tuple", "Không", "Chỉ tối đa 1 số", "Báo lỗi"], "answerIndex": 0, "explanation": "Python cho phép return a, b và giải nén x, y = f()."},
                {"question": "Có thể gọi một hàm bên trong một hàm khác không?", "options": ["Có", "Không", "Chỉ gọi 1 lần", "Báo lỗi"], "answerIndex": 0, "explanation": "Các hàm gọi lẫn nhau hoàn toàn bình thường."},
                {"question": "Tên hàm tuân theo quy tắc giống cái gì?", "options": ["Giống quy tắc đặt tên biến", "Phải bắt đầu bằng số", "Phải viết hoa hết", "Không có quy tắc"], "answerIndex": 0, "explanation": "Tên hàm tuân theo đúng quy tắc đặt tên biến."}
            ]
        }
    }),

    ("chuong-06/bai-02.json", {
        "id": "6.2",
        "chapterId": "chuong-06",
        "chapterTitle": "Chương 6. Hàm và thư viện",
        "order": 21,
        "kind": "lesson",
        "title": "Bài 6.2. Phạm vi biến và giá trị mặc định",
        "subtitle": "Biến cục bộ (local), biến toàn cục (global) và tham số mặc định",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Quan sát hai căn phòng chứa biến x sau đây:",
            "code": "x = 10\ndef doi():\n    x = 25\n    print('Trong:', x)\ndoi()\nprint('Ngoai:', x)",
            "question": "Dòng 'Ngoai:' sẽ in ra số nào?",
            "options": ["25", "10", "35", "Báo lỗi"],
            "answerIndex": 1,
            "explanation": "Biến x = 25 bên trong hàm là biến CỤC BỘ (local) chỉ sống trong phòng riêng của hàm. Biến x = 10 ở ngoài (toàn cục) KHÔNG hề bị đổi!"
        },
        "theory": [
            {
                "heading": "Phạm vi biến và tham số mặc định",
                "paragraphs": [
                    "Biến tạo bên trong hàm là biến cục bộ (local): chỉ tồn tại khi hàm đang chạy, ra khỏi hàm là biến mất. Biến tạo ở ngoài cùng là biến toàn cục (global).",
                    "Tránh lạm dụng từ khóa global! Cách viết chuyên nghiệp là truyền dữ liệu qua tham số và trả kết quả bằng return.",
                    "Tham số mặc định (default parameter) cho phép người gọi bỏ qua đối số nếu muốn dùng giá trị sẵn có: def chao(ten, loi=\"Chào\"):."
                ],
                "syntax": {
                    "title": "Tham số mặc định",
                    "code": 'def chao(ten, loi="Chao"):\n    return f"{loi}, {ten}!"\n\nprint(chao("An"))            # Chao, An!\nprint(chao("An", "Hi"))      # Hi, An!',
                    "caption": "Tham số có giá trị mặc định phải đặt SAU các tham số bắt buộc."
                },
                "remember": [
                    "Biến cục bộ chỉ dùng được bên trong hàm tạo ra nó.",
                    "Ưu tiên truyền tham số và return, hạn chế sửa biến global.",
                    "Tham số mặc định đứng sau tham số không có mặc định."
                ],
                "understand": [
                    "Nhờ hạn chế dùng global, mỗi hàm trở nên độc lập, dễ kiểm thử và không gây lỗi bất ngờ cho phần khác của chương trình."
                ],
                "commonMistakes": [
                    {"wrong": 'def chao(loi="Chao", ten):', "right": 'def chao(ten, loi="Chao"):', "reason": "Tham số mặc định không được đứng trước tham số bắt buộc (SyntaxError)."}
                ],
                "glossary": [
                    {"term": "Local variable", "vietnamese": "Biến cục bộ", "note": "Biến khai báo trong hàm."},
                    {"term": "Global variable", "vietnamese": "Biến toàn cục", "note": "Biến khai báo ở phạm vi ngoài cùng."},
                    {"term": "Default parameter", "vietnamese": "Tham số mặc định", "note": "Tham số được gán sẵn giá trị nếu người gọi không truyền."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-62-1",
                "title": "Hàm chào có lời chào mặc định",
                "description": "Gọi 1 đối số hoặc 2 đối số đều chạy đẹp.",
                "code": 'def chao(ten, loi="Chao"):\n    print(f"{loi} {ten}!")\n\nchao("Minh")\nchao("Minh", "Xin chao")',
                "lineExplanations": [
                    {"line": 4, "text": 'Không truyền loi nên dùng mặc định "Chao".'},
                    {"line": 5, "text": 'Truyền "Xin chao" sẽ thay thế giá trị mặc định.'}
                ]
            },
            {
                "id": "ex-62-2",
                "title": "Hàm tính lũy thừa với số mũ mặc định là 2",
                "description": "Tính bình phương nhanh khi không truyền số mũ.",
                "code": "def luy_thua(x, mu=2):\n    return x ** mu\n\nprint(luy_thua(5))\nprint(luy_thua(2, 4))",
                "lineExplanations": [
                    {"line": 4, "text": "Mặc định mu = 2 → 5^2 = 25."},
                    {"line": 5, "text": "Truyền mu = 4 → 2^4 = 16."}
                ]
            }
        ],
        "scene": {
            "type": "variableBoxes",
            "variant": "scope",
            "title": "Hai căn phòng kính chứa biến (Global & Local)",
            "description": "Quan sát biến x cục bộ chỉ tồn tại bên trong phòng hàm và không làm thay đổi x toàn cục.",
            "syncedCode": "x = 10\ndef doi_so():\n    x = 15\n    print(x)\ndoi_so()\nprint(x)",
            "customInput": {
                "label": "Thử nhập giá trị x ban đầu:",
                "placeholder": "10",
                "defaultValue": "10",
                "hint": "Xem phòng Local tạo bản x mới rồi biến mất khi hàm kết thúc."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-62-1",
                "type": "mcq",
                "prompt": "Sau khi chạy hàm def f(): y = 5, lệnh print(y) ở ngoài hàm sẽ ra gì?",
                "options": ["5", "0", "None", "Báo lỗi NameError vì y là biến cục bộ"],
                "answerIndex": 3,
                "hints": ["Biến y chỉ sống bên trong hàm f()."],
                "explanation": "Ra khỏi hàm f(), biến cục bộ y không còn tồn tại nữa."
            },
            {
                "id": "ad-62-2",
                "type": "mcq",
                "prompt": "Dòng định nghĩa hàm nào ĐÚNG cú pháp?",
                "options": ["def f(a=1, b):", "def f(a, b=1):", "def f(a=1, b, c=2):", "def f(=1):"],
                "answerIndex": 1,
                "hints": ["Tham số mặc định phải đặt ở phía sau."],
                "explanation": "def f(a, b=1): đặt tham số mặc định ở cuối."
            },
            {
                "id": "ad-62-3",
                "type": "predict",
                "prompt": "Kết quả của f(3) với def f(x, k=10): return x + k là gì?",
                "acceptedAnswers": ["13"],
                "placeholder": "Nhập số...",
                "hints": ["k dùng giá trị mặc định là 10."],
                "explanation": "3 + 10 = 13."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-62-1",
                "level": "luyen-tap",
                "title": "Máy tính bỏ túi chia thành hàm",
                "prompt": "Viết các hàm cong(a, b), tru(a, b), nhan(a, b), chia(a, b). Nhập dòng 1 là phép toán (+, -, *, /), dòng 2 là số nguyên a, dòng 3 là số nguyên b. In kết quả (phép / in làm tròn 2 chữ số, nếu b == 0 in 'LOI CHIA 0').",
                "starterCode": "def cong(a, b): return a + b\ndef tru(a, b): return a - b\ndef nhan(a, b): return a * b\ndef chia(a, b):\n    # Kiểm tra b == 0\n    pass\n\nop = input().strip()\na = int(input())\nb = int(input())\n",
                "sampleInput": "+\n7\n5",
                "tests": [
                    {"input": "+\n7\n5", "expected": "12", "description": "Phép cộng"},
                    {"input": "/\n7\n2", "expected": "3.50", "description": "Phép chia làm tròn 2 chữ số"},
                    {"input": "/\n5\n0", "expected": "LOI CHIA 0", "description": "Biên: chia cho 0"}
                ],
                "hints": [
                    "Trong hàm chia(a, b): nếu b == 0 trả về 'LOI CHIA 0', ngược lại trả về f'{a / b:.2f}'.",
                    'if op == "+": print(cong(a, b))\nelif op == "-": print(tru(a, b))\nelif op == "*": print(nhan(a, b))\nelif op == "/": print(chia(a, b))',
                    "Chia mỗi phép toán thành 1 hàm gọn gàng, không dùng biến global."
                ],
                "solutionCode": 'def cong(a, b):\n    return a + b\n\ndef tru(a, b):\n    return a - b\n\ndef nhan(a, b):\n    return a * b\n\ndef chia(a, b):\n    if b == 0:\n        return "LOI CHIA 0"\n    return f"{a / b:.2f}"\n\nop = input().strip()\na = int(input())\nb = int(input())\nif op == "+":\n    print(cong(a, b))\nelif op == "-":\n    print(tru(a, b))\nelif op == "*":\n    print(nhan(a, b))\nelif op == "/":\n    print(chia(a, b))',
                "solutionExplanation": "Mỗi phép tính là một hàm riêng biệt chỉ nhận tham số và return kết quả."
            },
            {
                "id": "lt-62-2",
                "level": "luyen-tap",
                "title": "Hàm tính giá sau giảm giá mặc định 10%",
                "prompt": "Viết hàm tinh_gia(gia, giam=10) trả về giá nguyên sau khi giảm giam%. Nhập giá gốc (số nguyên) trên dòng 1. In dòng 1 là giá giảm mặc định 10% (chia nguyên // 100), dòng 2 là giá giảm 25%.",
                "starterCode": "def tinh_gia(gia, giam=10):\n    return gia * (100 - giam) // 100\n\ngia = int(input())\n",
                "sampleInput": "100000",
                "tests": [
                    {"input": "100000", "expected": "90000\n75000", "description": "100000 giảm 10% và 25%"},
                    {"input": "200", "expected": "180\n150", "description": "200 giảm 10% và 25%"},
                    {"input": "0", "expected": "0\n0", "description": "Biên: giá 0"}
                ],
                "hints": [
                    "Gọi tinh_gia(gia) cho mặc định 10% và tinh_gia(gia, 25) cho 25%.",
                    "print(tinh_gia(gia))\nprint(tinh_gia(gia, 25))",
                    "Một hàm dùng cho cả trường hợp mặc định và tùy chỉnh."
                ],
                "solutionCode": "def tinh_gia(gia, giam=10):\n    return gia * (100 - giam) // 100\n\ngia = int(input())\nprint(tinh_gia(gia))\nprint(tinh_gia(gia, 25))",
                "solutionExplanation": "Tham số mặc định giam=10 giúp gọi ngắn gọn khi cần mức giảm phổ biến."
            },
            {
                "id": "nc-62-1",
                "level": "nang-cao",
                "title": "Sửa chương trình lạm dụng global",
                "prompt": "Thay vì sửa biến toàn cục điểm số, hãy viết hàm cap_nhat_diem(diem, thay_doi, thuong=0) trả về điểm mới (không nhỏ hơn 0). Nhập điểm đầu d, số thay đổi t, điểm thưởng th (3 dòng) và in điểm mới.",
                "starterCode": "def cap_nhat_diem(diem, thay_doi, thuong=0):\n    # Trả về điểm mới (tối thiểu 0) mà không dùng global\n    pass\n\nd = int(input())\nt = int(input())\nth = int(input())\nprint(cap_nhat_diem(d, t, th))\n",
                "sampleInput": "50\n-20\n5",
                "tests": [
                    {"input": "50\n-20\n5", "expected": "35", "description": "50 - 20 + 5 = 35"},
                    {"input": "10\n-50\n0", "expected": "0", "description": "Biên: không nhỏ hơn 0"},
                    {"input": "0\n15\n10", "expected": "25", "description": "Tăng từ 0"}
                ],
                "hints": [
                    "Tính moi = diem + thay_doi + thuong; nếu moi < 0 thì trả về 0.",
                    "moi = diem + thay_doi + thuong\nreturn moi if moi > 0 else 0",
                    "Hàm thuần túy (pure function) không đụng global luôn dễ kiểm tra và ít lỗi!"
                ],
                "solutionCode": "def cap_nhat_diem(diem, thay_doi, thuong=0):\n    moi = diem + thay_doi + thuong\n    if moi < 0:\n        return 0\n    return moi\n\nd = int(input())\nt = int(input())\nth = int(input())\nprint(cap_nhat_diem(d, t, th))",
                "solutionExplanation": "Truyền tham số và return kết quả thay cho việc thay đổi biến global."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Biến cục bộ", "content": "Chỉ tồn tại bên trong hàm tạo ra nó."},
                {"title": "Hạn chế global", "content": "Truyền qua tham số và trả về bằng return sẽ sạch hơn."},
                {"title": "Tham số mặc định", "content": "def f(a, b=1): đặt sau các tham số bắt buộc."}
            ],
            "selfCheck": [
                {"question": "Biến khai báo bên trong hàm gọi là gì?", "options": ["Biến toàn cục", "Biến cục bộ", "Hằng số", "Thư viện"], "answerIndex": 1, "explanation": "Biến tạo trong hàm là biến cục bộ (local)."},
                {"question": "Vì sao không nên lạm dụng biến global?", "options": ["Khó theo dõi ai đang sửa giá trị biến và dễ phát sinh lỗi ngầm", "Python không hỗ trợ global", "Làm code ngắn hơn", "Không có lý do"], "answerIndex": 0, "explanation": "Biến global bị sửa ở nhiều nơi gây khó gỡ lỗi."},
                {"question": "Với def f(x, y=2): return x * y, lời gọi f(4) trả về?", "options": ["4", "6", "8", "Lỗi"], "answerIndex": 2, "explanation": "y mặc định là 2 → 4 * 2 = 8."},
                {"question": "Lời gọi f(4, 5) với hàm trên trả về?", "options": ["8", "20", "9", "Lỗi"], "answerIndex": 1, "explanation": "Đối số 5 thay thế mặc định 2 → 4 * 5 = 20."},
                {"question": "Hàm có thể ĐỌC giá trị biến toàn cục không?", "options": ["Có, nhưng muốn gán mới cùng tên thì Python tạo biến cục bộ mới", "Không bao giờ", "Chỉ đọc được chuỗi", "Báo lỗi ngay"], "answerIndex": 0, "explanation": "Đọc global được, nhưng gán x = ... trong hàm sẽ tạo biến local x."}
            ]
        }
    }),

    ("chuong-06/bai-03.json", {
        "id": "6.3",
        "chapterId": "chuong-06",
        "chapterTitle": "Chương 6. Hàm và thư viện",
        "order": 22,
        "kind": "lesson",
        "title": "Bài 6.3. Thư viện chuẩn Python",
        "subtitle": "Lệnh import và bộ 3 thư viện cực hữu ích: math, random, time",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Bạn muốn mô phỏng tung một viên xúc xắc 6 mặt (ra số từ 1 đến 6).",
            "code": "import random\nprint(random.randint(1, 6))",
            "question": "random.randint(1, 6) có thể trả về số 6 không?",
            "options": [
                "Không, giống range nên chỉ ra 1 đến 5",
                "Có! randint(a, b) lấy cả hai đầu mút a và b (1 đến 6)",
                "Chỉ ra số thực 1.0 đến 6.0",
                "Luôn ra số 3"
            ],
            "answerIndex": 1,
            "explanation": "Điểm rất cần nhớ: khác với range(1, 6), random.randint(1, 6) LẤY CẢ 1 VÀ 6!"
        },
        "theory": [
            {
                "heading": "Nạp thư viện với import",
                "paragraphs": [
                    "Python có sẵn 'kho đồ nghề' gọi là thư viện chuẩn (standard library). Chỉ cần gọi import ten_thu_vien là dùng được ngay hàng chục hàm viết sẵn rất tối ưu.",
                    "Ba thư viện hay dùng nhất ở THCS: math (sqrt, gcd, pi, floor, ceil), random (randint, choice, shuffle, seed) và time (time để đo tốc độ chạy chương trình)."
                ],
                "syntax": {
                    "title": "Sử dụng math, random và time",
                    "code": 'import math, random, time\nprint(math.sqrt(25))         # 5.0\nprint(math.gcd(48, 18))      # 6\nprint(random.randint(1, 6))  # 1..6\nprint(random.choice(["Keo", "Bua", "Bao"]))',
                    "caption": "Có thể viết: from math import sqrt, gcd để gọi ngắn gọn không cần math."
                },
                "remember": [
                    "math.sqrt(x): căn bậc hai; math.gcd(a, b): ƯCLN; math.pi: số π.",
                    "random.randint(a, b): số nguyên ngẫu nhiên từ a đến b (GỒM cả b!).",
                    "random.choice(ds): chọn ngẫu nhiên 1 phần tử trong danh sách."
                ],
                "understand": [
                    "random.seed(so) cố định bộ sinh ngẫu nhiên để chạy lại vẫn ra đúng kết quả giống hệt nhau — rất hữu ích khi kiểm thử!"
                ],
                "commonMistakes": [
                    {"wrong": "print(sqrt(16)) # chưa import", "right": "import math\nprint(math.sqrt(16))", "reason": "Phải import math trước khi dùng math.sqrt."}
                ],
                "glossary": [
                    {"term": "Module / Library", "vietnamese": "Thư viện / Mô-đun", "note": "Tập hợp các hàm và hằng số viết sẵn."},
                    {"term": "import", "vietnamese": "Nạp thư viện", "note": "Đưa thư viện vào chương trình để sử dụng."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-63-1",
                "title": "Gieo xúc xắc 100 lần và thống kê",
                "description": "Dùng random.seed(1) để kết quả ổn định khi học, đếm số lần ra từng mặt 1..6.",
                "code": "import random\nrandom.seed(1)\ndem = [0] * 7\nfor _ in range(100):\n    mat = random.randint(1, 6)\n    dem[mat] += 1\nfor m in range(1, 7):\n    print(f'Mat {m}: {dem[m]} lan')",
                "lineExplanations": [
                    {"line": 3, "text": "Tạo mảng đếm 7 phần tử (chỉ số 1..6 tương ứng 6 mặt)."},
                    {"line": 5, "text": "Gieo 1 lần lấy số ngẫu nhiên 1..6."}
                ]
            },
            {
                "id": "ex-63-2",
                "title": "Tính cạnh huyền tam giác vuông với math",
                "description": "Áp dụng định lý Pythagoras bằng math.sqrt.",
                "code": "import math\na, b = 3, 4\nc = math.sqrt(a * a + b * b)\nprint(c)",
                "lineExplanations": [
                    {"line": 3, "text": "sqrt(9 + 16) = 5.0."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "dice",
            "title": "Xúc xắc 3D lăn với random.randint(1, 6)",
            "description": "Quan sát viên xúc xắc lăn qua từng lượt và cập nhật thống kê.",
            "syncedCode": "import random\nfor i in range(5):\n    mat = random.randint(1, 6)\n    print(mat)",
            "customInput": {
                "label": "Thử số lượt gieo xúc xắc (1–8):",
                "placeholder": "5",
                "defaultValue": "5",
                "hint": "Xem kết quả từng lượt gieo."
            },
            "params": {"rolls": 5}
        },
        "applyExercises": [
            {
                "id": "ad-63-1",
                "type": "mcq",
                "prompt": "Để tính căn bậc hai của 81, hàm nào trong thư viện math là đúng?",
                "options": ["math.root(81)", "math.sqrt(81)", "math.pow2(81)", "math.abs(81)"],
                "answerIndex": 1,
                "hints": ["sqrt là viết tắt của square root."],
                "explanation": "math.sqrt(81) trả về 9.0."
            },
            {
                "id": "ad-63-2",
                "type": "mcq",
                "prompt": "Hàm random.randint(1, 10) có thể sinh ra số 10 không?",
                "options": ["Có", "Không", "Chỉ sinh số chẵn", "Báo lỗi"],
                "answerIndex": 0,
                "hints": ["Khác range, randint bao gồm cả hai đầu mút!"],
                "explanation": "randint(1, 10) trả về số nguyên từ 1 đến 10 (gồm cả 1 và 10)."
            },
            {
                "id": "ad-63-3",
                "type": "fill",
                "prompt": "Điền tên hàm thư viện math để tìm ƯCLN của a và b: math.____(a, b)",
                "acceptedAnswers": ["gcd"],
                "placeholder": "3 chữ cái...",
                "hints": ["Viết tắt của Greatest Common Divisor."],
                "explanation": "math.gcd(a, b) tính ước chung lớn nhất cực nhanh."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-63-1",
                "level": "luyen-tap",
                "title": "Tính cạnh huyền bằng thư viện math",
                "prompt": "Nhập hai cạnh góc vuông a, b (số thực, 2 dòng). Dùng math.sqrt tính và in cạnh huyền làm tròn 2 chữ số thập phân.",
                "starterCode": "import math\na = float(input())\nb = float(input())\n",
                "sampleInput": "3\n4",
                "tests": [
                    {"input": "3\n4", "expected": "5.00", "description": "Tam giác 3-4-5"},
                    {"input": "5\n12", "expected": "13.00", "description": "Tam giác 5-12-13"},
                    {"input": "1\n1", "expected": "1.41", "description": "Biên: căn 2 ≈ 1.41"}
                ],
                "hints": [
                    "c = math.sqrt(a * a + b * b).",
                    'print(f"{math.sqrt(a * a + b * b):.2f}")',
                    "Dùng :.2f để làm tròn 2 chữ số."
                ],
                "solutionCode": 'import math\na = float(input())\nb = float(input())\nc = math.sqrt(a * a + b * b)\nprint(f"{c:.2f}")',
                "solutionExplanation": "Áp dụng định lý Pythagoras với math.sqrt."
            },
            {
                "id": "lt-63-2",
                "level": "luyen-tap",
                "title": "Gieo xúc xắc có seed và đếm mặt 6",
                "prompt": "Nhập số nguyên s (seed) và số lượt gieo n (2 dòng). Gọi random.seed(s), sau đó gieo xúc xắc random.randint(1, 6) đúng n lần. In ra số lần xuất hiện mặt 6.",
                "starterCode": "import random\ns = int(input())\nn = int(input())\nrandom.seed(s)\n",
                "sampleInput": "42\n20",
                "tests": [
                    {"input": "42\n20", "expected": "5", "description": "seed=42, 20 lần gieo"},
                    {"input": "1\n10", "expected": "1", "description": "seed=1, 10 lần gieo"},
                    {"input": "7\n0", "expected": "0", "description": "Biên: 0 lần gieo"}
                ],
                "hints": [
                    "Gọi random.seed(s), lặp n lần gọi random.randint(1, 6), nếu == 6 thì tăng dem.",
                    "dem = 0\nfor _ in range(n):\n    if random.randint(1, 6) == 6:\n        dem += 1\nprint(dem)",
                    "seed cố định giúp kết quả ngẫu nhiên tái lập chính xác để chấm test!"
                ],
                "solutionCode": "import random\ns = int(input())\nn = int(input())\nrandom.seed(s)\ndem = 0\nfor _ in range(n):\n    if random.randint(1, 6) == 6:\n        dem += 1\nprint(dem)",
                "solutionExplanation": "Kết hợp random.seed và random.randint để mô phỏng và thống kê."
            },
            {
                "id": "nc-63-1",
                "level": "nang-cao",
                "title": "Trọng tài Kéo – Búa – Bao nhiều ván",
                "prompt": "Dòng 1 nhập số ván n. Tiếp theo n dòng, mỗi dòng gồm 2 lựa chọn của Người 1 và Người 2 (K=Kéo, B=Búa, G=Bao/Giấy). Biết K thắng G, G thắng B, B thắng K. In ra tỉ số: <thang_1> <thang_2> <hoa>.",
                "starterCode": "n = int(input())\nt1 = t2 = hoa = 0\n",
                "sampleInput": "3\nK G\nB K\nG G",
                "tests": [
                    {"input": "3\nK G\nB K\nG G", "expected": "2 0 1", "description": "Người 1 thắng 2, hòa 1"},
                    {"input": "3\nG K\nK B\nB G", "expected": "0 3 0", "description": "Người 2 thắng cả 3"},
                    {"input": "1\nB B", "expected": "0 0 1", "description": "Biên: 1 ván hòa"}
                ],
                "hints": [
                    "Nếu a == b thì hòa; nếu (a, b) in [('K','G'), ('G','B'), ('B','K')] thì Người 1 thắng, ngược lại Người 2 thắng!",
                    'for _ in range(n):\n    a, b = input().split()\n    if a == b: hoa += 1\n    elif (a, b) in [("K", "G"), ("G", "B"), ("B", "K")]: t1 += 1\n    else: t2 += 1',
                    "Dùng danh sách cặp tuple thắng làm code cực ngắn và không nhầm!"
                ],
                "solutionCode": 'n = int(input())\nt1 = t2 = hoa = 0\nfor _ in range(n):\n    a, b = input().split()\n    if a == b:\n        hoa += 1\n    elif (a, b) in [("K", "G"), ("G", "B"), ("B", "K")]:\n        t1 += 1\n    else:\n        t2 += 1\nprint(t1, t2, hoa)',
                "solutionExplanation": "Kiểm tra cặp tuple thắng giúp xử lý luật Kéo–Búa–Bao rất sạch."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "math", "content": "sqrt, gcd, pi, ceil, floor cho bài toán Toán học."},
                {"title": "random", "content": "randint(a, b) lấy cả hai đầu; choice(ds) chọn ngẫu nhiên."},
                {"title": "time", "content": "time.time() đo thời gian thực thi của thuật toán."}
            ],
            "selfCheck": [
                {"question": "Lệnh nào nạp thư viện math?", "options": ["include math", "import math", "use math", "load math"], "answerIndex": 1, "explanation": "Python dùng từ khóa import."},
                {"question": "math.gcd(12, 18) bằng mấy?", "options": ["2", "3", "6", "36"], "answerIndex": 2, "explanation": "ƯCLN của 12 và 18 là 6."},
                {"question": "random.choice(['A', 'B', 'C']) làm gì?", "options": ["Trả về tất cả", "Chọn ngẫu nhiên 1 phần tử trong danh sách", "Sắp xếp danh sách", "Xóa 1 phần tử"], "answerIndex": 1, "explanation": "choice() chọn ngẫu nhiên một phần tử."},
                {"question": "random.randint(5, 5) luôn trả về số nào?", "options": ["5", "0", "Lỗi", "Ngẫu nhiên"], "answerIndex": 0, "explanation": "Vì lấy cả đầu và cuối nên chỉ có duy nhất số 5."},
                {"question": "math.ceil(3.2) trả về mấy?", "options": ["3", "4", "3.2", "3.0"], "answerIndex": 1, "explanation": "ceil (trần) làm tròn lên số nguyên gần nhất là 4."}
            ]
        }
    }),

    ("chuong-06/bai-04.json", {
        "id": "6.4",
        "chapterId": "chuong-06",
        "chapterTitle": "Chương 6. Hàm và thư viện",
        "order": 23,
        "kind": "lesson",
        "title": "Bài 6.4. Vẽ hình với turtle",
        "subtitle": "Điều khiển rùa forward, left, right, góc ngoài đa giác đều và vẽ ngay trên trình duyệt",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Chú rùa cầm bút vẽ một hình vuông: lặp 4 lần bước 'đi thẳng 80 rồi rẽ trái một góc'.",
            "code": "import turtle\nfor _ in range(4):\n    turtle.forward(80)\n    turtle.left(90)",
            "question": "Nếu muốn rùa vẽ hình TAM GIÁC ĐỀU (3 cạnh), cần lặp 3 lần và rẽ trái bao nhiêu độ?",
            "options": ["60 độ", "90 độ", "120 độ", "180 độ"],
            "answerIndex": 2,
            "explanation": "Cẩn thận nhé! Rùa rẽ theo GÓC NGOÀI của đa giác! Để đi hết 1 vòng khép kín 360° qua 3 góc, mỗi lần rùa phải rẽ 360 / 3 = 120 độ!"
        },
        "theory": [
            {
                "heading": "Lập trình đồ họa Rùa (Turtle Graphics)",
                "paragraphs": [
                    "Cuốn sách tích hợp sẵn bộ vẽ turtle chạy ngay trong trình duyệt (cả mô phỏng 3D rùa bò trên giấy lẫn Bàn vẽ Rùa trong Sổ tay code!).",
                    "Các lệnh cơ bản: forward(d) đi thẳng d bước, left(goc) rẽ trái, right(goc) rẽ phải, penup() nhấc bút, pendown() hạ bút, color('blue') đổi màu bút.",
                    "Công thức vàng vẽ đa giác đều n cạnh: lặp n lần { forward(canh); left(360 / n) }."
                ],
                "syntax": {
                    "title": "Vẽ đa giác đều n cạnh với turtle",
                    "code": 'import turtle\nn = 6\nturtle.color("teal")\nfor _ in range(n):\n    turtle.forward(60)\n    turtle.left(360 / n)',
                    "caption": "Tổng các góc ngoài của mọi đa giác lồi luôn bằng 360°!"
                },
                "remember": [
                    "forward(d) / fd(d): đi thẳng; left(g) / lt(g): rẽ trái; right(g) / rt(g): rẽ phải.",
                    "Góc rẽ của đa giác đều n cạnh là 360 / n (góc ngoài, KHÔNG phải góc trong!).",
                    "Kết hợp vòng lặp lồng để xoay nhiều đa giác tạo thành bông hoa tuyệt đẹp."
                ],
                "understand": [
                    "Vì trình duyệt web không có sẵn cửa sổ đồ họa Tkinter của Python desktop, sách đã tự xây dựng bộ thông dịch lệnh turtle để rùa vẽ trực tiếp trên Canvas!"
                ],
                "commonMistakes": [
                    {"wrong": "Vẽ tam giác đều dùng left(60)", "right": "Dùng left(120) vì 360 / 3 = 120", "reason": "left(60) là góc rẽ của hình lục giác (6 cạnh), không phải tam giác!"}
                ],
                "glossary": [
                    {"term": "Exterior angle", "vietnamese": "Góc ngoài", "note": "Góc rùa cần xoay ở mỗi đỉnh: 360 / n."},
                    {"term": "Canvas", "vietnamese": "Khung vẽ", "note": "Vùng đồ họa trên trang web để hiển thị nét vẽ."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-64-1",
                "title": "Vẽ hình vuông màu xanh",
                "description": "Mở Sổ tay code và bấm Chạy để xem Bàn vẽ Rùa hoạt động!",
                "code": 'import turtle\nturtle.color("#2563eb")\nturtle.pensize(3)\nfor _ in range(4):\n    turtle.forward(80)\n    turtle.left(90)\nprint("Da ve hinh vuong!")',
                "useTurtle": True,
                "lineExplanations": [
                    {"line": 2, "text": "Chọn màu bút xanh dương."},
                    {"line": 4, "text": "Lặp 4 cạnh: mỗi cạnh dài 80 và rẽ trái 90°."}
                ]
            },
            {
                "id": "ex-64-2",
                "title": "Vẽ bông hoa xoay 6 cánh",
                "description": "Lồng vòng lặp vẽ đa giác rồi xoay nhẹ góc sau mỗi cánh hoa.",
                "code": 'import turtle\nmau = ["#2563eb", "#0d9488", "#d97706", "#dc2626", "#7c3aed", "#059669"]\nfor i in range(6):\n    turtle.color(mau[i])\n    for _ in range(4):\n        turtle.forward(65)\n        turtle.left(90)\n    turtle.left(60)\nprint("Da ve bong hoa 6 canh!")',
                "useTurtle": True,
                "lineExplanations": [
                    {"line": 3, "text": "Vẽ 6 hình vuông xoay đều nhau 360 / 6 = 60°."}
                ]
            }
        ],
        "scene": {
            "type": "turtlePaper",
            "variant": "polygon",
            "title": "Rùa 3D bò trên trang giấy vẽ đa giác",
            "description": "Thử thay đổi số cạnh n (3 đến 12) để thấy rùa tự tính góc ngoài 360/n và vẽ đa giác đều!",
            "syncedCode": "import turtle\nn = 4\nfor i in range(n):\n    turtle.forward(60)\n    turtle.left(360 / n)",
            "customInput": {
                "label": "Thử nhập số cạnh n của đa giác đều (3–12):",
                "placeholder": "4",
                "defaultValue": "4",
                "hint": "Thử 3 (tam giác), 5 (ngũ giác), 6 (lục giác), 8 (bát giác)!"
            },
            "params": {"sides": 4}
        },
        "applyExercises": [
            {
                "id": "ad-64-1",
                "type": "predict",
                "prompt": "Để vẽ hình NGŨ GIÁC ĐỀU (5 cạnh), mỗi góc rùa cần rẽ trái bao nhiêu độ?",
                "acceptedAnswers": ["72", "72 độ"],
                "placeholder": "Nhập số độ...",
                "hints": ["Tính 360 / 5."],
                "explanation": "360 / 5 = 72 độ."
            },
            {
                "id": "ad-64-2",
                "type": "mcq",
                "prompt": "Đoạn code lặp 6 lần: forward(50); left(60) vẽ ra hình gì?",
                "options": ["Tam giác đều", "Hình vuông", "Lục giác đều (6 cạnh)", "Ngôi sao"],
                "answerIndex": 2,
                "hints": ["6 cạnh bằng nhau, góc ngoài 60° (6 × 60 = 360°)."],
                "explanation": "Vẽ ra hình lục giác đều!"
            },
            {
                "id": "ad-64-3",
                "type": "mcq",
                "prompt": "Muốn di chuyển rùa sang chỗ mới MÀ KHÔNG để lại nét vẽ, gọi lệnh nào?",
                "options": ["turtle.penup()", "turtle.pendown()", "turtle.left(90)", "turtle.clear()"],
                "answerIndex": 0,
                "hints": ["Nhấc bút lên khỏi trang giấy."],
                "explanation": "penup() nhấc bút, đi tới chỗ mới rồi pendown() để vẽ tiếp."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-64-1",
                "level": "luyen-tap",
                "title": "Vẽ đa giác đều n cạnh và in góc rẽ",
                "prompt": "Nhập số cạnh nguyên n (3 <= n <= 12). Dùng turtle vẽ đa giác đều n cạnh (mỗi cạnh dài 50), đồng thời in ra góc rẽ ngoài làm tròn 1 chữ số thập phân.",
                "starterCode": "import turtle\nn = int(input())\n# Vẽ đa giác n cạnh và in góc rẽ 360 / n\n",
                "sampleInput": "6",
                "useTurtle": True,
                "tests": [
                    {"input": "4", "expected": "90.0", "description": "Hình vuông → 90.0 độ"},
                    {"input": "3", "expected": "120.0", "description": "Tam giác đều → 120.0 độ"},
                    {"input": "5", "expected": "72.0", "description": "Ngũ giác đều → 72.0 độ"}
                ],
                "hints": [
                    "goc = 360 / n; lặp n lần gọi turtle.forward(50) và turtle.left(goc).",
                    'goc = 360 / n\nfor _ in range(n):\n    turtle.forward(50)\n    turtle.left(goc)\nprint(f"{goc:.1f}")',
                    "Chạy thử để xem hình vẽ ngay trên Bàn vẽ Rùa!"
                ],
                "solutionCode": 'import turtle\nn = int(input())\ngoc = 360 / n\nfor _ in range(n):\n    turtle.forward(50)\n    turtle.left(goc)\nprint(f"{goc:.1f}")',
                "solutionExplanation": "Áp dụng công thức góc ngoài 360 / n cho mọi đa giác đều."
            },
            {
                "id": "lt-64-2",
                "level": "luyen-tap",
                "title": "Tính chu vi đường rùa đi",
                "prompt": "Nhập số cạnh n và độ dài mỗi cạnh d (2 dòng). Dùng turtle vẽ đa giác n cạnh độ dài d và in ra tổng quãng đường rùa đã bò (chu vi = n * d).",
                "starterCode": "import turtle\nn = int(input())\nd = int(input())\n",
                "sampleInput": "5\n40",
                "useTurtle": True,
                "tests": [
                    {"input": "5\n40", "expected": "200", "description": "5 cạnh × 40 = 200"},
                    {"input": "3\n60", "expected": "180", "description": "Tam giác cạnh 60"},
                    {"input": "8\n25", "expected": "200", "description": "Bát giác cạnh 25"}
                ],
                "hints": [
                    "Lặp n lần forward(d), left(360 / n), rồi in n * d.",
                    "for _ in range(n):\n    turtle.forward(d)\n    turtle.left(360 / n)\nprint(n * d)",
                    "Chu vi đa giác đều là n * d."
                ],
                "solutionCode": "import turtle\nn = int(input())\nd = int(input())\nfor _ in range(n):\n    turtle.forward(d)\n    turtle.left(360 / n)\nprint(n * d)",
                "solutionExplanation": "Rùa đi n đoạn thẳng dài d nên tổng quãng đường là n * d."
            },
            {
                "id": "nc-64-1",
                "level": "nang-cao",
                "title": "Bông hoa lặp xoay k cánh",
                "prompt": "Nhập số cánh hoa k (k >= 1). Viết hàm ve_canh() vẽ 1 hình vuông cạnh 55, sau đó lặp k lần vẽ cánh và xoay trái 360 / k độ. In tổng số đoạn thẳng rùa đã vẽ (k * 4).",
                "starterCode": "import turtle\n\ndef ve_canh():\n    for _ in range(4):\n        turtle.forward(55)\n        turtle.left(90)\n\nk = int(input())\n",
                "sampleInput": "8",
                "useTurtle": True,
                "tests": [
                    {"input": "8", "expected": "32", "description": "8 cánh × 4 cạnh = 32"},
                    {"input": "1", "expected": "4", "description": "Biên: 1 cánh = 4"},
                    {"input": "12", "expected": "48", "description": "12 cánh = 48"}
                ],
                "hints": [
                    "Lặp k lần: gọi ve_canh() rồi turtle.left(360 / k).",
                    "for _ in range(k):\n    ve_canh()\n    turtle.left(360 / k)\nprint(k * 4)",
                    "Bấm Chạy code để chiêm ngưỡng bông hoa k cánh ngay trong Sổ tay!"
                ],
                "solutionCode": "import turtle\n\ndef ve_canh():\n    for _ in range(4):\n        turtle.forward(55)\n        turtle.left(90)\n\nk = int(input())\nfor _ in range(k):\n    ve_canh()\n    turtle.left(360 / k)\nprint(k * 4)",
                "solutionExplanation": "Kết hợp hàm và vòng lặp lồng tạo họa tiết hình học đối xứng."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Lệnh cơ bản", "content": "forward(d), left(g), right(g), penup(), pendown(), color()."},
                {"title": "Đa giác đều", "content": "Lặp n lần: đi thẳng d rồi rẽ trái 360 / n độ."},
                {"title": "Hoa văn xoay", "content": "Vẽ 1 hình cơ bản rồi xoay 360 / k để tạo k cánh."}
            ],
            "selfCheck": [
                {"question": "Tổng góc rẽ ngoài của một vòng khép kín bằng bao nhiêu độ?", "options": ["90°", "180°", "360°", "720°"], "answerIndex": 2, "explanation": "Một vòng quay trọn vẹn là 360°."},
                {"question": "Góc rẽ vẽ hình bát giác đều (8 cạnh) là bao nhiêu độ?", "options": ["45°", "60°", "30°", "90°"], "answerIndex": 0, "explanation": "360 / 8 = 45°."},
                {"question": "Lệnh viết tắt của turtle.forward(50) là gì?", "options": ["turtle.fw(50)", "turtle.fd(50)", "turtle.go(50)", "turtle.mv(50)"], "answerIndex": 1, "explanation": "fd viết tắt của forward."},
                {"question": "Lệnh nào hạ bút xuống để tiếp tục vẽ?", "options": ["pendown()", "penup()", "pencolor()", "pensize()"], "answerIndex": 0, "explanation": "pendown() hạ bút vẽ."},
                {"question": "Để vẽ ngôi sao 5 cánh khép kín, mỗi đỉnh rùa rẽ bao nhiêu độ?", "options": ["72°", "144°", "108°", "120°"], "answerIndex": 1, "explanation": "Ngôi sao 5 cánh quay 2 vòng (720°) qua 5 đỉnh → 720 / 5 = 144°!"}
            ]
        }
    }),

    ("chuong-06/bai-05.json", {
        "id": "6.5",
        "chapterId": "chuong-06",
        "chapterTitle": "Chương 6. Hàm và thư viện",
        "order": 24,
        "kind": "lesson",
        "title": "Bài 6.5. Đệ quy (Tự chọn)",
        "subtitle": "Hàm tự gọi lại chính nó, điểm dừng (base case) và bài toán Tháp Hà Nội",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Hãy tưởng tượng một con búp bê Nga Matryoshka: mở con lớn thấy con nhỏ hơn, mở tiếp đến khi gặp con nhỏ nhất không mở được nữa!",
            "code": "def gt(n):\n    if n == 0:\n        return 1\n    return n * gt(n - 1)\nprint(gt(4))",
            "question": "Nếu ta XÓA hai dòng `if n == 0: return 1`, chuyện gì sẽ xảy ra khi gọi gt(4)?",
            "options": [
                "Trả về 0",
                "Hàm tự gọi mãi gt(3)→gt(2)→gt(1)→gt(0)→gt(-1)... cho đến khi báo lỗi RecursionError!",
                "Vẫn trả về 24",
                "Chỉ chạy 4 lần rồi dừng"
            ],
            "answerIndex": 1,
            "explanation": "Mọi hàm đệ quy BẮT BUỘC phải có điểm dừng (base case) và bước gọi phải tiến dần về điểm dừng!"
        },
        "theory": [
            {
                "heading": "Đệ quy (Recursion) là gì?",
                "paragraphs": [
                    "Đệ quy là kỹ thuật một hàm tự gọi lại chính nó với bài toán kích thước NHỎ HƠN. Ví dụ: n! = n × (n - 1)!, còn 0! = 1.",
                    "Mọi hàm đệ quy đều gồm 2 phần bắt buộc: (1) Điểm dừng (base case) — trường hợp nhỏ nhất trả kết quả ngay; (2) Lời gọi đệ quy — đưa bài toán lớn về bài toán nhỏ hơn tiến gần tới điểm dừng."
                ],
                "syntax": {
                    "title": "Giai thừa và Tháp Hà Nội bằng đệ quy",
                    "code": "def hanoi(n, nguon, dich, trung_gian):\n    if n == 1:\n        print(nguon, '->', dich)\n        return\n    hanoi(n - 1, nguon, trung_gian, dich)\n    print(nguon, '->', dich)\n    hanoi(n - 1, trung_gian, dich, nguon)",
                    "caption": "Tháp Hà Nội n đĩa cần đúng 2^n − 1 bước chuyển!"
                },
                "remember": [
                    "Luôn có điểm dừng (base case) rõ ràng.",
                    "Tham số trong lời gọi đệ quy phải nhỏ dần tiến về điểm dừng.",
                    "Thiếu điểm dừng gây RecursionError (tràn ngăn xếp lời gọi)."
                ],
                "understand": [
                    "Để chuyển n đĩa từ A sang C: chuyển (n-1) đĩa trên từ A sang B → chuyển đĩa lớn nhất từ A sang C → chuyển (n-1) đĩa từ B sang C!"
                ],
                "commonMistakes": [
                    {"wrong": "Quên return trước lời gọi đệ quy (ví dụ chỉ viết gt(n - 1))", "right": "return n * gt(n - 1)", "reason": "Không return sẽ trả về None."}
                ],
                "glossary": [
                    {"term": "Recursion", "vietnamese": "Đệ quy", "note": "Hàm tự gọi lại chính nó trên bài toán con nhỏ hơn."},
                    {"term": "Base case", "vietnamese": "Điểm dừng", "note": "Trường hợp cơ sở không gọi đệ quy nữa."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-65-1",
                "title": "Tính giai thừa đệ quy",
                "description": "4! = 4 × 3! = 4 × 3 × 2! = 24.",
                "code": "def gt(n):\n    if n <= 1:\n        return 1\n    return n * gt(n - 1)\nprint(gt(5))",
                "lineExplanations": [
                    {"line": 2, "text": "Điểm dừng: 0! = 1 và 1! = 1."},
                    {"line": 4, "text": "Lời gọi đệ quy giảm n đi 1."}
                ]
            },
            {
                "id": "ex-65-2",
                "title": "Tháp Hà Nội 3 đĩa",
                "description": "In ra đúng 7 bước chuyển đĩa từ A sang C.",
                "code": 'def hanoi(n, a, c, b):\n    if n == 1:\n        print(f"{a} -> {c}")\n        return\n    hanoi(n - 1, a, b, c)\n    print(f"{a} -> {c}")\n    hanoi(n - 1, b, c, a)\n\nhanoi(3, "A", "C", "B")',
                "lineExplanations": [
                    {"line": 5, "text": "Chuyển n-1 đĩa nhỏ sang cọc trung gian B."},
                    {"line": 6, "text": "Chuyển đĩa to nhất từ A sang C."},
                    {"line": 7, "text": "Chuyển n-1 đĩa từ B sang C."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "hanoi",
            "title": "Tháp Hà Nội 3D — Ba cọc và các đĩa",
            "description": "Quan sát thuật toán đệ quy di chuyển từng đĩa giữa 3 cọc A, B, C mà không bao giờ đặt đĩa lớn lên đĩa nhỏ!",
            "syncedCode": "def hanoi(n, A, C, B):\n    if n == 1: move(A, C); return\n    hanoi(n - 1, A, B, C)\n    move(A, C)\n    hanoi(n - 1, B, C, A)",
            "customInput": {
                "label": "Thử số đĩa n (2 đến 4):",
                "placeholder": "3",
                "defaultValue": "3",
                "hint": "2 đĩa = 3 bước, 3 đĩa = 7 bước, 4 đĩa = 15 bước!"
            },
            "params": {"n": 3}
        },
        "applyExercises": [
            {
                "id": "ad-65-1",
                "type": "predict",
                "prompt": "Tháp Hà Nội với 4 đĩa cần ít nhất bao nhiêu bước chuyển? (Gợi ý: 2^n - 1)",
                "acceptedAnswers": ["15"],
                "placeholder": "Nhập số bước...",
                "hints": ["2^4 - 1 = 16 - 1."],
                "explanation": "Với n = 4 cần đúng 15 bước."
            },
            {
                "id": "ad-65-2",
                "type": "mcq",
                "prompt": "Nếu hàm đệ quy không có điểm dừng, Python báo lỗi gì?",
                "options": ["ZeroDivisionError", "RecursionError", "KeyError", "IndexError"],
                "answerIndex": 1,
                "hints": ["Tên lỗi chứa từ 'Recursion'."],
                "explanation": "Python giới hạn độ sâu đệ quy (~1000) và báo RecursionError."
            },
            {
                "id": "ad-65-3",
                "type": "predict",
                "prompt": "Với def f(n): return 0 if n == 0 else n + f(n - 1), gọi f(3) sẽ gọi hàm f tổng cộng MẤY lần (tính cả lần đầu)?",
                "acceptedAnswers": ["4"],
                "placeholder": "Nhập số lần gọi...",
                "hints": ["f(3) → f(2) → f(1) → f(0)."],
                "explanation": "Gọi 4 lần: f(3), f(2), f(1) và điểm dừng f(0)."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-65-1",
                "level": "luyen-tap",
                "title": "Tính tổng 1 đến n bằng đệ quy",
                "prompt": "Viết hàm đệ quy tong(n) trả về 1 + 2 + ... + n (với n >= 0, tong(0) = 0). Nhập n và in tong(n).",
                "starterCode": "def tong(n):\n    # Điểm dừng và lời gọi đệ quy\n    pass\n\nn = int(input())\nprint(tong(n))\n",
                "sampleInput": "5",
                "tests": [
                    {"input": "5", "expected": "15", "description": "1+2+3+4+5 = 15"},
                    {"input": "0", "expected": "0", "description": "Biên: điểm dừng n = 0"},
                    {"input": "10", "expected": "55", "description": "n = 10 → 55"}
                ],
                "hints": [
                    "Nếu n == 0 trả về 0; ngược lại trả về n + tong(n - 1).",
                    "def tong(n):\n    if n == 0:\n        return 0\n    return n + tong(n - 1)",
                    "Mỗi lần gọi giảm n đi 1 cho tới điểm dừng 0."
                ],
                "solutionCode": "def tong(n):\n    if n == 0:\n        return 0\n    return n + tong(n - 1)\n\nn = int(input())\nprint(tong(n))",
                "solutionExplanation": "Điểm dừng n == 0, công thức truy hồi tong(n) = n + tong(n - 1)."
            },
            {
                "id": "lt-65-2",
                "level": "luyen-tap",
                "title": "Số Fibonacci thứ n bằng đệ quy",
                "prompt": "Dãy Fibonacci: F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2). Nhập n (0 <= n <= 20), dùng hàm đệ quy tính và in F(n).",
                "starterCode": "def fib(n):\n    pass\n\nn = int(input())\nprint(fib(n))\n",
                "sampleInput": "6",
                "tests": [
                    {"input": "6", "expected": "8", "description": "0,1,1,2,3,5,8 → F(6)=8"},
                    {"input": "0", "expected": "0", "description": "Biên: F(0)=0"},
                    {"input": "1", "expected": "1", "description": "Biên: F(1)=1"},
                    {"input": "10", "expected": "55", "description": "F(10)=55"}
                ],
                "hints": [
                    "Hai điểm dừng: nếu n <= 1 return n.",
                    "def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)",
                    "Công thức đệ quy thể hiện trực tiếp định nghĩa toán học!"
                ],
                "solutionCode": "def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nn = int(input())\nprint(fib(n))",
                "solutionExplanation": "Hai trường hợp cơ sở n=0 và n=1 ngăn gọi âm."
            },
            {
                "id": "nc-65-1",
                "level": "nang-cao",
                "title": "Giải bài toán Tháp Hà Nội",
                "prompt": "Nhập số đĩa n (1 <= n <= 5). In ra danh sách tối thiểu các bước chuyển đĩa từ cọc A sang cọc C (dùng cọc B làm trung gian), mỗi dòng dạng: A -> C.",
                "starterCode": "def hanoi(n, nguon, dich, trung):\n    pass\n\nn = int(input())\nhanoi(n, 'A', 'C', 'B')\n",
                "sampleInput": "2",
                "tests": [
                    {"input": "1", "expected": "A -> C", "description": "Biên: 1 đĩa"},
                    {"input": "2", "expected": "A -> B\nA -> C\nB -> C", "description": "2 đĩa (3 bước)"},
                    {"input": "3", "expected": "A -> C\nA -> B\nC -> B\nA -> C\nB -> A\nB -> C\nA -> C", "description": "3 đĩa (7 bước)"}
                ],
                "hints": [
                    "Nếu n == 1: in nguon -> dich rồi return.",
                    'hanoi(n - 1, nguon, trung, dich)\nprint(f"{nguon} -> {dich}")\nhanoi(n - 1, trung, dich, nguon)',
                    "Ba dòng đệ quy giải quyết trọn vẹn bài toán kinh điển!"
                ],
                "solutionCode": 'def hanoi(n, nguon, dich, trung):\n    if n == 1:\n        print(f"{nguon} -> {dich}")\n        return\n    hanoi(n - 1, nguon, trung, dich)\n    print(f"{nguon} -> {dich}")\n    hanoi(n - 1, trung, dich, nguon)\n\nn = int(input())\nhanoi(n, "A", "C", "B")',
                "solutionExplanation": "Chuyển n-1 đĩa sang cọc phụ, đưa đĩa đáy về đích, rồi chuyển n-1 đĩa sang đích."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Hai phần bắt buộc", "content": "Điểm dừng (base case) + lời gọi đệ quy nhỏ dần."},
                {"title": "Tháp Hà Nội", "content": "n đĩa cần 2^n - 1 bước chuyển."},
                {"title": "Cảnh báo", "content": "Thiếu điểm dừng sẽ báo RecursionError."}
            ],
            "selfCheck": [
                {"question": "Hàm đệ quy là gì?", "options": ["Hàm tự gọi lại chính nó", "Vòng lặp while", "Hàm không có tham số", "Thư viện toán học"], "answerIndex": 0, "explanation": "Đệ quy là hàm gọi chính nó trên bài toán nhỏ hơn."},
                {"question": "Thành phần nào giúp đệ quy dừng lại?", "options": ["break", "Điểm dừng (base case)", "import", "print"], "answerIndex": 1, "explanation": "Điểm dừng trả kết quả trực tiếp không gọi thêm."},
                {"question": "Tháp Hà Nội 3 đĩa cần mấy bước?", "options": ["3", "6", "7", "8"], "answerIndex": 2, "explanation": "2^3 - 1 = 7 bước."},
                {"question": "Giai thừa 3! tính theo đệ quy bằng?", "options": ["3 * gt(2)", "3 + gt(2)", "gt(4)", "3"], "answerIndex": 0, "explanation": "n! = n * (n - 1)!."},
                {"question": "Mọi bài toán đệ quy có viết lại bằng vòng lặp được không?", "options": ["Có", "Không", "Chỉ trong Python", "Chỉ với số chẵn"], "answerIndex": 0, "explanation": "Đệ quy giúp code ngắn đẹp, nhưng luôn có cách viết bằng vòng lặp."}
            ]
        }
    }),

    # ==================== CHƯƠNG 7 ====================
    ("chuong-07/bai-01.json", {
        "id": "7.1",
        "chapterId": "chuong-07",
        "chapterTitle": "Chương 7. Lỗi, gỡ lỗi và tệp",
        "order": 25,
        "kind": "lesson",
        "title": "Bài 7.1. Đọc thông báo lỗi",
        "subtitle": "8 loại lỗi phổ biến nhất trong Python và cách phân biệt lỗi logic",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Khi chương trình báo lỗi đỏ dài nhiều dòng, bạn nên nhìn vào dòng nào TRƯỚC TIÊN?",
            "code": 'Traceback (most recent call last):\n  File "bai.py", line 3, in <module>\n    print(10 / 0)\nZeroDivisionError: division by zero',
            "question": "Mẹo đọc thông báo lỗi (Traceback) nhanh nhất là gì?",
            "options": [
                "Xóa hết code viết lại từ đầu",
                "Đọc dòng CUỐI CÙNG để biết loại lỗi, rồi xem số dòng (line) bị lỗi",
                "Chỉ đọc dòng đầu tiên",
                "Đóng trình duyệt mở lại"
            ],
            "answerIndex": 1,
            "explanation": "Dòng cuối cho biết ngay tên lỗi (ZeroDivisionError) và lý do, còn dòng phía trên chỉ rõ 'line 3' — tìm bug trong 3 giây!"
        },
        "theory": [
            {
                "heading": "8 loại lỗi kinh điển và Lỗi logic",
                "paragraphs": [
                    "Gặp lỗi không có gì đáng sợ — thông báo lỗi là người bạn chỉ đường cho ta sửa code! 8 lỗi hay gặp nhất ở THCS gồm: SyntaxError (sai cú pháp), IndentationError (sai thụt lề), NameError (tên chưa khai báo), TypeError (sai kiểu dữ liệu), ValueError (giá trị không hợp lệ), IndexError (vượt chỉ số list/str), KeyError (thiếu khóa dict), ZeroDivisionError (chia cho 0).",
                    "Nguy hiểm nhất là LỖI LOGIC (logic error): chương trình vẫn chạy êm ru KHÔNG báo lỗi đỏ nào, nhưng ra KẾT QUẢ SAI (ví dụ tính diện tích tam giác quên chia 2)! Muốn bắt lỗi logic phải tự viết nhiều bộ test, đặc biệt là trường hợp biên."
                ],
                "syntax": {
                    "title": "Bảng nhận diện nhanh 8 lỗi",
                    "code": '# SyntaxError:       if x > 5  (thiếu dấu :)\n# IndentationError:  thụt lề lệch\n# NameError:         print(chua_tao)\n# TypeError:         "tuoi: " + 12\n# ValueError:        int("abc")\n# IndexError:        [1, 2][5]\n# KeyError:          {"a": 1}["b"]\n# ZeroDivisionError: 10 / 0',
                    "caption": "Lỗi logic không hề có thông báo đỏ — chỉ phát hiện nhờ chạy thử test!"
                },
                "remember": [
                    "Đọc từ DÒNG CUỐI lên: biết tên lỗi → nhìn số dòng (line) → kiểm tra chính dòng đó và dòng ngay phía trên.",
                    "Lỗi logic chạy bình thường nhưng ra sai đáp án — cần thử các test biên (0, 1, số âm, dãy rỗng)."
                ],
                "understand": [
                    "Đôi khi Python báo SyntaxError ở dòng 5, nhưng nguyên nhân thực sự là em quên đóng ngoặc ')' ở dòng 4 ngay phía trên!"
                ],
                "commonMistakes": [
                    {"wrong": "Sợ thông báo đỏ không dám đọc", "right": "Đọc tên lỗi ở dòng cuối và kiểm tra số dòng", "reason": "Mỗi tên lỗi nói rõ chính xác loại sai sót."}
                ],
                "glossary": [
                    {"term": "Traceback", "vietnamese": "Vết báo lỗi", "note": "Bản ghi các dòng code dẫn tới lỗi."},
                    {"term": "Debug", "vietnamese": "Gỡ lỗi", "note": "Quá trình tìm và sửa lỗi chương trình."},
                    {"term": "Logic error", "vietnamese": "Lỗi logic", "note": "Code chạy không báo lỗi nhưng sai kết quả."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-71-1",
                "title": "Sửa lỗi TypeError và IndexError",
                "description": "Đoạn code đã được sửa sạch hai lỗi phổ biến.",
                "code": 'a = [10, 20, 30]\n# Lỗi cũ: a[3] (IndexError) -> sửa thành a[-1]\nprint("Phan tu cuoi: " + str(a[-1]))',
                "lineExplanations": [
                    {"line": 3, "text": "Dùng a[-1] tránh IndexError và str(...) tránh TypeError."}
                ]
            },
            {
                "id": "ex-71-2",
                "title": "Bắt lỗi logic bằng test biên",
                "description": "Tính trung bình 2 số: (a + b) / 2 khác hoàn toàn a + b / 2!",
                "code": "a, b = 4, 6\nsai = a + b / 2       # 7.0 (lỗi logic!)\ndung = (a + b) / 2    # 5.0\nprint('Sai:', sai, '| Dung:', dung)",
                "lineExplanations": [
                    {"line": 2, "text": "Thiếu ngoặc nên chia 6/2=3 trước rồi cộng 4 ra 7.0!"}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "errorLens",
            "title": "Kính lúp soi dòng lỗi Python",
            "description": "Quan sát kính lúp kiểm tra từng loại lỗi phổ biến và cách sửa nhanh.",
            "syncedCode": 'print("Xin chào"     # 1. SyntaxError\nif x > 5:\nprint(x)             # 2. IndentationError\nprint(diem_toan)     # 3. NameError\nkq = 10 / 0          # 4. ZeroDivisionError',
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-71-1",
                "type": "mcq",
                "prompt": 'Lệnh int("hello") gây ra lỗi gì?',
                "options": ["TypeError", "ValueError", "IndexError", "NameError"],
                "answerIndex": 1,
                "hints": ['"hello" đúng là chuỗi (đúng kiểu) nhưng giá trị không đổi sang số được!'],
                "explanation": "Sai định dạng giá trị → ValueError."
            },
            {
                "id": "ad-71-2",
                "type": "mcq",
                "prompt": "Truy cập phần tử a[10] của danh sách chỉ có 3 phần tử gây lỗi nào?",
                "options": ["KeyError", "IndexError", "SyntaxError", "ZeroDivisionError"],
                "answerIndex": 1,
                "hints": ["Lỗi vượt chỉ số (index)."],
                "explanation": "Vượt phạm vi chỉ số gây IndexError."
            },
            {
                "id": "ad-71-3",
                "type": "mcq",
                "prompt": "Loại lỗi nào KHÔNG hiển thị bất kỳ thông báo đỏ nào khi chạy?",
                "options": ["SyntaxError", "IndentationError", "Lỗi logic", "NameError"],
                "answerIndex": 2,
                "hints": ["Code đúng cú pháp hoàn toàn nhưng công thức sai."],
                "explanation": "Lỗi logic không làm dừng chương trình mà cho ra đáp án sai."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-71-1",
                "level": "luyen-tap",
                "title": "Sửa lỗi tính trung bình cộng 3 số",
                "prompt": "Đoạn code mẫu có 3 lỗi (thiếu ép kiểu, sai ngoặc thứ tự ưu tiên, sai tên biến). Hãy sửa lại để nhập 3 số nguyên a, b, c (3 dòng) và in trung bình cộng làm tròn 2 chữ số.",
                "starterCode": '# Đoạn code lỗi — hãy sửa lại cho đúng!\na = input()\nb = int(input())\nc = int(input())\ntb = a + b + c / 3\nprint(f"{trung_binh:.2f}")\n',
                "sampleInput": "4\n5\n6",
                "tests": [
                    {"input": "4\n5\n6", "expected": "5.00", "description": "(4+5+6)/3 = 5.00"},
                    {"input": "1\n2\n2", "expected": "1.67", "description": "Làm tròn 2 chữ số"},
                    {"input": "0\n0\n0", "expected": "0.00", "description": "Biên: toàn 0"}
                ],
                "hints": [
                    "Lỗi 1: a = int(input()). Lỗi 2: (a + b + c) / 3. Lỗi 3: biến tên là tb, không phải trung_binh!",
                    'a = int(input())\nb = int(input())\nc = int(input())\ntb = (a + b + c) / 3\nprint(f"{tb:.2f}")',
                    "Đã sửa đủ cả 3 lỗi: TypeError, LogicError và NameError!"
                ],
                "solutionCode": 'a = int(input())\nb = int(input())\nc = int(input())\ntb = (a + b + c) / 3\nprint(f"{tb:.2f}")',
                "solutionExplanation": "Sửa ép kiểu int cho a, bọc ngoặc tổng trước khi chia 3, và in đúng tên biến tb."
            },
            {
                "id": "lt-71-2",
                "level": "luyen-tap",
                "title": "Sửa lỗi IndexError khi tính tổng danh sách",
                "prompt": "Đoạn code mẫu bị lỗi vượt chỉ số (IndexError) và lỗi khởi tạo. Hãy sửa để nhập 1 dòng số nguyên và in tổng của chúng.",
                "starterCode": "a = list(map(int, input().split()))\ntong = 1\nfor i in range(1, len(a) + 1):\n    tong += a[i]\nprint(tong)\n",
                "sampleInput": "2 4 6",
                "tests": [
                    {"input": "2 4 6", "expected": "12", "description": "2+4+6 = 12"},
                    {"input": "10", "expected": "10", "description": "Biên: 1 phần tử"},
                    {"input": "-3 3 0", "expected": "0", "description": "Tổng bằng 0"}
                ],
                "hints": [
                    "Chỉ số list chạy từ 0 đến len(a) - 1 (range(len(a))), và tong phải khởi tạo từ 0!",
                    "tong = 0\nfor i in range(len(a)):\n    tong += a[i]\nprint(tong)",
                    "Hoặc đơn giản hơn nữa: for x in a: tong += x."
                ],
                "solutionCode": "a = list(map(int, input().split()))\ntong = 0\nfor i in range(len(a)):\n    tong += a[i]\nprint(tong)",
                "solutionExplanation": "Đổi tong = 0 và range(len(a)) để duyệt đúng chỉ số 0..len(a)-1."
            },
            {
                "id": "nc-71-1",
                "level": "nang-cao",
                "title": "Sửa lỗi logic hàm tìm số nhỏ nhất",
                "prompt": "Hàm tìm số nhỏ nhất dưới đây bị lỗi logic (khởi tạo kq = 0 nên sai khi dãy toàn số dương!). Hãy sửa lại để luôn đúng với mọi danh sách số nguyên.",
                "starterCode": "a = list(map(int, input().split()))\nkq = 0\nfor x in a:\n    if x < kq:\n        kq = x\nprint(kq)\n",
                "sampleInput": "5 8 3 9",
                "tests": [
                    {"input": "5 8 3 9", "expected": "3", "description": "Dãy toàn số dương (code cũ in sai 0!)"},
                    {"input": "-2 -9 -1", "expected": "-9", "description": "Dãy toàn số âm"},
                    {"input": "100", "expected": "100", "description": "Biên: 1 số lớn"}
                ],
                "hints": [
                    "Không bao giờ khởi tạo min/max bằng 0! Hãy khởi tạo bằng phần tử đầu tiên a[0].",
                    "kq = a[0]\nfor x in a:\n    if x < kq:\n        kq = x\nprint(kq)",
                    "Khởi tạo từ a[0] đảm bảo đúng với cả số dương, số âm và số cực lớn."
                ],
                "solutionCode": "a = list(map(int, input().split()))\nkq = a[0]\nfor x in a:\n    if x < kq:\n        kq = x\nprint(kq)",
                "solutionExplanation": "Khởi tạo kq = a[0] sửa triệt để lỗi logic khi mọi phần tử > 0."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Đọc lỗi nhanh", "content": "Xem dòng cuối biết tên lỗi → xem số dòng (line)."},
                {"title": "8 lỗi thường gặp", "content": "Syntax, Indentation, Name, Type, Value, Index, Key, ZeroDivision."},
                {"title": "Lỗi logic", "content": "Không báo đỏ — hãy thử các test biên 0, âm, 1 phần tử."}
            ],
            "selfCheck": [
                {"question": "5 / 0 gây lỗi nào?", "options": ["ValueError", "ZeroDivisionError", "TypeError", "SyntaxError"], "answerIndex": 1, "explanation": "Chia cho 0 gây ZeroDivisionError."},
                {"question": "Gõ sai tên biến từ tong thành ton gây lỗi gì?", "options": ["NameError", "TypeError", "IndexError", "KeyError"], "answerIndex": 0, "explanation": "Biến chưa tồn tại gây NameError."},
                {"question": "Trong Traceback, tên loại lỗi nằm ở đâu?", "options": ["Dòng đầu tiên", "Dòng cuối cùng", "Không hiển thị", "Trong file khác"], "answerIndex": 1, "explanation": "Dòng cuối luôn ghi TênLỗi: mô tả chi tiết."},
                {"question": "Cách tốt nhất phát hiện lỗi logic là gì?", "options": ["Đọc lại không chạy", "Tự kiểm tra với nhiều bộ test gồm trường hợp biên", "Đổi tên biến", "Xóa chú thích"], "answerIndex": 1, "explanation": "Bộ test biên giúp lộ ngay lỗi logic."},
                {"question": "'a' + 5 gây lỗi nào?", "options": ["ValueError", "TypeError", "NameError", "KeyError"], "answerIndex": 1, "explanation": "Không thể cộng str với int → TypeError."}
            ]
        }
    }),

    ("chuong-07/bai-02.json", {
        "id": "7.2",
        "chapterId": "chuong-07",
        "chapterTitle": "Chương 7. Lỗi, gỡ lỗi và tệp",
        "order": 26,
        "kind": "lesson",
        "title": "Bài 7.2. try–except và chạy từng bước",
        "subtitle": "Bắt đúng loại lỗi để chương trình không sập, dùng print và bảng theo dõi biến",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Chương trình yêu cầu nhập số nguyên, nhưng người dùng lỡ gõ chữ 'abc'.",
            "code": 'try:\n    n = int("abc")\n    print("Thanh cong")\nexcept ValueError:\n    print("Hay nhap so nguyen!")',
            "question": "Màn hình sẽ in ra gì?",
            "options": [
                "Thanh cong",
                "Hay nhap so nguyen!",
                "Chương trình bị sập báo lỗi đỏ",
                "In cả hai dòng"
            ],
            "answerIndex": 1,
            "explanation": "Khối try–except đã 'đỡ' lấy lỗi ValueError và chuyển sang nhánh except in thông báo nhẹ nhàng thay vì làm sập chương trình!"
        },
        "theory": [
            {
                "heading": "Xử lý ngoại lệ với try–except và gỡ lỗi từng bước",
                "paragraphs": [
                    "Khi chương trình nhận dữ liệu từ người dùng, lỗi như ValueError hay ZeroDivisionError rất dễ xảy ra. Khối try–except cho phép ta dự phòng và xử lý lịch sự.",
                    "Kinh nghiệm gỡ lỗi chuyên nghiệp: luôn bắt ĐÚNG loại lỗi (ví dụ except ValueError:, except ZeroDivisionError:) thay vì bắt chung chung, và dùng bảng theo dõi biến (trace table) hoặc lệnh print tạm để xem biến thay đổi ra sao qua từng dòng!"
                ],
                "syntax": {
                    "title": "Bắt đúng từng loại lỗi",
                    "code": 'try:\n    x = int(input())\n    print(100 / x)\nexcept ValueError:\n    print("Ban chua nhap so nguyen!")\nexcept ZeroDivisionError:\n    print("Khong the chia cho 0!")',
                    "caption": "Gặp lỗi ở dòng nào trong try, Python nhảy ngay sang except tương ứng và bỏ qua các dòng còn lại trong try."
                },
                "remember": [
                    "Đặt đoạn code có thể phát sinh lỗi vào khối try:.",
                    "Bắt rõ từng loại lỗi: except ValueError:, except ZeroDivisionError:.",
                    "Bảng theo dõi biến giúp phát hiện lỗi logic nhanh chóng."
                ],
                "understand": [
                    "Kết hợp while True với try–except và break giúp tạo hàm nhập số an toàn: nhập sai thì hỏi lại cho đến khi đúng!"
                ],
                "commonMistakes": [
                    {"wrong": "Bắt except: trống cho toàn bộ chương trình", "right": "Chỉ bọc try quanh lệnh có thể lỗi và ghi rõ tên lỗi", "reason": "Bắt chung chung dễ che giấu cả lỗi gõ nhầm tên biến!"}
                ],
                "glossary": [
                    {"term": "Exception", "vietnamese": "Ngoại lệ / Lỗi khi chạy", "note": "Lỗi xảy ra trong lúc thực thi chương trình."},
                    {"term": "Trace table", "vietnamese": "Bảng theo dõi biến", "note": "Bảng ghi giá trị từng biến sau mỗi bước chạy."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-72-1",
                "title": "Nhập lại đến khi đúng số nguyên",
                "description": "Đọc lần lượt từng dòng input cho đến khi gặp một số hợp lệ.",
                "code": 'while True:\n    try:\n        n = int(input())\n        print("Da nhan so:", n)\n        break\n    except ValueError:\n        print("Sai dinh dang, thu lai!")',
                "defaultInput": "abc\n3.5\n12",
                "lineExplanations": [
                    {"line": 3, "text": "Thử chuyển chuỗi sang int."},
                    {"line": 5, "text": "Thành công thì thoát vòng lặp bằng break."},
                    {"line": 7, "text": "Gặp chữ sai thì báo nhẹ rồi vòng lặp đọc tiếp."}
                ]
            },
            {
                "id": "ex-72-2",
                "title": "Chống chia cho 0 an toàn",
                "description": "Bắt cả ValueError lẫn ZeroDivisionError.",
                "code": 'try:\n    a = int(input())\n    b = int(input())\n    print(f"{a / b:.2f}")\nexcept ZeroDivisionError:\n    print("Khong chia duoc cho 0")',
                "defaultInput": "10\n0",
                "lineExplanations": [
                    {"line": 5, "text": "Khi b == 0, nhánh except bắt gọn lỗi ZeroDivisionError."}
                ]
            }
        ],
        "scene": {
            "type": "variableBoxes",
            "variant": "trace",
            "title": "Bảng theo dõi biến & luồng try–except",
            "description": "Thử nhập một số bình thường (4), số 0, hoặc chữ 'abc' để xem chương trình nhảy vào nhánh nào!",
            "syncedCode": 'try:\n    x = int(input())\n    kq = 100 / x\n    print(kq)\nexcept ValueError:\n    print("Loi nhap chu!")\nexcept ZeroDivisionError:\n    print("Loi chia 0!")',
            "customInput": {
                "label": "Thử nhập giá trị x (ví dụ: 4, 0 hoặc abc):",
                "placeholder": "0",
                "defaultValue": "0",
                "hint": "Thử lần lượt 4, 0 và abc để quan sát cả 3 kịch bản!"
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-72-1",
                "type": "predict",
                "prompt": "Đoạn code dưới đây in ra chữ gì?",
                "code": 'try:\n    x = 10 // 2\n    print("A")\nexcept ZeroDivisionError:\n    print("B")\nprint("C")',
                "acceptedAnswers": ["A\nC", "A C", "A và C"],
                "placeholder": "Những chữ nào được in?",
                "hints": ["10 // 2 không lỗi nên chạy A, bỏ qua B, rồi chạy C."],
                "explanation": "Không có lỗi nên in A rồi in C."
            },
            {
                "id": "ad-72-2",
                "type": "mcq",
                "prompt": "Để bắt lỗi người dùng nhập chữ thay vì số nguyên trong int(input()), ta dùng nhánh nào?",
                "options": ["except NameError:", "except ValueError:", "except KeyError:", "except IndexError:"],
                "answerIndex": 1,
                "hints": ["int('abc') phát sinh lỗi gì?"],
                "explanation": "int('abc') gây ValueError."
            },
            {
                "id": "ad-72-3",
                "type": "mcq",
                "prompt": "Mục đích của bảng theo dõi biến (trace table) là gì?",
                "options": ["Làm đẹp giao diện", "Theo dõi giá trị biến qua từng bước để tìm lỗi logic", "Tăng tốc CPU", "Thay thế vòng lặp"],
                "answerIndex": 1,
                "hints": ["Ghi ra giấy giá trị biến ở mỗi lượt lặp."],
                "explanation": "Bảng theo dõi biến giúp em nhìn rõ máy tính đang tính sai ở bước nào."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-72-1",
                "level": "luyen-tap",
                "title": "Phép chia an toàn chống chia cho 0",
                "prompt": "Nhập 2 chuỗi trên 2 dòng (có thể chứa chữ sai hoặc số 0 ở mẫu). Dùng try–except in thương a / b làm tròn 2 chữ số. Nếu nhập không phải số thực in 'LOI GIA TRI', nếu b == 0 in 'LOI CHIA 0'.",
                "starterCode": "try:\n    a = float(input())\n    b = float(input())\n    print(f'{a / b:.2f}')\nexcept ValueError:\n    pass\n",
                "sampleInput": "10\n0",
                "tests": [
                    {"input": "10\n4", "expected": "2.50", "description": "Chia bình thường"},
                    {"input": "10\n0", "expected": "LOI CHIA 0", "description": "Bắt ZeroDivisionError"},
                    {"input": "abc\n5", "expected": "LOI GIA TRI", "description": "Bắt ValueError"}
                ],
                "hints": [
                    "Bổ sung đủ 2 nhánh except ValueError và except ZeroDivisionError.",
                    'except ValueError:\n    print("LOI GIA TRI")\nexcept ZeroDivisionError:\n    print("LOI CHIA 0")',
                    "Chương trình không bao giờ bị sập dù người dùng nhập gì!"
                ],
                "solutionCode": 'try:\n    a = float(input())\n    b = float(input())\n    print(f"{a / b:.2f}")\nexcept ValueError:\n    print("LOI GIA TRI")\nexcept ZeroDivisionError:\n    print("LOI CHIA 0")',
                "solutionExplanation": "Bắt riêng từng loại ngoại lệ để đưa thông báo chính xác."
            },
            {
                "id": "lt-72-2",
                "level": "luyen-tap",
                "title": "Tính tổng các số hợp lệ trong dòng",
                "prompt": "Nhập 1 dòng gồm nhiều từ lẫn lộn cả số nguyên và chữ (ví dụ: '10 abc 25 ? -5'). Dùng try–except để bỏ qua các từ không phải số nguyên và in tổng các số nguyên hợp lệ.",
                "starterCode": "cac_tu = input().split()\ntong = 0\n",
                "sampleInput": "10 abc 25 ? -5",
                "tests": [
                    {"input": "10 abc 25 ? -5", "expected": "30", "description": "10 + 25 - 5 = 30"},
                    {"input": "xin chao", "expected": "0", "description": "Biên: không có số nào"},
                    {"input": "3 4 5", "expected": "12", "description": "Toàn bộ hợp lệ"}
                ],
                "hints": [
                    "Với mỗi từ w, thử tong += int(w) trong try, nếu ValueError thì bỏ qua (pass).",
                    "for w in cac_tu:\n    try:\n        tong += int(w)\n    except ValueError:\n        pass\nprint(tong)",
                    "Cách này xử lý gọn cả số âm như '-5' (điều mà isdigit() không làm được!)."
                ],
                "solutionCode": "cac_tu = input().split()\ntong = 0\nfor w in cac_tu:\n    try:\n        tong += int(w)\n    except ValueError:\n        pass\nprint(tong)",
                "solutionExplanation": "try–except chuyển được cả số nguyên âm và bỏ qua an toàn các từ chữ."
            },
            {
                "id": "nc-72-1",
                "level": "nang-cao",
                "title": "Hàm nhập số nguyên an toàn trong đoạn [lo, hi]",
                "prompt": "Đọc liên tiếp các dòng input cho đến khi gặp một số nguyên hợp lệ nằm trong đoạn [1, 10]. Mỗi lần gặp dòng sai định dạng hoặc ngoài [1, 10] thì bỏ qua; khi gặp số hợp lệ đầu tiên thì in số đó và dừng.",
                "starterCode": "def nhap_so_an_toan(lo, hi):\n    while True:\n        try:\n            x = int(input())\n            if lo <= x <= hi:\n                return x\n        except ValueError:\n            pass\n\nprint(nhap_so_an_toan(1, 10))\n",
                "sampleInput": "abc\n15\n0\n7",
                "tests": [
                    {"input": "abc\n15\n0\n7", "expected": "7", "description": "Bỏ chữ, >10, <1 rồi nhận 7"},
                    {"input": "1", "expected": "1", "description": "Biên dưới 1"},
                    {"input": "3.5\n10", "expected": "10", "description": "Bỏ số thực rồi nhận biên trên 10"}
                ],
                "hints": [
                    "Trong vòng while True, dùng try: x = int(input()); nếu lo <= x <= hi thì return x.",
                    "except ValueError: pass để tiếp tục đọc dòng kế tiếp.",
                    "Hàm này rất hữu ích cho các ứng dụng thực tế và dự án cuối sách!"
                ],
                "solutionCode": "def nhap_so_an_toan(lo, hi):\n    while True:\n        try:\n            x = int(input())\n            if lo <= x <= hi:\n                return x\n        except ValueError:\n            pass\n\nprint(nhap_so_an_toan(1, 10))",
                "solutionExplanation": "Kết hợp vòng lặp, try–except và kiểm tra khoảng để bảo vệ đầu vào."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "try – except", "content": "Đỡ lỗi khi chạy để chương trình tiếp tục an toàn."},
                {"title": "Bắt đúng lỗi", "content": "Ghi rõ except ValueError:, except ZeroDivisionError:."},
                {"title": "Gỡ lỗi từng bước", "content": "Dùng bảng theo dõi biến và lệnh print tạm để soi bug."}
            ],
            "selfCheck": [
                {"question": "Khi không có lỗi trong khối try, nhánh except có chạy không?", "options": ["Có", "Không", "Chạy 1 nửa", "Tùy phiên bản"], "answerIndex": 1, "explanation": "except chỉ chạy khi khối try xảy ra lỗi tương ứng."},
                {"question": "Có thể có nhiều nhánh except cho một khối try không?", "options": ["Có", "Không", "Tối đa 1", "Báo lỗi"], "answerIndex": 0, "explanation": "Mỗi nhánh except bắt một loại lỗi riêng."},
                {"question": "Lệnh pass trong Python làm gì?", "options": ["Thoát chương trình", "Không làm gì cả (giữ chỗ hợp lệ)", "Báo lỗi", "Nhảy lặp"], "answerIndex": 1, "explanation": "pass là câu lệnh rỗng giữ đúng cấu trúc thụt lề."},
                {"question": "int('-5') có gây ValueError không?", "options": ["Có", "Không, cho ra -5", "Cho ra 5", "Gây TypeError"], "answerIndex": 1, "explanation": "'-5' là chuỗi số nguyên âm hoàn toàn hợp lệ."},
                {"question": "Khối finally (nếu có) chạy khi nào?", "options": ["Chỉ khi có lỗi", "Chỉ khi không lỗi", "Luôn chạy dù có lỗi hay không", "Không bao giờ"], "answerIndex": 2, "explanation": "finally luôn được thực thi cuối cùng."}
            ]
        }
    }),

    ("chuong-07/bai-03.json", {
        "id": "7.3",
        "chapterId": "chuong-07",
        "chapterTitle": "Chương 7. Lỗi, gỡ lỗi và tệp",
        "order": 27,
        "kind": "lesson",
        "title": "Bài 7.3. Đọc và ghi tệp",
        "subtitle": 'with open(...), chế độ r, w, a, encoding="utf-8" và đọc INP / ghi OUT kiểu đề thi',
        "estimatedMinutes": 25,
        "warmup": {
            "story": 'Tệp "diem.txt" đang chứa 10 dòng điểm quý giá của cả lớp. Bạn mở tệp bằng chế độ "w" để thêm 1 dòng mới:',
            "code": 'with open("diem.txt", "w", encoding="utf-8") as f:\n    f.write("Minh: 10\\n")',
            "question": "10 dòng điểm cũ trong tệp diem.txt sẽ ra sao?",
            "options": [
                "Vẫn còn nguyên, Minh được thêm vào cuối",
                "Bị XÓA SẠCH hoàn toàn! Tệp chỉ còn đúng dòng Minh: 10",
                "Báo lỗi không cho ghi",
                "Tự động sao lưu sang tệp khác"
            ],
            "answerIndex": 1,
            "explanation": 'Rất quan trọng! Chế độ "w" (write) luôn XÓA TRẮNG nội dung cũ của tệp! Muốn ghi nối thêm vào cuối mà giữ nguyên dữ liệu cũ phải dùng chế độ "a" (append)!'
        },
        "theory": [
            {
                "heading": "Làm việc với tệp văn bản trong Python",
                "paragraphs": [
                    'Ta dùng cấu trúc with open("ten_tep", "che_do", encoding="utf-8") as f: để mở tệp. Từ khóa with giúp Python TỰ ĐỘNG đóng tệp an toàn ngay khi ra khỏi khối, còn encoding="utf-8" đảm bảo đọc/ghi tiếng Việt có dấu không bị lỗi font.',
                    'Ba chế độ cơ bản: "r" (read — đọc tệp có sẵn), "w" (write — ghi mới, xóa nội dung cũ), "a" (append — ghi nối thêm vào cuối tệp). Trong sách này, em có thể thực hành ngay với Tệp ảo trong Sổ tay code!'
                ],
                "syntax": {
                    "title": "Đọc tệp INP và ghi tệp OUT kiểu đề thi HSG",
                    "code": 'with open("SUM.INP", "r", encoding="utf-8") as f:\n    a, b = map(int, f.read().split())\n\nwith open("SUM.OUT", "w", encoding="utf-8") as f:\n    f.write(str(a + b))',
                    "caption": "Kỹ năng đọc .INP / ghi .OUT cực kỳ cần thiết khi đi thi học sinh giỏi Tin học!"
                },
                "remember": [
                    'Luôn dùng with open(..., encoding="utf-8") as f:.',
                    '"r": đọc; "w": ghi đè (XÓA nội dung cũ!); "a": ghi nối thêm vào cuối.',
                    "f.write(...) chỉ nhận chuỗi (str), nên ghi số phải dùng str(x)."
                ],
                "understand": [
                    "f.read() đọc toàn bộ tệp thành 1 chuỗi; f.readlines() hoặc duyệt for line in f: đọc từng dòng một."
                ],
                "commonMistakes": [
                    {"wrong": "f.write(123)", "right": "f.write(str(123))", "reason": "write() chỉ nhận chuỗi str (truyền int sẽ gây TypeError)."}
                ],
                "glossary": [
                    {"term": "UTF-8", "vietnamese": "Bảng mã UTF-8", "note": "Chuẩn mã hóa hỗ trợ đầy đủ tiếng Việt có dấu."},
                    {"term": "Append mode ('a')", "vietnamese": "Chế độ ghi nối", "note": "Thêm nội dung mới vào cuối tệp mà không xóa dữ liệu cũ."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-73-1",
                "title": "Lưu điểm vào tệp ảo rồi đọc lại",
                "description": "Ghi dữ liệu vào diem.txt rồi đọc và hiển thị ra màn hình.",
                "code": 'with open("diem.txt", "w", encoding="utf-8") as f:\n    f.write("An: 9.5\\n")\n    f.write("Binh: 8.0\\n")\n\nwith open("diem.txt", "r", encoding="utf-8") as f:\n    print(f.read())',
                "virtualFiles": {"diem.txt": ""},
                "lineExplanations": [
                    {"line": 1, "text": "Mở tệp ở chế độ 'w' để ghi mới."},
                    {"line": 5, "text": "Mở lại ở chế độ 'r' để đọc toàn bộ nội dung."}
                ]
            },
            {
                "id": "ex-73-2",
                "title": "Đọc tệp DATA.INP và ghi kết quả ra DATA.OUT",
                "description": "Mẫu bài thi học sinh giỏi Tin học THCS.",
                "code": 'with open("DATA.INP", "r", encoding="utf-8") as f:\n    nums = list(map(int, f.read().split()))\n\nwith open("DATA.OUT", "w", encoding="utf-8") as f:\n    f.write(str(sum(nums)))\n\nprint("Tong ghi vao DATA.OUT:", sum(nums))',
                "virtualFiles": {"DATA.INP": "10 20 30\n40"},
                "lineExplanations": [
                    {"line": 2, "text": "f.read().split() đọc mọi số bất kể nằm trên nhiều dòng."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "fileDrawer",
            "title": "Ngăn kéo hồ sơ (Tệp ảo trong trình duyệt)",
            "description": "Quan sát Python mở ngăn kéo ghi dữ liệu, đọc lại với encoding UTF-8 và tự động đóng tệp nhờ with.",
            "syncedCode": 'with open("diem.txt", "w", encoding="utf-8") as f:\n    f.write("An: 9.5\\nBinh: 8.0")\n\nwith open("diem.txt", "r", encoding="utf-8") as f:\n    noi_dung = f.read()',
            "customInput": {
                "label": "Thử nội dung ghi vào tệp (ngăn dòng bằng \\n):",
                "placeholder": "An: 9.5\\nBinh: 8.0",
                "defaultValue": "An: 9.5\\nBinh: 8.0",
                "hint": "Xem dữ liệu được cất vào ngăn kéo tệp ảo."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-73-1",
                "type": "mcq",
                "prompt": "Muốn ghi thêm dòng mới vào CUỐI tệp mà không xóa nội dung cũ, dùng chế độ nào?",
                "options": ['"r"', '"w"', '"a"', '"x"'],
                "answerIndex": 2,
                "hints": ["Viết tắt của append (nối thêm)."],
                "explanation": 'Chế độ "a" giữ nguyên nội dung cũ và ghi nối tiếp vào cuối.'
            },
            {
                "id": "ad-73-2",
                "type": "mcq",
                "prompt": "Lợi ích lớn nhất của việc mở tệp bằng `with open(...) as f:` là gì?",
                "options": ["Tệp tự động được đóng an toàn sau khi xong khối lệnh", "Tự động dịch sang tiếng Anh", "Chạy nhanh gấp 100 lần", "Không cần tên tệp"],
                "answerIndex": 0,
                "hints": ["Không lo quên gọi f.close()."],
                "explanation": "with quản lý ngữ cảnh và tự đóng tệp kể cả khi xảy ra lỗi."
            },
            {
                "id": "ad-73-3",
                "type": "fill",
                "prompt": 'Điền giá trị tham số mã hóa để không lỗi tiếng Việt: open("a.txt", "r", encoding="_____")',
                "acceptedAnswers": ["utf-8", "UTF-8"],
                "placeholder": "Ví dụ: ...",
                "hints": ["Chuẩn mã hóa quốc tế 5 ký tự có số 8."],
                "explanation": 'encoding="utf-8" hỗ trợ đầy đủ tiếng Việt.'
            }
        ],
        "codingExercises": [
            {
                "id": "lt-73-1",
                "level": "luyen-tap",
                "title": "Đếm số dòng khác rỗng trong tệp",
                "prompt": 'Tệp ảo "ghichu.txt" đã có sẵn (hoặc đọc từ input một đoạn gồm các dòng rồi ghi vào "ghichu.txt"). Hãy ghi số dòng đầu vào vào "ghichu.txt", rồi mở đọc lại "ghichu.txt" để đếm và in ra số dòng khác rỗng.',
                "starterCode": '# Đọc n và n dòng, ghi vào ghichu.txt rồi mở đọc lại để đếm\nn = int(input())\nwith open("ghichu.txt", "w", encoding="utf-8") as f:\n    for _ in range(n):\n        f.write(input() + "\\n")\n\n# Mở chế độ "r" đếm số dòng khác rỗng và in ra\n',
                "sampleInput": "3\nXin chao\n\nPython",
                "virtualFiles": {"ghichu.txt": ""},
                "tests": [
                    {"input": "3\nXin chao\n\nPython", "expected": "2", "description": "3 dòng, 1 dòng trống → 2"},
                    {"input": "2\nDong 1\nDong 2", "expected": "2", "description": "2 dòng đầy đủ"},
                    {"input": "2\n   \n   ", "expected": "0", "description": "Biên: toàn dòng trống"}
                ],
                "hints": [
                    "Mở ghichu.txt chế độ 'r', duyệt for line in f: nếu line.strip() != '' thì tăng dem.",
                    'dem = 0\nwith open("ghichu.txt", "r", encoding="utf-8") as f:\n    for line in f:\n        if line.strip() != "":\n            dem += 1\nprint(dem)',
                    "line.strip() bỏ cả dấu cách và ký tự xuống dòng \\n."
                ],
                "solutionCode": 'n = int(input())\nwith open("ghichu.txt", "w", encoding="utf-8") as f:\n    for _ in range(n):\n        f.write(input() + "\\n")\n\ndem = 0\nwith open("ghichu.txt", "r", encoding="utf-8") as f:\n    for line in f:\n        if line.strip() != "":\n            dem += 1\nprint(dem)',
                "solutionExplanation": "Thực hành trọn quy trình ghi tệp 'w' và đọc từng dòng 'r'."
            },
            {
                "id": "lt-73-2",
                "level": "luyen-tap",
                "title": "Ghi nối thêm vào nhật ký bằng chế độ 'a'",
                "prompt": 'Tệp "nhatky.txt" khởi đầu có sẵn 1 dòng "Ngay 1". Nhập 1 dòng ghi chú mới từ input, dùng chế độ "a" ghi nối thêm dòng đó vào cuối "nhatky.txt", rồi đọc và in toàn bộ tệp.',
                "starterCode": 'them = input()\nwith open("nhatky.txt", "w", encoding="utf-8") as f:\n    f.write("Ngay 1\\n")\n# Dùng chế độ "a" ghi thêm dòng mới rồi đọc in toàn bộ\n',
                "sampleInput": "Ngay 2: Hoc tep",
                "virtualFiles": {"nhatky.txt": "Ngay 1\n"},
                "tests": [
                    {"input": "Ngay 2: Hoc tep", "expected": "Ngay 1\nNgay 2: Hoc tep", "description": "Nối thêm dòng thứ 2"},
                    {"input": "Hoc Python", "expected": "Ngay 1\nHoc Python", "description": "Giữ nguyên dòng 1"},
                    {"input": "Xong!", "expected": "Ngay 1\nXong!", "description": "Nối chuỗi ngắn"}
                ],
                "hints": [
                    'Mở với chế độ "a": f.write(them + "\\n").',
                    'with open("nhatky.txt", "a", encoding="utf-8") as f:\n    f.write(them + "\\n")\nwith open("nhatky.txt", "r", encoding="utf-8") as f:\n    print(f.read().strip())',
                    'Chế độ "a" bảo toàn dòng "Ngay 1" cũ!'
                ],
                "solutionCode": 'them = input()\nwith open("nhatky.txt", "w", encoding="utf-8") as f:\n    f.write("Ngay 1\\n")\nwith open("nhatky.txt", "a", encoding="utf-8") as f:\n    f.write(them + "\\n")\nwith open("nhatky.txt", "r", encoding="utf-8") as f:\n    print(f.read().strip())',
                "solutionExplanation": 'Dùng chế độ "a" để thêm dữ liệu mới mà không xóa dữ liệu cũ.'
            },
            {
                "id": "nc-73-1",
                "level": "nang-cao",
                "title": "Đọc INP, ghi OUT kiểu đề thi HSG",
                "prompt": 'Đọc 1 dòng số nguyên từ input và lưu vào tệp "TONG.INP". Sau đó viết đúng phần xử lý kiểu đề thi: đọc các số từ "TONG.INP", ghi tổng của chúng vào "TONG.OUT", rồi đọc lại "TONG.OUT" và in ra màn hình.',
                "starterCode": '# Tạo tệp TONG.INP từ input\nwith open("TONG.INP", "w", encoding="utf-8") as f:\n    f.write(input())\n\n# 1. Đọc từ TONG.INP -> tính tổng -> ghi ra TONG.OUT\n# 2. Đọc TONG.OUT và in ra màn hình\n',
                "sampleInput": "10 25 15",
                "virtualFiles": {"TONG.INP": "10 25 15"},
                "tests": [
                    {"input": "10 25 15", "expected": "50", "description": "Tổng 50"},
                    {"input": "-5 5 100", "expected": "100", "description": "Có số âm"},
                    {"input": "7", "expected": "7", "description": "Biên: 1 số"}
                ],
                "hints": [
                    "Đọc bằng nums = list(map(int, f.read().split())).",
                    'with open("TONG.INP", "r", encoding="utf-8") as f:\n    tong = sum(map(int, f.read().split()))\nwith open("TONG.OUT", "w", encoding="utf-8") as f:\n    f.write(str(tong))\nwith open("TONG.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())',
                    "Đây chính là khung đọc/ghi tệp chuẩn cho mọi kỳ thi Tin học THCS!"
                ],
                "solutionCode": 'with open("TONG.INP", "w", encoding="utf-8") as f:\n    f.write(input())\n\nwith open("TONG.INP", "r", encoding="utf-8") as f:\n    tong = sum(map(int, f.read().split()))\n\nwith open("TONG.OUT", "w", encoding="utf-8") as f:\n    f.write(str(tong))\n\nwith open("TONG.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())',
                "solutionExplanation": "Đọc INP bằng f.read().split(), tính toán rồi ghi str(tong) ra OUT."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "with open()", "content": 'Tự động đóng tệp; luôn kèm encoding="utf-8".'},
                {"title": "3 chế độ", "content": '"r" đọc, "w" ghi mới (xóa cũ!), "a" ghi nối cuối.'},
                {"title": "Đề thi HSG", "content": "Đọc tệp .INP bằng f.read().split(), ghi kết quả ra .OUT."}
            ],
            "selfCheck": [
                {"question": 'Mở tệp đang có sẵn dữ liệu bằng chế độ "w" sẽ làm gì?', "options": ["Giữ nguyên dữ liệu cũ", "Xóa sạch dữ liệu cũ", "Báo lỗi", "Chỉ cho đọc"], "answerIndex": 1, "explanation": '"w" luôn xóa trắng nội dung cũ.'},
                {"question": "f.write(50) bị lỗi gì?", "options": ["TypeError (write chỉ nhận chuỗi str)", "NameError", "KeyError", "Không lỗi"], "answerIndex": 0, "explanation": "Phải viết f.write(str(50))."},
                {"question": 'Mở tệp chưa tồn tại bằng chế độ "r" gây lỗi gì?', "options": ["FileNotFoundError", "ZeroDivisionError", "SyntaxError", "Tự tạo tệp mới"], "answerIndex": 0, "explanation": 'Chế độ "r" yêu cầu tệp đã tồn tại.'},
                {"question": "Hàm nào đọc toàn bộ nội dung tệp thành một chuỗi duy nhất?", "options": ["f.read()", "f.write()", "f.close()", "f.open()"], "answerIndex": 0, "explanation": "f.read() trả về toàn bộ văn bản trong tệp."},
                {"question": "Ký tự nào biểu diễn xuống dòng khi ghi vào tệp?", "options": ["/n", "\\n", "<br>", "endl"], "answerIndex": 1, "explanation": "Ký tự xuống dòng là \\n."}
            ]
        }
    })
]

if __name__ == "__main__":
    for rel, data in LESSONS:
        write_lesson(rel, data)
    print(f"Generated {len(LESSONS)} lessons (Chapters 4-7).")
