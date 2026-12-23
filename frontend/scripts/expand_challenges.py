"""
Idempotent enrichment script adding +93 distinct, lesson-specific coding challenges
(Debug `sua-loi`, Complete-the-Code `hoan-thien`, and Real-World `luyen-tap`/`nang-cao`)
and +62 extra Apply drills across ALL 31 core lessons in Chapters 0-8.
"""
import json
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"


def mk_ex(eid, level, title, prompt, starter, sample_in, tests, hints, sol, exp, vfiles=None, turtle=False):
    obj = {
        "id": eid,
        "level": level,
        "title": title,
        "prompt": prompt,
        "starterCode": starter,
        "sampleInput": sample_in,
        "tests": tests,
        "hints": hints,
        "solutionCode": sol,
        "solutionExplanation": exp
    }
    if vfiles:
        obj["virtualFiles"] = vfiles
    if turtle:
        obj["useTurtle"] = True
    return obj


# 31 lessons -> each gets 3 new distinct coding challenges (sua-loi + hoan-thien + extra challenge) & 2 extra apply exercises!
EXPANSIONS = {
    "0.1": {
        "apply": [
            {"id": "ad-01-4", "type": "mcq", "prompt": "Trong thuật toán nấu cơm, bước nào KHÔNG THỂ làm trước bước 'Vo gạo'?", "options": ["Đong gạo vào nồi", "Bấm nút nấu chín", "Lấy nồi", "Rửa tay"], "answerIndex": 1, "hints": ["Chưa vo gạo và đổ nước thì không thể bấm nấu chín."], "explanation": "Thứ tự bước sai sẽ hỏng kết quả thuật toán."},
            {"id": "ad-01-5", "type": "mcq", "prompt": "Đầu vào (Input) của thuật toán tính diện tích hình chữ nhật là gì?", "options": ["Diện tích", "Chiều dài và chiều rộng", "Tên học sinh", "Màu sắc"], "answerIndex": 1, "hints": ["Cần biết 2 kích thước nào để nhân với nhau?"], "explanation": "Chiều dài và chiều rộng là dữ liệu đầu vào."}
        ],
        "coding": [
            mk_ex("sl-01-1", "sua-loi", "Sửa thứ tự thuật toán pha trà",
                  "Đoạn code dưới đây đang in sai thứ tự các bước pha trà! Hãy sắp lại đúng thứ tự: 1. Cho tra -> 2. Rot nuoc soi -> 3. Thuong thuc.",
                  'print("2. Rot nuoc soi")\nprint("3. Thuong thuc")\nprint("1. Cho tra")\n', "",
                  [{"input": "", "expected": "1. Cho tra\n2. Rot nuoc soi\n3. Thuong thuc", "description": "Đúng thứ tự 1 -> 2 -> 3"},
                   {"input": "", "expected": "1. Cho tra\n2. Rot nuoc soi\n3. Thuong thuc", "description": "Đủ 3 dòng"},
                   {"input": "", "expected": "1. Cho tra\n2. Rot nuoc soi\n3. Thuong thuc", "description": "Đúng chính tả"}],
                  ["Đưa dòng 1 lên đầu tiên.", 'print("1. Cho tra")\nprint("2. Rot nuoc soi")\nprint("3. Thuong thuc")', "Python chạy lệnh lần lượt từ trên xuống dưới."],
                  'print("1. Cho tra")\nprint("2. Rot nuoc soi")\nprint("3. Thuong thuc")', "Sắp xếp đúng trình tự các bước của thuật toán."),
            mk_ex("ht-01-1", "hoan-thien", "Hoàn thiện thuật toán tìm số nhỏ nhất trong 3 số",
                  "Nhập 3 số nguyên a, b, c (3 dòng). Hoàn thiện phần `# TODO` để in ra số nhỏ nhất.",
                  "a = int(input())\nb = int(input())\nc = int(input())\nnho_nhat = a\n# TODO: so sánh nho_nhat với b và c\n\nprint(nho_nhat)\n", "8\n3\n5",
                  [{"input": "8\n3\n5", "expected": "3", "description": "3 nhỏ nhất"},
                   {"input": "-2\n-9\n0", "expected": "-9", "description": "Số âm"},
                   {"input": "4\n4\n4", "expected": "4", "description": "Biên: 3 số bằng nhau"}],
                  ["Dùng 2 lệnh if kiểm tra b < nho_nhat và c < nho_nhat.", "if b < nho_nhat:\n    nho_nhat = b\nif c < nho_nhat:\n    nho_nhat = c", "Cập nhật dần giá trị nhỏ nhất."],
                  "a = int(input())\nb = int(input())\nc = int(input())\nnho_nhat = a\nif b < nho_nhat:\n    nho_nhat = b\nif c < nho_nhat:\n    nho_nhat = c\nprint(nho_nhat)", "Giả sử a nhỏ nhất rồi so với b và c."),
            mk_ex("tt-01-1", "nang-cao", "Thử thách: Đổi 2 chai nước (tư duy bước trung gian)",
                  "Cho 2 số nguyên a, b (2 dòng). In ra 2 dòng: dòng 1 là giá trị trước khi đổi 'Truoc: a b', dòng 2 là sau khi đổi chỗ 'Sau: b a'.",
                  "a = int(input())\nb = int(input())\n", "10\n25",
                  [{"input": "10\n25", "expected": "Truoc: 10 25\nSau: 25 10", "description": "10 và 25"},
                   {"input": "0\n7", "expected": "Truoc: 0 7\nSau: 7 0", "description": "Có số 0"},
                   {"input": "5\n5", "expected": "Truoc: 5 5\nSau: 5 5", "description": "Hai số bằng nhau"}],
                  ["In Truoc trước, đổi chỗ a và b bằng biến tạm, rồi in Sau.", 'print("Truoc:", a, b)\ntam = a\na = b\nb = tam\nprint("Sau:", a, b)', "Minh họa rõ trạng thái đầu vào và đầu ra."],
                  'a = int(input())\nb = int(input())\nprint("Truoc:", a, b)\ntam = a\na = b\nb = tam\nprint("Sau:", a, b)', "Lưu bước trung gian bằng biến tạm.")
        ]
    },
    "0.2": {
        "apply": [
            {"id": "ad-02-4", "type": "mcq", "prompt": 'Lệnh nào in ra chính xác chữ: I\'m 12?', "options": ['print("I\'m 12")', "print('I'm 12')", "print(I'm 12)", 'Print("I\'m 12")'], "answerIndex": 0, "hints": ["Bên trong có nháy đơn thì bên ngoài bọc nháy kép!"], "explanation": 'Bọc nháy kép bên ngoài giúp giữ nguyên dấu nháy đơn bên trong.'},
            {"id": "ad-02-5", "type": "predict", "prompt": 'Kết quả của print("A" + "B") là gì?', "code": 'print("A" + "B")', "acceptedAnswers": ["AB"], "placeholder": "Nhập chuỗi...", "hints": ["Dấu + nối liền hai chuỗi không thêm dấu cách."], "explanation": 'Ghép "A" và "B" thành "AB".'}
        ],
        "coding": [
            mk_ex("sl-02-1", "sua-loi", "Sửa 3 lỗi trong chương trình chào hỏi",
                  "Đoạn code dưới đây có lỗi viết hoa, thiếu ngoặc và thiếu dấu nháy. Hãy sửa để in đúng 2 dòng:\nXin chao Python\nChuc hoc tot!",
                  'Print("Xin chao Python")\nprint(Chuc hoc tot!)\n', "",
                  [{"input": "", "expected": "Xin chao Python\nChuc hoc tot!", "description": "Đúng 2 dòng"},
                   {"input": "", "expected": "Xin chao Python\nChuc hoc tot!", "description": "Sửa Print thành print"},
                   {"input": "", "expected": "Xin chao Python\nChuc hoc tot!", "description": "Bọc dấu nháy đầy đủ"}],
                  ["Đổi Print thành print viết thường và bọc chuỗi thứ hai trong nháy kép.", 'print("Xin chao Python")\nprint("Chuc hoc tot!")', "Sửa NameError và SyntaxError."],
                  'print("Xin chao Python")\nprint("Chuc hoc tot!")', "print viết thường và chuỗi đặt trong cặp dấu nháy."),
            mk_ex("ht-02-1", "hoan-thien", "Hoàn thiện bảng thực đơn 3 món",
                  "Hoàn thiện code để in đúng 3 dòng thực đơn:\n=== MENU ===\n1. Pho bo\n2. Banh mi",
                  'print("=== MENU ===")\n# TODO: in thêm 2 dòng món ăn\n', "",
                  [{"input": "", "expected": "=== MENU ===\n1. Pho bo\n2. Banh mi", "description": "Đủ 3 dòng"},
                   {"input": "", "expected": "=== MENU ===\n1. Pho bo\n2. Banh mi", "description": "Đúng số thứ tự"},
                   {"input": "", "expected": "=== MENU ===\n1. Pho bo\n2. Banh mi", "description": "Đúng chính tả"}],
                  ["Thêm 2 lệnh print cho 2 món.", 'print("=== MENU ===")\nprint("1. Pho bo")\nprint("2. Banh mi")', "Mỗi lệnh print tự xuống dòng."],
                  'print("=== MENU ===")\nprint("1. Pho bo")\nprint("2. Banh mi")', "In tuần tự từng dòng của thực đơn."),
            mk_ex("tt-02-1", "nang-cao", "Thử thách: Vẽ hình ngôi nhà ASCII",
                  "In ra ngôi nhà nhỏ gồm đúng 4 dòng:\n  /\\\n /  \\\n+----+\n|    |",
                  '# Lưu ý: muốn in 1 dấu \\ trong chuỗi phải viết \\\\\n', "",
                  [{"input": "", "expected": "  /\\\n /  \\\n+----+\n|    |", "description": "Đúng hình ngôi nhà", "checkMode": "exact"},
                   {"input": "", "expected": "  /\\\n /  \\\n+----+\n|    |", "description": "Mái nhà cân đối"},
                   {"input": "", "expected": "  /\\\n /  \\\n+----+\n|    |", "description": "Thân nhà 4 dấu cách"}],
                  ["Dùng \\\\ để in ra một dấu gạch chéo ngược \\.", 'print("  /\\\\")\nprint(" /  \\\\")\nprint("+----+")\nprint("|    |")', "Ký tự thoát \\\\ biểu diễn 1 dấu \\ thật."],
                  'print("  /\\\\")\nprint(" /  \\\\")\nprint("+----+")\nprint("|    |")', "Escaping dấu gạch ngược bằng \\\\.")
        ]
    },
    "1.1": {
        "apply": [
            {"id": "ad-11-4", "type": "predict", "prompt": "Sau 3 dòng lệnh sau, b bằng mấy?", "code": "a = 5\nb = a\na = 100\nprint(b)", "acceptedAnswers": ["5"], "placeholder": "Nhập số...", "hints": ["Sửa a sau đó không làm đổi giá trị số nguyên đã cất trong b!"], "explanation": "b giữ giá trị 5 đã được sao chép từ a lúc dòng 2."},
            {"id": "ad-11-5", "type": "mcq", "prompt": "Tên biến nào sau đây vi phạm quy tắc Python?", "options": ["diem_tb", "_x", "lop-6a", "so2"], "answerIndex": 2, "hints": ["Dấu gạch ngang '-' bị hiểu là phép trừ!"], "explanation": "Tên biến chỉ dùng gạch dưới _, không dùng gạch ngang -."}
        ],
        "coding": [
            mk_ex("sl-11-1", "sua-loi", "Sửa lỗi hoán đổi bị mất giá trị",
                  "Đoạn code dưới bị sai nên sau khi chạy cả hai số đều giống nhau! Hãy sửa để đổi chỗ a và b đúng.",
                  "a = int(input())\nb = int(input())\na = b\nb = a\nprint(a, b)\n", "4\n9",
                  [{"input": "4\n9", "expected": "9 4", "description": "4 và 9 -> 9 4"},
                   {"input": "-1\n8", "expected": "8 -1", "description": "Có số âm"},
                   {"input": "0\n5", "expected": "5 0", "description": "Có số 0"}],
                  ["Dùng a, b = b, a hoặc thêm biến tạm tam = a.", "a, b = b, a", "Gán trực tiếp a = b làm mất giá trị cũ của a."],
                  "a = int(input())\nb = int(input())\na, b = b, a\nprint(a, b)", "Dùng gán đồng thời a, b = b, a."),
            mk_ex("ht-11-1", "hoan-thien", "Hoàn thiện bộ đếm điểm bóng rổ",
                  "Nhập số quả 2 điểm (x) và số quả 3 điểm (y) trên 2 dòng. Hoàn thiện để tính tổng điểm và in ra.",
                  "x = int(input())\ny = int(input())\n# TODO: tính tong_diem từ x và y\n\nprint(tong_diem)\n", "4\n2",
                  [{"input": "4\n2", "expected": "14", "description": "4*2 + 2*3 = 14"},
                   {"input": "0\n0", "expected": "0", "description": "Biên: 0 quả"},
                   {"input": "5\n3", "expected": "19", "description": "10 + 9 = 19"}],
                  ["tong_diem = x * 2 + y * 3.", "tong_diem = x * 2 + y * 3", "Tính tổng từ 2 biến."],
                  "x = int(input())\ny = int(input())\ntong_diem = x * 2 + y * 3\nprint(tong_diem)", "Đặt tên biến rõ nghĩa giúp code dễ hiểu."),
            mk_ex("tt-11-1", "luyen-tap", "Thử thách: Đổi chỗ không dùng biến tạm bằng cộng trừ",
                  "Nhập 2 số nguyên a, b (2 dòng). Hoán đổi a và b rồi in tổng (a + b) trên dòng 1 và cặp (a, b) sau khi đổi trên dòng 2.",
                  "a = int(input())\nb = int(input())\n", "7\n3",
                  [{"input": "7\n3", "expected": "10\n3 7", "description": "7 và 3"},
                   {"input": "-5\n5", "expected": "0\n5 -5", "description": "Tổng bằng 0"},
                   {"input": "12\n20", "expected": "32\n20 12", "description": "Hai số dương"}],
                  ["Hoán đổi a, b = b, a rồi in a + b và in a, b.", "a, b = b, a\nprint(a + b)\nprint(a, b)", "In hai dòng theo đúng thứ tự yêu cầu."],
                  "a = int(input())\nb = int(input())\na, b = b, a\nprint(a + b)\nprint(a, b)", "Luyện gán biến và hiển thị kết quả.")
        ]
    },
    "1.2": {
        "apply": [
            {"id": "ad-12-4", "type": "predict", "prompt": 'Kết quả của str(2) + str(5) là gì?', "acceptedAnswers": ["25", '"25"'], "placeholder": "Nhập kết quả...", "hints": ["str(2) là '2', nối với '5'."], "explanation": 'Ghép 2 chuỗi tạo thành "25".'},
            {"id": "ad-12-5", "type": "mcq", "prompt": "Giá trị bool(0) trong Python trả về gì?", "options": ["True", "False", "0", "Lỗi"], "answerIndex": 1, "hints": ["Số 0 tương ứng với Sai (False), số khác 0 là Đúng (True)."], "explanation": "bool(0) là False."}
        ],
        "coding": [
            mk_ex("sl-12-1", "sua-loi", "Sửa lỗi TypeError khi ghép số và chữ",
                  "Code dưới báo TypeError vì cộng str với int. Hãy sửa để nhập tên (dòng 1) và số quyển vở (dòng 2), in: '<Ten> co <So> quyen vo'.",
                  'ten = input()\nso = int(input())\nprint(ten + " co " + so + " quyen vo")\n', "Lan\n5",
                  [{"input": "Lan\n5", "expected": "Lan co 5 quyen vo", "description": "Lan có 5 quyển"},
                   {"input": "Nam\n0", "expected": "Nam co 0 quyen vo", "description": "Biên: 0 quyển"},
                   {"input": "An\n12", "expected": "An co 12 quyen vo", "description": "12 quyển"}],
                  ["Đổi so thành str(so) khi nối bằng dấu +.", 'print(ten + " co " + str(so) + " quyen vo")', "Ép kiểu int -> str."],
                  'ten = input()\nso = int(input())\nprint(ten + " co " + str(so) + " quyen vo")', "Dùng str(so) để nối chuỗi hợp lệ."),
            mk_ex("ht-12-1", "hoan-thien", "Hoàn thiện tính tổng 2 số thực nhập từ chuỗi",
                  "Nhập 2 chuỗi số thực (2 dòng). Hoàn thiện để in tổng nguyên (bỏ phần thập phân của tổng).",
                  "s1 = input()\ns2 = input()\n# TODO: đổi sang float, cộng lại rồi lấy int()\n", "2.7\n3.6",
                  [{"input": "2.7\n3.6", "expected": "6", "description": "2.7 + 3.6 = 6.3 -> 6"},
                   {"input": "1.2\n1.2", "expected": "2", "description": "2.4 -> 2"},
                   {"input": "5\n4.9", "expected": "9", "description": "9.9 -> 9"}],
                  ["t = float(s1) + float(s2), sau đó in int(t).", "print(int(float(s1) + float(s2)))", "Cộng dưới dạng float trước rồi mới ép int."],
                  "s1 = input()\ns2 = input()\nprint(int(float(s1) + float(s2)))", "Kết hợp float() và int()."),
            mk_ex("tt-12-1", "nang-cao", "Thử thách: Nhân bản chuỗi theo số nguyên",
                  "Nhập một chuỗi s (dòng 1) và số nguyên dương k (dòng 2). In ra chuỗi s lặp lại đúng k lần liền nhau (ví dụ 'Ha' và 3 -> 'HaHaHa').",
                  "s = input()\nk = int(input())\n", "Ha\n3",
                  [{"input": "Ha\n3", "expected": "HaHaHa", "description": "Lặp 3 lần"},
                   {"input": "*\n5", "expected": "*****", "description": "5 dấu sao"},
                   {"input": "Py\n1", "expected": "Py", "description": "Biên: 1 lần"}],
                  ["Trong Python, chuỗi * số_nguyên sẽ lặp chuỗi đó k lần!", "print(s * k)", "Chỉ 1 phép nhân str * int!"],
                  "s = input()\nk = int(input())\nprint(s * k)", "Phép nhân giữa str và int lặp chuỗi rất tiện.")
        ]
    },
    "1.3": {
        "apply": [
            {"id": "ad-13-4", "type": "predict", "prompt": 'Kết quả của f"{5:.1f}" là gì?', "acceptedAnswers": ["5.0"], "placeholder": "Nhập kết quả...", "hints": [".1f luôn hiển thị đúng 1 chữ số sau dấu chấm."], "explanation": "5.0."},
            {"id": "ad-13-5", "type": "mcq", "prompt": 'print(1, 2, sep=":") in ra gì?', "options": ["1 2:", "1:2", ":1:2:", "1 : 2"], "answerIndex": 1, "hints": ["sep đặt giữa các giá trị."], "explanation": "1:2."}
        ],
        "coding": [
            mk_ex("sl-13-1", "sua-loi", "Sửa lỗi quên chữ f trong f-string",
                  "Đoạn code dưới đang in nguyên chữ {ten} và {diem}! Hãy sửa để nhập tên (dòng 1) và điểm số thực (dòng 2) rồi in: 'Ban <Ten> dat <Diem:.1f> diem'.",
                  'ten = input()\ndiem = float(input())\nprint("Ban {ten} dat {diem:.1f} diem")\n', "Minh\n8.75",
                  [{"input": "Minh\n8.75", "expected": "Ban Minh dat 8.8 diem", "description": "Làm tròn 1 chữ số"},
                   {"input": "An\n9", "expected": "Ban An dat 9.0 diem", "description": "9 -> 9.0"},
                   {"input": "Hoa\n10", "expected": "Ban Hoa dat 10.0 diem", "description": "Biên 10.0"}],
                  ["Thêm chữ f ngay trước dấu nháy mở của chuỗi.", 'print(f"Ban {ten} dat {diem:.1f} diem")', "f-string kích hoạt việc thay thế biến trong {}."],
                  'ten = input()\ndiem = float(input())\nprint(f"Ban {ten} dat {diem:.1f} diem")', "Đặt tiền tố f trước dấu nháy."),
            mk_ex("ht-13-1", "hoan-thien", "Hoàn thiện in ngày tháng năm với sep",
                  "Nhập ngày, tháng, năm (3 dòng số nguyên). Hoàn thiện lệnh print dùng sep='/' để in dạng ngay/thang/nam.",
                  "d = int(input())\nm = int(input())\ny = int(input())\n# TODO: in bằng 1 lệnh print có sep='/'\n", "23\n12\n2026",
                  [{"input": "23\n12\n2026", "expected": "23/12/2026", "description": "23/12/2026"},
                   {"input": "1\n1\n2025", "expected": "1/1/2025", "description": "1/1/2025"},
                   {"input": "30\n4\n1975", "expected": "30/4/1975", "description": "30/4/1975"}],
                  ['Truyền sep="/" vào lệnh print(d, m, y, ...).', 'print(d, m, y, sep="/")', "sep đổi dấu cách mặc định thành '/'."],
                  'd = int(input())\nm = int(input())\ny = int(input())\nprint(d, m, y, sep="/")', "Sử dụng tham số sep."),
            mk_ex("tt-13-1", "luyen-tap", "Thử thách: Đổi nhiệt độ C sang độ F",
                  "Nhập nhiệt độ C (số thực). Đổi sang độ F theo công thức F = C * 9 / 5 + 32 và in làm tròn 2 chữ số thập phân.",
                  "c = float(input())\n", "0",
                  [{"input": "0", "expected": "32.00", "description": "0°C = 32.00°F"},
                   {"input": "100", "expected": "212.00", "description": "100°C = 212.00°F"},
                   {"input": "36.5", "expected": "97.70", "description": "Thân nhiệt 36.5°C"}],
                  ["Tính f = c * 9 / 5 + 32 rồi in f'{f:.2f}'.", 'f = c * 9 / 5 + 32\nprint(f"{f:.2f}")', "Ứng dụng công thức Vật lý với f-string."],
                  'c = float(input())\nf = c * 9 / 5 + 32\nprint(f"{f:.2f}")', "Áp dụng công thức và định dạng 2 chữ số.")
        ]
    },
    "1.4": {
        "apply": [
            {"id": "ad-14-4", "type": "predict", "prompt": "Kết quả của 2 ** 3 ** 2 (ưu tiên từ phải sang trái) là gì? (Tính 3**2 trước!)", "acceptedAnswers": ["512"], "placeholder": "Nhập số...", "hints": ["3 ** 2 = 9, sau đó 2 ** 9 = 512."], "explanation": "Lũy thừa ** kết hợp từ phải sang trái: 2 ** (3 ** 2) = 512."},
            {"id": "ad-14-5", "type": "predict", "prompt": "Giá trị của 100 % 10 là bao nhiêu?", "acceptedAnswers": ["0"], "placeholder": "Nhập số...", "hints": ["100 chia hết cho 10."], "explanation": "Chia hết nên số dư bằng 0."}
        ],
        "coding": [
            mk_ex("sl-14-1", "sua-loi", "Sửa lỗi chia lấy nguyên bị ra số thực",
                  "Có n viên bi chia đều cho 4 bạn. Code dưới dùng '/' nên ra số thập phân! Hãy sửa để in số bi nguyên mỗi bạn nhận được.",
                  "n = int(input())\nprint(n / 4)\n", "15",
                  [{"input": "15", "expected": "3", "description": "15 // 4 = 3"},
                   {"input": "8", "expected": "2", "description": "8 // 4 = 2"},
                   {"input": "3", "expected": "0", "description": "Biên: 3 // 4 = 0"}],
                  ["Đổi / thành // để chia lấy phần nguyên.", "print(n // 4)", "// luôn trả về thương nguyên."],
                  "n = int(input())\nprint(n // 4)", "Dùng // thay cho /."),
            mk_ex("ht-14-1", "hoan-thien", "Hoàn thiện tính số trang sách cần in",
                  "Có n bài tập, mỗi trang in tối đa k bài (n >= 1, k >= 1, 2 dòng). Hoàn thiện công thức tính số trang tối thiểu cần dùng (mẹo: (n + k - 1) // k!).",
                  "n = int(input())\nk = int(input())\n# TODO: tính số trang tối thiểu cần dùng\n", "10\n3",
                  [{"input": "10\n3", "expected": "4", "description": "10 bài, 3 bài/trang -> 4 trang"},
                   {"input": "9\n3", "expected": "3", "description": "Biên chia hết: 9/3 = 3 trang"},
                   {"input": "1\n5", "expected": "1", "description": "Biên: 1 bài -> 1 trang"}],
                  ["Công thức làm tròn lên nguyên cực hay: (n + k - 1) // k!", "print((n + k - 1) // k)", "Tránh được cả if lẫn số thực!"],
                  "n = int(input())\nk = int(input())\nprint((n + k - 1) // k)", "Mẹo chia nguyên làm tròn lên rất phổ biến trong thi Tin học."),
            mk_ex("tt-14-1", "nang-cao", "Thử thách: Đảo ngược số có 3 chữ số",
                  "Nhập số nguyên dương n có đúng 3 chữ số (100..999, chữ số cuối khác 0). Tách chữ số bằng // và % rồi in số đảo ngược của n.",
                  "n = int(input())\n", "475",
                  [{"input": "475", "expected": "574", "description": "475 -> 574"},
                   {"input": "123", "expected": "321", "description": "123 -> 321"},
                   {"input": "901", "expected": "109", "description": "Biên có chữ số 0 ở giữa"}],
                  ["a = n // 100, b = (n // 10) % 10, c = n % 10 -> số đảo là c * 100 + b * 10 + a.", "a = n // 100\nb = (n // 10) % 10\nc = n % 10\nprint(c * 100 + b * 10 + a)", "Ghép ngược 3 chữ số lại thành số nguyên mới."],
                  "n = int(input())\na = n // 100\nb = (n // 10) % 10\nc = n % 10\nprint(c * 100 + b * 10 + a)", "Tách và ghép ngược 3 chữ số bằng // và %.")
        ]
    },
    "2.1": {
        "apply": [
            {"id": "ad-21-4", "type": "predict", "prompt": "Kết quả của (3 <= 3) and (4 != 5) là gì?", "acceptedAnswers": ["True"], "placeholder": "True hoặc False", "hints": ["Cả hai vế đều Đúng."], "explanation": "True and True -> True."},
            {"id": "ad-21-5", "type": "predict", "prompt": "Kết quả của (7 % 2 == 0) or (7 > 5) là gì?", "acceptedAnswers": ["True"], "placeholder": "True hoặc False", "hints": ["False or True bằng gì?"], "explanation": "Chỉ cần 1 vế True thì phép or là True."}
        ],
        "coding": [
            mk_ex("sl-21-1", "sua-loi", "Sửa lỗi dùng dấu = thay cho == và thiếu vế and",
                  "Sửa đoạn code dưới để kiểm tra số nguyên n chia hết cho cả 2 và 5 (in True hoặc False).",
                  "n = int(input())\nprint(n % 2 = 0 and 5 == 0)\n", "20",
                  [{"input": "20", "expected": "True", "description": "20 chia hết cả 2 và 5"},
                   {"input": "15", "expected": "False", "description": "Chỉ chia hết 5"},
                   {"input": "0", "expected": "True", "description": "Biên: 0"}],
                  ["Dùng == và viết đủ n % 5 == 0.", "print(n % 2 == 0 and n % 5 == 0)", "Mỗi vế của and phải là một điều kiện hoàn chỉnh."],
                  "n = int(input())\nprint(n % 2 == 0 and n % 5 == 0)", "Sửa dấu == và viết đủ điều kiện thứ hai."),
            mk_ex("ht-21-1", "hoan-thien", "Hoàn thiện điều kiện vé miễn phí",
                  "Khách được miễn vé vào bảo tàng nếu tuổi < 6 HOẶC tuổi >= 65. Nhập tuổi t, in True nếu được miễn, ngược lại False.",
                  "t = int(input())\n# TODO: dùng toán tử or\n", "5",
                  [{"input": "5", "expected": "True", "description": "Trẻ em dưới 6 tuổi"},
                   {"input": "65", "expected": "True", "description": "Biên: đúng 65 tuổi"},
                   {"input": "20", "expected": "False", "description": "Tuổi 20 không miễn"}],
                  ["Ghép t < 6 và t >= 65 bằng or.", "print(t < 6 or t >= 65)", "Dùng or cho điều kiện 'hoặc'."],
                  "t = int(input())\nprint(t < 6 or t >= 65)", "Sử dụng toán tử logic or."),
            mk_ex("tt-21-1", "nang-cao", "Thử thách: Kiểm tra 3 số lập thành cấp số cộng",
                  "Nhập 3 số nguyên a, b, c (3 dòng). In True nếu a, b, c theo đúng thứ tự lập thành cấp số cộng (tức b - a == c - b), ngược lại in False.",
                  "a = int(input())\nb = int(input())\nc = int(input())\n", "3\n6\n9",
                  [{"input": "3\n6\n9", "expected": "True", "description": "3, 6, 9 bước +3"},
                   {"input": "10\n5\n0", "expected": "True", "description": "Bước âm -5"},
                   {"input": "1\n2\n4", "expected": "False", "description": "Không đều"}],
                  ["Kiểm tra b - a == c - b.", "print(b - a == c - b)", "Khoảng cách liên tiếp bằng nhau."],
                  "a = int(input())\nb = int(input())\nc = int(input())\nprint(b - a == c - b)", "Biểu thức so sánh hiệu hai cặp liên tiếp.")
        ]
    },
    "2.2": {
        "apply": [
            {"id": "ad-22-4", "type": "predict", "prompt": "Nếu x = 3, đoạn code sau in mấy dòng?", "code": 'x = 3\nif x > 5:\n    print("A")\nprint("B")', "acceptedAnswers": ["1", "1 dòng"], "placeholder": "Nhập số dòng...", "hints": ["print('B') nằm ngoài if nên vẫn chạy!"], "explanation": "Chỉ in 1 dòng là B."},
            {"id": "ad-22-5", "type": "fill", "prompt": "Điền dấu còn thiếu ở cuối dòng: if n % 2 == 0___", "acceptedAnswers": [":"], "placeholder": "1 ký tự...", "hints": ["Dấu hai chấm."], "explanation": "Cuối dòng if luôn có dấu :."}
        ],
        "coding": [
            mk_ex("sl-22-1", "sua-loi", "Sửa lỗi thiếu dấu hai chấm và thụt lề",
                  "Sửa đoạn code dưới để nhập số nguyên n: nếu n >= 0 in 'Khong am', ngược lại in 'So am'.",
                  'n = int(input())\nif n >= 0\nprint("Khong am")\nelse\nprint("So am")\n', "-3",
                  [{"input": "-3", "expected": "So am", "description": "Số âm"},
                   {"input": "0", "expected": "Khong am", "description": "Biên: 0 là không âm"},
                   {"input": "7", "expected": "Khong am", "description": "Số dương"}],
                  ["Thêm dấu : sau if và else, thụt vào 4 dấu cách cho 2 lệnh print.", 'if n >= 0:\n    print("Khong am")\nelse:\n    print("So am")', "Sửa SyntaxError và IndentationError."],
                  'n = int(input())\nif n >= 0:\n    print("Khong am")\nelse:\n    print("So am")', "Đúng dấu : và thụt lề 4 dấu cách."),
            mk_ex("ht-22-1", "hoan-thien", "Hoàn thiện tính tiền giảm giá hóa đơn",
                  "Nhập tổng tiền T (số nguyên). Nếu T >= 200000 thì giảm 20000, ngược lại giữ nguyên. In số tiền phải trả.",
                  "T = int(input())\n# TODO: dùng if để giảm giá khi T >= 200000\n\nprint(T)\n", "250000",
                  [{"input": "250000", "expected": "230000", "description": "Đủ điều kiện giảm 20000"},
                   {"input": "200000", "expected": "180000", "description": "Biên đúng 200000"},
                   {"input": "150000", "expected": "150000", "description": "Chưa đủ giảm"}],
                  ["if T >= 200000: T -= 20000.", "if T >= 200000:\n    T -= 20000", "Không cần else vì không giảm thì giữ nguyên T."],
                  "T = int(input())\nif T >= 200000:\n    T -= 20000\nprint(T)", "Dùng if đơn khi chỉ cần xử lý 1 nhánh."),
            mk_ex("tt-22-1", "nang-cao", "Thử thách: Số chẵn nhỏ nhất >= n",
                  "Nhập một số nguyên n. Nếu n đã chẵn thì in n, nếu n lẻ thì in n + 1.",
                  "n = int(input())\n", "7",
                  [{"input": "7", "expected": "8", "description": "7 lẻ -> 8"},
                   {"input": "6", "expected": "6", "description": "6 chẵn -> 6"},
                   {"input": "-3", "expected": "-2", "description": "Biên số âm: -3 lẻ -> -2"}],
                  ["Kiểm tra n % 2 == 0.", "if n % 2 == 0:\n    print(n)\nelse:\n    print(n + 1)", "Đúng với cả số nguyên âm!"],
                  "n = int(input())\nif n % 2 == 0:\n    print(n)\nelse:\n    print(n + 1)", "Rẽ nhánh dựa vào tính chẵn lẻ.")
        ]
    },
    "2.3": {
        "apply": [
            {"id": "ad-23-4", "type": "mcq", "prompt": "Trong 1 tháng dương lịch, tháng nào có thể có 28 hoặc 29 ngày?", "options": ["Tháng 1", "Tháng 2", "Tháng 4", "Tháng 12"], "answerIndex": 1, "hints": ["Tháng đặc biệt của năm nhuận."], "explanation": "Tháng 2 có 29 ngày vào năm nhuận và 28 ngày vào năm thường."},
            {"id": "ad-23-5", "type": "predict", "prompt": "Nếu n = 15, đoạn code sau in gì?", "code": 'n = 15\nif n % 3 == 0:\n    print("A")\nelif n % 5 == 0:\n    print("B")', "acceptedAnswers": ["A"], "placeholder": "A hay B?", "hints": ["Gặp điều kiện đúng đầu tiên thì dừng!"], "explanation": "15 chia hết cho 3 nên in A rồi thoát luôn, không xét elif."}
        ],
        "coding": [
            mk_ex("sl-23-1", "sua-loi", "Sửa lỗi thứ tự điều kiện phân loại nhiệt độ",
                  "Code dưới bị đặt sai thứ tự nên 38°C lại in 'Mat me'! Hãy sửa để: >= 35 in 'Nong', >= 20 in 'Mat me', còn lại in 'Lanh'.",
                  't = int(input())\nif t >= 20:\n    print("Mat me")\nelif t >= 35:\n    print("Nong")\nelse:\n    print("Lanh")\n', "38",
                  [{"input": "38", "expected": "Nong", "description": "38°C -> Nong"},
                   {"input": "25", "expected": "Mat me", "description": "25°C -> Mat me"},
                   {"input": "15", "expected": "Lanh", "description": "15°C -> Lanh"}],
                  ["Đưa điều kiện t >= 35 lên đầu tiên trước t >= 20!", 'if t >= 35:\n    print("Nong")\nelif t >= 20:\n    print("Mat me")\nelse:\n    print("Lanh")', "Xếp ngưỡng cao lên trước."],
                  't = int(input())\nif t >= 35:\n    print("Nong")\nelif t >= 20:\n    print("Mat me")\nelse:\n    print("Lanh")', "Đảo đúng thứ tự từ cao xuống thấp."),
            mk_ex("ht-23-1", "hoan-thien", "Hoàn thiện bài toán FizzBuzz mini",
                  "Nhập số nguyên dương n. Nếu chia hết cho cả 3 và 5 in 'FizzBuzz', chỉ chia hết cho 3 in 'Fizz', chỉ chia hết cho 5 in 'Buzz', còn lại in chính số n.",
                  "n = int(input())\n# TODO: chú ý đặt điều kiện chia hết cả 3 và 5 lên đầu!\n", "15",
                  [{"input": "15", "expected": "FizzBuzz", "description": "Chia hết cả 3 và 5"},
                   {"input": "9", "expected": "Fizz", "description": "Chỉ chia hết 3"},
                   {"input": "10", "expected": "Buzz", "description": "Chỉ chia hết 5"},
                   {"input": "7", "expected": "7", "description": "Không chia hết"}],
                  ["Kiểm tra n % 15 == 0 trước tiên.", 'if n % 15 == 0: print("FizzBuzz")\nelif n % 3 == 0: print("Fizz")\nelif n % 5 == 0: print("Buzz")\nelse: print(n)', "Bài phỏng vấn lập trình kinh điển!"],
                  'n = int(input())\nif n % 15 == 0:\n    print("FizzBuzz")\nelif n % 3 == 0:\n    print("Fizz")\nelif n % 5 == 0:\n    print("Buzz")\nelse:\n    print(n)', "Xét điều kiện hẹp nhất (chia hết 15) đầu tiên."),
            mk_ex("tt-23-1", "nang-cao", "Thử thách: Số ngày trong tháng",
                  "Nhập tháng m (1..12) và năm y (2 dòng). In ra số ngày của tháng m trong năm y (nhớ tính năm nhuận cho tháng 2!).",
                  "m = int(input())\ny = int(input())\n", "2\n2024",
                  [{"input": "2\n2024", "expected": "29", "description": "Tháng 2 năm nhuận"},
                   {"input": "2\n2023", "expected": "28", "description": "Tháng 2 năm thường"},
                   {"input": "4\n2026", "expected": "30", "description": "Tháng 4 có 30 ngày"},
                   {"input": "7\n2026", "expected": "31", "description": "Tháng 7 có 31 ngày"}],
                  ["Tháng 4, 6, 9, 11 có 30 ngày; tháng 2 có 29 nếu nhuận ngược lại 28; còn lại 31.", "if m in (4, 6, 9, 11): print(30)\nelif m == 2:\n    nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n    print(29 if nhuan else 28)\nelse: print(31)", "Kết hợp if–elif–else và công thức năm nhuận."],
                  "m = int(input())\ny = int(input())\nif m in (4, 6, 9, 11):\n    print(30)\nelif m == 2:\n    if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):\n        print(29)\n    else:\n        print(28)\nelse:\n    print(31)", "Phân loại tháng bằng if–elif–else lồng nhau.")
        ]
    },
    "3.1": {
        "apply": [
            {"id": "ad-31-4", "type": "predict", "prompt": "range(5, 1, -1) có bao nhiêu phần tử?", "acceptedAnswers": ["4"], "placeholder": "Nhập số lượng...", "hints": ["5, 4, 3, 2 (không lấy 1)."], "explanation": "Gồm 4 số: 5, 4, 3, 2."},
            {"id": "ad-31-5", "type": "fill", "prompt": "Điền bước nhảy để in 0, 5, 10, 15: range(0, 16, ___)", "acceptedAnswers": ["5"], "placeholder": "Nhập bước nhảy...", "hints": ["Mỗi số cách nhau 5 đơn vị."], "explanation": "Bước nhảy là 5."}
        ],
        "coding": [
            mk_ex("sl-31-1", "sua-loi", "Sửa lỗi thiếu số cuối n trong range",
                  "Code dưới muốn tính tổng 1 + 2 + ... + n nhưng bị thiếu mất số n! Hãy sửa lại cho đúng.",
                  "n = int(input())\ntong = 0\nfor i in range(1, n):\n    tong += i\nprint(tong)\n", "5",
                  [{"input": "5", "expected": "15", "description": "1+2+3+4+5 = 15"},
                   {"input": "1", "expected": "1", "description": "Biên: n = 1"},
                   {"input": "10", "expected": "55", "description": "n = 10 -> 55"}],
                  ["range(1, n) dừng ở n - 1, phải sửa thành range(1, n + 1).", "for i in range(1, n + 1):", "Lỗi off-by-one phổ biến nhất với range()."],
                  "n = int(input())\ntong = 0\nfor i in range(1, n + 1):\n    tong += i\nprint(tong)", "Đổi cận trên thành n + 1."),
            mk_ex("ht-31-1", "hoan-thien", "Hoàn thiện đếm ngược phóng tên lửa",
                  "Nhập số nguyên dương n. Hoàn thiện vòng for với bước âm để in từ n xuống 1 (mỗi số 1 dòng), cuối cùng in 'Phong!'.",
                  'n = int(input())\n# TODO: for i in range(...)\n\nprint("Phong!")\n', "3",
                  [{"input": "3", "expected": "3\n2\n1\nPhong!", "description": "Đếm ngược 3..1"},
                   {"input": "1", "expected": "1\nPhong!", "description": "Biên: n = 1"},
                   {"input": "5", "expected": "5\n4\n3\n2\n1\nPhong!", "description": "5..1"}],
                  ["Dùng range(n, 0, -1).", 'for i in range(n, 0, -1):\n    print(i)\nprint("Phong!")', "Cận dừng 0 để lấy được số 1."],
                  'n = int(input())\nfor i in range(n, 0, -1):\n    print(i)\nprint("Phong!")', "Vòng for với bước âm -1."),
            mk_ex("tt-31-1", "luyen-tap", "Thử thách: Tổng bình phương 1² + 2² + ... + n²",
                  "Nhập số nguyên dương n. Tính và in tổng 1² + 2² + ... + n².",
                  "n = int(input())\n", "3",
                  [{"input": "3", "expected": "14", "description": "1 + 4 + 9 = 14"},
                   {"input": "1", "expected": "1", "description": "Biên: 1"},
                   {"input": "5", "expected": "55", "description": "1+4+9+16+25 = 55"}],
                  ["Mỗi lượt cộng i * i vào biến tong.", "tong = 0\nfor i in range(1, n + 1):\n    tong += i * i\nprint(tong)", "Luyện cộng dồn biểu thức trong for."],
                  "n = int(input())\ntong = 0\nfor i in range(1, n + 1):\n    tong += i * i\nprint(tong)", "Cộng dồn i * i qua từng lượt lặp.")
        ]
    },
    "3.2": {
        "apply": [
            {"id": "ad-32-4", "type": "predict", "prompt": "Có bao nhiêu số lẻ từ 1 đến 9 (gồm cả 1 và 9)?", "acceptedAnswers": ["5"], "placeholder": "Nhập số...", "hints": ["1, 3, 5, 7, 9."], "explanation": "Có 5 số lẻ."},
            {"id": "ad-32-5", "type": "mcq", "prompt": "Số nguyên tố chẵn duy nhất là số nào?", "options": ["0", "2", "4", "Không có"], "answerIndex": 1, "hints": ["Mọi số chẵn > 2 đều chia hết cho 2."], "explanation": "Số 2 là số nguyên tố chẵn duy nhất."}
        ],
        "coding": [
            mk_ex("sl-32-1", "sua-loi", "Sửa lỗi khởi tạo biến tích bằng 0",
                  "Code tính lũy thừa a^b dưới đây luôn in 0! Hãy sửa lỗi khởi tạo để tính đúng a^b (với b >= 0) bằng vòng lặp.",
                  "a = int(input())\nb = int(input())\nkq = 0\nfor _ in range(b):\n    kq *= a\nprint(kq)\n", "2\n5",
                  [{"input": "2\n5", "expected": "32", "description": "2^5 = 32"},
                   {"input": "7\n0", "expected": "1", "description": "Biên: 7^0 = 1"},
                   {"input": "3\n4", "expected": "81", "description": "3^4 = 81"}],
                  ["Phép nhân phải khởi tạo kq = 1!", "kq = 1", "Khi b = 0, kq giữ nguyên 1 -> 7^0 = 1 chính xác!"],
                  "a = int(input())\nb = int(input())\nkq = 1\nfor _ in range(b):\n    kq *= a\nprint(kq)", "Khởi tạo tích từ 1."),
            mk_ex("ht-32-1", "hoan-thien", "Hoàn thiện tính tổng các ước dương của n",
                  "Nhập số nguyên dương n. Hoàn thiện vòng for để tính và in tổng TẤT CẢ các ước dương của n (gồm cả 1 và n).",
                  "n = int(input())\ntong = 0\n# TODO: duyệt i từ 1 đến n, nếu n % i == 0 thì cộng vào tong\n\nprint(tong)\n", "6",
                  [{"input": "6", "expected": "12", "description": "1+2+3+6 = 12"},
                   {"input": "1", "expected": "1", "description": "Biên: 1"},
                   {"input": "10", "expected": "18", "description": "1+2+5+10 = 18"}],
                  ["Duyệt range(1, n + 1), kiểm tra n % i == 0.", "for i in range(1, n + 1):\n    if n % i == 0:\n        tong += i", "Cộng dồn mọi ước của n."],
                  "n = int(input())\ntong = 0\nfor i in range(1, n + 1):\n    if n % i == 0:\n        tong += i\nprint(tong)", "Tích lũy các ước thỏa điều kiện chia hết."),
            mk_ex("tt-32-1", "luyen-tap", "Thử thách: Đếm số chia hết cho 4 trong [a, b]",
                  "Nhập 2 số nguyên a, b (a <= b, 2 dòng). Đếm và in số lượng số nguyên trong đoạn [a, b] chia hết cho 4.",
                  "a = int(input())\nb = int(input())\n", "1\n12",
                  [{"input": "1\n12", "expected": "3", "description": "4, 8, 12 -> 3"},
                   {"input": "5\n7", "expected": "0", "description": "Biên: không có số nào"},
                   {"input": "0\n8", "expected": "3", "description": "0, 4, 8 -> 3"}],
                  ["Dùng biến đếm dem = 0, duyệt range(a, b + 1).", "dem = 0\nfor i in range(a, b + 1):\n    if i % 4 == 0:\n        dem += 1\nprint(dem)", "Luyện biến đếm kết hợp điều kiện."],
                  "a = int(input())\nb = int(input())\ndem = 0\nfor i in range(a, b + 1):\n    if i % 4 == 0:\n        dem += 1\nprint(dem)", "Đếm từng số thỏa i % 4 == 0.")
        ]
    },
    "3.3": {
        "apply": [
            {"id": "ad-33-4", "type": "predict", "prompt": "Đoạn code sau lặp mấy lần?", "code": "x = 1\nwhile x < 10:\n    x *= 2", "acceptedAnswers": ["4"], "placeholder": "Nhập số lượt...", "hints": ["1 -> 2 -> 4 -> 8 -> 16 (dừng)."], "explanation": "Lặp 4 lần (x nhận 1, 2, 4, 8 rồi thành 16)."},
            {"id": "ad-33-5", "type": "mcq", "prompt": "Để tính tổng các chữ số của số nguyên dương n bằng while, mỗi lượt ta lấy chữ số cuối bằng phép nào?", "options": ["n // 10", "n % 10", "n * 10", "n - 10"], "answerIndex": 1, "hints": ["Chia lấy dư cho 10."], "explanation": "n % 10 lấy chữ số cuối, n //= 10 bỏ chữ số cuối."}
        ],
        "coding": [
            mk_ex("sl-33-1", "sua-loi", "Sửa lỗi vòng while lặp vô hạn",
                  "Code dưới bị thiếu cập nhật biến i nên lặp vô hạn! Hãy sửa để tính tổng 1 + 2 + ... + n bằng vòng while.",
                  "n = int(input())\ntong = 0\ni = 1\nwhile i <= n:\n    tong += i\n    # Thiếu lệnh tăng i!\nprint(tong)\n", "5",
                  [{"input": "5", "expected": "15", "description": "n = 5 -> 15"},
                   {"input": "0", "expected": "0", "description": "Biên: n = 0"},
                   {"input": "10", "expected": "55", "description": "n = 10 -> 55"}],
                  ["Thêm i += 1 bên trong vòng while.", "i += 1", "Luôn cập nhật biến điều kiện trong while!"],
                  "n = int(input())\ntong = 0\ni = 1\nwhile i <= n:\n    tong += i\n    i += 1\nprint(tong)", "Thêm i += 1 để vòng while dừng an toàn."),
            mk_ex("ht-33-1", "hoan-thien", "Hoàn thiện tính tổng chữ số bằng while",
                  "Nhập số nguyên không âm n. Hoàn thiện vòng while để tính tổng tất cả các chữ số của n.",
                  "n = int(input())\ntong = 0\nwhile n > 0:\n    # TODO: cộng chữ số cuối vào tong rồi bỏ chữ số cuối\n    pass\nprint(tong)\n", "2026",
                  [{"input": "2026", "expected": "10", "description": "2+0+2+6 = 10"},
                   {"input": "0", "expected": "0", "description": "Biên: 0"},
                   {"input": "999", "expected": "27", "description": "27"}],
                  ["tong += n % 10 và n //= 10.", "tong += n % 10\nn //= 10", "Mỗi lượt lấy % 10 rồi chia nguyên // 10."],
                  "n = int(input())\ntong = 0\nwhile n > 0:\n    tong += n % 10\n    n //= 10\nprint(tong)", "Tách từng chữ số bằng while."),
            mk_ex("tt-33-1", "nang-cao", "Thử thách: Tìm lũy thừa nhỏ nhất của 2 lớn hơn hoặc bằng n",
                  "Nhập số nguyên dương n. Dùng vòng while tìm và in số dạng 2^k nhỏ nhất sao cho 2^k >= n.",
                  "n = int(input())\n", "10",
                  [{"input": "10", "expected": "16", "description": "2^4 = 16 >= 10"},
                   {"input": "8", "expected": "8", "description": "Biên: 8 đã là 2^3"},
                   {"input": "1", "expected": "1", "description": "Biên: 2^0 = 1"}],
                  ["Khởi tạo p = 1; while p < n: p *= 2.", "p = 1\nwhile p < n:\n    p *= 2\nprint(p)", "Nhân đôi liên tiếp cho tới khi >= n."],
                  "n = int(input())\np = 1\nwhile p < n:\n    p *= 2\nprint(p)", "Vòng while cực gọn khi chưa biết trước số mũ k.")
        ]
    },
    "3.4": {
        "apply": [
            {"id": "ad-34-4", "type": "predict", "prompt": "Đoạn code dưới đây in ra tổng bằng mấy?", "code": "s = 0\nfor i in range(1, 6):\n    if i % 2 == 0:\n        continue\n    s += i\nprint(s)", "acceptedAnswers": ["9"], "placeholder": "Nhập tổng...", "hints": ["Bỏ qua số chẵn 2, 4 -> cộng 1 + 3 + 5."], "explanation": "1 + 3 + 5 = 9."},
            {"id": "ad-34-5", "type": "mcq", "prompt": "Để in ma trận 5 hàng × 3 cột dấu #, vòng for ngoài lặp mấy lần?", "options": ["3", "5", "8", "15"], "answerIndex": 1, "hints": ["Vòng ngoài quản lý số hàng."], "explanation": "5 hàng nên vòng ngoài lặp 5 lần."}
        ],
        "coding": [
            mk_ex("sl-34-1", "sua-loi", "Sửa lỗi thiếu lệnh xuống dòng khi vẽ hình chữ nhật sao",
                  "Code dưới in tất cả dấu * dính thành 1 dòng! Hãy sửa để nhập r (hàng) và c (cột) trên 2 dòng và in hình chữ nhật r hàng × c cột dấu * (liền nhau, không dấu cách).",
                  'r = int(input())\nc = int(input())\nfor i in range(r):\n    for j in range(c):\n        print("*", end="")\n', "2\n4",
                  [{"input": "2\n4", "expected": "****\n****", "description": "2 hàng × 4 cột"},
                   {"input": "3\n1", "expected": "*\n*\n*", "description": "Biên: 1 cột"},
                   {"input": "1\n5", "expected": "*****", "description": "Biên: 1 hàng"}],
                  ["Thêm print() sau vòng for trong (thụt ngang hàng với for j).", 'for i in range(r):\n    for j in range(c):\n        print("*", end="")\n    print()', "print() giúp xuống dòng mới sau mỗi hàng."],
                  'r = int(input())\nc = int(input())\nfor i in range(r):\n    for j in range(c):\n        print("*", end="")\n    print()', "Thêm lệnh print() cuối mỗi vòng ngoài."),
            mk_ex("ht-34-1", "hoan-thien", "Hoàn thiện tổng các số trước khi gặp số âm (dùng break)",
                  "Nhập liên tiếp các số nguyên (mỗi số 1 dòng). Cộng dồn cho đến khi gặp số âm (< 0) thì dừng ngay bằng break và in tổng.",
                  "tong = 0\nwhile True:\n    x = int(input())\n    # TODO: nếu x < 0 thì break, ngược lại cộng vào tong\n\nprint(tong)\n", "4\n6\n-1",
                  [{"input": "4\n6\n-1", "expected": "10", "description": "4 + 6 rồi dừng ở -1"},
                   {"input": "-5", "expected": "0", "description": "Biên: gặp số âm ngay đầu"},
                   {"input": "0\n3\n7\n-2", "expected": "10", "description": "Có số 0"}],
                  ["if x < 0: break; tong += x.", "if x < 0:\n    break\ntong += x", "break thoát vòng while True tức thì."],
                  "tong = 0\nwhile True:\n    x = int(input())\n    if x < 0:\n        break\n    tong += x\nprint(tong)", "Đọc luồng dữ liệu dừng bằng điều kiện lính canh."),
            mk_ex("tt-34-1", "nang-cao", "Thử thách: Tam giác số tăng dần",
                  "Nhập số nguyên dương n. In n dòng, dòng thứ i in các số từ 1 đến i cách nhau bởi 1 dấu cách (ví dụ n=3:\n1\n1 2\n1 2 3).",
                  "n = int(input())\n", "3",
                  [{"input": "3", "expected": "1\n1 2\n1 2 3", "description": "n = 3"},
                   {"input": "1", "expected": "1", "description": "Biên: n = 1"},
                   {"input": "4", "expected": "1\n1 2\n1 2 3\n1 2 3 4", "description": "n = 4"}],
                  ["Dùng 2 vòng lặp lồng hoặc print(*range(1, i + 1)).", "for i in range(1, n + 1):\n    print(*range(1, i + 1))", "Rất gọn và không bị thừa dấu cách cuối dòng!"],
                  "n = int(input())\nfor i in range(1, n + 1):\n    print(*range(1, i + 1))", "Vòng lặp lồng tạo mẫu tam giác số.")
        ]
    },
    "4.1": {
        "apply": [
            {"id": "ad-41-4", "type": "predict", "prompt": 'Cho s = "PYTHON". Kết quả của s[:2] + s[-2:] là gì?', "acceptedAnswers": ["PYON"], "placeholder": "Nhập chuỗi...", "hints": ["2 ký tự đầu + 2 ký tự cuối."], "explanation": "PY + ON = PYON."},
            {"id": "ad-41-5", "type": "predict", "prompt": 'len("") (chuỗi rỗng) bằng mấy?', "acceptedAnswers": ["0"], "placeholder": "Nhập số...", "hints": ["Không có ký tự nào."], "explanation": "Độ dài chuỗi rỗng là 0."}
        ],
        "coding": [
            mk_ex("sl-41-1", "sua-loi", "Sửa lỗi sửa trực tiếp ký tự chuỗi (TypeError)",
                  "Code dưới muốn đổi ký tự đầu của chuỗi s thành chữ 'P' nhưng báo lỗi vì chuỗi bất biến! Hãy sửa lại cho đúng.",
                  's = input()\ns[0] = "P"\nprint(s)\n', "cython",
                  [{"input": "cython", "expected": "Python", "description": "cython -> Python"},
                   {"input": "a", "expected": "P", "description": "Biên: 1 ký tự"},
                   {"input": "jython", "expected": "Python", "description": "jython -> Python"}],
                  ['Tạo chuỗi mới bằng "P" + s[1:].', 's = "P" + s[1:]\nprint(s)', "Chuỗi bất biến nên phải ghép lát cắt tạo chuỗi mới."],
                  's = input()\ns = "P" + s[1:]\nprint(s)', "Dùng slicing s[1:] để tạo chuỗi mới."),
            mk_ex("ht-41-1", "hoan-thien", "Hoàn thiện trích xuất ký tự ở vị trí chẵn",
                  "Nhập chuỗi s. Hoàn thiện bằng lát cắt s[...] để in các ký tự nằm ở chỉ số chẵn (0, 2, 4, ...).",
                  "s = input()\n# TODO: dùng cắt chuỗi bước nhảy 2\n", "ABCDEF",
                  [{"input": "ABCDEF", "expected": "ACE", "description": "0, 2, 4 -> ACE"},
                   {"input": "P", "expected": "P", "description": "Biên: 1 ký tự"},
                   {"input": "0123456", "expected": "0246", "description": "7 ký tự"}],
                  ["s[::2] lấy từ đầu đến cuối với bước nhảy 2.", "print(s[::2])", "Cú pháp s[::k] rất ngắn gọn."],
                  "s = input()\nprint(s[::2])", "Cắt lát chuỗi với bước nhảy 2."),
            mk_ex("tt-41-1", "luyen-tap", "Thử thách: Lấy 3 ký tự giữa hoặc đảo nửa sau",
                  "Nhập chuỗi s có độ dài chẵn (>= 2). Cắt chuỗi làm 2 nửa bằng nhau rồi in nửa sau ghép trước nửa đầu (ví dụ 'PYTHON' -> 'HONPYT').",
                  "s = input()\n", "PYTHON",
                  [{"input": "PYTHON", "expected": "HONPYT", "description": "PYT | HON -> HONPYT"},
                   {"input": "AB", "expected": "BA", "description": "Biên: 2 ký tự"},
                   {"input": "12345678", "expected": "56781234", "description": "8 ký tự"}],
                  ["mid = len(s) // 2; in s[mid:] + s[:mid].", "mid = len(s) // 2\nprint(s[mid:] + s[:mid])", "Cắt đôi chuỗi bằng // 2."],
                  "s = input()\nmid = len(s) // 2\nprint(s[mid:] + s[:mid])", "Luyện thành thạo slicing s[mid:] và s[:mid].")
        ]
    },
    "4.2": {
        "apply": [
            {"id": "ad-42-4", "type": "predict", "prompt": '"hoc python".title() cho chuỗi nào?', "acceptedAnswers": ["Hoc Python"], "placeholder": "Nhập chuỗi...", "hints": ["Viết hoa chữ cái đầu mỗi từ."], "explanation": '"Hoc Python".'},
            {"id": "ad-42-5", "type": "mcq", "prompt": '"12a".isdigit() trả về gì?', "options": ["True", "False", "12", "Lỗi"], "answerIndex": 1, "hints": ["Có chữ 'a' không phải chữ số."], "explanation": "isdigit() chỉ True khi TẤT CẢ ký tự đều là chữ số."}
        ],
        "coding": [
            mk_ex("sl-42-1", "sua-loi", "Sửa lỗi quên gán lại kết quả phương thức chuỗi",
                  "Code dưới gọi .strip() và .upper() nhưng không gán lại nên đầu ra không đổi! Hãy sửa để cắt khoảng trắng thừa hai đầu và đổi thành chữ in hoa.",
                  "s = input()\ns.strip()\ns.upper()\nprint(s)\n", "  python  ",
                  [{"input": "  python  ", "expected": "PYTHON", "description": "Cắt dấu cách & in hoa"},
                   {"input": "Tin Hoc", "expected": "TIN HOC", "description": "Giữ dấu cách giữa"},
                   {"input": "   a   ", "expected": "A", "description": "Biên: 1 chữ cái"}],
                  ["Gán lại: s = s.strip().upper().", "s = s.strip().upper()\nprint(s)", "Phương thức chuỗi luôn trả về chuỗi mới."],
                  "s = input()\ns = s.strip().upper()\nprint(s)", "Chuỗi bất biến nên phải gán kết quả lại cho biến."),
            mk_ex("ht-42-1", "hoan-thien", "Hoàn thiện thay thế từ cấm bằng dấu ***",
                  "Nhập một câu s. Hoàn thiện để thay mọi từ 'xau' (chữ thường) thành '***' bằng replace().",
                  's = input()\n# TODO: dùng .replace()\n', "thoi tiet xau qua",
                  [{"input": "thoi tiet xau qua", "expected": "thoi tiet *** qua", "description": "Thay 1 lần"},
                   {"input": "xau va xau", "expected": "*** va ***", "description": "Thay nhiều lần"},
                   {"input": "dep qua", "expected": "dep qua", "description": "Biên: không có từ cần thay"}],
                  ['s.replace("xau", "***").', 'print(s.replace("xau", "***"))', "replace() tự thay tất cả các chỗ khớp."],
                  's = input()\nprint(s.replace("xau", "***"))', "Sử dụng phương thức replace()."),
            mk_ex("tt-42-1", "nang-cao", "Thử thách: Tạo chữ viết tắt tên (Acronym)",
                  "Nhập một cụm từ gồm nhiều từ (có thể dư dấu cách, ví dụ '  hoc sinh   gioi  '). In ra chuỗi chữ cái đầu viết hoa của từng từ (ví dụ 'HSG').",
                  "s = input()\n", "  hoc sinh   gioi  ",
                  [{"input": "  hoc sinh   gioi  ", "expected": "HSG", "description": "HSG"},
                   {"input": "Ai Robotic Center", "expected": "ARC", "description": "ARC"},
                   {"input": "python", "expected": "P", "description": "Biên: 1 từ"}],
                  ["Tách từ bằng s.split(), lấy w[0].upper() của từng từ rồi ghép bằng ''.join(...).", 'print("".join(w[0].upper() for w in s.split()))', "Kết hợp split(), upper() và join() cực đẹp."],
                  's = input()\nprint("".join(w[0].upper() for w in s.split()))', "Tách từ rồi lấy ký tự đầu in hoa.")
        ]
    },
    "5.1": {
        "apply": [
            {"id": "ad-51-4", "type": "predict", "prompt": "Sau a = [1, 2, 3]; a.insert(1, 9), giá trị của a[1] là mấy?", "acceptedAnswers": ["9"], "placeholder": "Nhập số...", "hints": ["insert(1, 9) chèn 9 vào đúng chỉ số 1."], "explanation": "a trở thành [1, 9, 2, 3] nên a[1] = 9."},
            {"id": "ad-51-5", "type": "mcq", "prompt": "Toán tử nào kiểm tra số 5 có nằm trong danh sách a không?", "options": ["5 in a", "a has 5", "a.contains(5)", "5 == a"], "answerIndex": 0, "hints": ["Từ khóa 2 chữ cái trong tiếng Anh nghĩa là 'trong'."], "explanation": "5 in a trả về True hoặc False."}
        ],
        "coding": [
            mk_ex("sl-51-1", "sua-loi", "Sửa lỗi a = a.append(x) ra None",
                  "Code dưới bị in ra None vì viết a = a.append(x)! Hãy sửa để nhập dãy số (dòng 1) và số x (dòng 2), thêm x vào cuối dãy rồi in các số cách nhau bởi dấu cách.",
                  "a = list(map(int, input().split()))\nx = int(input())\na = a.append(x)\nprint(*a)\n", "1 2 3\n4",
                  [{"input": "1 2 3\n4", "expected": "1 2 3 4", "description": "Thêm 4 vào cuối"},
                   {"input": "9\n0", "expected": "9 0", "description": "Biên: 1 phần tử + 0"},
                   {"input": "-1 -2\n5", "expected": "-1 -2 5", "description": "Có số âm"}],
                  ["Chỉ gọi a.append(x), KHÔNG gán a = a.append(x)!", "a.append(x)\nprint(*a)", "append() sửa trực tiếp trên list a."],
                  "a = list(map(int, input().split()))\nx = int(input())\na.append(x)\nprint(*a)", "Bỏ phép gán a = trước append()."),
            mk_ex("ht-51-1", "hoan-thien", "Hoàn thiện chèn phần tử vào đầu và xóa phần tử cuối",
                  "Nhập 1 dòng số nguyên (ít nhất 1 số). Chèn số 0 vào ĐẦU danh sách (insert), rồi xóa phần tử CUỐI (pop). In các phần tử còn lại.",
                  "a = list(map(int, input().split()))\n# TODO: chèn 0 vào đầu và pop phần tử cuối\n\nprint(*a)\n", "5 6 7",
                  [{"input": "5 6 7", "expected": "0 5 6", "description": "Chèn 0 đầu, bỏ 7 cuối"},
                   {"input": "9", "expected": "0", "description": "Biên: 1 phần tử -> còn 0"},
                   {"input": "1 2", "expected": "0 1", "description": "2 phần tử"}],
                  ["a.insert(0, 0) và a.pop().", "a.insert(0, 0)\na.pop()", "Thực hành insert() và pop() cùng lúc."],
                  "a = list(map(int, input().split()))\na.insert(0, 0)\na.pop()\nprint(*a)", "Kết hợp insert(0, 0) và pop()."),
            mk_ex("tt-51-1", "nang-cao", "Thử thách: Xoay trái danh sách k vị trí",
                  "Dòng 1 nhập danh sách số nguyên a. Dòng 2 nhập số nguyên không âm k. Xoay trái danh sách k bước (ví dụ [1,2,3,4,5] xoay 2 -> [3,4,5,1,2]) và in kết quả.",
                  "a = list(map(int, input().split()))\nk = int(input())\n", "1 2 3 4 5\n2",
                  [{"input": "1 2 3 4 5\n2", "expected": "3 4 5 1 2", "description": "Xoay trái 2 bước"},
                   {"input": "1 2 3\n5", "expected": "3 1 2", "description": "Biên: k > len(a) (5 % 3 = 2)"},
                   {"input": "7 8 9\n0", "expected": "7 8 9", "description": "Biên: k = 0"}],
                  ["Dùng k = k % len(a) rồi ghép lát cắt a[k:] + a[:k]!", "k = k % len(a)\nprint(*(a[k:] + a[:k]))", "Phép % len(a) xử lý gọn cả trường hợp k lớn hơn độ dài dãy!"],
                  "a = list(map(int, input().split()))\nk = int(input()) % len(a)\nprint(*(a[k:] + a[:k]))", "Dùng slicing và phép chia dư xoay mảng trong 2 dòng.")
        ]
    },
    "5.2": {
        "apply": [
            {"id": "ad-52-4", "type": "predict", "prompt": "Kết quả của [x for x in [1, 2, 3, 4] if x > 2] là gì?", "acceptedAnswers": ["[3, 4]"], "placeholder": "[...]", "hints": ["Chỉ giữ các phần tử lớn hơn 2."], "explanation": "[3, 4]."},
            {"id": "ad-52-5", "type": "mcq", "prompt": "Hàm nào trả về giá trị NHỎ NHẤT trong danh sách số a?", "options": ["min(a)", "small(a)", "low(a)", "first(a)"], "answerIndex": 0, "hints": ["Đối ngược với max(a)."], "explanation": "min(a)."}
        ],
        "coding": [
            mk_ex("sl-52-1", "sua-loi", "Sửa lỗi b = a.sort() và dính tham chiếu",
                  "Code dưới muốn giữ nguyên dãy gốc a, đồng thời tạo dãy b tăng dần rồi in dòng 1 là a gốc, dòng 2 là b tăng dần — nhưng đang bị lỗi None! Hãy sửa lại.",
                  "a = list(map(int, input().split()))\nb = a.sort()\nprint(*a)\nprint(*b)\n", "4 1 3 2",
                  [{"input": "4 1 3 2", "expected": "4 1 3 2\n1 2 3 4", "description": "Giữ nguyên a, b đã xếp"},
                   {"input": "5", "expected": "5\n5", "description": "Biên: 1 số"},
                   {"input": "3 2 1", "expected": "3 2 1\n1 2 3", "description": "Đảo ngược"}],
                  ["Dùng b = sorted(a) thay cho b = a.sort()!", "b = sorted(a)", "sorted(a) tạo list mới không làm đổi a."],
                  "a = list(map(int, input().split()))\nb = sorted(a)\nprint(*a)\nprint(*b)", "sorted(a) giữ nguyên danh sách gốc."),
            mk_ex("ht-52-1", "hoan-thien", "Hoàn thiện nhân đôi mọi phần tử bằng list comprehension",
                  "Nhập 1 dòng số nguyên a. Hoàn thiện 1 dòng list comprehension tạo dãy mới gấp đôi từng phần tử và in ra.",
                  "a = list(map(int, input().split()))\n# TODO: kq = [...]\n", "1 3 5",
                  [{"input": "1 3 5", "expected": "2 6 10", "description": "Gấp đôi 1, 3, 5"},
                   {"input": "0 -2", "expected": "0 -4", "description": "Có 0 và số âm"},
                   {"input": "7", "expected": "14", "description": "1 phần tử"}],
                  ["kq = [x * 2 for x in a].", "kq = [x * 2 for x in a]\nprint(*kq)", "Cú pháp list comprehension siêu gọn."],
                  "a = list(map(int, input().split()))\nkq = [x * 2 for x in a]\nprint(*kq)", "Biến đổi danh sách trong 1 dòng."),
            mk_ex("tt-52-1", "nang-cao", "Thử thách: Đếm số phần tử lớn hơn trung bình cộng",
                  "Nhập 1 dòng số nguyên (ít nhất 1 số). Tính trung bình cộng cả dãy rồi đếm xem có bao nhiêu phần tử LỚN HƠN NGHIÊM NGẶT trung bình cộng đó.",
                  "a = list(map(int, input().split()))\n", "2 4 6 8",
                  [{"input": "2 4 6 8", "expected": "2", "description": "TB=5 -> 6, 8 lớn hơn TB"},
                   {"input": "5 5 5", "expected": "0", "description": "Biên: tất cả bằng TB -> 0"},
                   {"input": "1 1 10", "expected": "1", "description": "TB=4 -> chỉ có 10"}],
                  ["tb = sum(a) / len(a), đếm len([x for x in a if x > tb]).", "tb = sum(a) / len(a)\nprint(len([x for x in a if x > tb]))", "Kết hợp sum(), len() và list comprehension."],
                  "a = list(map(int, input().split()))\ntb = sum(a) / len(a)\nprint(len([x for x in a if x > tb]))", "Lọc và đếm phần tử vượt trung bình.")
        ]
    },
    "5.3": {
        "apply": [
            {"id": "ad-53-4", "type": "predict", "prompt": "Bảng vuông 4×4 có bao nhiêu ô tất cả?", "acceptedAnswers": ["16"], "placeholder": "Nhập số ô...", "hints": ["4 × 4."], "explanation": "4 × 4 = 16 ô."},
            {"id": "ad-53-5", "type": "predict", "prompt": "Cho a = [[1, 2], [3, 4]]. Giá trị của a[0][0] + a[1][1] là mấy?", "acceptedAnswers": ["5"], "placeholder": "Nhập tổng...", "hints": ["1 + 4."], "explanation": "Tổng đường chéo chính = 1 + 4 = 5."}
        ],
        "coding": [
            mk_ex("sl-53-1", "sua-loi", "Sửa lỗi tạo bảng 2D bị dính hàng [[0]*n]*n",
                  "Code dưới muốn tạo bảng n×n toàn số 0 rồi đặt đường chéo chính bằng 1, nhưng lại in toàn số 1 vì lỗi [[0]*n]*n! Hãy sửa lại.",
                  "n = int(input())\na = [[0] * n] * n\nfor i in range(n):\n    a[i][i] = 1\nfor hang in a:\n    print(*hang)\n", "3",
                  [{"input": "3", "expected": "1 0 0\n0 1 0\n0 0 1", "description": "Ma trận đơn vị 3×3"},
                   {"input": "1", "expected": "1", "description": "Biên: 1×1"},
                   {"input": "2", "expected": "1 0\n0 1", "description": "2×2"}],
                  ["Thay [[0]*n]*n bằng [[0] * n for _ in range(n)].", "a = [[0] * n for _ in range(n)]", "Tạo n hàng độc lập nhau."],
                  "n = int(input())\na = [[0] * n for _ in range(n)]\nfor i in range(n):\n    a[i][i] = 1\nfor hang in a:\n    print(*hang)", "Cách tạo bảng 2D chuẩn trong Python."),
            mk_ex("ht-53-1", "hoan-thien", "Hoàn thiện tính tổng từng CỘT của bảng",
                  "Dòng 1 nhập m, n. Tiếp m dòng, mỗi dòng n số nguyên. Hoàn thiện để in tổng từng cột trên 1 dòng cách nhau bởi dấu cách.",
                  "m, n = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(m)]\nkq = []\n# TODO: với mỗi cột c từ 0..n-1, tính tổng a[r][c]\n\nprint(*kq)\n", "2 3\n1 2 3\n4 5 6",
                  [{"input": "2 3\n1 2 3\n4 5 6", "expected": "5 7 9", "description": "Cột 0:5, Cột 1:7, Cột 2:9"},
                   {"input": "1 3\n7 8 9", "expected": "7 8 9", "description": "Biên: 1 hàng"},
                   {"input": "3 1\n2\n3\n5", "expected": "10", "description": "Biên: 1 cột"}],
                  ["Duyệt c in range(n), cộng sum(a[r][c] for r in range(m)).", "for c in range(n):\n    kq.append(sum(a[r][c] for r in range(m)))", "Cố định cột c, duyệt r từ 0 đến m-1."],
                  "m, n = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(m)]\nkq = []\nfor c in range(n):\n    kq.append(sum(a[r][c] for r in range(m)))\nprint(*kq)", "Duyệt theo cột của ma trận 2D."),
            mk_ex("tt-53-1", "nang-cao", "Thử thách: Chuyển vị ma trận (đổi hàng thành cột)",
                  "Dòng 1 nhập m, n. Tiếp m dòng, mỗi dòng n số nguyên. In ra ma trận chuyển vị kích thước n×m (hàng r của bảng mới là cột r của bảng cũ).",
                  "m, n = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(m)]\n", "2 3\n1 2 3\n4 5 6",
                  [{"input": "2 3\n1 2 3\n4 5 6", "expected": "1 4\n2 5\n3 6", "description": "2×3 -> 3×2"},
                   {"input": "1 2\n8 9", "expected": "8\n9", "description": "1×2 -> 2×1"},
                   {"input": "2 2\n1 2\n3 4", "expected": "1 3\n2 4", "description": "Bảng vuông 2×2"}],
                  ["Với mỗi cột c trong range(n), in [a[r][c] for r in range(m)].", "for c in range(n):\n    print(*[a[r][c] for r in range(m)])", "Chuyển vị ma trận rất hay gặp trong bài xử lý ảnh/bảng."],
                  "m, n = map(int, input().split())\na = [list(map(int, input().split())) for _ in range(m)]\nfor c in range(n):\n    print(*[a[r][c] for r in range(m)])", "Đổi vai trò chỉ số hàng và cột.")
        ]
    },
    "5.4": {
        "apply": [
            {"id": "ad-54-4", "type": "predict", "prompt": 'Cho d = {"x": 10}. Kết quả của d.get("y", 0) là mấy?', "acceptedAnswers": ["0"], "placeholder": "Nhập số...", "hints": ["Không có khóa 'y' nên trả về giá trị mặc định 0."], "explanation": "d.get('y', 0) trả về 0 mà không gây KeyError."},
            {"id": "ad-54-5", "type": "mcq", "prompt": "Toán tử nào lấy HỢP (tất cả phần tử của cả hai tập) của 2 set s1 và s2?", "options": ["s1 | s2", "s1 & s2", "s1 - s2", "s1 / s2"], "answerIndex": 0, "hints": ["Dấu gạch đứng |."], "explanation": "s1 | s2 là hợp, s1 & s2 là giao, s1 - s2 là hiệu."}
        ],
        "coding": [
            mk_ex("sl-54-1", "sua-loi", "Sửa lỗi KeyError khi tra từ điển",
                  "Code dưới báo KeyError khi khóa k không có trong dict! Hãy sửa dùng .get() để in 0 nếu tên không có trong danh sách điểm.",
                  'diem = {"An": 9, "Binh": 8, "Lan": 10}\nten = input().strip()\nprint(diem[ten])\n', "Minh",
                  [{"input": "An", "expected": "9", "description": "Có trong dict"},
                   {"input": "Minh", "expected": "0", "description": "Không có -> in 0"},
                   {"input": "Lan", "expected": "10", "description": "Có trong dict"}],
                  ["Dùng diem.get(ten, 0).", "print(diem.get(ten, 0))", ".get() tránh hoàn toàn lỗi KeyError."],
                  'diem = {"An": 9, "Binh": 8, "Lan": 10}\nten = input().strip()\nprint(diem.get(ten, 0))', "Tra cứu dict an toàn bằng .get()."),
            mk_ex("ht-54-1", "hoan-thien", "Hoàn thiện tìm phần tử chung của 2 dãy bằng set",
                  "Nhập 2 dòng số nguyên. Dùng set tìm các số xuất hiện ở CẢ HAI dòng, in theo thứ tự tăng dần cách nhau bởi dấu cách (nếu không có in KHONG).",
                  "s1 = set(map(int, input().split()))\ns2 = set(map(int, input().split()))\n# TODO: lấy giao s1 & s2 rồi sắp xếp\n", "1 2 3 4\n3 4 5 6",
                  [{"input": "1 2 3 4\n3 4 5 6", "expected": "3 4", "description": "Chung 3 và 4"},
                   {"input": "1 2\n3 4", "expected": "KHONG", "description": "Biên: không có số chung"},
                   {"input": "5 5 1\n1 5", "expected": "1 5", "description": "Có phần tử lặp"}],
                  ["chung = sorted(s1 & s2).", 'chung = sorted(s1 & s2)\nprint(*chung) if chung else print("KHONG")', "Phép giao & trên set cực nhanh."],
                  's1 = set(map(int, input().split()))\ns2 = set(map(int, input().split()))\nchung = sorted(s1 & s2)\nif chung:\n    print(*chung)\nelse:\n    print("KHONG")', "Dùng giao hai tập hợp s1 & s2."),
            mk_ex("tt-54-1", "nang-cao", "Thử thách: Đếm tần suất từ trong câu",
                  "Nhập 1 câu tiếng Anh (không phân biệt hoa–thường). Dùng dict đếm số lần xuất hiện của từng từ rồi in theo thứ tự A–Z: '<tu> <so_lan>'.",
                  "words = input().lower().split()\n", "Cat dog cat BIRD dog cat",
                  [{"input": "Cat dog cat BIRD dog cat", "expected": "bird 1\ncat 3\ndog 2", "description": "Không phân biệt hoa thường"},
                   {"input": "hi", "expected": "hi 1", "description": "Biên: 1 từ"},
                   {"input": "a b a b", "expected": "a 2\nb 2", "description": "Tần suất bằng nhau"}],
                  ["Dùng dict dem[w] = dem.get(w, 0) + 1 rồi duyệt sorted(dem).", "dem = {}\nfor w in words:\n    dem[w] = dem.get(w, 0) + 1\nfor k in sorted(dem):\n    print(k, dem[k])", "Ứng dụng dict xử lý văn bản thực tế."],
                  "words = input().lower().split()\ndem = {}\nfor w in words:\n    dem[w] = dem.get(w, 0) + 1\nfor k in sorted(dem):\n    print(k, dem[k])", "Chuẩn hóa chữ thường rồi đếm tần suất bằng dict.")
        ]
    },
    "6.1": {
        "apply": [
            {"id": "ad-61-4", "type": "predict", "prompt": "Kết quả của đoạn code sau là gì?", "code": "def f(x):\n    return x + 1\nprint(f(f(3)))", "acceptedAnswers": ["5"], "placeholder": "Nhập số...", "hints": ["f(3) = 4, sau đó f(4) = 5."], "explanation": "Gọi lồng hàm: f(f(3)) = f(4) = 5."},
            {"id": "ad-61-5", "type": "mcq", "prompt": "Dòng lệnh viết SAU lệnh return trong cùng nhánh có chạy không?", "options": ["Có", "Không bao giờ chạy", "Chỉ chạy 1 lần", "Báo lỗi"], "answerIndex": 1, "hints": ["return thoát hàm ngay lập tức."], "explanation": "Các lệnh sau return trong cùng khối không bao giờ được thực thi."}
        ],
        "coding": [
            mk_ex("sl-61-1", "sua-loi", "Sửa lỗi hàm dùng print thay cho return",
                  "Code dưới báo TypeError vì hàm binh_phuong chỉ print mà quên return! Hãy sửa lại để tính và in a² + b².",
                  "def binh_phuong(x):\n    print(x * x)\n\na = int(input())\nb = int(input())\nprint(binh_phuong(a) + binh_phuong(b))\n", "3\n4",
                  [{"input": "3\n4", "expected": "25", "description": "9 + 16 = 25"},
                   {"input": "0\n5", "expected": "25", "description": "Biên: 0"},
                   {"input": "-2\n3", "expected": "13", "description": "4 + 9 = 13"}],
                  ["Đổi print(x * x) thành return x * x.", "def binh_phuong(x):\n    return x * x", "Chỉ hàm có return mới đem kết quả đi cộng tiếp được!"],
                  "def binh_phuong(x):\n    return x * x\n\na = int(input())\nb = int(input())\nprint(binh_phuong(a) + binh_phuong(b))", "Thay print bằng return."),
            mk_ex("ht-61-1", "hoan-thien", "Hoàn thiện hàm trả về nhiều giá trị (min và max)",
                  "Hoàn thiện hàm min_max(ds) trả về cặp (nho_nhat, lon_nhat). Nhập 1 dòng số nguyên và in min và max trên 1 dòng.",
                  "def min_max(ds):\n    # TODO: return min(ds), max(ds)\n    pass\n\na = list(map(int, input().split()))\nlo, hi = min_max(a)\nprint(lo, hi)\n", "4 9 2 7",
                  [{"input": "4 9 2 7", "expected": "2 9", "description": "min=2, max=9"},
                   {"input": "5", "expected": "5 5", "description": "Biên: 1 số"},
                   {"input": "-8 -1 -4", "expected": "-8 -1", "description": "Toàn số âm"}],
                  ["Viết return min(ds), max(ds).", "return min(ds), max(ds)", "Python cho phép 1 hàm trả về nhiều giá trị cùng lúc!"],
                  "def min_max(ds):\n    return min(ds), max(ds)\n\na = list(map(int, input().split()))\nlo, hi = min_max(a)\nprint(lo, hi)", "Giải nén cặp giá trị trả về từ hàm."),
            mk_ex("tt-61-1", "nang-cao", "Thử thách: Đếm số đối xứng trong đoạn [a, b] bằng hàm",
                  "Viết hàm la_doi_xung(n) trả về True nếu n đối xứng. Nhập a, b (2 dòng, 1 <= a <= b). Đếm và in số lượng số đối xứng trong đoạn [a, b].",
                  "def la_doi_xung(n):\n    s = str(n)\n    return s == s[::-1]\n\na = int(input())\nb = int(input())\n", "10\n30",
                  [{"input": "10\n30", "expected": "2", "description": "11 và 22 -> 2"},
                   {"input": "1\n9", "expected": "9", "description": "Biên: mọi số 1 chữ số đều đối xứng"},
                   {"input": "100\n120", "expected": "2", "description": "101 và 111"}],
                  ["Duyệt i từ a đến b, gọi la_doi_xung(i) để đếm.", "dem = 0\nfor i in range(a, b + 1):\n    if la_doi_xung(i):\n        dem += 1\nprint(dem)", "Tái sử dụng hàm kiểm tra trong vòng lặp."],
                  "def la_doi_xung(n):\n    s = str(n)\n    return s == s[::-1]\n\na = int(input())\nb = int(input())\ndem = 0\nfor i in range(a, b + 1):\n    if la_doi_xung(i):\n        dem += 1\nprint(dem)", "Kết hợp hàm kiểm tra và vòng lặp đếm.")
        ]
    },
    "6.2": {
        "apply": [
            {"id": "ad-62-4", "type": "predict", "prompt": "Với def f(a, b=3, c=2): return a + b * c, kết quả của f(1) là mấy?", "acceptedAnswers": ["7"], "placeholder": "Nhập số...", "hints": ["1 + 3 * 2."], "explanation": "1 + 6 = 7."},
            {"id": "ad-62-5", "type": "predict", "prompt": "Với hàm trên, kết quả của f(1, c=5) (truyền theo tên tham số) là mấy?", "acceptedAnswers": ["16"], "placeholder": "Nhập số...", "hints": ["a=1, b=3 (mặc định), c=5 -> 1 + 3 * 5."], "explanation": "1 + 15 = 16."}
        ],
        "coding": [
            mk_ex("sl-62-1", "sua-loi", "Sửa lỗi thứ tự tham số mặc định",
                  "Code dưới báo SyntaxError vì tham số mặc định đứng trước tham số bắt buộc! Hãy sửa để nhập tên (dòng 1) và in 2 dòng: chào mặc định 'Chao <Ten>' và chào 'Hi <Ten>'.",
                  'def chao(loi="Chao", ten):\n    return f"{loi} {ten}"\n\nt = input()\nprint(chao(ten=t))\nprint(chao("Hi", t))\n', "An",
                  [{"input": "An", "expected": "Chao An\nHi An", "description": "Mặc định và tùy chỉnh"},
                   {"input": "Binh", "expected": "Chao Binh\nHi Binh", "description": "Tên Binh"},
                   {"input": "Minh", "expected": "Chao Minh\nHi Minh", "description": "Tên Minh"}],
                  ['Đổi thành def chao(ten, loi="Chao"): và gọi chao(t), chao(t, "Hi").', 'def chao(ten, loi="Chao"):\n    return f"{loi} {ten}"\nt = input()\nprint(chao(t))\nprint(chao(t, "Hi"))', "Tham số mặc định luôn đặt phía sau."],
                  'def chao(ten, loi="Chao"):\n    return f"{loi} {ten}"\n\nt = input()\nprint(chao(t))\nprint(chao(t, "Hi"))', "Đặt tham số bắt buộc trước tham số mặc định."),
            mk_ex("ht-62-1", "hoan-thien", "Hoàn thiện hàm tính tiền ship có mức miễn phí mặc định",
                  "Viết hàm phi_ship(tien_hang, nguong=300000, phi=25000): nếu tien_hang >= nguong trả về 0, ngược lại trả về phi. Nhập tien_hang và in kết quả gọi mặc định.",
                  "def phi_ship(tien_hang, nguong=300000, phi=25000):\n    # TODO\n    pass\n\nt = int(input())\nprint(phi_ship(t))\n", "200000",
                  [{"input": "200000", "expected": "25000", "description": "Chưa đủ freeship"},
                   {"input": "300000", "expected": "0", "description": "Biên: đúng 300000 -> freeship"},
                   {"input": "500000", "expected": "0", "description": "Vượt ngưỡng"}],
                  ["return 0 if tien_hang >= nguong else phi.", "return 0 if tien_hang >= nguong else phi", "Ứng dụng thực tế của tham số mặc định."],
                  "def phi_ship(tien_hang, nguong=300000, phi=25000):\n    return 0 if tien_hang >= nguong else phi\n\nt = int(input())\nprint(phi_ship(t))", "Hàm với 2 tham số mặc định rõ ràng."),
            mk_ex("tt-62-1", "nang-cao", "Thử thách: Hàm cộng dồn điểm thưởng không dùng global",
                  "Nhập điểm đầu d (dòng 1) và danh sách các điểm cộng/trừ trên dòng 2. Viết hàm tinh_tong(d, ds, san=0) cộng từng phần tử vào d, nhưng mỗi bước không cho phép điểm tụt dưới san (mặc định 0). In điểm cuối.",
                  "def tinh_tong(d, ds, san=0):\n    pass\n\nd = int(input())\nds = list(map(int, input().split()))\nprint(tinh_tong(d, ds))\n", "10\n-15 8 -3",
                  [{"input": "10\n-15 8 -3", "expected": "5", "description": "10-15->0, +8->8, -3->5"},
                   {"input": "0\n-5 -2", "expected": "0", "description": "Biên: luôn chặn sàn 0"},
                   {"input": "5\n10 5", "expected": "20", "description": "Tăng liên tục"}],
                  ["Trong hàm duyệt x in ds: d = max(san, d + x), cuối cùng return d.", "for x in ds:\n    d = max(san, d + x)\nreturn d", "Cập nhật biến cục bộ d rồi return."],
                  "def tinh_tong(d, ds, san=0):\n    for x in ds:\n        d = max(san, d + x)\n    return d\n\nd = int(input())\nds = list(map(int, input().split()))\nprint(tinh_tong(d, ds))", "Không đụng global, hàm thuần túy dễ kiểm thử.")
        ]
    },
    "6.3": {
        "apply": [
            {"id": "ad-63-4", "type": "predict", "prompt": "math.floor(4.9) trả về số nguyên nào?", "acceptedAnswers": ["4"], "placeholder": "Nhập số...", "hints": ["floor (sàn) làm tròn xuống."], "explanation": "math.floor(4.9) = 4."},
            {"id": "ad-63-5", "type": "mcq", "prompt": "Để gọi thẳng sqrt(16) mà không cần viết math.sqrt(16), ta import thế nào?", "options": ["from math import sqrt", "import sqrt from math", "use math.sqrt", "get math.sqrt"], "answerIndex": 0, "hints": ["Cú pháp from <thư_viện> import <hàm>."], "explanation": "from math import sqrt."}
        ],
        "coding": [
            mk_ex("sl-63-1", "sua-loi", "Sửa lỗi quên import math",
                  "Code dưới báo NameError vì chưa nạp thư viện math! Hãy sửa để nhập bán kính r (số thực) và in diện tích hình tròn (math.pi * r * r) làm tròn 2 chữ số.",
                  'r = float(input())\ns = math.pi * r * r\nprint(f"{s:.2f}")\n', "5",
                  [{"input": "5", "expected": "78.54", "description": "r = 5 -> 78.54"},
                   {"input": "1", "expected": "3.14", "description": "r = 1 -> 3.14"},
                   {"input": "0", "expected": "0.00", "description": "Biên: r = 0"}],
                  ["Thêm dòng import math ở đầu chương trình.", 'import math\nr = float(input())\ns = math.pi * r * r\nprint(f"{s:.2f}")', "Dùng hằng số math.pi chính xác cao."],
                  'import math\nr = float(input())\ns = math.pi * r * r\nprint(f"{s:.2f}")', "Nạp thư viện math trước khi dùng math.pi."),
            mk_ex("ht-63-1", "hoan-thien", "Hoàn thiện tính số xe buýt cần thuê bằng math.ceil",
                  "Nhập số học sinh n và sức chứa 1 xe k (2 dòng). Dùng math.ceil(n / k) in số xe tối thiểu cần thuê.",
                  "import math\nn = int(input())\nk = int(input())\n# TODO: dùng math.ceil\n", "45\n20",
                  [{"input": "45\n20", "expected": "3", "description": "45 / 20 -> 3 xe"},
                   {"input": "40\n20", "expected": "2", "description": "Biên chia hết: 2 xe"},
                   {"input": "1\n30", "expected": "1", "description": "Biên: 1 học sinh -> 1 xe"}],
                  ["print(math.ceil(n / k)).", "print(math.ceil(n / k))", "math.ceil làm tròn lên số nguyên."],
                  "import math\nn = int(input())\nk = int(input())\nprint(math.ceil(n / k))", "Ứng dụng thực tế của math.ceil."),
            mk_ex("tt-63-1", "nang-cao", "Thử thách: Kiểm tra số chính phương bằng math.isqrt",
                  "Nhập số nguyên không âm n. Dùng math.isqrt(n) kiểm tra n có phải số chính phương không (in CO hoặc KHONG).",
                  "import math\nn = int(input())\n", "49",
                  [{"input": "49", "expected": "CO", "description": "7 * 7 = 49"},
                   {"input": "50", "expected": "KHONG", "description": "50 không chính phương"},
                   {"input": "0", "expected": "CO", "description": "Biên: 0 = 0*0"}],
                  ["r = math.isqrt(n); kiểm tra r * r == n.", 'r = math.isqrt(n)\nprint("CO" if r * r == n else "KHONG")', "math.isqrt chính xác tuyệt đối với số cực lớn!"],
                  'import math\nn = int(input())\nr = math.isqrt(n)\nprint("CO" if r * r == n else "KHONG")', "Tránh sai số dấu phẩy động nhờ math.isqrt.")
        ]
    },
    "6.4": {
        "apply": [
            {"id": "ad-64-4", "type": "predict", "prompt": "Góc rẽ ngoài để vẽ hình lục giác đều (6 cạnh) là bao nhiêu độ?", "acceptedAnswers": ["60", "60 độ"], "placeholder": "Nhập số độ...", "hints": ["360 / 6."], "explanation": "360 / 6 = 60 độ."},
            {"id": "ad-64-5", "type": "mcq", "prompt": "Để đổi độ dày nét bút của rùa thành 5 pixel, gọi lệnh nào?", "options": ["turtle.pensize(5)", "turtle.forward(5)", "turtle.left(5)", "turtle.color(5)"], "answerIndex": 0, "hints": ["size nghĩa là kích thước nét bút."], "explanation": "turtle.pensize(5) hoặc turtle.width(5)."}
        ],
        "coding": [
            mk_ex("sl-64-1", "sua-loi", "Sửa lỗi góc rẽ vẽ tam giác đều (60° vs 120°)",
                  "Code dưới dùng left(60) nên vẽ hở thay vì tam giác đều! Hãy sửa góc rẽ cho đúng để vẽ tam giác đều cạnh d (nhập từ input) và in ra góc rẽ ngoài đúng (120).",
                  "import turtle\nd = int(input())\ngoc = 60\nfor _ in range(3):\n    turtle.forward(d)\n    turtle.left(goc)\nprint(goc)\n", "80",
                  [{"input": "80", "expected": "120", "description": "Góc ngoài tam giác đều = 120"},
                   {"input": "50", "expected": "120", "description": "Cạnh 50"},
                   {"input": "100", "expected": "120", "description": "Cạnh 100"}],
                  ["Góc ngoài tam giác đều là 360 // 3 = 120°!", "goc = 120", "Phân biệt góc trong 60° và góc ngoài rùa rẽ 120°."],
                  "import turtle\nd = int(input())\ngoc = 120\nfor _ in range(3):\n    turtle.forward(d)\n    turtle.left(goc)\nprint(goc)", "Sửa góc rẽ ngoài thành 120°.", turtle=True),
            mk_ex("ht-64-1", "hoan-thien", "Hoàn thiện vẽ hình chữ nhật kích thước a × b",
                  "Nhập chiều dài a và chiều rộng b (2 dòng). Dùng turtle vẽ hình chữ nhật a × b (lặp 2 lần: đi a, rẽ 90, đi b, rẽ 90) rồi in diện tích a * b.",
                  "import turtle\na = int(input())\nb = int(input())\n# TODO: vẽ hình chữ nhật và in diện tích\n", "90\n50",
                  [{"input": "90\n50", "expected": "4500", "description": "90 × 50 = 4500"},
                   {"input": "40\n40", "expected": "1600", "description": "Hình vuông 40×40"},
                   {"input": "100\n25", "expected": "2500", "description": "100 × 25"}],
                  ["for _ in range(2): forward(a); left(90); forward(b); left(90).", "for _ in range(2):\n    turtle.forward(a)\n    turtle.left(90)\n    turtle.forward(b)\n    turtle.left(90)\nprint(a * b)", "Bấm Chạy thử để xem hình chữ nhật ngay trên Bàn vẽ Rùa!"],
                  "import turtle\na = int(input())\nb = int(input())\nfor _ in range(2):\n    turtle.forward(a)\n    turtle.left(90)\n    turtle.forward(b)\n    turtle.left(90)\nprint(a * b)", "Lặp 2 cặp cạnh đối song song.", turtle=True),
            mk_ex("tt-64-1", "nang-cao", "Thử thách: Vẽ cầu thang k bậc",
                  "Nhập số bậc thang k và kích thước mỗi bậc s (2 dòng). Lặp k lần: rẽ trái 90, đi s, rẽ phải 90, đi s. In tổng quãng đường rùa đi (2 * k * s).",
                  "import turtle\nk = int(input())\ns = int(input())\n", "4\n25",
                  [{"input": "4\n25", "expected": "200", "description": "4 bậc × 2 × 25 = 200"},
                   {"input": "1\n30", "expected": "60", "description": "Biên: 1 bậc"},
                   {"input": "5\n20", "expected": "200", "description": "5 bậc"}],
                  ["Mỗi bậc rùa đi 1 đoạn đứng s và 1 đoạn ngang s.", "for _ in range(k):\n    turtle.left(90)\n    turtle.forward(s)\n    turtle.right(90)\n    turtle.forward(s)\nprint(2 * k * s)", "Luyện kết hợp rẽ trái và rẽ phải."],
                  "import turtle\nk = int(input())\ns = int(input())\nfor _ in range(k):\n    turtle.left(90)\n    turtle.forward(s)\n    turtle.right(90)\n    turtle.forward(s)\nprint(2 * k * s)", "Mỗi bậc gồm 2 đoạn thẳng độ dài s.", turtle=True)
        ]
    },
    "6.5": {
        "apply": [
            {"id": "ad-65-4", "type": "predict", "prompt": "Tháp Hà Nội với 5 đĩa cần ít nhất bao nhiêu bước chuyển?", "acceptedAnswers": ["31"], "placeholder": "Nhập số bước...", "hints": ["2^5 - 1 = 32 - 1."], "explanation": "31 bước."},
            {"id": "ad-65-5", "type": "predict", "prompt": "Với hàm đệ quy đếm chữ số f(n) = 1 nếu n < 10 else 1 + f(n // 10), kết quả f(502) bằng mấy?", "acceptedAnswers": ["3"], "placeholder": "Nhập số...", "hints": ["502 -> 50 -> 5 (3 chữ số)."], "explanation": "3."}
        ],
        "coding": [
            mk_ex("sl-65-1", "sua-loi", "Sửa lỗi thiếu điểm dừng gây RecursionError",
                  "Hàm giai thừa đệ quy dưới đây bị thiếu điểm dừng! Hãy thêm điểm dừng n <= 1 -> return 1 để tính đúng n!.",
                  "def gt(n):\n    return n * gt(n - 1)\n\nn = int(input())\nprint(gt(n))\n", "5",
                  [{"input": "5", "expected": "120", "description": "5! = 120"},
                   {"input": "0", "expected": "1", "description": "Biên: 0! = 1"},
                   {"input": "1", "expected": "1", "description": "Biên: 1! = 1"}],
                  ["Thêm if n <= 1: return 1 ở đầu hàm.", "if n <= 1:\n    return 1", "Điểm dừng là bắt buộc trong mọi hàm đệ quy."],
                  "def gt(n):\n    if n <= 1:\n        return 1\n    return n * gt(n - 1)\n\nn = int(input())\nprint(gt(n))", "Bổ sung base case n <= 1."),
            mk_ex("ht-65-1", "hoan-thien", "Hoàn thiện tính lũy thừa a^b bằng đệ quy",
                  "Nhập a, b (b >= 0, 2 dòng). Hoàn thiện hàm đệ quy mu(a, b) với điểm dừng b == 0 trả về 1.",
                  "def mu(a, b):\n    if b == 0:\n        return 1\n    # TODO: lời gọi đệ quy\n\na = int(input())\nb = int(input())\nprint(mu(a, b))\n", "2\n6",
                  [{"input": "2\n6", "expected": "64", "description": "2^6 = 64"},
                   {"input": "5\n0", "expected": "1", "description": "Biên: 5^0 = 1"},
                   {"input": "3\n3", "expected": "27", "description": "3^3 = 27"}],
                  ["return a * mu(a, b - 1).", "return a * mu(a, b - 1)", "Giảm số mũ b đi 1 ở mỗi bước."],
                  "def mu(a, b):\n    if b == 0:\n        return 1\n    return a * mu(a, b - 1)\n\na = int(input())\nb = int(input())\nprint(mu(a, b))", "a^b = a * a^(b-1)."),
            mk_ex("tt-65-1", "nang-cao", "Thử thách: Tìm ƯCLN bằng đệ quy Euclid",
                  "Nhập 2 số nguyên dương a, b (2 dòng). Viết hàm đệ quy ucln(a, b): nếu b == 0 trả về a, ngược lại trả về ucln(b, a % b).",
                  "def ucln(a, b):\n    pass\n\na = int(input())\nb = int(input())\nprint(ucln(a, b))\n", "48\n18",
                  [{"input": "48\n18", "expected": "6", "description": "ƯCLN(48, 18) = 6"},
                   {"input": "17\n13", "expected": "1", "description": "Nguyên tố cùng nhau"},
                   {"input": "25\n100", "expected": "25", "description": "25 chia hết 100"}],
                  ["if b == 0: return a; return ucln(b, a % b).", "if b == 0:\n    return a\nreturn ucln(b, a % b)", "Bản đệ quy 3 dòng cực thanh lịch của Euclid."],
                  "def ucln(a, b):\n    if b == 0:\n        return a\n    return ucln(b, a % b)\n\na = int(input())\nb = int(input())\nprint(ucln(a, b))", "Thuật toán Euclid dạng đệ quy.")
        ]
    },
    "7.1": {
        "apply": [
            {"id": "ad-71-4", "type": "mcq", "prompt": "Lỗi nào xảy ra khi viết `d = {'a': 1}; print(d['z'])`?", "options": ["IndexError", "KeyError", "NameError", "ValueError"], "answerIndex": 1, "hints": ["Từ điển dùng khóa (Key)."], "explanation": "KeyError."},
            {"id": "ad-71-5", "type": "mcq", "prompt": "Đoạn code tính diện tích tam giác `s = a * h` (quên chia 2) là loại lỗi gì?", "options": ["SyntaxError", "TypeError", "Lỗi logic", "IndentationError"], "answerIndex": 2, "hints": ["Code chạy bình thường nhưng ra sai đáp án."], "explanation": "Lỗi logic."}
        ],
        "coding": [
            mk_ex("sl-71-1", "sua-loi", "Sửa lỗi thiếu ép kiểu & nhầm phép chia khi tính diện tích tam giác",
                  "Đoạn code dưới có lỗi không ép kiểu float và lỗi logic quên chia 2! Hãy sửa để nhập đáy a và chiều cao h (2 dòng), in diện tích làm tròn 2 chữ số.",
                  'a = input()\nh = float(input())\ns = a * h\nprint(f"{s:.2f}")\n', "6\n4",
                  [{"input": "6\n4", "expected": "12.00", "description": "6 * 4 / 2 = 12.00"},
                   {"input": "5\n3", "expected": "7.50", "description": "7.50"},
                   {"input": "0\n10", "expected": "0.00", "description": "Biên: đáy = 0"}],
                  ["Ép a = float(input()) và tính s = a * h / 2.", 'a = float(input())\nh = float(input())\ns = a * h / 2\nprint(f"{s:.2f}")', "Sửa cả TypeError lẫn lỗi logic."],
                  'a = float(input())\nh = float(input())\ns = a * h / 2\nprint(f"{s:.2f}")', "Đủ kiểu float và công thức chia 2."),
            mk_ex("ht-71-1", "hoan-thien", "Hoàn thiện bộ test kiểm tra hàm la_chan bị sai",
                  "Nhập một số nguyên n. Sửa lại hàm kiểm tra số chẵn (đang bị lỗi dùng dấu != thay cho ==) và in 'CHAN' hoặc 'LE'.",
                  'def la_chan(n):\n    return n % 2 != 0  # LỖI LOGIC!\n\nn = int(input())\nprint("CHAN" if la_chan(n) else "LE")\n', "8",
                  [{"input": "8", "expected": "CHAN", "description": "8 là chẵn"},
                   {"input": "7", "expected": "LE", "description": "7 là lẻ"},
                   {"input": "0", "expected": "CHAN", "description": "Biên: 0 là chẵn"}],
                  ["Đổi != 0 thành == 0.", "return n % 2 == 0", "Sửa lỗi đảo ngược điều kiện."],
                  'def la_chan(n):\n    return n % 2 == 0\n\nn = int(input())\nprint("CHAN" if la_chan(n) else "LE")', "Phát hiện và sửa lỗi logic đảo điều kiện."),
            mk_ex("tt-71-1", "luyen-tap", "Thử thách: Sửa 4 lỗi trong bài đếm số dương",
                  "Đoạn code mẫu có 4 lỗi (tên biến, thụt lề, điều kiện biên, khởi tạo). Hãy sửa để nhập 1 dòng số nguyên và in số lượng số DƯƠNG (> 0).",
                  "a = list(map(int, input().split()))\ndem = 1\nfor x in a\nif x >= 0:\n    dem += 1\nprint(dem_so)\n", "-2 0 3 5",
                  [{"input": "-2 0 3 5", "expected": "2", "description": "Chỉ 3 và 5 > 0 (0 không dương!)"},
                   {"input": "0 -1 -5", "expected": "0", "description": "Biên: không có số dương"},
                   {"input": "1 2 3", "expected": "3", "description": "Toàn số dương"}],
                  ["dem = 0; thêm dấu : sau for; đổi >= 0 thành > 0; in biến dem.", "dem = 0\nfor x in a:\n    if x > 0:\n        dem += 1\nprint(dem)", "Sửa trọn 4 lỗi kinh điển!"],
                  "a = list(map(int, input().split()))\ndem = 0\nfor x in a:\n    if x > 0:\n        dem += 1\nprint(dem)", "Sửa SyntaxError, IndentationError, NameError và LogicError.")
        ]
    },
    "7.2": {
        "apply": [
            {"id": "ad-72-4", "type": "mcq", "prompt": "Trong try–except, nếu dòng 1 trong try bị lỗi thì dòng 2 trong try có chạy không?", "options": ["Có", "Không, nhảy ngay sang except", "Chạy sau except", "Lặp lại dòng 1"], "answerIndex": 1, "hints": ["Gặp lỗi là ngắt ngay khối try."], "explanation": "Python nhảy thẳng sang nhánh except tương ứng."},
            {"id": "ad-72-5", "type": "mcq", "prompt": "Nhánh except nào bắt được lỗi truy cập a[99] vượt độ dài list?", "options": ["except KeyError:", "except IndexError:", "except ValueError:", "except ZeroDivisionError:"], "answerIndex": 1, "hints": ["Lỗi chỉ số."], "explanation": "except IndexError:."}
        ],
        "coding": [
            mk_ex("sl-72-1", "sua-loi", "Sửa lỗi bắt nhầm loại ngoại lệ",
                  "Code dưới bắt nhầm NameError nên khi nhập chữ 'abc' vẫn bị sập! Hãy sửa nhánh except cho đúng để in 'KHONG PHAI SO' khi nhập sai, ngược lại in n * 2.",
                  'try:\n    n = int(input())\n    print(n * 2)\nexcept NameError:\n    print("KHONG PHAI SO")\n', "abc",
                  [{"input": "abc", "expected": "KHONG PHAI SO", "description": "Bắt ValueError"},
                   {"input": "7", "expected": "14", "description": "Số hợp lệ"},
                   {"input": "3.5", "expected": "KHONG PHAI SO", "description": "Biên: số thực không đổi int trực tiếp"}],
                  ["Đổi except NameError thành except ValueError.", 'except ValueError:\n    print("KHONG PHAI SO")', "int() phát sinh ValueError."],
                  'try:\n    n = int(input())\n    print(n * 2)\nexcept ValueError:\n    print("KHONG PHAI SO")', "Bắt đúng loại ngoại lệ ValueError."),
            mk_ex("ht-72-1", "hoan-thien", "Hoàn thiện lấy phần tử list an toàn chống IndexError",
                  "Dòng 1 nhập danh sách số nguyên a. Dòng 2 nhập chỉ số k. Dùng try–except in a[k]; nếu vượt chỉ số in 'NGOAI PHAM VI'.",
                  "a = list(map(int, input().split()))\nk = int(input())\ntry:\n    print(a[k])\n# TODO: bắt IndexError\n", "10 20 30\n5",
                  [{"input": "10 20 30\n1", "expected": "20", "description": "Chỉ số hợp lệ"},
                   {"input": "10 20 30\n5", "expected": "NGOAI PHAM VI", "description": "Vượt chỉ số"},
                   {"input": "10 20 30\n-1", "expected": "30", "description": "Biên: chỉ số âm hợp lệ"}],
                  ['Thêm except IndexError: print("NGOAI PHAM VI").', 'except IndexError:\n    print("NGOAI PHAM VI")', "Bảo vệ truy cập mảng bằng IndexError."],
                  'a = list(map(int, input().split()))\nk = int(input())\ntry:\n    print(a[k])\nexcept IndexError:\n    print("NGOAI PHAM VI")', "Bắt ngoại lệ IndexError."),
            mk_ex("tt-72-1", "nang-cao", "Thử thách: Chia trung bình an toàn các số hợp lệ",
                  "Nhập 1 dòng gồm các từ lẫn chữ và số thực. Bỏ qua các từ không phải số thực, in trung bình cộng làm tròn 2 chữ số; nếu không có số hợp lệ nào in 'KHONG CO SO'.",
                  "tokens = input().split()\n", "10 abc 20 ? 30",
                  [{"input": "10 abc 20 ? 30", "expected": "20.00", "description": "(10+20+30)/3 = 20.00"},
                   {"input": "xin chao", "expected": "KHONG CO SO", "description": "Biên: tránh ZeroDivisionError!"},
                   {"input": "2.5 3.5", "expected": "3.00", "description": "Số thực"}],
                  ["Dùng try–except ValueError lọc số vào list nums, kiểm tra if not nums.", 'nums = []\nfor t in tokens:\n    try: nums.append(float(t))\n    except ValueError: pass\nprint(f"{sum(nums)/len(nums):.2f}" if nums else "KHONG CO SO")', "Chống cả ValueError lẫn ZeroDivisionError!"],
                  'tokens = input().split()\nnums = []\nfor t in tokens:\n    try:\n        nums.append(float(t))\n    except ValueError:\n        pass\nif nums:\n    print(f"{sum(nums) / len(nums):.2f}")\nelse:\n    print("KHONG CO SO")', "Lọc dữ liệu sạch và tránh chia cho 0.")
        ]
    },
    "7.3": {
        "apply": [
            {"id": "ad-73-4", "type": "mcq", "prompt": 'Chế độ nào cho phép ĐỌC tệp sẵn có mà không sửa nội dung?', "options": ['"r"', '"w"', '"a"', '"d"'], "answerIndex": 0, "hints": ["Viết tắt của read."], "explanation": '"r" mở tệp chỉ đọc.'},
            {"id": "ad-73-5", "type": "mcq", "prompt": "Để ghi số nguyên 99 vào tệp f, viết lệnh nào đúng?", "options": ["f.write(99)", "f.write(str(99))", "f.print(99)", "write(f, 99)"], "answerIndex": 1, "hints": ["f.write() chỉ nhận chuỗi."], "explanation": "Phải đổi sang str(99)."}
        ],
        "coding": [
            mk_ex("sl-73-1", "sua-loi", "Sửa lỗi f.write(số) gây TypeError",
                  'Code dưới muốn ghi tổng 2 số nguyên a, b vào "KQ.OUT" rồi đọc in ra, nhưng bị lỗi f.write(tong)! Hãy sửa lại.',
                  'a = int(input())\nb = int(input())\ntong = a + b\nwith open("KQ.OUT", "w", encoding="utf-8") as f:\n    f.write(tong)\nwith open("KQ.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())\n', "12\n8",
                  [{"input": "12\n8", "expected": "20", "description": "12 + 8 = 20"},
                   {"input": "0\n0", "expected": "0", "description": "Biên: 0"},
                   {"input": "-5\n9", "expected": "4", "description": "Có số âm"}],
                  ["Đổi f.write(tong) thành f.write(str(tong)).", "f.write(str(tong))", "write() chỉ nhận chuỗi str."],
                  'a = int(input())\nb = int(input())\ntong = a + b\nwith open("KQ.OUT", "w", encoding="utf-8") as f:\n    f.write(str(tong))\nwith open("KQ.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())', "Ép kiểu sang str trước khi ghi tệp.", vfiles={"KQ.OUT": ""}),
            mk_ex("ht-73-1", "hoan-thien", "Hoàn thiện đọc tệp MAX.INP và ghi số lớn nhất ra MAX.OUT",
                  'Đọc 1 dòng số nguyên lưu vào "MAX.INP". Hoàn thiện phần đọc từ "MAX.INP", tìm số lớn nhất ghi vào "MAX.OUT", rồi đọc "MAX.OUT" in ra màn hình.',
                  'with open("MAX.INP", "w", encoding="utf-8") as f:\n    f.write(input())\n# TODO: đọc MAX.INP -> ghi max ra MAX.OUT -> đọc in MAX.OUT\n', "4 19 7 12",
                  [{"input": "4 19 7 12", "expected": "19", "description": "Số lớn nhất 19"},
                   {"input": "-5 -2 -9", "expected": "-2", "description": "Toàn số âm"},
                   {"input": "7", "expected": "7", "description": "Biên: 1 số"}],
                  ["Đọc list(map(int, f.read().split())), ghi str(max(nums)).", 'with open("MAX.INP", "r", encoding="utf-8") as f:\n    m = max(map(int, f.read().split()))\nwith open("MAX.OUT", "w", encoding="utf-8") as f:\n    f.write(str(m))\nwith open("MAX.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())', "Luyện chuẩn thao tác tệp đề thi HSG."],
                  'with open("MAX.INP", "w", encoding="utf-8") as f:\n    f.write(input())\nwith open("MAX.INP", "r", encoding="utf-8") as f:\n    m = max(map(int, f.read().split()))\nwith open("MAX.OUT", "w", encoding="utf-8") as f:\n    f.write(str(m))\nwith open("MAX.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())', "Đọc INP, tính max, ghi OUT.", vfiles={"MAX.INP": ""}),
            mk_ex("tt-73-1", "nang-cao", "Thử thách: Lọc các số chẵn từ tệp SO.INP sang CHAN.OUT",
                  'Ghi dòng số nguyên từ input vào "SO.INP". Đọc "SO.INP", lọc các số chẵn ghi cách nhau bởi dấu cách vào "CHAN.OUT" (nếu không có ghi "KHONG"), rồi đọc in "CHAN.OUT".',
                  'with open("SO.INP", "w", encoding="utf-8") as f:\n    f.write(input())\n', "1 4 7 8 2",
                  [{"input": "1 4 7 8 2", "expected": "4 8 2", "description": "3 số chẵn"},
                   {"input": "1 3 5", "expected": "KHONG", "description": "Biên: không có số chẵn"},
                   {"input": "0 -2 5", "expected": "0 -2", "description": "Số 0 và số âm chẵn"}],
                  ["Lọc chan = [str(x) for x in nums if x % 2 == 0], ghi ' '.join(chan) hoặc 'KHONG'.", 'with open("SO.INP", "r", encoding="utf-8") as f:\n    chan = [str(x) for x in map(int, f.read().split()) if x % 2 == 0]\nwith open("CHAN.OUT", "w", encoding="utf-8") as f:\n    f.write(" ".join(chan) if chan else "KHONG")\nwith open("CHAN.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())', "Xử lý lọc dữ liệu qua tệp."],
                  'with open("SO.INP", "w", encoding="utf-8") as f:\n    f.write(input())\nwith open("SO.INP", "r", encoding="utf-8") as f:\n    chan = [str(x) for x in map(int, f.read().split()) if x % 2 == 0]\nwith open("CHAN.OUT", "w", encoding="utf-8") as f:\n    f.write(" ".join(chan) if chan else "KHONG")\nwith open("CHAN.OUT", "r", encoding="utf-8") as f:\n    print(f.read().strip())', "Lọc và ghi kết quả chuỗi vào tệp OUT.", vfiles={"SO.INP": ""})
        ]
    },
    "8.1": {
        "apply": [
            {"id": "ad-81-4", "type": "predict", "prompt": "Trong tìm kiếm nhị phân trên [3, 6, 9, 12, 15, 18], tìm x = 15: bước 1 mid = 2 (giá trị 9 < 15), bước 2 lo bằng mấy?", "acceptedAnswers": ["3"], "placeholder": "Nhập lo...", "hints": ["lo = mid + 1 = 2 + 1."], "explanation": "lo cập nhật thành 3."},
            {"id": "ad-81-5", "type": "mcq", "prompt": "Vì sao tìm kiếm nhị phân lại nhanh hơn tìm kiếm tuần tự rất nhiều?", "options": ["Vì mỗi bước loại bỏ hẳn một nửa số phần tử còn lại", "Vì nó bỏ qua số lẻ", "Vì nó dùng ít biến hơn", "Vì chỉ tìm từ cuối"], "answerIndex": 0, "hints": ["Chia đôi liên tiếp."], "explanation": "Mỗi bước chia đôi làm số bước chỉ còn ~log2(n)."}
        ],
        "coding": [
            mk_ex("sl-81-1", "sua-loi", "Sửa lỗi lo < hi bỏ sót phần tử duy nhất",
                  "Code tìm kiếm nhị phân dưới dùng `while lo < hi:` nên sai khi phần tử ở biên hoặc dãy 1 phần tử! Hãy sửa lại cho đúng.",
                  "a = list(map(int, input().split()))\nx = int(input())\nlo, hi, kq = 0, len(a) - 1, -1\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        kq = mid\n        break\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)\n", "7\n7",
                  [{"input": "7\n7", "expected": "0", "description": "Biên: 1 phần tử (code cũ in sai -1!)"},
                   {"input": "1 3 5 7 9\n9", "expected": "4", "description": "Biên phải cuối dãy"},
                   {"input": "1 3 5 7 9\n4", "expected": "-1", "description": "Không có"}],
                  ["Đổi while lo < hi: thành while lo <= hi:.", "while lo <= hi:", "Dấu = đảm bảo kiểm tra cả khi lo == hi."],
                  "a = list(map(int, input().split()))\nx = int(input())\nlo, hi, kq = 0, len(a) - 1, -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        kq = mid\n        break\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)", "Điều kiện chuẩn là lo <= hi."),
            mk_ex("ht-81-1", "hoan-thien", "Hoàn thiện tìm vị trí CUỐI CÙNG của x",
                  "Dòng 1 nhập dãy tăng dần (có thể trùng). Dòng 2 nhập x. Hoàn thiện tìm kiếm nhị phân để tìm chỉ số xuất hiện CUỐI CÙNG (lớn nhất) của x, không có in -1.",
                  "a = list(map(int, input().split()))\nx = int(input())\nlo, hi, kq = 0, len(a) - 1, -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        # TODO: lưu kq và đẩy tìm tiếp sang phải!\n        pass\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)\n", "1 2 2 2 5\n2",
                  [{"input": "1 2 2 2 5\n2", "expected": "3", "description": "Vị trí cuối của số 2 là 3"},
                   {"input": "4 4 4\n4", "expected": "2", "description": "Biên: toàn bộ bằng 4 -> 2"},
                   {"input": "1 3 5\n2", "expected": "-1", "description": "Không có"}],
                  ["Lưu kq = mid rồi đặt lo = mid + 1 để tìm tiếp về bên phải!", "kq = mid\nlo = mid + 1", "Đối xứng với bài tìm vị trí đầu tiên!"],
                  "a = list(map(int, input().split()))\nx = int(input())\nlo, hi, kq = 0, len(a) - 1, -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        kq = mid\n        lo = mid + 1\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)", "Lưu kq và thu hẹp về nửa phải tìm biên trên."),
            mk_ex("tt-81-1", "nang-cao", "Thử thách: Đếm số lần xuất hiện của x bằng tìm kiếm nhị phân",
                  "Dòng 1 nhập dãy số tăng dần. Dòng 2 nhập x. Dùng tìm vị trí đầu tiên và vị trí cuối cùng của x (tìm kiếm nhị phân) để in ra số lần xuất hiện của x.",
                  "a = list(map(int, input().split()))\nx = int(input())\n", "1 2 2 2 2 5 7\n2",
                  [{"input": "1 2 2 2 2 5 7\n2", "expected": "4", "description": "4 số 2"},
                   {"input": "1 3 5\n2", "expected": "0", "description": "Biên: 0 lần"},
                   {"input": "9\n9", "expected": "1", "description": "Biên: 1 phần tử"}],
                  ["Tìm first và last bằng nhị phân; nếu first == -1 in 0, ngược lại in last - first + 1!", "def tim(a, x, dau):\n    lo, hi, kq = 0, len(a) - 1, -1\n    while lo <= hi:\n        m = (lo + hi) // 2\n        if a[m] == x:\n            kq = m\n            if dau: hi = m - 1\n            else: lo = m + 1\n        elif a[m] < x: lo = m + 1\n        else: hi = m - 1\n    return kq", "Chỉ tốn O(log n) kể cả khi dãy có hàng triệu số!"],
                  "def tim(a, x, dau):\n    lo, hi, kq = 0, len(a) - 1, -1\n    while lo <= hi:\n        m = (lo + hi) // 2\n        if a[m] == x:\n            kq = m\n            if dau:\n                hi = m - 1\n            else:\n                lo = m + 1\n        elif a[m] < x:\n            lo = m + 1\n        else:\n            hi = m - 1\n    return kq\n\na = list(map(int, input().split()))\nx = int(input())\nf = tim(a, x, True)\nif f == -1:\n    print(0)\nelse:\n    print(tim(a, x, False) - f + 1)", "Đếm tần suất trong dãy đã xếp bằng O(log n).")
        ]
    },
    "8.2": {
        "apply": [
            {"id": "ad-82-4", "type": "predict", "prompt": "Với dãy [3, 1, 2], sắp xếp nổi bọt cần ít nhất mấy lần đổi chỗ để thành [1, 2, 3]?", "acceptedAnswers": ["2"], "placeholder": "Nhập số lần...", "hints": ["(3,1) -> [1,3,2], rồi (3,2) -> [1,2,3]."], "explanation": "2 lần đổi chỗ."},
            {"id": "ad-82-5", "type": "mcq", "prompt": "Nếu muốn sắp xếp danh sách học sinh theo điểm giảm dần trong Python bằng hàm có sẵn, viết sao?", "options": ["sorted(a, reverse=True)", "sorted(a, down=True)", "a.reverse()", "min(a)"], "answerIndex": 0, "hints": ["Tham số reverse=True."], "explanation": "sorted(a, reverse=True)."}
        ],
        "coding": [
            mk_ex("sl-82-1", "sua-loi", "Sửa lỗi IndexError ở vòng j trong nổi bọt",
                  "Code sắp xếp nổi bọt dưới bị lỗi IndexError vì `range(n)` để j chạm n - 1 rồi đọc a[j + 1]! Hãy sửa lại để xếp tăng dần.",
                  "a = list(map(int, input().split()))\nn = len(a)\nfor i in range(n - 1):\n    for j in range(n):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\nprint(*a)\n", "4 2 5 1",
                  [{"input": "4 2 5 1", "expected": "1 2 4 5", "description": "4 số"},
                   {"input": "9", "expected": "9", "description": "Biên: 1 số"},
                   {"input": "3 3 1", "expected": "1 3 3", "description": "Có số trùng"}],
                  ["Đổi range(n) thành range(n - 1 - i).", "for j in range(n - 1 - i):", "j tối đa là n - 2 - i nên j + 1 luôn nằm trong mảng."],
                  "a = list(map(int, input().split()))\nn = len(a)\nfor i in range(n - 1):\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\nprint(*a)", "Sửa giới hạn vòng lặp trong tránh IndexError."),
            mk_ex("ht-82-1", "hoan-thien", "Hoàn thiện cài đặt Sắp xếp chèn (Insertion Sort)",
                  "Nhập 1 dòng số nguyên. Hoàn thiện vòng while trong Insertion Sort để xếp tăng dần (không dùng sort/sorted).",
                  "a = list(map(int, input().split()))\nfor i in range(1, len(a)):\n    key = a[i]\n    j = i - 1\n    # TODO: dịch các phần tử > key sang phải rồi đặt key vào a[j + 1]\n\nprint(*a)\n", "5 2 4 6 1 3",
                  [{"input": "5 2 4 6 1 3", "expected": "1 2 3 4 5 6", "description": "6 số"},
                   {"input": "1 2 3", "expected": "1 2 3", "description": "Biên: đã xếp sẵn"},
                   {"input": "4 -1 0", "expected": "-1 0 4", "description": "Có số âm"}],
                  ["while j >= 0 and a[j] > key: a[j+1] = a[j]; j -= 1; sau đó a[j+1] = key.", "while j >= 0 and a[j] > key:\n    a[j + 1] = a[j]\n    j -= 1\na[j + 1] = key", "Giống xếp bài tú lơ khơ trên tay."],
                  "a = list(map(int, input().split()))\nfor i in range(1, len(a)):\n    key = a[i]\n    j = i - 1\n    while j >= 0 and a[j] > key:\n        a[j + 1] = a[j]\n        j -= 1\n    a[j + 1] = key\nprint(*a)", "Hoàn thiện chuẩn thuật toán Insertion Sort."),
            mk_ex("tt-82-1", "nang-cao", "Thử thách: Sắp xếp chẵn tăng dần, lẻ giảm dần",
                  "Nhập 1 dòng các số nguyên. In 1 dòng gồm tất cả các số CHẴN xếp tăng dần, theo sau bởi tất cả các số LẺ xếp giảm dần.",
                  "a = list(map(int, input().split()))\n", "5 2 8 1 4 7",
                  [{"input": "5 2 8 1 4 7", "expected": "2 4 8 7 5 1", "description": "Chẵn tăng, lẻ giảm"},
                   {"input": "3 1 5", "expected": "5 3 1", "description": "Biên: toàn lẻ"},
                   {"input": "6 2 4", "expected": "2 4 6", "description": "Biên: toàn chẵn"}],
                  ["Tách 2 list chan và le, sắp chan tăng, le giảm rồi nối lại.", "chan = sorted([x for x in a if x % 2 == 0])\nle = sorted([x for x in a if x % 2 != 0], reverse=True)\nprint(*(chan + le))", "Bài toán phân nhóm + sắp xếp rất hay ra thi HSG."],
                  "a = list(map(int, input().split()))\nchan = sorted([x for x in a if x % 2 == 0])\nle = sorted([x for x in a if x % 2 != 0], reverse=True)\nprint(*(chan + le))", "Tách nhóm rồi sắp theo hai chiều khác nhau.")
        ]
    },
    "8.3": {
        "apply": [
            {"id": "ad-83-4", "type": "predict", "prompt": "Phân tích 12 ra thừa số nguyên tố là 2 × 2 × 3. Vậy tổng các thừa số nguyên tố (tính cả lặp) của 12 là mấy?", "acceptedAnswers": ["7"], "placeholder": "Nhập tổng...", "hints": ["2 + 2 + 3."], "explanation": "2 + 2 + 3 = 7."},
            {"id": "ad-83-5", "type": "mcq", "prompt": "ƯCLN của 2 số nguyên tố khác nhau bất kỳ (ví dụ 13 và 29) luôn bằng mấy?", "options": ["0", "1", "Tích của chúng", "Tổng của chúng"], "answerIndex": 1, "hints": ["Chúng không có ước chung nào ngoài 1."], "explanation": "Luôn bằng 1."}
        ],
        "coding": [
            mk_ex("sl-83-1", "sua-loi", "Sửa lỗi sàng Eratosthenes quên loại 0 và 1",
                  "Code sàng dưới đếm thừa thêm 2 số (vì để sang[0] và sang[1] là True)! Hãy sửa lại để đếm đúng số nguyên tố <= n.",
                  "n = int(input())\nsang = [True] * (n + 1)\nfor p in range(2, int(n ** 0.5) + 1):\n    if sang[p]:\n        for m in range(p * p, n + 1, p):\n            sang[m] = False\nprint(sum(sang))\n", "10",
                  [{"input": "10", "expected": "4", "description": "2, 3, 5, 7 -> 4"},
                   {"input": "1", "expected": "0", "description": "Biên: n = 1 -> 0"},
                   {"input": "2", "expected": "1", "description": "Biên: n = 2 -> 1"}],
                  ["Xử lý n < 2 in 0, và đặt sang[0] = sang[1] = False.", "if n < 2: print(0)\nelse:\n    sang = [True] * (n + 1)\n    sang[0] = sang[1] = False\n    ...", "0 và 1 không phải số nguyên tố!"],
                  "n = int(input())\nif n < 2:\n    print(0)\nelse:\n    sang = [True] * (n + 1)\n    sang[0] = sang[1] = False\n    for p in range(2, int(n ** 0.5) + 1):\n        if sang[p]:\n            for m in range(p * p, n + 1, p):\n                sang[m] = False\n    print(sum(sang))", "Đánh dấu False cho 0 và 1."),
            mk_ex("ht-83-1", "hoan-thien", "Hoàn thiện phân tích n ra thừa số nguyên tố",
                  "Nhập số nguyên n >= 2. Hoàn thiện vòng lặp duyệt đến √n để in các thừa số nguyên tố tăng dần cách nhau bởi dấu cách (ví dụ 12 -> 2 2 3).",
                  "n = int(input())\nkq = []\nd = 2\nwhile d * d <= n:\n    while n % d == 0:\n        # TODO: thêm d vào kq và chia nguyên n cho d\n        pass\n    d += 1\nif n > 1:\n    kq.append(n)\nprint(*kq)\n", "12",
                  [{"input": "12", "expected": "2 2 3", "description": "12 = 2 * 2 * 3"},
                   {"input": "17", "expected": "17", "description": "Biên: số nguyên tố"},
                   {"input": "36", "expected": "2 2 3 3", "description": "36 = 2*2*3*3"}],
                  ["kq.append(d) và n //= d.", "kq.append(d)\nn //= d", "Nếu sau vòng lặp còn n > 1 thì phần dư đó chắc chắn là thừa số nguyên tố cuối!"],
                  "n = int(input())\nkq = []\nd = 2\nwhile d * d <= n:\n    while n % d == 0:\n        kq.append(d)\n        n //= d\n    d += 1\nif n > 1:\n    kq.append(n)\nprint(*kq)", "Thuật toán phân tích thừa số nguyên tố O(√n)."),
            mk_ex("tt-83-1", "nang-cao", "Thử thách: Tìm số nguyên tố nhỏ nhất lớn hơn n",
                  "Nhập số nguyên dương n. Tìm và in số nguyên tố nhỏ nhất mà LỚN HƠN NGHIÊM NGẶT n.",
                  "n = int(input())\n", "10",
                  [{"input": "10", "expected": "11", "description": "Sau 10 là 11"},
                   {"input": "1", "expected": "2", "description": "Biên: sau 1 là 2"},
                   {"input": "13", "expected": "17", "description": "Biên: 13 đã nguyên tố nhưng phải LỚN HƠN 13 -> 17"}],
                  ["Viết hàm la_nt(k), đặt x = n + 1, lặp while not la_nt(x): x += 1.", "def la_nt(k):\n    if k < 2: return False\n    for i in range(2, int(k**0.5) + 1):\n        if k % i == 0: return False\n    return True\nx = n + 1\nwhile not la_nt(x): x += 1\nprint(x)", "Kết hợp hàm kiểm tra đến √n và vòng while."],
                  "def la_nt(k):\n    if k < 2:\n        return False\n    for i in range(2, int(k ** 0.5) + 1):\n        if k % i == 0:\n            return False\n    return True\n\nn = int(input())\nx = n + 1\nwhile not la_nt(x):\n    x += 1\nprint(x)", "Tìm số nguyên tố kế tiếp.")
        ]
    },
    "8.4": {
        "apply": [
            {"id": "ad-84-4", "type": "predict", "prompt": "Với dãy a = [5, 2, 3, 4], mảng cộng dồn pref = [0, 5, 7, 10, 14]. Tổng đoạn [1, 2] là pref[2] - pref[0] = mấy?", "acceptedAnswers": ["7"], "placeholder": "Nhập tổng...", "hints": ["7 - 0 = 7."], "explanation": "5 + 2 = 7."},
            {"id": "ad-84-5", "type": "mcq", "prompt": "Để kiểm tra nhanh có tồn tại cặp số tổng bằng k trong 100 000 số không, nên dùng cấu trúc nào?", "options": ["set lưu các số đã gặp (O(n))", "2 vòng lặp lồng (O(n²))", "Đệ quy", "Chuyển sang 2D list"], "answerIndex": 0, "hints": ["Kiểm tra (k - x) in da_gap tốn O(1)."], "explanation": "Dùng set giúp chạy trong O(n)."}
        ],
        "coding": [
            mk_ex("sl-84-1", "sua-loi", "Sửa lỗi công thức pref[r] - pref[l] mất phần tử đầu",
                  "Code dưới tính tổng đoạn [l, r] (đánh số từ 1) nhưng trừ nhầm pref[l] thay vì pref[l - 1]! Hãy sửa cho đúng.",
                  "a = list(map(int, input().split()))\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\nl, r = map(int, input().split())\nprint(pref[r] - pref[l])\n", "2 5 3 8\n2 4",
                  [{"input": "2 5 3 8\n2 4", "expected": "16", "description": "5 + 3 + 8 = 16"},
                   {"input": "2 5 3 8\n1 1", "expected": "2", "description": "Biên: đoạn 1 phần tử [1,1]"},
                   {"input": "2 5 3 8\n1 4", "expected": "18", "description": "Cả dãy"}],
                  ["Sửa thành pref[r] - pref[l - 1].", "print(pref[r] - pref[l - 1])", "Phải trừ đi tổng phía TRƯỚC vị trí l."],
                  "a = list(map(int, input().split()))\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\nl, r = map(int, input().split())\nprint(pref[r] - pref[l - 1])", "Công thức chuẩn mảng cộng dồn 1-based."),
            mk_ex("ht-84-1", "hoan-thien", "Hoàn thiện tổng lớn nhất của đoạn con độ dài đúng k (Cửa sổ trượt)",
                  "Dòng 1 nhập dãy số nguyên a. Dòng 2 nhập k (1 <= k <= len(a)). Dùng mảng cộng dồn tính tổng lớn nhất của một đoạn liên tiếp có ĐÚNG k phần tử.",
                  "a = list(map(int, input().split()))\nk = int(input())\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\n# TODO: tìm max của pref[i] - pref[i - k] với i từ k..len(a)\n", "2 1 5 1 3 2\n3",
                  [{"input": "2 1 5 1 3 2\n3", "expected": "9", "description": "[5, 1, 3] tổng 9"},
                   {"input": "-1 -2 -3\n2", "expected": "-3", "description": "Biên: toàn số âm -> [-1,-2] = -3"},
                   {"input": "4 7\n2", "expected": "11", "description": "Biên: k == len(a)"}],
                  ["best = max(pref[i] - pref[i - k] for i in range(k, len(a) + 1)).", "best = max(pref[i] - pref[i - k] for i in range(k, len(a) + 1))\nprint(best)", "Chạy trong đúng O(n)!"],
                  "a = list(map(int, input().split()))\nk = int(input())\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\nbest = max(pref[i] - pref[i - k] for i in range(k, len(a) + 1))\nprint(best)", "Kết hợp mảng cộng dồn và cửa sổ độ dài k."),
            mk_ex("tt-84-1", "nang-cao", "Thử thách: Đếm số đoạn con [l, r] có tổng bằng 0 trong O(n)",
                  "Nhập 1 dòng các số nguyên a. Đếm có bao nhiêu đoạn con liên tiếp có tổng đúng bằng 0 bằng mẹo mảng cộng dồn + dict đếm (gợi ý: nếu pref[r] == pref[l-1] thì đoạn [l, r] có tổng bằng 0!).",
                  "a = list(map(int, input().split()))\n", "1 -1 2 -2",
                  [{"input": "1 -1 2 -2", "expected": "3", "description": "[1,-1], [2,-2], [1,-1,2,-2] -> 3 đoạn"},
                   {"input": "0 0", "expected": "3", "description": "Biên: [0], [0], [0,0] -> 3 đoạn"},
                   {"input": "1 2 3", "expected": "0", "description": "Không có đoạn nào"}],
                  ["Khởi tạo dem = {0: 1}, s = 0, kq = 0; mỗi phần tử x: s += x; kq += dem.get(s, 0); dem[s] = dem.get(s, 0) + 1!", "dem = {0: 1}\ns = 0\nkq = 0\nfor x in a:\n    s += x\n    kq += dem.get(s, 0)\n    dem[s] = dem.get(s, 0) + 1\nprint(kq)", "Tuyệt chiêu HSG cấp tỉnh chạy trong O(n)!"],
                  "a = list(map(int, input().split()))\ndem = {0: 1}\ns = 0\nkq = 0\nfor x in a:\n    s += x\n    kq += dem.get(s, 0)\n    dem[s] = dem.get(s, 0) + 1\nprint(kq)", "Hai vị trí có cùng tổng tiền tố tạo ra đoạn con tổng bằng 0.")
        ]
    }
}


def main():
    updated_files = 0
    added_apply = 0
    added_coding = 0

    for path in sorted(CONTENT.rglob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        lid = data.get("id")
        if lid not in EXPANSIONS:
            continue
        exp = EXPANSIONS[lid]

        existing_apply_ids = {a["id"] for a in data.get("applyExercises", [])}
        for item in exp.get("apply", []):
            if item["id"] not in existing_apply_ids:
                data.setdefault("applyExercises", []).append(item)
                added_apply += 1

        existing_code_ids = {c["id"] for c in data.get("codingExercises", [])}
        for item in exp.get("coding", []):
            if item["id"] not in existing_code_ids:
                data.setdefault("codingExercises", []).append(item)
                added_coding += 1

        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        updated_files += 1

    print(f"Enriched {updated_files} lessons: +{added_apply} Apply drills, +{added_coding} Coding challenges.")


if __name__ == "__main__":
    main()

