import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"


def write_lesson(rel_path: str, data: dict):
    target = ROOT / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


LESSONS = [
    # ==================== CHƯƠNG 8 ====================
    ("chuong-08/bai-01.json", {
        "id": "8.1",
        "chapterId": "chuong-08",
        "chapterTitle": "Chương 8. Thuật toán cơ bản và ôn thi",
        "order": 28,
        "kind": "lesson",
        "title": "Bài 8.1. Thuật toán tìm kiếm",
        "subtitle": "Tìm kiếm tuần tự O(n), tìm kiếm nhị phân O(log n) và tìm vị trí đầu tiên",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn cần tìm từ 'Python' trong cuốn từ điển giấy dày 1000 trang đã xếp theo bảng chữ cái.",
            "question": "Cách nào tìm nhanh nhất?",
            "options": [
                "Lật lần lượt từng trang từ trang 1, 2, 3... cho đến khi gặp",
                "Mở đôi cuốn từ điển ở giữa, xem chữ cần tìm ở nửa trái hay nửa phải rồi bỏ hẳn nửa kia!",
                "Mở ngẫu nhiên từng trang",
                "Đọc ngược từ trang 1000 về 1"
            ],
            "answerIndex": 1,
            "explanation": "Đó chính là Tìm kiếm nhị phân (Binary Search)! Với 1000 trang, mỗi lần loại một nửa nên chỉ mất tối đa 10 lần lật thay vì 1000 lần!"
        },
        "theory": [
            {
                "heading": "Tìm kiếm tuần tự và Tìm kiếm nhị phân",
                "paragraphs": [
                    "Tìm kiếm tuần tự (Linear Search): đi từ đầu đến cuối danh sách. Dùng được cho MỌI danh sách (kể cả chưa sắp xếp), nhưng chậm nếu danh sách có hàng triệu phần tử.",
                    "Tìm kiếm nhị phân (Binary Search): BẮT BUỘC danh sách đã được sắp xếp! Ta đặt low = 0, high = n - 1, mỗi bước xem phần tử giữa mid = (low + high) // 2 rồi loại bỏ hẳn một nửa."
                ],
                "syntax": {
                    "title": "Cài đặt tìm kiếm nhị phân chuẩn",
                    "code": "def tim_nhi_phan(a, x):\n    lo, hi = 0, len(a) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if a[mid] == x:\n            return mid\n        elif a[mid] < x:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1",
                    "caption": "Điều kiện lặp là lo <= hi (có dấu = để không bỏ sót khi chỉ còn 1 phần tử!)."
                },
                "remember": [
                    "Tìm kiếm tuần tự: mọi dãy, tối đa n bước.",
                    "Tìm kiếm nhị phân: CHỈ dùng cho dãy đã sắp xếp, cực nhanh (~log2 n bước).",
                    "Muốn tìm vị trí ĐẦU TIÊN của x khi có nhiều phần tử trùng: khi thấy a[mid] == x, lưu kq = mid rồi tiếp tục thu hẹp về trái (hi = mid - 1)!"
                ],
                "understand": [
                    "Với 1 000 000 phần tử đã sắp xếp, tìm kiếm nhị phân chỉ tốn tối đa 20 lần so sánh!"
                ],
                "commonMistakes": [
                    {"wrong": "Dùng tìm kiếm nhị phân trên danh sách chưa sắp xếp", "right": "Chỉ dùng khi dãy đã tăng dần (hoặc giảm dần)", "reason": "Nếu dãy lộn xộn thì việc loại nửa trái/phải sẽ bỏ nhầm phần tử cần tìm!"}
                ],
                "glossary": [
                    {"term": "Linear Search", "vietnamese": "Tìm kiếm tuần tự", "note": "Kiểm tra lần lượt từng phần tử."},
                    {"term": "Binary Search", "vietnamese": "Tìm kiếm nhị phân", "note": "Chia đôi không gian tìm kiếm ở mỗi bước."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-81-1",
                "title": "Tìm kiếm tuần tự",
                "description": "Trả về chỉ số đầu tiên của x hoặc -1.",
                "code": "def tim_tuan_tu(a, x):\n    for i in range(len(a)):\n        if a[i] == x:\n            return i\n    return -1\n\nprint(tim_tuan_tu([7, 2, 9, 4], 9))",
                "lineExplanations": [
                    {"line": 3, "text": "Gặp phần tử bằng x trả về ngay chỉ số i."}
                ]
            },
            {
                "id": "ex-81-2",
                "title": "Tìm kiếm nhị phân",
                "description": "Tìm số 23 trong dãy tăng dần chỉ trong 2 bước!",
                "code": "def tim_nhi_phan(a, x):\n    lo, hi = 0, len(a) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if a[mid] == x: return mid\n        elif a[mid] < x: lo = mid + 1\n        else: hi = mid - 1\n    return -1\n\nprint(tim_nhi_phan([2, 5, 8, 12, 16, 23, 38, 56], 23))",
                "lineExplanations": [
                    {"line": 4, "text": "Lấy vị trí ở chính giữa đoạn [lo, hi]."},
                    {"line": 6, "text": "Nếu a[mid] < x thì loại bỏ nửa trái."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "binarySearch",
            "title": "Dãy thẻ tìm kiếm nhị phân (nửa bị loại mờ đi)",
            "description": "Quan sát mỗi bước chỉ lật đúng thẻ giữa mid rồi loại bỏ hẳn một nửa không cần xét!",
            "syncedCode": "lo, hi = 0, len(a) - 1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        return mid\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nreturn -1",
            "customInput": {
                "label": "Thử nhập: dãy_số | số_cần_tìm x:",
                "placeholder": "2 5 8 12 16 23 38 56 | 23",
                "defaultValue": "2 5 8 12 16 23 38 56 | 23",
                "hint": "Thử đổi 23 thành 5 hoặc 99 (không có) để xem cách loại nửa dãy!"
            },
            "params": {"target": 23}
        },
        "applyExercises": [
            {
                "id": "ad-81-1",
                "type": "mcq",
                "prompt": "Điều kiện BẮT BUỘC để dùng tìm kiếm nhị phân là gì?",
                "options": ["Dãy chỉ gồm số dương", "Dãy đã được sắp xếp có thứ tự", "Dãy có độ dài chẵn", "Không có điều kiện"],
                "answerIndex": 1,
                "hints": ["Nhớ ví dụ cuốn từ điển xếp theo bảng chữ cái!"],
                "explanation": "Tìm kiếm nhị phân yêu cầu dữ liệu đã sắp xếp."
            },
            {
                "id": "ad-81-2",
                "type": "predict",
                "prompt": "Với dãy [10, 20, 30, 40, 50] (chỉ số 0..4), bước đầu tiên tìm kiếm nhị phân xét phần tử giá trị mấy?",
                "acceptedAnswers": ["30"],
                "placeholder": "Nhập giá trị...",
                "hints": ["mid = (0 + 4) // 2 = 2 → a[2] là..."],
                "explanation": "Phần tử ở giữa (chỉ số 2) là 30."
            },
            {
                "id": "ad-81-3",
                "type": "mcq",
                "prompt": "Tìm một số trong 1024 số đã sắp xếp bằng tìm kiếm nhị phân cần TỐI ĐA khoảng mấy lần so sánh?",
                "options": ["512", "100", "11", "1024"],
                "answerIndex": 2,
                "hints": ["2^10 = 1024, mỗi bước chia đôi!"],
                "explanation": "Chỉ cần khoảng log2(1024) + 1 = 11 lần so sánh!"
            }
        ],
        "codingExercises": [
            {
                "id": "lt-81-1",
                "level": "luyen-tap",
                "title": "Cài đặt tìm kiếm tuần tự",
                "prompt": "Dòng 1 nhập danh sách số nguyên (chưa sắp xếp). Dòng 2 nhập số x. In chỉ số xuất hiện đầu tiên của x (đếm từ 0), nếu không có in -1.",
                "starterCode": "a = list(map(int, input().split()))\nx = int(input())\n",
                "sampleInput": "9 3 7 3 5\n3",
                "tests": [
                    {"input": "9 3 7 3 5\n3", "expected": "1", "description": "Tìm thấy tại vị trí 1"},
                    {"input": "1 2 3\n9", "expected": "-1", "description": "Không có → -1"},
                    {"input": "5\n5", "expected": "0", "description": "Biên: 1 phần tử ở chỉ số 0"}
                ],
                "hints": [
                    "Duyệt i từ 0 đến len(a)-1, thấy a[i] == x thì in i và break.",
                    "kq = -1\nfor i in range(len(a)):\n    if a[i] == x:\n        kq = i\n        break\nprint(kq)",
                    "Dùng break để dừng ngay tại vị trí đầu tiên."
                ],
                "solutionCode": "a = list(map(int, input().split()))\nx = int(input())\nkq = -1\nfor i in range(len(a)):\n    if a[i] == x:\n        kq = i\n        break\nprint(kq)",
                "solutionExplanation": "Duyệt tuần tự từng phần tử và dừng ngay khi tìm thấy."
            },
            {
                "id": "lt-81-2",
                "level": "luyen-tap",
                "title": "Cài đặt tìm kiếm nhị phân",
                "prompt": "Dòng 1 nhập dãy số nguyên ĐÃ SẮP XẾP TĂNG DẦN (các phần tử đôi một khác nhau). Dòng 2 nhập x. Dùng tìm kiếm nhị phân in chỉ số của x, nếu không có in -1.",
                "starterCode": "a = list(map(int, input().split()))\nx = int(input())\n",
                "sampleInput": "2 5 8 12 16 23 38\n16",
                "tests": [
                    {"input": "2 5 8 12 16 23 38\n16", "expected": "4", "description": "Tìm 16 ở chỉ số 4"},
                    {"input": "2 5 8 12\n2", "expected": "0", "description": "Biên trái đầu dãy"},
                    {"input": "2 5 8 12\n10", "expected": "-1", "description": "Không tồn tại"}
                ],
                "hints": [
                    "Đặt lo = 0, hi = len(a) - 1, lặp while lo <= hi.",
                    "lo, hi, kq = 0, len(a) - 1, -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x: kq = mid; break\n    elif a[mid] < x: lo = mid + 1\n    else: hi = mid - 1\nprint(kq)",
                    "Nhớ cập nhật lo = mid + 1 và hi = mid - 1 để không lặp vô hạn!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nx = int(input())\nlo, hi = 0, len(a) - 1\nkq = -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        kq = mid\n        break\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)",
                "solutionExplanation": "Mỗi bước thu hẹp một nửa khoảng [lo, hi]."
            },
            {
                "id": "nc-81-1",
                "level": "nang-cao",
                "title": "Tìm kiếm nhị phân vị trí ĐẦU TIÊN của x",
                "prompt": "Dòng 1 nhập dãy số nguyên tăng dần (CÓ THỂ CÓ NHIỀU PHẦN TỬ BẰNG NHAU). Dòng 2 nhập x. Dùng tìm kiếm nhị phân in vị trí xuất hiện ĐẦU TIÊN (nhỏ nhất) của x, hoặc -1 nếu không có.",
                "starterCode": "a = list(map(int, input().split()))\nx = int(input())\n",
                "sampleInput": "1 2 2 2 5 7\n2",
                "tests": [
                    {"input": "1 2 2 2 5 7\n2", "expected": "1", "description": "Nhiều số 2 → vị trí đầu tiên là 1"},
                    {"input": "4 4 4 4\n4", "expected": "0", "description": "Biên: toàn bộ bằng x → 0"},
                    {"input": "1 3 5 7\n4", "expected": "-1", "description": "Không tồn tại"}
                ],
                "hints": [
                    "Khi thấy a[mid] == x, ĐỪNG break ngay! Hãy lưu kq = mid rồi gán hi = mid - 1 để tìm tiếp bên trái xem có vị trí nào sớm hơn không!",
                    "lo, hi, kq = 0, len(a) - 1, -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        kq = mid\n        hi = mid - 1\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)",
                    "Đây là kỹ thuật tìm kiếm nhị phân biên trái (lower bound) cực hay trong thi HSG!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nx = int(input())\nlo, hi = 0, len(a) - 1\nkq = -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if a[mid] == x:\n        kq = mid\n        hi = mid - 1\n    elif a[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(kq)",
                "solutionExplanation": "Lưu tạm kq = mid và tiếp tục tìm sang trái đảm bảo tìm đúng chỉ số nhỏ nhất."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Tuần tự", "content": "Chạy trên mọi dãy, tối đa n bước."},
                {"title": "Nhị phân", "content": "Cần dãy đã sắp xếp, chỉ tốn ~log2(n) bước."},
                {"title": "Vị trí đầu tiên", "content": "Gặp a[mid] == x thì lưu kq = mid và đẩy hi = mid - 1."}
            ],
            "selfCheck": [
                {"question": "Tìm kiếm nhị phân dùng được cho dãy [9, 2, 7, 1] chưa sắp xếp không?", "options": ["Được", "Không được", "Chỉ khi tìm số 1", "Luôn được"], "answerIndex": 1, "explanation": "Phải sắp xếp trước khi tìm kiếm nhị phân."},
                {"question": "Trong tìm kiếm nhị phân, nếu a[mid] < x thì cập nhật gì?", "options": ["lo = mid + 1", "hi = mid - 1", "lo = mid - 1", "Dừng luôn"], "answerIndex": 0, "explanation": "x nằm bên phải mid nên dịch lo sang mid + 1."},
                {"question": "Vì sao điều kiện vòng lặp là lo <= hi thay vì lo < hi?", "options": ["Để không bỏ sót trường hợp đoạn còn đúng 1 phần tử (lo == hi)", "Cho đẹp", "Không có sự khác biệt", "Bắt buộc bởi Python"], "answerIndex": 0, "explanation": "Khi lo == hi vẫn còn 1 phần tử chưa kiểm tra."},
                {"question": "Tìm kiếm tuần tự trả về gì khi không thấy x?", "options": ["0", "-1 (theo quy ước phổ biến)", "len(a)", "1"], "answerIndex": 1, "explanation": "Quy ước -1 vì chỉ số hợp lệ luôn >= 0."},
                {"question": "Số bước tìm kiếm nhị phân trên 64 phần tử tối đa khoảng mấy?", "options": ["7", "32", "64", "16"], "answerIndex": 0, "explanation": "2^6 = 64 nên chỉ cần tối đa 7 bước."}
            ]
        }
    }),

    ("chuong-08/bai-02.json", {
        "id": "8.2",
        "chapterId": "chuong-08",
        "chapterTitle": "Chương 8. Thuật toán cơ bản và ôn thi",
        "order": 29,
        "kind": "lesson",
        "title": "Bài 8.2. Thuật toán sắp xếp",
        "subtitle": "Sắp xếp nổi bọt (Bubble), chọn (Selection), chèn (Insertion) và dừng sớm",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Cho dãy [5, 1, 4, 2, 8]. Ta thực hiện ĐÚNG 1 LƯỢT sắp xếp nổi bọt (so sánh từng cặp kề nhau, trái lớn hơn phải thì đổi chỗ).",
            "question": "Sau lượt nổi bọt ĐẦU TIÊN, dãy trở thành gì?",
            "options": [
                "[1, 2, 4, 5, 8]",
                "[1, 4, 2, 5, 8]",
                "[5, 4, 2, 1, 8]",
                "[1, 5, 4, 2, 8]"
            ],
            "answerIndex": 1,
            "explanation": "(5,1)→đổi [1,5,4,2,8]; (5,4)→đổi [1,4,5,2,8]; (5,2)→đổi [1,4,2,5,8]; (5,8)→giữ. Sau lượt 1 được [1, 4, 2, 5, 8] và số lớn nhất (8) đã yên vị ở cuối!"
        },
        "theory": [
            {
                "heading": "Ba thuật toán sắp xếp nền tảng",
                "paragraphs": [
                    "Tuy Python có sẵn sort(), học sinh THCS ôn thi cần hiểu rõ bản chất 3 thuật toán cơ bản: Nổi bọt (Bubble Sort — so cặp kề nhau, số lớn nổi về cuối), Chọn (Selection Sort — mỗi lượt tìm số nhỏ nhất đưa lên đầu), và Chèn (Insertion Sort — giống xếp bài tú lơ khơ, chèn từng lá vào đúng vị trí).",
                    "Mẹo tối ưu cho Nổi bọt: dùng cờ `da_doi = False`; nếu cả lượt không có cặp nào đổi chỗ nghĩa là dãy ĐÃ XONG → break dừng sớm ngay!"
                ],
                "syntax": {
                    "title": "Sắp xếp nổi bọt có dừng sớm",
                    "code": "for i in range(n - 1):\n    da_doi = False\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n            da_doi = True\n    if not da_doi:\n        break",
                    "caption": "Nhờ cờ da_doi, nếu dãy đã tăng dần sẵn thì nổi bọt chỉ chạy đúng 1 lượt!"
                },
                "remember": [
                    "Nổi bọt: so cặp kề a[j] > a[j+1] rồi đổi chỗ.",
                    "Chọn: tìm vị trí nhỏ nhất trong đoạn còn lại rồi đổi lên vị trí i.",
                    "Chèn: dịch các phần tử lớn hơn sang phải rồi chèn key vào chỗ trống."
                ],
                "understand": [
                    "Cả 3 thuật toán cơ bản đều dùng 2 vòng lặp lồng nhau (tốn khoảng n² bước), phù hợp cho n vài nghìn; khi n rất lớn ta dùng hàm sort() tích hợp (Timsort, O(n log n))."
                ],
                "commonMistakes": [
                    {"wrong": "for j in range(n): if a[j] > a[j + 1]", "right": "for j in range(n - 1 - i):", "reason": "Khi j = n - 1 thì a[j + 1] sẽ vượt chỉ số gây IndexError!"}
                ],
                "glossary": [
                    {"term": "Bubble Sort", "vietnamese": "Sắp xếp nổi bọt", "note": "Đổi chỗ các cặp kề nhau sai thứ tự."},
                    {"term": "Selection Sort", "vietnamese": "Sắp xếp chọn", "note": "Chọn phần tử nhỏ nhất đưa dần về đầu."},
                    {"term": "Insertion Sort", "vietnamese": "Sắp xếp chèn", "note": "Chèn từng phần tử vào đoạn đã xếp phía trước."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-82-1",
                "title": "Sắp xếp chọn (Selection Sort)",
                "description": "Mỗi lượt tìm vị trí nhỏ nhất min_idx rồi hoán đổi với a[i].",
                "code": "a = [64, 25, 12, 22, 11]\nn = len(a)\nfor i in range(n - 1):\n    min_idx = i\n    for j in range(i + 1, n):\n        if a[j] < a[min_idx]:\n            min_idx = j\n    a[i], a[min_idx] = a[min_idx], a[i]\nprint(a)",
                "lineExplanations": [
                    {"line": 4, "text": "Giả sử a[i] nhỏ nhất trong đoạn từ i về cuối."},
                    {"line": 8, "text": "Đưa phần tử nhỏ nhất tìm được về đúng vị trí i."}
                ]
            },
            {
                "id": "ex-82-2",
                "title": "Sắp xếp chèn (Insertion Sort)",
                "description": "Giống cách xếp từng lá bài trên tay cho tăng dần.",
                "code": "a = [5, 2, 4, 6, 1, 3]\nfor i in range(1, len(a)):\n    key = a[i]\n    j = i - 1\n    while j >= 0 and a[j] > key:\n        a[j + 1] = a[j]\n        j -= 1\n    a[j + 1] = key\nprint(a)",
                "lineExplanations": [
                    {"line": 5, "text": "Đẩy các phần tử lớn hơn key sang phải 1 ô."},
                    {"line": 8, "text": "Đặt key vào vị trí trống vừa tạo."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "sort",
            "title": "Ống nghiệm và tia laser — Sắp xếp nổi bọt 3D",
            "description": "Tia laser quét từng cặp ống nghiệm kề nhau và đổi chỗ cho đến khi cả dãy tăng dần!",
            "syncedCode": "for i in range(n - 1):\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\nprint(a)",
            "customInput": {
                "label": "Thử dãy ống nghiệm mới (3–7 số):",
                "placeholder": "5 1 4 2 8",
                "defaultValue": "5 1 4 2 8",
                "hint": "Ví dụ: 9 3 7 1 5 rồi bấm Chạy xem tia laser sắp xếp!"
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-82-1",
                "type": "predict",
                "prompt": "Với dãy [4, 2, 5, 1], sau LƯỢT 1 của sắp xếp CHỌN (tìm min đưa lên đầu), dãy thành gì? (Viết 4 số cách nhau dấu cách)",
                "acceptedAnswers": ["1 2 5 4"],
                "placeholder": "Ví dụ: 1 ...",
                "hints": ["Số nhỏ nhất là 1 (vị trí 3), đổi chỗ với phần tử đầu (4)."],
                "explanation": "Đổi chỗ 4 và 1 được 1 2 5 4."
            },
            {
                "id": "ad-82-2",
                "type": "mcq",
                "prompt": "Thuật toán nào giống cách em xếp bài trên tay: rút từng lá mới chèn vào đúng chỗ trong phần đã xếp?",
                "options": ["Nổi bọt", "Chọn", "Chèn (Insertion Sort)", "Tìm nhị phân"],
                "answerIndex": 2,
                "hints": ["Tên thuật toán có chữ 'chèn'."],
                "explanation": "Insertion Sort chèn từng phần tử vào vị trí thích hợp."
            },
            {
                "id": "ad-82-3",
                "type": "mcq",
                "prompt": "Khi thêm cờ dừng sớm cho nổi bọt, nếu dãy ban đầu ĐÃ tăng dần thì chạy mấy lượt vòng ngoài?",
                "options": ["1 lượt rồi dừng ngay", "n lượt", "n * n lượt", "0 lượt"],
                "answerIndex": 0,
                "hints": ["Lượt 1 kiểm tra thấy không đổi chỗ cặp nào → break!"],
                "explanation": "Chỉ cần đúng 1 lượt kiểm tra để biết dãy đã sắp xếp xong."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-82-1",
                "level": "luyen-tap",
                "title": "Cài đặt sắp xếp nổi bọt & đếm số lần đổi chỗ",
                "prompt": "Nhập 1 dòng các số nguyên. Cài đặt sắp xếp nổi bọt (tăng dần). Dòng 1 in dãy đã sắp xếp (cách nhau dấu cách), dòng 2 in tổng số lần đổi chỗ đã thực hiện.",
                "starterCode": "a = list(map(int, input().split()))\nn = len(a)\ndem = 0\n",
                "sampleInput": "5 1 4 2 8",
                "tests": [
                    {"input": "5 1 4 2 8", "expected": "1 2 4 5 8\n4", "description": "Dãy mẫu cần 4 lần đổi"},
                    {"input": "1 2 3 4", "expected": "1 2 3 4\n0", "description": "Biên: đã tăng dần → 0 lần đổi"},
                    {"input": "3 2 1", "expected": "1 2 3\n3", "description": "Biên: giảm dần hoàn toàn → 3 lần đổi"}
                ],
                "hints": [
                    "Mỗi khi a[j] > a[j + 1], hoán đổi và tăng dem += 1.",
                    "for i in range(n - 1):\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n            dem += 1\nprint(*a)\nprint(dem)",
                    "Số lần đổi chỗ của nổi bọt cũng chính là số cặp nghịch thế của dãy!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nn = len(a)\ndem = 0\nfor i in range(n - 1):\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n            dem += 1\nprint(*a)\nprint(dem)",
                "solutionExplanation": "Đếm trực tiếp mỗi lần thực hiện phép hoán đổi."
            },
            {
                "id": "lt-82-2",
                "level": "luyen-tap",
                "title": "Cài đặt sắp xếp chọn (Selection Sort)",
                "prompt": "Nhập 1 dòng các số nguyên. Tự cài đặt sắp xếp chọn (không dùng sort/sorted) để xếp tăng dần và in dãy kết quả.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "9 4 7 2 5",
                "tests": [
                    {"input": "9 4 7 2 5", "expected": "2 4 5 7 9", "description": "Dãy 5 số"},
                    {"input": "5", "expected": "5", "description": "Biên: 1 số"},
                    {"input": "-3 0 -7 2", "expected": "-7 -3 0 2", "description": "Có số âm và 0"}
                ],
                "hints": [
                    "Với mỗi i từ 0 đến n - 2, tìm chỉ số min_idx nhỏ nhất từ i đến n - 1 rồi đổi với i.",
                    "n = len(a)\nfor i in range(n - 1):\n    m = i\n    for j in range(i + 1, n):\n        if a[j] < a[m]: m = j\n    a[i], a[m] = a[m], a[i]\nprint(*a)",
                    "Đổi chỗ đúng 1 lần sau mỗi lượt vòng ngoài."
                ],
                "solutionCode": "a = list(map(int, input().split()))\nn = len(a)\nfor i in range(n - 1):\n    m = i\n    for j in range(i + 1, n):\n        if a[j] < a[m]:\n            m = j\n    a[i], a[m] = a[m], a[i]\nprint(*a)",
                "solutionExplanation": "Selection Sort tìm min đoạn chưa xếp rồi hoán đổi lên đầu đoạn."
            },
            {
                "id": "nc-82-1",
                "level": "nang-cao",
                "title": "Nổi bọt dừng sớm & đếm số lượt đã chạy",
                "prompt": "Nhập 1 dòng các số nguyên (n >= 2). Cài đặt nổi bọt có cờ dừng sớm (break ngay khi một lượt không có lần đổi chỗ nào). Dòng 1 in dãy đã xếp, dòng 2 in số lượt vòng ngoài đã chạy.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "1 2 4 3 5",
                "tests": [
                    {"input": "1 2 3 4 5", "expected": "1 2 3 4 5\n1", "description": "Đã tăng sẵn → chỉ chạy đúng 1 lượt!"},
                    {"input": "1 2 4 3 5", "expected": "1 2 3 4 5\n2", "description": "Lượt 1 đổi (4,3), lượt 2 không đổi → dừng ở lượt 2"},
                    {"input": "3 2 1", "expected": "1 2 3\n2", "description": "3 phần tử tối đa n-1 = 2 lượt"}
                ],
                "hints": [
                    "Tăng biến luot += 1 ở đầu mỗi vòng ngoài; cuối vòng ngoài nếu not da_doi thì break.",
                    "n = len(a)\nluot = 0\nfor i in range(n - 1):\n    luot += 1\n    da_doi = False\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n            da_doi = True\n    if not da_doi:\n        break\nprint(*a)\nprint(luot)",
                    "Dừng sớm tiết kiệm rất nhiều thời gian với dãy gần như đã xếp!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nn = len(a)\nluot = 0\nfor i in range(n - 1):\n    luot += 1\n    da_doi = False\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n            da_doi = True\n    if not da_doi:\n        break\nprint(*a)\nprint(luot)",
                "solutionExplanation": "Cờ da_doi phát hiện ngay khi dãy đã hoàn chỉnh."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Nổi bọt", "content": "So từng cặp kề, thêm cờ dừng sớm cho tối ưu."},
                {"title": "Chọn", "content": "Tìm min đoạn sau đổi lên vị trí i."},
                {"title": "Chèn", "content": "Chèn từng phần tử vào đúng chỗ trong đoạn đã xếp."}
            ],
            "selfCheck": [
                {"question": "Sau lượt nổi bọt đầu tiên (tăng dần), phần tử nào chắc chắn đứng cuối?", "options": ["Nhỏ nhất", "Lớn nhất", "Phần tử giữa", "Ngẫu nhiên"], "answerIndex": 1, "explanation": "Phần tử lớn nhất nổi lên tận vị trí cuối cùng."},
                {"question": "Ba thuật toán nổi bọt, chọn, chèn có tốc độ trung bình bậc mấy?", "options": ["O(1)", "O(n)", "O(n²)", "O(log n)"], "answerIndex": 2, "explanation": "Đều dùng hai vòng lặp lồng nhau nên bậc O(n²)."},
                {"question": "Khi dãy có 5 phần tử, vòng ngoài của nổi bọt chạy tối đa mấy lượt?", "options": ["3", "4", "5", "25"], "answerIndex": 1, "explanation": "Tối đa n - 1 = 4 lượt (phần tử cuối tự đúng chỗ)."},
                {"question": "Thuật toán nào đổi chỗ ít nhất (tối đa n - 1 lần)?", "options": ["Nổi bọt", "Chọn (Selection Sort)", "Cả hai như nhau", "Không cái nào"], "answerIndex": 1, "explanation": "Selection Sort mỗi lượt chỉ đổi tối đa 1 lần."},
                {"question": "Muốn sắp xếp giảm dần trong nổi bọt, đổi điều kiện a[j] > a[j+1] thành gì?", "options": ["a[j] < a[j+1]", "a[j] == a[j+1]", "a[j] != a[j+1]", "Không đổi được"], "answerIndex": 0, "explanation": "Đổi dấu > thành < sẽ đẩy số nhỏ về cuối."}
            ]
        }
    }),

    ("chuong-08/bai-03.json", {
        "id": "8.3",
        "chapterId": "chuong-08",
        "chapterTitle": "Chương 8. Thuật toán cơ bản và ôn thi",
        "order": 30,
        "kind": "lesson",
        "title": "Bài 8.3. Thuật toán số học",
        "subtitle": "Ước–bội, ƯCLN–BCNN, kiểm tra nguyên tố đến √n và Sàng Eratosthenes",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Để kiểm tra số 97 có phải số nguyên tố không, bạn An thử chia từ 2 đến 96 (95 phép chia). Bạn Bình chỉ thử chia từ 2 đến 9 (chỉ 8 phép chia!).",
            "question": "Vì sao bạn Bình chỉ cần thử đến 9 (phần nguyên của √97)?",
            "options": [
                "Vì Bình đoán bừa",
                "Vì nếu n = a × b là hợp số thì ít nhất một trong hai ước a hoặc b PHẢI nhỏ hơn hoặc bằng √n!",
                "Vì mọi số nguyên tố đều nhỏ hơn 10",
                "Vì 97 chia hết cho 9"
            ],
            "answerIndex": 1,
            "explanation": "Nếu cả a và b đều > √n thì a × b > n (vô lý!). Nhờ định lý nhỏ này, kiểm tra số 1 tỷ chỉ cần 31 622 bước thay vì 1 tỷ bước!"
        },
        "theory": [
            {
                "heading": "Kiểm tra đến √n, ƯCLN–BCNN và Sàng Eratosthenes",
                "paragraphs": [
                    "Bội chung nhỏ nhất liên hệ trực tiếp với ƯCLN: BCNN(a, b) = (a * b) // UCLN(a, b).",
                    "Khi cần tìm TẤT CẢ số nguyên tố từ 1 đến N lớn (như 1 000 000), kiểm tra từng số vẫn chậm — ta dùng Sàng Eratosthenes: đánh dấu mọi số là nguyên tố, rồi với mỗi số nguyên tố p từ 2 đến √N, gạch bỏ hết các bội số p², p²+p, p²+2p...!"
                ],
                "syntax": {
                    "title": "Sàng Eratosthenes siêu tốc",
                    "code": "sang = [True] * (n + 1)\nsang[0] = sang[1] = False\nfor p in range(2, int(n ** 0.5) + 1):\n    if sang[p]:\n        for m in range(p * p, n + 1, p):\n            sang[m] = False\nso_luong = sum(sang)",
                    "caption": "Sàng Eratosthenes tìm hết 78 498 số nguyên tố đến 1 000 000 chỉ trong tích tắc!"
                },
                "remember": [
                    "Kiểm tra nguyên tố chỉ cần duyệt i từ 2 đến int(n ** 0.5).",
                    "BCNN(a, b) = a * b // math.gcd(a, b).",
                    "Sàng Eratosthenes gạch bội từ p * p (vì các bội nhỏ hơn như 2p, 3p đã bị gạch trước đó rồi!)."
                ],
                "understand": [
                    "Đếm số ước của n cũng chỉ cần duyệt đến √n: mỗi khi n % i == 0 thì ta tìm được CẢ HAI ước là i và n // i (trừ trường hợp i == n // i chỉ đếm 1)!"
                ],
                "commonMistakes": [
                    {"wrong": "Quên đặt sang[0] = sang[1] = False", "right": "Luôn loại 0 và 1 trước khi đếm", "reason": "0 và 1 không phải số nguyên tố."}
                ],
                "glossary": [
                    {"term": "Sieve of Eratosthenes", "vietnamese": "Sàng Eratosthenes", "note": "Thuật toán cổ đại tìm nhanh mọi số nguyên tố đến N."},
                    {"term": "GCD / LCM", "vietnamese": "ƯCLN / BCNN", "note": "Ước chung lớn nhất và Bội chung nhỏ nhất."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-83-1",
                "title": "Kiểm tra số 97 chỉ trong 8 bước",
                "description": "Duyệt i từ 2 đến √97 = 9.",
                "code": "def la_nt(n):\n    if n < 2: return False\n    for i in range(2, int(n ** 0.5) + 1):\n        if n % i == 0:\n            return False\n    return True\n\nprint('97:', la_nt(97), '| 91:', la_nt(91))",
                "lineExplanations": [
                    {"line": 3, "text": "91 = 7 * 13 bị phát hiện ngay ở i = 7."}
                ]
            },
            {
                "id": "ex-83-2",
                "title": "Tính ƯCLN và BCNN",
                "description": "Dùng math.gcd và công thức BCNN.",
                "code": "import math\na, b = 12, 18\nu = math.gcd(a, b)\nbcnn = a * b // u\nprint('UCLN:', u, 'BCNN:', bcnn)",
                "lineExplanations": [
                    {"line": 4, "text": "12 * 18 // 6 = 36."}
                ]
            }
        ],
        "scene": {
            "type": "gridCubes",
            "variant": "sieve",
            "title": "Bảng số Sàng Eratosthenes — Hợp số chìm xuống",
            "description": "Xem từng số nguyên tố p đánh chìm tất cả các bội số của nó; những khối còn nổi lên chính là số nguyên tố!",
            "syncedCode": "sang = [True] * (n + 1)\nsang[0] = sang[1] = False\nfor p in range(2, int(n**0.5) + 1):\n    if sang[p]:\n        for m in range(p*p, n + 1, p):\n            sang[m] = False",
            "customInput": {
                "label": "Thử giới hạn sàng N (10 đến 36):",
                "placeholder": "30",
                "defaultValue": "30",
                "hint": "Thử nhập 20 hoặc 36 để xem bảng số sàng."
            },
            "params": {"limit": 30}
        },
        "applyExercises": [
            {
                "id": "ad-83-1",
                "type": "predict",
                "prompt": "Để kiểm tra 101 có nguyên tố không bằng cách đến √n, cần thử chia tối đa đến số nguyên nào?",
                "acceptedAnswers": ["10"],
                "placeholder": "Nhập số...",
                "hints": ["10 × 10 = 100 <= 101 < 11 × 11."],
                "explanation": "int(101 ** 0.5) = 10."
            },
            {
                "id": "ad-83-2",
                "type": "predict",
                "prompt": "BCNN của 6 và 8 là bao nhiêu?",
                "acceptedAnswers": ["24"],
                "placeholder": "Nhập BCNN...",
                "hints": ["ƯCLN(6, 8) = 2 → 6 * 8 // 2."],
                "explanation": "BCNN(6, 8) = 24."
            },
            {
                "id": "ad-83-3",
                "type": "mcq",
                "prompt": "Trong sàng Eratosthenes, khi p = 5, ta bắt đầu gạch bội của 5 từ số nào?",
                "options": ["10", "15", "20", "25 (tức p * p)"],
                "answerIndex": 3,
                "hints": ["10, 15, 20 đã bị gạch khi p = 2 và p = 3 rồi!"],
                "explanation": "Bắt đầu từ p * p = 25 giúp tránh gạch lại các bội đã bị gạch trước đó."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-83-1",
                "level": "luyen-tap",
                "title": "Tính ƯCLN và BCNN của hai số",
                "prompt": "Nhập 2 số nguyên dương a và b (2 dòng). In ra ƯCLN và BCNN trên 1 dòng cách nhau bởi dấu cách.",
                "starterCode": "import math\na = int(input())\nb = int(input())\n",
                "sampleInput": "12\n18",
                "tests": [
                    {"input": "12\n18", "expected": "6 36", "description": "12 và 18"},
                    {"input": "7\n13", "expected": "1 91", "description": "Biên: hai số nguyên tố cùng nhau"},
                    {"input": "5\n5", "expected": "5 5", "description": "Biên: hai số bằng nhau"}
                ],
                "hints": [
                    "u = math.gcd(a, b), bcnn = a * b // u.",
                    "print(u, a * b // u)",
                    "Dùng chia nguyên // để BCNN luôn là số nguyên."
                ],
                "solutionCode": "import math\na = int(input())\nb = int(input())\nu = math.gcd(a, b)\nprint(u, a * b // u)",
                "solutionExplanation": "Công thức cơ bản BCNN(a, b) = a * b // UCLN(a, b)."
            },
            {
                "id": "lt-83-2",
                "level": "luyen-tap",
                "title": "Liệt kê tất cả ước của n theo thứ tự tăng dần (đến √n)",
                "prompt": "Nhập số nguyên dương n (có thể tới 10^9). Tìm tất cả các ước dương của n bằng cách duyệt đến √n và in theo thứ tự tăng dần trên 1 dòng.",
                "starterCode": "n = int(input())\n",
                "sampleInput": "36",
                "tests": [
                    {"input": "36", "expected": "1 2 3 4 6 9 12 18 36", "description": "Biên số chính phương: 6 chỉ xuất hiện 1 lần!"},
                    {"input": "12", "expected": "1 2 3 4 6 12", "description": "n = 12"},
                    {"input": "1", "expected": "1", "description": "Biên: n = 1"}
                ],
                "hints": [
                    "Duyệt i từ 1 đến int(n ** 0.5). Nếu n % i == 0: thêm i; nếu n // i != i thì thêm cả n // i. Cuối cùng sắp xếp và in!",
                    "uoc = []\nfor i in range(1, int(n ** 0.5) + 1):\n    if n % i == 0:\n        uoc.append(i)\n        if i != n // i:\n            uoc.append(n // i)\nuoc.sort()\nprint(*uoc)",
                    "Kiểm tra i != n // i tránh lặp đôi ước √n với số chính phương như 36."
                ],
                "solutionCode": "n = int(input())\nuoc = []\nfor i in range(1, int(n ** 0.5) + 1):\n    if n % i == 0:\n        uoc.append(i)\n        if i != n // i:\n            uoc.append(n // i)\nuoc.sort()\nprint(*uoc)",
                "solutionExplanation": "Duyệt đến √n xử lý cực nhanh kể cả n = 10^9."
            },
            {
                "id": "nc-83-1",
                "level": "nang-cao",
                "title": "Đếm số nguyên tố đến N bằng Sàng Eratosthenes",
                "prompt": "Nhập số nguyên dương n (có thể tới 1 000 000). Dùng Sàng Eratosthenes đếm và in số lượng số nguyên tố <= n.",
                "starterCode": "n = int(input())\n# Cài đặt Sàng Eratosthenes\n",
                "sampleInput": "100",
                "tests": [
                    {"input": "100", "expected": "25", "description": "25 số nguyên tố <= 100"},
                    {"input": "1", "expected": "0", "description": "Biên: n = 1 → 0"},
                    {"input": "10000", "expected": "1229", "description": "1229 số nguyên tố <= 10 000"}
                ],
                "hints": [
                    "Nếu n < 2 in 0; ngược lại tạo mảng sang = [True] * (n + 1), đánh False cho 0, 1 và mọi bội p*p..n.",
                    "if n < 2:\n    print(0)\nelse:\n    sang = [True] * (n + 1)\n    sang[0] = sang[1] = False\n    for p in range(2, int(n ** 0.5) + 1):\n        if sang[p]:\n            for m in range(p * p, n + 1, p):\n                sang[m] = False\n    print(sum(sang))",
                    "Trong Python, True có giá trị 1 và False có giá trị 0 nên sum(sang) đếm ngay số lượng số nguyên tố!"
                ],
                "solutionCode": "n = int(input())\nif n < 2:\n    print(0)\nelse:\n    sang = [True] * (n + 1)\n    sang[0] = sang[1] = False\n    for p in range(2, int(n ** 0.5) + 1):\n        if sang[p]:\n            for m in range(p * p, n + 1, p):\n                sang[m] = False\n    print(sum(sang))",
                "solutionExplanation": "Sàng Eratosthenes chạy trong O(n log log n), dễ dàng xử lý tới 1 000 000."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Nguyên tố đến √n", "content": "Chỉ duyệt từ 2 đến int(n ** 0.5)."},
                {"title": "ƯCLN & BCNN", "content": "BCNN(a, b) = a * b // gcd(a, b)."},
                {"title": "Sàng Eratosthenes", "content": "Tìm toàn bộ số nguyên tố đến N siêu tốc."}
            ],
            "selfCheck": [
                {"question": "Có bao nhiêu số nguyên tố nhỏ hơn hoặc bằng 10?", "options": ["3", "4 (2, 3, 5, 7)", "5", "6"], "answerIndex": 1, "explanation": "2, 3, 5, 7."},
                {"question": "Nếu a = 4, b = 6 thì ƯCLN và BCNN là?", "options": ["2 và 12", "4 và 24", "2 và 24", "1 và 24"], "answerIndex": 0, "explanation": "ƯCLN = 2, BCNN = 24 // 2 = 12."},
                {"question": "Trong sàng Eratosthenes đến N, vòng ngoài chỉ cần chạy p đến đâu?", "options": ["N", "N // 2", "int(N ** 0.5)", "10"], "answerIndex": 2, "explanation": "Mọi hợp số <= N đều có ít nhất 1 ước nguyên tố <= √N."},
                {"question": "Số 25 có mấy ước dương?", "options": ["2", "3 (1, 5, 25)", "4", "5"], "answerIndex": 1, "explanation": "Số chính phương luôn có số lượng ước là số lẻ!"},
                {"question": "sum([False, False, True, True, False]) bằng mấy?", "options": ["2", "5", "True", "Lỗi"], "answerIndex": 0, "explanation": "True tương ứng 1, False tương ứng 0."}
            ]
        }
    }),

    ("chuong-08/bai-04.json", {
        "id": "8.4",
        "chapterId": "chuong-08",
        "chapterTitle": "Chương 8. Thuật toán cơ bản và ôn thi",
        "order": 31,
        "kind": "lesson",
        "title": "Bài 8.4. Mảng đếm, mảng cộng dồn và độ phức tạp",
        "subtitle": "Tổng đoạn [l, r] trong 1 phép trừ, mảng đếm tần suất và vì sao O(n) nhanh hơn O(n²)",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Cho dãy 100 000 số và 100 000 câu hỏi: 'Tổng các số từ vị trí l đến r là bao nhiêu?'. Nếu mỗi câu lại chạy 1 vòng for cộng từ l đến r thì cần tới 10 TỶ phép tính (quá thời gian ngay!).",
            "question": "Làm sao trả lời MỖI câu hỏi tổng đoạn [l, r] chỉ bằng ĐÚNG 1 PHÉP TRỪ?",
            "options": [
                "Không thể làm được",
                "Tính trước mảng cộng dồn pref[i] = tổng i phần tử đầu, rồi tổng [l, r] = pref[r] - pref[l - 1]!",
                "Sắp xếp lại mảng",
                "Chỉ cộng 10 phần tử đầu"
            ],
            "answerIndex": 1,
            "explanation": "Tuyệt chiêu Mảng cộng dồn (Prefix Sum)! Chỉ cần 1 vòng lặp chuẩn bị ban đầu (O(n)), sau đó MỖI câu hỏi trả lời tức thì O(1)!"
        },
        "theory": [
            {
                "heading": "Mảng cộng dồn, Mảng đếm và Độ phức tạp nhập môn",
                "paragraphs": [
                    "Khi dữ liệu lớn (n = 100 000), thuật toán 2 vòng lặp lồng nhau tốn ~n² = 10 tỷ bước (chạy hàng chục giây — bị TLE quá thời gian!). Còn thuật toán 1 vòng lặp chỉ tốn ~n = 100 000 bước (chạy chưa tới 0.05 giây!).",
                    "Hai kỹ thuật tối ưu kinh điển nhất thi HSG THCS:\n1. Mảng cộng dồn (Prefix Sum): pref[0] = 0, pref[i] = pref[i-1] + a[i-1] → tổng đoạn 1-based [l..r] là pref[r] - pref[l-1].\n2. Mảng đếm / Từ điển đếm (Frequency Count): đếm cặp có tổng bằng k chỉ trong 1 vòng lặp duy nhất!"
                ],
                "syntax": {
                    "title": "Mảng cộng dồn trả lời tổng đoạn [l, r] trong O(1)",
                    "code": "a = [3, 1, 4, 1, 5]\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\n# pref = [0, 3, 4, 8, 9, 14]\n# Tổng từ phần tử thứ 2 đến thứ 4 (1 + 4 + 1 = 6):\nprint(pref[4] - pref[2 - 1])  # 9 - 3 = 6",
                    "caption": "Quy ước đánh số 1..n cho l, r thì công thức luôn là pref[r] - pref[l - 1], không bao giờ sợ lỗi chỉ số âm!"
                },
                "remember": [
                    "pref[0] = 0 giúp công thức pref[r] - pref[l - 1] đúng cả khi l = 1.",
                    "Đếm cặp a[i] + a[j] == k trong O(n): với mỗi x, cộng thêm so_lan.get(k - x, 0) rồi tăng so_lan[x]!",
                    "Khi n <= 1000, O(n²) ổn; khi n >= 100 000, cần thuật toán O(n) hoặc O(n log n)."
                ],
                "understand": [
                    "Độ phức tạp thời gian (Time Complexity) đo số bước cơ bản tăng nhanh cỡ nào khi kích thước dữ liệu n tăng lên."
                ],
                "commonMistakes": [
                    {"wrong": "Tổng đoạn [l, r] tính bằng pref[r] - pref[l]", "right": "pref[r] - pref[l - 1]", "reason": "Trừ pref[l] sẽ làm mất luôn phần tử tại vị trí l!"}
                ],
                "glossary": [
                    {"term": "Prefix Sum", "vietnamese": "Mảng cộng dồn", "note": "Lưu tổng tiền tố để tính tổng đoạn trong O(1)."},
                    {"term": "Time Complexity", "vietnamese": "Độ phức tạp thời gian", "note": "Đánh giá tốc độ thuật toán theo kích thước đầu vào n."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-84-1",
                "title": "Trả lời nhanh nhiều truy vấn tổng đoạn",
                "description": "Chuẩn bị pref một lần rồi trả lời mọi (l, r) tức thì.",
                "code": "a = [2, 5, 1, 8, 3]\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\nfor l, r in [(1, 3), (2, 5), (4, 4)]:\n    print(f'[{l}..{r}] =', pref[r] - pref[l - 1])",
                "lineExplanations": [
                    {"line": 4, "text": "pref = [0, 2, 7, 8, 16, 19]."},
                    {"line": 6, "text": "Mỗi câu hỏi chỉ tốn đúng 1 phép trừ!"}
                ]
            },
            {
                "id": "ex-84-2",
                "title": "Đếm số cặp có tổng bằng k trong 1 vòng lặp O(n)",
                "description": "Dùng dict đếm số lần đã thấy giá trị bù (k - x).",
                "code": "a = [1, 5, 7, -1, 5]\nk = 6\ndem_so = {}\nket_qua = 0\nfor x in a:\n    ket_qua += dem_so.get(k - x, 0)\n    dem_so[x] = dem_so.get(x, 0) + 1\nprint(ket_qua)",
                "lineExplanations": [
                    {"line": 6, "text": "Cộng số lần phần tử bù (k - x) đã xuất hiện trước đó."},
                    {"line": 7, "text": "Ghi nhận x vừa đi qua để ghép với các phần tử phía sau."}
                ]
            }
        ],
        "scene": {
            "type": "robotCards",
            "variant": "race",
            "title": "Hai đội robot đua số bước: O(n) vs O(n²)",
            "description": "Quan sát đội Xanh (1 vòng lặp) bỏ xa đội Đỏ (2 vòng lặp lồng) khi n tăng lên!",
            "syncedCode": "# Đội Xanh: O(n)\nfor i in range(n):\n    buoc += 1\n\n# Đội Đỏ: O(n²)\nfor i in range(n):\n    for j in range(n):\n        buoc += 1",
            "customInput": {
                "label": "Thử tăng kích thước n (3 đến 20):",
                "placeholder": "8",
                "defaultValue": "8",
                "hint": "Thử n = 15 để thấy 15 bước vs 225 bước chênh lệch cỡ nào!"
            },
            "params": {"n": 8}
        },
        "applyExercises": [
            {
                "id": "ad-84-1",
                "type": "predict",
                "prompt": "Cho a = [2, 4, 6, 8]. Mảng cộng dồn pref = [0, 2, 6, 12, 20]. Tổng từ vị trí 2 đến 4 (4 + 6 + 8) là pref[4] - pref[1] = mấy?",
                "acceptedAnswers": ["18"],
                "placeholder": "Nhập tổng...",
                "hints": ["20 - 2 = ..."],
                "explanation": "pref[4] - pref[1] = 20 - 2 = 18."
            },
            {
                "id": "ad-84-2",
                "type": "mcq",
                "prompt": "Với n = 1000, vòng lặp O(n) chạy khoảng 1000 bước thì hai vòng lồng O(n²) chạy khoảng bao nhiêu bước?",
                "options": ["2 000", "10 000", "1 000 000 (1 triệu)", "100"],
                "answerIndex": 2,
                "hints": ["1000 × 1000 = ..."],
                "explanation": "n² = 1000 × 1000 = 1 000 000 bước — gấp 1000 lần!"
            },
            {
                "id": "ad-84-3",
                "type": "fill",
                "prompt": "Với chỉ số l, r đếm từ 1 và pref[0] = 0, tổng đoạn [l, r] bằng: pref[r] - pref[_____]",
                "acceptedAnswers": ["l - 1", "l-1"],
                "placeholder": "Điền biểu thức...",
                "hints": ["Phải trừ đi tổng phía TRƯỚC vị trí l."],
                "explanation": "pref[r] - pref[l - 1]."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-84-1",
                "level": "luyen-tap",
                "title": "Trả lời nhiều truy vấn tổng đoạn [l, r]",
                "prompt": "Dòng 1 nhập dãy số nguyên a. Dòng 2 nhập số truy vấn q. Tiếp theo q dòng, mỗi dòng gồm 2 số l, r (đánh số từ 1, 1 <= l <= r <= len(a)). Dùng mảng cộng dồn in tổng đoạn [l, r] cho mỗi truy vấn.",
                "starterCode": "a = list(map(int, input().split()))\nq = int(input())\n# Lập mảng cộng dồn pref rồi trả lời q truy vấn\n",
                "sampleInput": "3 1 4 1 5\n3\n1 3\n2 4\n1 5",
                "tests": [
                    {"input": "3 1 4 1 5\n3\n1 3\n2 4\n1 5", "expected": "8\n6\n14", "description": "3 truy vấn trên 5 số"},
                    {"input": "10\n1\n1 1", "expected": "10", "description": "Biên: 1 phần tử"},
                    {"input": "-2 5 -3 4\n2\n1 2\n2 4", "expected": "3\n6", "description": "Có số âm"}
                ],
                "hints": [
                    "pref = [0]; for x in a: pref.append(pref[-1] + x).",
                    "for _ in range(q):\n    l, r = map(int, input().split())\n    print(pref[r] - pref[l - 1])",
                    "Mỗi truy vấn chạy tức thì O(1)!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\npref = [0]\nfor x in a:\n    pref.append(pref[-1] + x)\nq = int(input())\nfor _ in range(q):\n    l, r = map(int, input().split())\n    print(pref[r] - pref[l - 1])",
                "solutionExplanation": "Mảng cộng dồn xử lý mọi truy vấn tổng đoạn bằng 1 phép trừ."
            },
            {
                "id": "lt-84-2",
                "level": "luyen-tap",
                "title": "Tìm giá trị xuất hiện nhiều nhất (Mảng đếm)",
                "prompt": "Nhập 1 dòng các số nguyên. Tìm số xuất hiện nhiều lần nhất (nếu nhiều số cùng số lần lớn nhất, chọn số nhỏ nhất). In ra: <gia_tri> <so_lan>.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "4 2 4 3 2 4",
                "tests": [
                    {"input": "4 2 4 3 2 4", "expected": "4 3", "description": "Số 4 xuất hiện 3 lần"},
                    {"input": "5 2 5 2", "expected": "2 2", "description": "Biên hòa: 2 và 5 đều 2 lần → chọn số nhỏ hơn 2"},
                    {"input": "9", "expected": "9 1", "description": "Biên: 1 phần tử"}
                ],
                "hints": [
                    "Đếm bằng dict, sau đó duyệt sorted(dem.keys()) để tìm giá trị có tần suất lớn nhất (gặp > chứ không >= để ưu tiên số nhỏ!).",
                    "dem = {}\nfor x in a:\n    dem[x] = dem.get(x, 0) + 1\nbest_k = min(dem)\nfor k in sorted(dem):\n    if dem[k] > dem[best_k]:\n        best_k = k\nprint(best_k, dem[best_k])",
                    "Duyệt theo khóa tăng dần giúp tự động ưu tiên số nhỏ hơn khi tần suất bằng nhau."
                ],
                "solutionCode": "a = list(map(int, input().split()))\ndem = {}\nfor x in a:\n    dem[x] = dem.get(x, 0) + 1\nbest_k = min(dem)\nfor k in sorted(dem):\n    if dem[k] > dem[best_k]:\n        best_k = k\nprint(best_k, dem[best_k])",
                "solutionExplanation": "Đếm tần suất trong O(n) rồi chọn giá trị có số lần xuất hiện lớn nhất."
            },
            {
                "id": "nc-84-1",
                "level": "nang-cao",
                "title": "Đếm số cặp (i < j) có tổng bằng k trong O(n)",
                "prompt": "Dòng 1 nhập dãy số nguyên a. Dòng 2 nhập số nguyên k. Đếm số cặp chỉ số (i, j) với i < j sao cho a[i] + a[j] == k bằng thuật toán 1 vòng lặp (dict đếm).",
                "starterCode": "a = list(map(int, input().split()))\nk = int(input())\n",
                "sampleInput": "1 5 7 -1 5\n6",
                "tests": [
                    {"input": "1 5 7 -1 5\n6", "expected": "3", "description": "(1,5), (1,5), (7,-1) → 3 cặp"},
                    {"input": "3 3 3 3\n6", "expected": "6", "description": "Biên: 4 số 3 tạo 4*3/2 = 6 cặp"},
                    {"input": "1 2 3\n10", "expected": "0", "description": "Biên: không có cặp nào"}
                ],
                "hints": [
                    "Với mỗi phần tử x: số phần tử trước đó ghép được với x tạo tổng k chính là dem.get(k - x, 0)!",
                    "dem = {}\nkq = 0\nfor x in a:\n    kq += dem.get(k - x, 0)\n    dem[x] = dem.get(x, 0) + 1\nprint(kq)",
                    "Thuật toán chạy cực nhanh trong O(n) kể cả với 100 000 số!"
                ],
                "solutionCode": "a = list(map(int, input().split()))\nk = int(input())\ndem = {}\nkq = 0\nfor x in a:\n    kq += dem.get(k - x, 0)\n    dem[x] = dem.get(x, 0) + 1\nprint(kq)",
                "solutionExplanation": "Ghép mỗi x với số lượng (k - x) đã xuất hiện trước đó đảm bảo luôn đúng i < j."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Mảng cộng dồn", "content": "pref[r] - pref[l - 1] tính tổng đoạn trong O(1)."},
                {"title": "Mảng/Dict đếm", "content": "Đếm tần suất và đếm cặp tổng k chỉ trong O(n)."},
                {"title": "Độ phức tạp", "content": "O(n) nhanh hơn O(n²) hàng nghìn lần khi n lớn."}
            ],
            "selfCheck": [
                {"question": "Mảng cộng dồn giúp giảm thời gian tính MỖI truy vấn tổng đoạn từ O(n) xuống bao nhiêu?", "options": ["O(1)", "O(n²)", "O(n)", "Không giảm"], "answerIndex": 0, "explanation": "Chỉ cần 1 phép trừ duy nhất O(1)."},
                {"question": "Cho a = [1, 2, 3, 4], pref[0] = 0. Giá trị pref[3] là mấy?", "options": ["3", "6", "10", "4"], "answerIndex": 1, "explanation": "pref[3] = 1 + 2 + 3 = 6."},
                {"question": "Thuật toán nào chạy NHANH HƠN khi n = 100 000?", "options": ["O(n²)", "O(n)", "Như nhau", "Không so sánh được"], "answerIndex": 1, "explanation": "O(n) là 100 000 bước, còn O(n²) là 10 tỷ bước."},
                {"question": "Để đếm số cặp a[i] + a[j] == k với n = 100 000, nên dùng cấu trúc nào?", "options": ["2 vòng for lồng", "dict đếm số lần xuất hiện", "Chuyển sang chuỗi", "Đệ quy"], "answerIndex": 1, "explanation": "Dùng dict giúp chạy trong O(n)."},
                {"question": "Với 5 số 2 giống hệt nhau [2, 2, 2, 2, 2], có bao nhiêu cặp có tổng bằng 4?", "options": ["5", "10", "25", "4"], "answerIndex": 1, "explanation": "5 * 4 / 2 = 10 cặp."}
            ]
        }
    }),

    # ==================== CHƯƠNG 9: 5 DỰ ÁN CUỐI SÁCH ====================
    ("chuong-09/du-an-01.json", {
        "id": "9.1",
        "chapterId": "chuong-09",
        "chapterTitle": "Chương 9. Dự án cuối sách",
        "order": 32,
        "kind": "project",
        "title": "Dự án 9.1. Game Đoán số có giới hạn lượt & chấm điểm",
        "subtitle": "Kết hợp vòng lặp, rẽ nhánh và thư viện random",
        "estimatedMinutes": 30,
        "theory": [
            {
                "heading": "Thiết kế trò chơi Đoán số hoàn chỉnh",
                "paragraphs": [
                    "Chào mừng em đến với Dự án 1! Em sẽ xây dựng trò chơi Đoán số có giới hạn tối đa M lượt và tự động chấm điểm thưởng dựa trên số lượt còn dư.",
                    "Quy tắc: Máy chọn (hoặc nhận) số bí mật S và số lượt tối đa M. Mỗi lần đoán: nếu sai và còn lượt thì báo 'Lon hon' hoặc 'Nho hon'; nếu đoán đúng ở lượt thứ k thì in 'THANG' và điểm = (M - k + 1) * 10; nếu hết M lượt vẫn chưa đúng thì in 'THUA'."
                ],
                "remember": [
                    "Kiến thức sử dụng: vòng lặp for/while, rẽ nhánh if–elif–else, random, break.",
                    "Mở rộng tự do: sinh số ngẫu nhiên bằng random.randint(1, 100) và chơi nhiều ván!"
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-91-1",
                "title": "Bản mẫu game Đoán số ngẫu nhiên",
                "description": "Minh họa cách sinh số ngẫu nhiên với random.randint.",
                "code": 'import random\nrandom.seed(7)\nbi_mat = random.randint(1, 20)\nprint("So bi mat (an khi choi):", bi_mat)',
                "lineExplanations": [
                    {"line": 3, "text": "Sinh ngẫu nhiên số nguyên từ 1 đến 20."}
                ]
            }
        ],
        "scene": {
            "type": "numberLine",
            "variant": "wheel",
            "title": "Vòng quay lượt chơi Đoán số",
            "description": "Mỗi lượt đoán sai giảm số lượt còn lại; khi đoán đúng hoặc hết lượt vòng chơi kết thúc!",
            "syncedCode": "for luot in range(1, M + 1):\n    d = int(input())\n    if d == S: break",
            "params": {"start": 5}
        },
        "applyExercises": [],
        "codingExercises": [
            {
                "id": "da-91-1",
                "level": "du-an",
                "title": "Hoàn thiện bộ xử lý Game Đoán số",
                "prompt": "Dòng 1 nhập S và M (số bí mật và số lượt tối đa, cách nhau dấu cách). Các dòng tiếp theo là các số người chơi đoán (tối đa M số). Với mỗi số đoán d:\n- Nếu d < S: in 'Lon hon'\n- Nếu d > S: in 'Nho hon'\n- Nếu d == S: in 'THANG <diem>' với diem = (M - luot + 1) * 10 rồi dừng ngay.\nNếu dùng hết M lượt vẫn sai, in dòng cuối 'THUA 0'.",
                "starterCode": "S, M = map(int, input().split())\nthang = False\nfor luot in range(1, M + 1):\n    d = int(input())\n    # Kiểm tra d với S\n",
                "sampleInput": "15 4\n10\n20\n15",
                "tests": [
                    {"input": "15 4\n10\n20\n15", "expected": "Lon hon\nNho hon\nTHANG 20", "description": "Đúng ở lượt 3/4 → (4-3+1)*10 = 20 điểm"},
                    {"input": "7 3\n7", "expected": "THANG 30", "description": "Đúng ngay lượt 1 → điểm tối đa 30"},
                    {"input": "50 2\n10\n90", "expected": "Lon hon\nNho hon\nTHUA 0", "description": "Hết 2 lượt → THUA 0"}
                ],
                "hints": [
                    "Dùng cờ thang = False; khi d == S in THANG + điểm, đặt thang = True rồi break.",
                    'if d == S:\n    print("THANG", (M - luot + 1) * 10)\n    thang = True\n    break',
                    "Sau vòng lặp, nếu not thang thì in 'THUA 0'."
                ],
                "solutionCode": 'S, M = map(int, input().split())\nthang = False\nfor luot in range(1, M + 1):\n    d = int(input())\n    if d == S:\n        print("THANG", (M - luot + 1) * 10)\n        thang = True\n        break\n    elif d < S:\n        print("Lon hon")\n    else:\n        print("Nho hon")\nif not thang:\n    print("THUA 0")',
                "solutionExplanation": "Kết hợp vòng for đếm lượt, if–elif–else, cờ trạng thái và công thức tính điểm."
            }
        ]
    }),

    ("chuong-09/du-an-02.json", {
        "id": "9.2",
        "chapterId": "chuong-09",
        "chapterTitle": "Chương 9. Dự án cuối sách",
        "order": 33,
        "kind": "project",
        "title": "Dự án 9.2. Máy tính bỏ túi lưu lịch sử",
        "subtitle": "Kết hợp hàm, try–except chống lỗi và lưu danh sách lịch sử tính toán",
        "estimatedMinutes": 30,
        "theory": [
            {
                "heading": "Xây dựng máy tính bỏ túi bền bỉ",
                "paragraphs": [
                    "Máy tính bỏ túi tốt phải tách từng phép tính thành hàm, xử lý an toàn chia cho 0 hoặc sai định dạng bằng try–except, và ghi lại lịch sử các phép tính hợp lệ để xem lại khi cần!"
                ],
                "remember": [
                    "Kiến thức sử dụng: def, try–except, list lưu lịch sử, xử lý chuỗi."
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-92-1",
                "title": "Hàm tính biểu thức 2 số",
                "description": "Tách logic tính toán ra hàm riêng.",
                "code": 'def tinh(a, op, b):\n    if op == "+": return a + b\n    if op == "-": return a - b\n    if op == "*": return a * b\n    if op == "/": return a / b\nprint(tinh(8, "*", 3))',
                "lineExplanations": [
                    {"line": 1, "text": "Hàm nhận 2 số và ký hiệu phép toán."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "function",
            "title": "Cỗ máy tính toán & Lưu lịch sử",
            "description": "Mỗi biểu thức đi qua hàm tính an toàn và kết quả được lưu vào lịch sử.",
            "syncedCode": "def tinh(a, op, b):\n    ...\n    return kq",
            "params": {"r": 4}
        },
        "applyExercises": [],
        "codingExercises": [
            {
                "id": "da-92-1",
                "level": "du-an",
                "title": "Máy tính bỏ túi có lịch sử (HIST) và thoát (Q)",
                "prompt": "Đọc lần lượt các dòng lệnh cho đến khi gặp 'Q':\n- Dạng 'a op b' (op là +, -, *, /): tính và in kết quả làm tròn 2 chữ số thập phân (nếu lỗi chia 0 in 'LOI CHIA 0', nếu lỗi giá trị in 'LOI'). Mỗi phép tính thành công lưu chuỗi 'a op b = kq' vào lịch sử.\n- Lệnh 'HIST': in từng dòng trong lịch sử (nếu chưa có in 'TRONG').",
                "starterCode": "lich_su = []\nwhile True:\n    dong = input().strip()\n    if dong == 'Q':\n        break\n    # Xử lý HIST và phép tính a op b\n",
                "sampleInput": "10 + 5\n10 / 0\n7 / 2\nHIST\nQ",
                "tests": [
                    {"input": "10 + 5\n10 / 0\n7 / 2\nHIST\nQ", "expected": "15.00\nLOI CHIA 0\n3.50\n10 + 5 = 15.00\n7 / 2 = 3.50", "description": "Cộng, chia 0, chia thường và xem HIST"},
                    {"input": "HIST\nQ", "expected": "TRONG", "description": "Biên: lịch sử trống"},
                    {"input": "abc + 2\n4 * 3\nHIST\nQ", "expected": "LOI\n12.00\n4 * 3 = 12.00", "description": "Bắt lỗi nhập chữ"}
                ],
                "hints": [
                    "Tách parts = dong.split(); bọc ép float(parts[0]), float(parts[2]) trong try–except.",
                    "Khi tính thành công, định dạng kq_str = f'{kq:.2f}', in kq_str và append f'{parts[0]} {op} {parts[2]} = {kq_str}' vào lich_su.",
                    "Với lệnh HIST, duyệt in từng phần tử trong lich_su (hoặc 'TRONG' nếu rỗng)."
                ],
                "solutionCode": 'def tinh(a, op, b):\n    if op == "+": return a + b\n    if op == "-": return a - b\n    if op == "*": return a * b\n    if op == "/": return a / b\n    raise ValueError("op")\n\nlich_su = []\nwhile True:\n    dong = input().strip()\n    if dong == "Q":\n        break\n    if dong == "HIST":\n        if not lich_su:\n            print("TRONG")\n        else:\n            for item in lich_su:\n                print(item)\n        continue\n    try:\n        p = dong.split()\n        a, op, b = float(p[0]), p[1], float(p[2])\n        kq = tinh(a, op, b)\n        s = f"{kq:.2f}"\n        print(s)\n        lich_su.append(f"{p[0]} {op} {p[2]} = {s}")\n    except ZeroDivisionError:\n        print("LOI CHIA 0")\n    except Exception:\n        print("LOI")',
                "solutionExplanation": "Kết hợp hàm tinh(), try–except đa nhánh và list lưu lịch sử."
            }
        ]
    }),

    ("chuong-09/du-an-03.json", {
        "id": "9.3",
        "chapterId": "chuong-09",
        "chapterTitle": "Chương 9. Dự án cuối sách",
        "order": 34,
        "kind": "project",
        "title": "Dự án 9.3. Trò chơi Đố vui đọc từ tệp",
        "subtitle": "Kết hợp list, dict và đọc ngân hàng câu hỏi từ tệp văn bản",
        "estimatedMinutes": 30,
        "theory": [
            {
                "heading": "Ứng dụng Đố vui trắc nghiệm",
                "paragraphs": [
                    "Lưu ngân hàng câu hỏi trong một tệp riêng (ví dụ `cauhoi.txt`, mỗi dòng gồm `Câu hỏi|Đáp án đúng`) giúp em dễ dàng thêm hàng trăm câu hỏi mới mà không phải sửa code!"
                ],
                "remember": [
                    "Kiến thức sử dụng: list các dict câu hỏi, split('|'), xử lý tệp UTF-8, chuẩn hóa chữ hoa/thường."
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-93-1",
                "title": "Nạp câu hỏi thành list các dict",
                "description": "Mỗi câu hỏi là một dict có khóa 'q' và 'a'.",
                "code": 'lines = ["2+2=?|4", "Thu do VN?|Ha Noi"]\nngan_hang = []\nfor ln in lines:\n    q, a = ln.split("|")\n    ngan_hang.append({"q": q, "a": a})\nprint(ngan_hang)',
                "lineExplanations": [
                    {"line": 4, "text": "Tách câu hỏi và đáp án theo dấu |."}
                ]
            }
        ],
        "scene": {
            "type": "cabinetMachine",
            "variant": "cabinet",
            "title": "Ngân hàng câu hỏi Đố vui (List + Dict)",
            "description": "Mỗi câu hỏi được lưu thành một thẻ dict gọn gàng.",
            "syncedCode": 'ngan_hang.append({"q": cau_hoi, "a": dap_an})',
            "params": {}
        },
        "applyExercises": [],
        "codingExercises": [
            {
                "id": "da-93-1",
                "level": "du-an",
                "title": "Chấm điểm bộ câu hỏi Đố vui từ tệp ảo",
                "prompt": "Dòng 1 nhập số câu hỏi n. Tiếp theo n dòng dạng 'Cau_hoi|Dap_an' (hãy ghi vào tệp 'quiz.txt' rồi đọc lại thành list các dict!). Tiếp theo là n dòng câu trả lời của người chơi. So sánh không phân biệt hoa–thường và khoảng trắng thừa, rồi in kết quả dạng: '<so_dung>/<n>'.",
                "starterCode": "n = int(input())\nwith open('quiz.txt', 'w', encoding='utf-8') as f:\n    for _ in range(n):\n        f.write(input() + '\\n')\n# Đọc quiz.txt thành list dict, đọc n câu trả lời và chấm điểm\n",
                "sampleInput": "3\n2+3=?|5\nNgon ngu dang hoc?|Python\nThu do Phap?|Paris\n5\npython\nLondon",
                "virtualFiles": {"quiz.txt": ""},
                "tests": [
                    {"input": "3\n2+3=?|5\nNgon ngu dang hoc?|Python\nThu do Phap?|Paris\n5\npython\nLondon", "expected": "2/3", "description": "Đúng 2/3 câu (không phân biệt hoa thường)"},
                    {"input": "2\nA?|yes\nB?|no\n  YES \nNO", "expected": "2/2", "description": "Đúng hết kèm khoảng trắng thừa"},
                    {"input": "1\n1+1?|2\n3", "expected": "0/1", "description": "Biên: đúng 0 câu"}
                ],
                "hints": [
                    "Đọc từng dòng trong quiz.txt, tách bằng split('|') lưu vào list dict.",
                    "Khi so sánh dùng ans.strip().lower() == item['a'].strip().lower().",
                    "In kết quả bằng f'{dung}/{n}'."
                ],
                "solutionCode": 'n = int(input())\nwith open("quiz.txt", "w", encoding="utf-8") as f:\n    for _ in range(n):\n        f.write(input() + "\\n")\n\nds = []\nwith open("quiz.txt", "r", encoding="utf-8") as f:\n    for line in f:\n        q, a = line.strip().split("|")\n        ds.append({"q": q, "a": a})\n\ndung = 0\nfor item in ds:\n    tra_loi = input().strip().lower()\n    if tra_loi == item["a"].strip().lower():\n        dung += 1\nprint(f"{dung}/{n}")',
                "solutionExplanation": "Kết hợp đọc/ghi tệp, tách chuỗi, cấu trúc list–dict và chấm điểm tự động."
            }
        ]
    }),

    ("chuong-09/du-an-04.json", {
        "id": "9.4",
        "chapterId": "chuong-09",
        "chapterTitle": "Chương 9. Dự án cuối sách",
        "order": 35,
        "kind": "project",
        "title": "Dự án 9.4. Quản lý điểm lớp — Xếp hạng & Thống kê",
        "subtitle": "Kết hợp dict, sắp xếp theo nhiều tiêu chí và xuất báo cáo ra tệp",
        "estimatedMinutes": 30,
        "theory": [
            {
                "heading": "Hệ thống xếp hạng điểm lớp mini",
                "paragraphs": [
                    "Một bài toán thực tế rất quen thuộc: nhập danh sách học sinh và điểm, sắp xếp theo điểm GIẢM DẦN (nếu điểm bằng nhau thì xếp tên theo thứ tự A–Z), tính điểm trung bình cả lớp và lưu bảng xếp hạng ra tệp!"
                ],
                "remember": [
                    "Mẹo sắp xếp đa tiêu chí siêu hay trong Python: sorted(ds, key=lambda x: (-x['diem'], x['ten']))!"
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-94-1",
                "title": "Sắp xếp điểm giảm dần, tên tăng dần",
                "description": "Dùng khóa tuple (-diem, ten) trong sorted().",
                "code": 'hs = [("Binh", 8.5), ("An", 9.0), ("Chi", 9.0)]\nhs.sort(key=lambda x: (-x[1], x[0]))\nprint(hs)',
                "lineExplanations": [
                    {"line": 2, "text": "Dấu trừ trước điểm giúp xếp điểm cao lên trước, cùng 9.0 thì An đứng trước Chi."}
                ]
            }
        ],
        "scene": {
            "type": "arrayTape",
            "variant": "sort",
            "title": "Xếp hạng bảng điểm học sinh",
            "description": "Các điểm số được sắp xếp và thống kê gọn gàng.",
            "syncedCode": "ds.sort(key=lambda x: (-x[1], x[0]))",
            "params": {}
        },
        "applyExercises": [],
        "codingExercises": [
            {
                "id": "da-94-1",
                "level": "du-an",
                "title": "Bảng xếp hạng & Điểm trung bình lớp",
                "prompt": "Dòng 1 nhập số học sinh n. Tiếp theo n dòng, mỗi dòng dạng '<Ten> <Diem>' (tên 1 từ, điểm số thực). Sắp xếp theo điểm GIẢM dần (bằng điểm thì theo tên A–Z). In ra n dòng dạng '<Hang>. <Ten>: <Diem:.1f>', và dòng cuối in 'TB: <trung_binh:.2f}'.",
                "starterCode": "n = int(input())\nds = []\n",
                "sampleInput": "3\nBinh 8.5\nChi 9.0\nAn 9.0",
                "tests": [
                    {"input": "3\nBinh 8.5\nChi 9.0\nAn 9.0", "expected": "1. An: 9.0\n2. Chi: 9.0\n3. Binh: 8.5\nTB: 8.83", "description": "3 bạn, 2 bạn đồng điểm 9.0"},
                    {"input": "1\nMinh 10", "expected": "1. Minh: 10.0\nTB: 10.00", "description": "Biên: 1 học sinh"},
                    {"input": "2\nLan 7.5\nHoa 8.5", "expected": "1. Hoa: 8.5\n2. Lan: 7.5\nTB: 8.00", "description": "2 học sinh"}
                ],
                "hints": [
                    "Lưu mỗi học sinh thành dict hoặc tuple (ten, float(diem)), rồi sort với key=lambda x: (-x[1], x[0]).",
                    'for i, (ten, d) in enumerate(ds, 1):\n    print(f"{i}. {ten}: {d:.1f}")',
                    "Tính trung bình bằng sum(d for _, d in ds) / n."
                ],
                "solutionCode": 'n = int(input())\nds = []\nfor _ in range(n):\n    ten, d = input().split()\n    ds.append((ten, float(d)))\nds.sort(key=lambda x: (-x[1], x[0]))\ntong = 0.0\nfor i, (ten, d) in enumerate(ds, 1):\n    print(f"{i}. {ten}: {d:.1f}")\n    tong += d\nprint(f"TB: {tong / n:.2f}")',
                "solutionExplanation": "Sắp xếp đa tiêu chí bằng tuple khóa (-điểm, tên) và định dạng bảng rõ ràng."
            }
        ]
    }),

    ("chuong-09/du-an-05.json", {
        "id": "9.5",
        "chapterId": "chuong-09",
        "chapterTitle": "Chương 9. Dự án cuối sách",
        "order": 36,
        "kind": "project",
        "title": "Dự án 9.5. Vẽ tranh hình học nghệ thuật với Turtle",
        "subtitle": "Kết hợp turtle, vòng lặp lồng, hàm và bảng màu sống động",
        "estimatedMinutes": 30,
        "theory": [
            {
                "heading": "Sáng tác tranh hình học Mandala bằng code",
                "paragraphs": [
                    "Chỉ bằng 15 dòng Python với turtle, hàm vẽ đa giác và vòng lặp xoay, em có thể vẽ ra những bức tranh hoa văn hình học tuyệt đẹp đầy màu sắc ngay trên Bàn vẽ Rùa của sách!"
                ],
                "remember": [
                    "Kiến thức sử dụng: turtle, def, vòng lặp lồng nhau, list bảng màu."
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-95-1",
                "title": "Tranh hoa Mandala ngũ giác 12 cánh",
                "description": "Mở Sổ tay code và bấm Chạy để xem tác phẩm!",
                "code": 'import turtle\nbang_mau = ["#2563eb", "#0d9488", "#d97706", "#dc2626", "#7c3aed", "#059669"]\ndef ve_da_giac(so_canh, dai):\n    for _ in range(so_canh):\n        turtle.forward(dai)\n        turtle.left(360 / so_canh)\n\nfor i in range(12):\n    turtle.color(bang_mau[i % len(bang_mau)])\n    ve_da_giac(5, 45)\n    turtle.left(30)\nprint("Hoan thanh tranh Mandala 12 canh!")',
                "useTurtle": True,
                "lineExplanations": [
                    {"line": 9, "text": "Chọn màu xoay vòng qua danh sách bang_mau."}
                ]
            }
        ],
        "scene": {
            "type": "turtlePaper",
            "variant": "flower",
            "title": "Rùa 3D vẽ bông hoa hình học xoay",
            "description": "Thay đổi số cạnh mỗi cánh (3–8) để tạo các bức tranh hoa văn 3D khác nhau!",
            "syncedCode": "for canh in range(6):\n    ve_da_giac(n, 42)\n    turtle.left(60)",
            "customInput": {
                "label": "Thử số cạnh của mỗi cánh hoa (3 đến 8):",
                "placeholder": "4",
                "defaultValue": "4",
                "hint": "Thử 3 (hoa tam giác), 5 (hoa ngũ giác), 6 (hoa lục giác)!"
            },
            "params": {"sides": 4}
        },
        "applyExercises": [],
        "codingExercises": [
            {
                "id": "da-95-1",
                "level": "du-an",
                "title": "Bộ sinh tranh hoa hình học theo tham số",
                "prompt": "Nhập 3 số nguyên trên 3 dòng: số cánh hoa k, số cạnh mỗi cánh n (n >= 3), độ dài cạnh d. Viết hàm ve_da_giac(n, d), xoay vẽ k cánh với màu luân phiên. Sau đó in ra 2 dòng:\nDòng 1: tổng số nét vẽ (k * n)\nDòng 2: tổng chiều dài mực rùa đã vẽ (k * n * d)",
                "starterCode": 'import turtle\nmau = ["#2563eb", "#0d9488", "#d97706", "#dc2626", "#7c3aed"]\n\ndef ve_da_giac(n, d):\n    for _ in range(n):\n        turtle.forward(d)\n        turtle.left(360 / n)\n\nk = int(input())\nn = int(input())\nd = int(input())\n',
                "sampleInput": "6\n5\n40",
                "useTurtle": True,
                "tests": [
                    {"input": "6\n5\n40", "expected": "30\n1200", "description": "6 cánh ngũ giác cạnh 40"},
                    {"input": "4\n3\n50", "expected": "12\n600", "description": "4 cánh tam giác cạnh 50"},
                    {"input": "1\n4\n30", "expected": "4\n120", "description": "Biên: 1 cánh hình vuông"}
                ],
                "hints": [
                    "Lặp i in range(k): đổi màu mau[i % len(mau)], gọi ve_da_giac(n, d), rẽ trái 360 / k.",
                    "print(k * n)\nprint(k * n * d)",
                    "Bấm Chạy code để xem ngay tác phẩm trên Bàn vẽ Rùa!"
                ],
                "solutionCode": 'import turtle\nmau = ["#2563eb", "#0d9488", "#d97706", "#dc2626", "#7c3aed"]\n\ndef ve_da_giac(n, d):\n    for _ in range(n):\n        turtle.forward(d)\n        turtle.left(360 / n)\n\nk = int(input())\nn = int(input())\nd = int(input())\nfor i in range(k):\n    turtle.color(mau[i % len(mau)])\n    ve_da_giac(n, d)\n    turtle.left(360 / k)\nprint(k * n)\nprint(k * n * d)',
                "solutionExplanation": "Kết hợp hàm, vòng lặp, danh sách màu và đồ họa Turtle trong trình duyệt."
            }
        ]
    }),

    # ==================== PHỤ LỤC ====================
    ("phu-luc/pl-01-cu-phap.json", {
        "id": "PL.1",
        "chapterId": "phu-luc",
        "chapterTitle": "Phụ lục & 10 đề tổng hợp",
        "order": 37,
        "kind": "appendix",
        "title": "Phụ lục 1. Bảng tra cú pháp Python THCS",
        "subtitle": "Tra nhanh mọi cú pháp cốt lõi từ Chương 0 đến Chương 8",
        "estimatedMinutes": 10,
        "theory": [],
        "examples": [],
        "scene": {
            "type": "typewriter",
            "variant": "print",
            "title": "Sổ tay tra cứu cú pháp nhanh",
            "description": "Xem bảng tra cứu chi tiết ở trang trái — dùng thanh Tìm kiếm phía trên để lọc tức thì!",
            "params": {"lines": ["print(), input()", "if / elif / else", "for / while", "list / dict / def"]}
        },
        "applyExercises": [],
        "codingExercises": [],
        "appendixData": {
            "kind": "syntax",
            "syntaxRows": [
                {"category": "Nhập / Xuất", "syntax": 'print(x, sep=" ", end="\\n")', "meaning": "In ra màn hình", "example": 'print(f"KQ: {x:.2f}")'},
                {"category": "Nhập / Xuất", "syntax": "n = int(input())", "meaning": "Nhập 1 số nguyên", "example": "a = list(map(int, input().split()))"},
                {"category": "Phép toán", "syntax": "//, %, **", "meaning": "Chia nguyên, chia dư, lũy thừa", "example": "17 // 5 == 3; 17 % 5 == 2; 2 ** 3 == 8"},
                {"category": "Rẽ nhánh", "syntax": "if ...: / elif ...: / else:", "meaning": "Kiểm tra điều kiện từ trên xuống", "example": "if 0 <= d <= 10: ..."},
                {"category": "Vòng lặp", "syntax": "for i in range(a, b, k):", "meaning": "Lặp từ a đến trước b bước k", "example": "for i in range(1, n + 1): ..."},
                {"category": "Vòng lặp", "syntax": "while dieu_kien:", "meaning": "Lặp khi điều kiện còn đúng", "example": "while b != 0: a, b = b, a % b"},
                {"category": "Chuỗi", "syntax": "s[a:b:k], strip, split, join", "meaning": "Cắt và xử lý chuỗi (bất biến)", "example": 's[::-1]; " ".join(s.split())'},
                {"category": "Danh sách", "syntax": "append, insert, remove, pop, copy", "meaning": "Thao tác list (sửa được)", "example": "[x*x for x in a if x > 0]"},
                {"category": "Dict / Set", "syntax": "d.get(k, 0); set(a)", "meaning": "Tra an toàn; tập không trùng", "example": "dem[x] = dem.get(x, 0) + 1"},
                {"category": "Hàm", "syntax": "def ten(a, b=1): return ...", "meaning": "Định nghĩa hàm và trả kết quả", "example": "def la_chan(x): return x % 2 == 0"},
                {"category": "Lỗi & Tệp", "syntax": "try: ... except ValueError:", "meaning": "Bắt lỗi an toàn", "example": 'with open("a.txt", "r", encoding="utf-8") as f:'}
            ]
        }
    }),

    ("phu-luc/pl-02-bang-loi.json", {
        "id": "PL.2",
        "chapterId": "phu-luc",
        "chapterTitle": "Phụ lục & 10 đề tổng hợp",
        "order": 38,
        "kind": "appendix",
        "title": "Phụ lục 2. Bảng lỗi thường gặp và cách sửa",
        "subtitle": "Cẩm nang gỡ lỗi nhanh cho học sinh THCS",
        "estimatedMinutes": 10,
        "theory": [],
        "examples": [],
        "scene": {
            "type": "cabinetMachine",
            "variant": "errorLens",
            "title": "Kính lúp tra cứu 8 loại lỗi Python",
            "description": "Đọc dòng cuối thông báo lỗi rồi đối chiếu ngay với bảng bên trái!",
            "params": {}
        },
        "applyExercises": [],
        "codingExercises": [],
        "appendixData": {
            "kind": "errors",
            "errorRows": [
                {"errorType": "SyntaxError", "vietnamese": "Lỗi cú pháp", "cause": "Thiếu dấu :, thiếu ngoặc ), quên đóng nháy", "badCode": "if x > 5\n    print(x)", "fixCode": "if x > 5:\n    print(x)"},
                {"errorType": "IndentationError", "vietnamese": "Lỗi thụt lề", "cause": "Thụt lề không đều hoặc quên thụt sau dấu :", "badCode": "for i in range(3):\nprint(i)", "fixCode": "for i in range(3):\n    print(i)"},
                {"errorType": "NameError", "vietnamese": "Lỗi tên biến/hàm", "cause": "Chưa khai báo biến, hoặc gõ sai hoa–thường", "badCode": 'Print("Hi")', "fixCode": 'print("Hi")'},
                {"errorType": "TypeError", "vietnamese": "Lỗi kiểu dữ liệu", "cause": "Cộng chuỗi với số, gọi len(123), sửa s[0]", "badCode": '"Tuoi: " + 12', "fixCode": '"Tuoi: " + str(12)'},
                {"errorType": "ValueError", "vietnamese": "Lỗi giá trị", "cause": "Ép kiểu chuỗi không hợp lệ như int('abc') hay int('3.5')", "badCode": 'int("3.5")', "fixCode": 'int(float("3.5"))'},
                {"errorType": "IndexError", "vietnamese": "Lỗi vượt chỉ số", "cause": "Truy cập vị trí >= len(a)", "badCode": "a = [1, 2]; print(a[2])", "fixCode": "a = [1, 2]; print(a[-1])"},
                {"errorType": "KeyError", "vietnamese": "Lỗi thiếu khóa dict", "cause": "Tra khóa chưa có bằng d[k]", "badCode": 'd = {"a": 1}; print(d["b"])', "fixCode": 'd = {"a": 1}; print(d.get("b", 0))'},
                {"errorType": "ZeroDivisionError", "vietnamese": "Lỗi chia cho 0", "cause": "Mẫu số bằng 0 trong /, //, %", "badCode": "10 / 0", "fixCode": "if b != 0: 10 / b"}
            ]
        }
    }),

    ("phu-luc/pl-03-tu-dien.json", {
        "id": "PL.3",
        "chapterId": "phu-luc",
        "chapterTitle": "Phụ lục & 10 đề tổng hợp",
        "order": 39,
        "kind": "appendix",
        "title": "Phụ lục 3. Từ điển thuật ngữ Anh – Việt",
        "subtitle": "Giải thích dễ hiểu mọi từ tiếng Anh em gặp khi học Python",
        "estimatedMinutes": 10,
        "theory": [],
        "examples": [],
        "scene": {
            "type": "cabinetMachine",
            "variant": "cabinet",
            "title": "Tủ thẻ từ điển thuật ngữ Tin học",
            "description": "Mỗi thuật ngữ tiếng Anh đều kèm nghĩa tiếng Việt dễ nhớ!",
            "params": {}
        },
        "applyExercises": [],
        "codingExercises": [],
        "appendixData": {
            "kind": "glossary",
            "glossaryRows": [
                {"term": "Algorithm", "vietnamese": "Thuật toán", "note": "Dãy bước rõ ràng, có kết thúc để giải bài toán."},
                {"term": "Variable", "vietnamese": "Biến", "note": "Tên đại diện cho vùng nhớ lưu dữ liệu."},
                {"term": "Data type", "vietnamese": "Kiểu dữ liệu", "note": "Phân loại giá trị: int, float, str, bool..."},
                {"term": "Indentation", "vietnamese": "Thụt lề", "note": "4 dấu cách đầu dòng xác định khối lệnh trong Python."},
                {"term": "Loop", "vietnamese": "Vòng lặp", "note": "Lặp lại khối lệnh bằng for hoặc while."},
                {"term": "Infinite loop", "vietnamese": "Vòng lặp vô hạn", "note": "Vòng lặp không bao giờ dừng vì điều kiện luôn đúng."},
                {"term": "Index / Slicing", "vietnamese": "Chỉ số / Cắt lát", "note": "Vị trí phần tử (từ 0) và trích đoạn [a:b:k]."},
                {"term": "Mutable / Immutable", "vietnamese": "Thay đổi được / Bất biến", "note": "List/dict sửa được; str/tuple không sửa trực tiếp được."},
                {"term": "Function", "vietnamese": "Hàm", "note": "Khối lệnh có tên định nghĩa bằng def để tái sử dụng."},
                {"term": "Parameter / Argument", "vietnamese": "Tham số / Đối số", "note": "Biến nhận ở dòng def / Giá trị truyền lúc gọi hàm."},
                {"term": "Recursion", "vietnamese": "Đệ quy", "note": "Hàm tự gọi lại chính nó với bài toán nhỏ hơn."},
                {"term": "Exception", "vietnamese": "Ngoại lệ", "note": "Lỗi xảy ra lúc chạy, có thể bắt bằng try–except."},
                {"term": "Binary Search", "vietnamese": "Tìm kiếm nhị phân", "note": "Chia đôi dãy đã sắp xếp để tìm cực nhanh O(log n)."},
                {"term": "Prefix Sum", "vietnamese": "Mảng cộng dồn", "note": "Mảng tổng tiền tố giúp tính tổng đoạn trong O(1)."},
                {"term": "Time Complexity", "vietnamese": "Độ phức tạp thời gian", "note": "Ước lượng tốc độ thuật toán khi dữ liệu n lớn."}
            ]
        }
    }),

    ("phu-luc/pl-04-de-tong-hop.json", {
        "id": "PL.4",
        "chapterId": "phu-luc",
        "chapterTitle": "Phụ lục & 10 đề tổng hợp",
        "order": 40,
        "kind": "appendix",
        "title": "Phụ lục 4. 10 Đề tổng hợp ôn thi HSG THCS",
        "subtitle": "10 bài luyện thi tổng hợp đủ cấp độ có chấm test tự động & gợi ý 3 mức",
        "estimatedMinutes": 90,
        "theory": [
            {
                "heading": "Hướng dẫn luyện 10 đề tổng hợp",
                "paragraphs": [
                    "10 đề dưới đây tổng hợp kiến thức từ Chương 1 đến Chương 8 theo phong cách đề thi học sinh giỏi Tin học THCS. Mỗi đề đều có ≥3 bộ test (gồm trường hợp biên) và 3 mức gợi ý.",
                    "Mẹo làm bài thi: đọc kỹ giới hạn đầu vào, thử tay với 1–2 ví dụ nhỏ rồi mới code, và kiểm tra trường hợp biên (0, 1, âm, rỗng) trước khi nộp!"
                ]
            }
        ],
        "examples": [],
        "scene": {
            "type": "robotCards",
            "variant": "race",
            "title": "Đấu trường 10 đề tổng hợp ôn thi",
            "description": "Mở từng đề ở trang trái và bấm 'Mở Sổ tay code' để làm bài và chấm test tự động!",
            "params": {"n": 10}
        },
        "applyExercises": [],
        "codingExercises": [
            {
                "id": "de-01",
                "level": "de-thi",
                "title": "Đề 1. Số đối xứng (Palindrome Number)",
                "prompt": "Nhập số nguyên dương n. In CO nếu n đọc xuôi và ngược giống nhau (ví dụ 12321), ngược lại in KHONG.",
                "starterCode": "n = input().strip()\n",
                "sampleInput": "12321",
                "tests": [
                    {"input": "12321", "expected": "CO", "description": "Đối xứng 5 chữ số"},
                    {"input": "1234", "expected": "KHONG", "description": "Không đối xứng"},
                    {"input": "7", "expected": "CO", "description": "Biên: 1 chữ số"}
                ],
                "hints": ["Đọc n dưới dạng chuỗi và so sánh với n[::-1].", 'print("CO" if n == n[::-1] else "KHONG")', "Chuyển sang chuỗi giúp kiểm tra đối xứng trong 1 dòng!"],
                "solutionCode": 'n = input().strip()\nprint("CO" if n == n[::-1] else "KHONG")',
                "solutionExplanation": "So sánh chuỗi gốc với chuỗi đảo ngược."
            },
            {
                "id": "de-02",
                "level": "de-thi",
                "title": "Đề 2. Tổng các chữ số chẵn của n",
                "prompt": "Nhập số nguyên không âm n. Tính và in tổng các chữ số CHẴN của n.",
                "starterCode": "s = input().strip()\n",
                "sampleInput": "24758",
                "tests": [
                    {"input": "24758", "expected": "14", "description": "2 + 4 + 8 = 14"},
                    {"input": "13579", "expected": "0", "description": "Biên: toàn chữ số lẻ"},
                    {"input": "0", "expected": "0", "description": "Biên: n = 0"}
                ],
                "hints": ["Duyệt từng ký tự c trong s, đổi d = int(c), nếu d % 2 == 0 thì cộng vào tổng.", "print(sum(int(c) for c in s if int(c) % 2 == 0))", "Hoặc tách bằng while n > 0 và % 10."],
                "solutionCode": "s = input().strip()\nprint(sum(int(c) for c in s if int(c) % 2 == 0))",
                "solutionExplanation": "Duyệt từng chữ số và cộng các chữ số chia hết cho 2."
            },
            {
                "id": "de-03",
                "level": "de-thi",
                "title": "Đề 3. Đếm số chính phương trong đoạn [a, b]",
                "prompt": "Nhập 2 số nguyên dương a và b (1 <= a <= b <= 10^9, trên 1 dòng). Đếm có bao nhiêu số chính phương (dạng k*k) nằm trong đoạn [a, b].",
                "starterCode": "import math\na, b = map(int, input().split())\n",
                "sampleInput": "4 25",
                "tests": [
                    {"input": "4 25", "expected": "4", "description": "4, 9, 16, 25 → 4 số"},
                    {"input": "5 8", "expected": "0", "description": "Biên: không có số nào"},
                    {"input": "1 100", "expected": "10", "description": "1^2 đến 10^2 → 10 số"}
                ],
                "hints": ["Số k nhỏ nhất sao cho k² >= a là ceil(√a), lớn nhất sao cho k² <= b là floor(√b).", "lo = math.isqrt(a - 1) + 1\nhi = math.isqrt(b)\nprint(max(0, hi - lo + 1))", "Dùng math.isqrt chính xác tuyệt đối với số tới 10^9 mà chạy trong O(1)!"],
                "solutionCode": "import math\na, b = map(int, input().split())\nlo = math.isqrt(a - 1) + 1\nhi = math.isqrt(b)\nprint(max(0, hi - lo + 1))",
                "solutionExplanation": "Công thức O(1) dùng math.isqrt tránh sai số số thực và không cần vòng lặp."
            },
            {
                "id": "de-04",
                "level": "de-thi",
                "title": "Đề 4. Rút gọn phân số a/b",
                "prompt": "Nhập tử số dương a và mẫu số dương b (1 dòng). In ra phân số tối giản dưới dạng 'tu/mau'.",
                "starterCode": "import math\na, b = map(int, input().split())\n",
                "sampleInput": "12 18",
                "tests": [
                    {"input": "12 18", "expected": "2/3", "description": "Chia cả tử mẫu cho 6"},
                    {"input": "7 13", "expected": "7/13", "description": "Đã tối giản sẵn"},
                    {"input": "10 5", "expected": "2/1", "description": "Biên: tử chia hết cho mẫu"}
                ],
                "hints": ["Tìm u = math.gcd(a, b) rồi chia nguyên cả a và b cho u.", 'u = math.gcd(a, b)\nprint(f"{a // u}/{b // u}")', "Chia nguyên // đảm bảo kết quả nguyên đẹp."],
                "solutionCode": 'import math\na, b = map(int, input().split())\nu = math.gcd(a, b)\nprint(f"{a // u}/{b // u}")',
                "solutionExplanation": "Chia tử và mẫu cho ước chung lớn nhất."
            },
            {
                "id": "de-05",
                "level": "de-thi",
                "title": "Đề 5. Nén chuỗi chạy dài (Run-Length Encoding)",
                "prompt": "Nhập một chuỗi chữ cái khác rỗng (ví dụ 'aaabbc'). Nén các ký tự liên tiếp giống nhau thành dạng '<ky_tu><so_lan>' (ví dụ 'a3b2c1').",
                "starterCode": "s = input().strip()\n",
                "sampleInput": "aaabbc",
                "tests": [
                    {"input": "aaabbc", "expected": "a3b2c1", "description": "Chuỗi chuẩn"},
                    {"input": "x", "expected": "x1", "description": "Biên: 1 ký tự"},
                    {"input": "aabbba", "expected": "a2b3a1", "description": "Chữ 'a' xuất hiện ở 2 cụm tách biệt"}
                ],
                "hints": ["Duyệt từ chỉ số 1: nếu s[i] == s[i-1] tăng dem, ngược lại ghi s[i-1] + str(dem) rồi đặt dem = 1. Nhớ ghi cụm cuối cùng sau vòng lặp!", 'kq = ""\ndem = 1\nfor i in range(1, len(s)):\n    if s[i] == s[i - 1]: dem += 1\n    else: kq += s[i - 1] + str(dem); dem = 1\nkq += s[-1] + str(dem)\nprint(kq)', "Rất phổ biến trong đề thi Tin học trẻ!"],
                "solutionCode": 's = input().strip()\nkq = ""\ndem = 1\nfor i in range(1, len(s)):\n    if s[i] == s[i - 1]:\n        dem += 1\n    else:\n        kq += s[i - 1] + str(dem)\n        dem = 1\nkq += s[-1] + str(dem)\nprint(kq)',
                "solutionExplanation": "Đếm độ dài từng cụm ký tự liên tiếp giống nhau và cộng thêm cụm cuối cùng."
            },
            {
                "id": "de-06",
                "level": "de-thi",
                "title": "Đề 6. Đoạn con liên tiếp tăng dài nhất",
                "prompt": "Nhập 1 dòng các số nguyên (ít nhất 1 số). Tìm độ dài lớn nhất của một đoạn con liên tiếp tăng nghiêm ngặt (a[i] > a[i-1]).",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "2 5 7 3 4 6 8 1",
                "tests": [
                    {"input": "2 5 7 3 4 6 8 1", "expected": "4", "description": "Đoạn [3, 4, 6, 8] dài 4"},
                    {"input": "9 7 5 3", "expected": "1", "description": "Biên: giảm dần → dài nhất là 1"},
                    {"input": "1 2 2 3 4", "expected": "3", "description": "Tăng nghiêm ngặt: [2, 3, 4] dài 3"}
                ],
                "hints": ["Dùng cur = 1, best = 1; nếu a[i] > a[i-1] thì cur += 1, ngược lại cur = 1; cập nhật best = max(best, cur).", "cur = best = 1\nfor i in range(1, len(a)):\n    cur = cur + 1 if a[i] > a[i - 1] else 1\n    if cur > best: best = cur\nprint(best)", "Chỉ cần 1 vòng lặp O(n)!"],
                "solutionCode": "a = list(map(int, input().split()))\ncur = best = 1\nfor i in range(1, len(a)):\n    if a[i] > a[i - 1]:\n        cur += 1\n    else:\n        cur = 1\n    if cur > best:\n        best = cur\nprint(best)",
                "solutionExplanation": "Theo dõi độ dài đoạn tăng hiện tại kết thúc tại i và cập nhật kỷ lục."
            },
            {
                "id": "de-07",
                "level": "de-thi",
                "title": "Đề 7. Tìm phần tử duy nhất không lặp lại",
                "prompt": "Nhập 1 dòng các số nguyên, trong đó có đúng một số xuất hiện 1 lần, các số còn lại đều xuất hiện từ 2 lần trở lên. Hãy in ra số xuất hiện đúng 1 lần đó.",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "4 1 2 1 2",
                "tests": [
                    {"input": "4 1 2 1 2", "expected": "4", "description": "Số 4 xuất hiện 1 lần"},
                    {"input": "9", "expected": "9", "description": "Biên: 1 phần tử"},
                    {"input": "-3 5 -3 5 0 5", "expected": "0", "description": "Có số 0 và số xuất hiện 3 lần"}
                ],
                "hints": ["Dùng dict đếm tần suất trong O(n), rồi tìm khóa có giá trị == 1.", "dem = {}\nfor x in a: dem[x] = dem.get(x, 0) + 1\nfor k, v in dem.items():\n    if v == 1: print(k)", "Dùng dict giải quyết được kể cả khi các số khác xuất hiện 3, 4 lần!"],
                "solutionCode": "a = list(map(int, input().split()))\ndem = {}\nfor x in a:\n    dem[x] = dem.get(x, 0) + 1\nfor k, v in dem.items():\n    if v == 1:\n        print(k)\n        break",
                "solutionExplanation": "Đếm tần suất từng phần tử bằng từ điển trong O(n)."
            },
            {
                "id": "de-08",
                "level": "de-thi",
                "title": "Đề 8. Kiểm tra hai từ là đảo chữ (Anagram)",
                "prompt": "Nhập 2 từ tiếng Anh trên 2 dòng (không dấu cách). Hai từ là đảo chữ nếu dùng đúng cùng các chữ cái với số lượng như nhau (không phân biệt hoa–thường, ví dụ 'Listen' và 'Silent'). In CO hoặc KHONG.",
                "starterCode": "a = input().strip().lower()\nb = input().strip().lower()\n",
                "sampleInput": "Listen\nSilent",
                "tests": [
                    {"input": "Listen\nSilent", "expected": "CO", "description": "Đảo chữ kinh điển"},
                    {"input": "aab\nabb", "expected": "KHONG", "description": "Cùng tập chữ nhưng khác số lượng"},
                    {"input": "Hello\nWorld", "expected": "KHONG", "description": "Khác nhau"}
                ],
                "hints": ["Nếu sắp xếp các ký tự của cả hai từ rồi so sánh sorted(a) == sorted(b) thì sao?", 'print("CO" if sorted(a) == sorted(b) else "KHONG")', "Hoặc so sánh 2 dict đếm ký tự đều đúng 100%!"],
                "solutionCode": 'a = input().strip().lower()\nb = input().strip().lower()\nprint("CO" if sorted(a) == sorted(b) else "KHONG")',
                "solutionExplanation": "Hai từ là đảo chữ khi và chỉ khi dãy ký tự đã sắp xếp của chúng giống hệt nhau."
            },
            {
                "id": "de-09",
                "level": "de-thi",
                "title": "Đề 9. Tổng đoạn con liên tiếp lớn nhất (Kadane)",
                "prompt": "Nhập 1 dòng các số nguyên (có thể gồm cả số âm, ít nhất 1 số). Tìm tổng lớn nhất của một đoạn con liên tiếp (gồm ít nhất 1 phần tử).",
                "starterCode": "a = list(map(int, input().split()))\n",
                "sampleInput": "-2 1 -3 4 -1 2 1 -5 4",
                "tests": [
                    {"input": "-2 1 -3 4 -1 2 1 -5 4", "expected": "6", "description": "Đoạn [4, -1, 2, 1] có tổng 6"},
                    {"input": "-5 -2 -8", "expected": "-2", "description": "Biên: toàn số âm → chọn số lớn nhất -2"},
                    {"input": "3 4 5", "expected": "12", "description": "Toàn số dương"}
                ],
                "hints": ["Thuật toán Kadane O(n): tại mỗi x, hoặc nối tiếp vào đoạn cũ (cur + x) hoặc bắt đầu đoạn mới từ x: cur = max(x, cur + x).", "cur = best = a[0]\nfor x in a[1:]:\n    cur = max(x, cur + x)\n    best = max(best, cur)\nprint(best)", "Khởi tạo từ a[0] xử lý chuẩn cả trường hợp toàn số âm!"],
                "solutionCode": "a = list(map(int, input().split()))\ncur = best = a[0]\nfor x in a[1:]:\n    cur = max(x, cur + x)\n    best = max(best, cur)\nprint(best)",
                "solutionExplanation": "Thuật toán Kadane siêu gọn, chỉ cần 1 vòng lặp O(n)."
            },
            {
                "id": "de-10",
                "level": "de-thi",
                "title": "Đề 10. Đếm số nguyên tố trong đoạn [L, R]",
                "prompt": "Nhập 2 số nguyên dương L, R (1 <= L <= R <= 200 000, trên 1 dòng). Dùng Sàng Eratosthenes + mảng cộng dồn để in số lượng số nguyên tố thuộc đoạn [L, R].",
                "starterCode": "L, R = map(int, input().split())\n",
                "sampleInput": "10 30",
                "tests": [
                    {"input": "10 30", "expected": "6", "description": "11, 13, 17, 19, 23, 29 → 6 số"},
                    {"input": "1 1", "expected": "0", "description": "Biên: [1, 1] → 0"},
                    {"input": "2 100", "expected": "25", "description": "25 số nguyên tố từ 2 đến 100"}
                ],
                "hints": ["Sàng đến R rồi tính tổng sang[L : R + 1].", "if R < 2: print(0)\nelse:\n    sang = [True] * (R + 1)\n    sang[0] = sang[1] = False\n    for p in range(2, int(R ** 0.5) + 1):\n        if sang[p]:\n            for m in range(p * p, R + 1, p): sang[m] = False\n    print(sum(sang[L:R + 1]))", "Kết hợp sàng Eratosthenes với cắt lát list cực nhanh và sạch!"],
                "solutionCode": "L, R = map(int, input().split())\nif R < 2:\n    print(0)\nelse:\n    sang = [True] * (R + 1)\n    sang[0] = sang[1] = False\n    for p in range(2, int(R ** 0.5) + 1):\n        if sang[p]:\n            for m in range(p * p, R + 1, p):\n                sang[m] = False\n    print(sum(sang[L:R + 1]))",
                "solutionExplanation": "Sàng toàn bộ đoạn [0..R] rồi cộng các phần tử True từ L đến R."
            }
        ],
        "appendixData": {"kind": "exams"}
    })
]

if __name__ == "__main__":
    for rel, data in LESSONS:
        write_lesson(rel, data)
    print(f"Generated {len(LESSONS)} lessons/projects/appendices (Chapters 8-9 & Appendices).")

