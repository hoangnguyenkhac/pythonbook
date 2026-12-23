import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"


def write_lesson(rel_path: str, data: dict):
    target = ROOT / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


LESSONS = [
    # ==================== CHƯƠNG 0 ====================
    ("chuong-00/bai-01.json", {
        "id": "0.1",
        "chapterId": "chuong-00",
        "chapterTitle": "Chương 0. Làm quen với lập trình",
        "order": 1,
        "kind": "lesson",
        "title": "Bài 0.1. Lập trình và thuật toán là gì",
        "subtitle": "Hiểu máy tính nghĩ như thế nào và cách viết các bước rõ ràng",
        "estimatedMinutes": 15,
        "warmup": {
            "story": "Bạn nhờ một chú robot pha giúp tô mì gói. Bạn chỉ nói ngắn gọn: 'Cho mì vào tô rồi đổ nước vào!'. Chú robot cầm nguyên cả gói mì chưa bóc thả vào tô và đổ nước lạnh!",
            "question": "Vì sao chú robot lại làm sai ý bạn?",
            "options": [
                "Vì robot cố tình trêu chọc bạn",
                "Vì máy tính chỉ làm đúng từng lệnh rõ ràng, không tự đoán ý",
                "Vì robot không thích ăn mì gói",
                "Vì chưa cắm điện cho robot"
            ],
            "answerIndex": 1,
            "explanation": "Máy tính rất nhanh nhưng không có 'ý hiểu ngầm' như con người. Mọi bước đều phải chỉ dẫn cụ thể, đúng thứ tự và có điểm dừng!"
        },
        "theory": [
            {
                "heading": "Chương trình và Thuật toán là gì?",
                "paragraphs": [
                    "Khi giải một việc hằng ngày như pha mì hay đánh răng, em làm theo một dãy các bước có thứ tự. Trong Tin học, dãy các bước rõ ràng và có kết thúc để giải quyết một bài toán gọi là thuật toán (algorithm).",
                    "Khi em viết thuật toán đó bằng ngôn ngữ mà máy tính hiểu được (như Python), ta có một chương trình (program). Người viết chương trình là lập trình viên."
                ],
                "syntax": {
                    "title": "Thuật toán pha mì gói (viết bằng lời)",
                    "code": "Bước 1: Xé vỏ gói mì và các gói gia vị.\nBước 2: Cho vắt mì và gia vị vào tô.\nBước 3: Đổ nước sôi ngập vắt mì.\nBước 4: Đậy nắp và chờ 3 phút.\nBước 5: Mở nắp, trộn đều và kết thúc.",
                    "caption": "Mỗi bước chỉ làm một việc rõ ràng và sau Bước 5 thuật toán dừng lại."
                },
                "remember": [
                    "Thuật toán (algorithm) gồm các bước rõ ràng, đúng thứ tự và phải có kết thúc.",
                    "Chương trình (program) là dãy lệnh viết cho máy tính thực hiện.",
                    "Máy tính luôn làm đúng theo lệnh từ trên xuống dưới, không tự suy đoán."
                ],
                "understand": [
                    "Cùng một bài toán có thể có nhiều thuật toán khác nhau: có cách chậm, có cách thông minh và nhanh hơn.",
                    "Nếu đảo sai thứ tự bước (ví dụ đổ nước sôi trước khi xé gói mì), kết quả sẽ sai ngay."
                ],
                "commonMistakes": [
                    {
                        "wrong": "Nói chung chung: 'Nấu mì cho ngon'",
                        "right": "Nêu rõ từng bước: đun nước sôi, cho mì vào, chờ 3 phút",
                        "reason": "Máy tính không hiểu từ mơ hồ như 'cho ngon' hay 'một chút'."
                    }
                ],
                "glossary": [
                    {"term": "Program", "vietnamese": "Chương trình", "note": "Tập hợp các câu lệnh giao cho máy tính."},
                    {"term": "Algorithm", "vietnamese": "Thuật toán", "note": "Trình tự các bước rõ ràng, hữu hạn để giải bài toán."},
                    {"term": "Input / Output", "vietnamese": "Đầu vào / Đầu ra", "note": "Dữ liệu đưa vào và kết quả thu được."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-01-1",
                "title": "Thuật toán đổi sang lệnh Python đơn giản",
                "description": "Máy tính in từng bước pha mì theo đúng thứ tự từ trên xuống.",
                "code": 'print("Bước 1: Xé gói mì")\nprint("Bước 2: Cho mì vào tô")\nprint("Bước 3: Rót nước sôi")\nprint("Bước 4: Chờ 3 phút")\nprint("Bước 5: Thưởng thức!")',
                "lineExplanations": [
                    {"line": 1, "text": "Thực hiện lệnh đầu tiên: in Bước 1."},
                    {"line": 2, "text": "Xong dòng 1 mới chạy sang dòng 2."},
                    {"line": 3, "text": "Tiếp tục thực hiện Bước 3."},
                    {"line": 4, "text": "Thực hiện Bước 4."},
                    {"line": 5, "text": "Thực hiện bước cuối rồi dừng chương trình."}
                ]
            },
            {
                "id": "ex-01-2",
                "title": "Thuật toán tìm số lớn nhất trong 3 số",
                "description": "Giả sử số đầu tiên là lớn nhất, rồi so lần lượt với hai số còn lại.",
                "code": "a = 7\nb = 12\nc = 9\nlon_nhat = a\nif b > lon_nhat:\n    lon_nhat = b\nif c > lon_nhat:\n    lon_nhat = c\nprint(lon_nhat)",
                "lineExplanations": [
                    {"line": 1, "text": "Ba số cần so sánh là 7, 12, 9."},
                    {"line": 4, "text": "Tạm coi a (7) là số lớn nhất."},
                    {"line": 5, "text": "Vì 12 > 7 nên cập nhật số lớn nhất thành 12."},
                    {"line": 7, "text": "Kiểm tra 9 > 12 (sai) nên giữ nguyên 12."},
                    {"line": 9, "text": "In ra kết quả 12."}
                ]
            }
        ],
        "scene": {
            "type": "robotCards",
            "variant": "cards",
            "title": "Robot làm theo từng thẻ lệnh trên bàn",
            "description": "Quan sát robot thực hiện từng thẻ lệnh đúng thứ tự từ trái sang phải.",
            "syncedCode": 'print("1. Mở gói mì")\nprint("2. Cho mì vào tô")\nprint("3. Rót nước sôi")\nprint("4. Đậy nắp 3 phút")\nprint("5. Thưởng thức!")',
            "customInput": {
                "label": "Thử tự viết các thẻ lệnh (ngăn cách bằng dấu |):",
                "placeholder": "Lấy bàn chải | Bôi kem | Chải răng | Súc miệng",
                "defaultValue": "Mở gói mì | Cho mì vào tô | Rót nước sôi | Đậy nắp 3 phút | Thưởng thức!",
                "hint": "Gõ 2–6 bước ngắn, ngăn cách bằng dấu | rồi bấm Thử ngay."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-01-1",
                "type": "mcq",
                "prompt": "Thứ tự ĐÚNG nhất cho thuật toán đánh răng buổi sáng là gì?",
                "options": [
                    "Chải răng → Bôi kem đánh răng → Súc miệng",
                    "Lấy bàn chải → Bôi kem → Chải răng → Súc miệng → Rửa bàn chải",
                    "Súc miệng → Rửa bàn chải → Bôi kem",
                    "Bôi kem → Súc miệng → Lấy bàn chải"
                ],
                "answerIndex": 1,
                "hints": ["Em phải có bàn chải và kem trước khi chải răng.", "Sau khi chải xong mới súc miệng và rửa sạch bàn chải."],
                "explanation": "Thứ tự các bước rất quan trọng trong thuật toán: chuẩn bị → thực hiện → kết thúc."
            },
            {
                "id": "ad-01-2",
                "type": "mcq",
                "prompt": "Tính chất nào BẮT BUỘC phải có của một thuật toán?",
                "options": [
                    "Phải dài hơn 100 bước",
                    "Phải có bước rõ ràng và kết thúc sau một số hữu hạn bước",
                    "Chỉ dùng được cho môn Toán",
                    "Máy tính tự nghĩ ra bước còn thiếu"
                ],
                "answerIndex": 1,
                "hints": ["Thuật toán chạy mãi không dừng có giải được bài toán không?"],
                "explanation": "Thuật toán phải rõ ràng, chính xác và dừng lại sau hữu hạn bước."
            },
            {
                "id": "ad-01-3",
                "type": "fill",
                "prompt": "Có 9 đồng xu giống hệt nhau, trong đó có 1 đồng xu nhẹ hơn. Dùng cân đĩa hai bên, ít nhất cần mấy lần cân để CHẮC CHẮN tìm ra đồng xu nhẹ? (Nhập một chữ số)",
                "acceptedAnswers": ["2"],
                "placeholder": "Nhập số lần cân...",
                "hints": [
                    "Đừng cân từng cặp 1-1! Hãy thử chia 9 đồng xu thành 3 nhóm bằng nhau.",
                    "Lần 1: cân nhóm 3 xu với nhóm 3 xu. Nhóm nào nhẹ hơn chứa xu giả (nếu bằng nhau thì xu giả ở nhóm 3 xu còn lại!).",
                    "Lần 2: trong nhóm 3 xu đó, cân 1 xu với 1 xu là tìm ra ngay!"
                ],
                "explanation": "Chỉ cần đúng 2 lần cân nhờ ý tưởng chia 3 nhóm — đây là ví dụ kinh điển về thuật toán thông minh!"
            }
        ],
        "codingExercises": [
            {
                "id": "lt-01-1",
                "level": "luyen-tap",
                "title": "In 3 bước đánh răng đúng thứ tự",
                "prompt": "Viết chương trình in ra đúng 3 dòng sau:\nBuoc 1: Boi kem\nBuoc 2: Chai rang\nBuoc 3: Suc mieng",
                "starterCode": '# In 3 bước theo đúng thứ tự\nprint("Buoc 1: Boi kem")\n',
                "tests": [
                    {"input": "", "expected": "Buoc 1: Boi kem\nBuoc 2: Chai rang\nBuoc 3: Suc mieng", "description": "In đúng 3 dòng không dấu"},
                    {"input": "", "expected": "Buoc 1: Boi kem\nBuoc 2: Chai rang\nBuoc 3: Suc mieng", "description": "Đúng thứ tự từ Bước 1 đến Bước 3"},
                    {"input": "", "expected": "Buoc 1: Boi kem\nBuoc 2: Chai rang\nBuoc 3: Suc mieng", "description": "Đúng chữ hoa/thường và khoảng trắng"}
                ],
                "hints": [
                    "Mỗi dòng cần một lệnh print(\"...\").",
                    'print("Buoc 1: Boi kem")\nprint("Buoc 2: ...")\nprint("Buoc 3: ...")',
                    "Dùng 3 lệnh print liên tiếp từ trên xuống dưới."
                ],
                "solutionCode": 'print("Buoc 1: Boi kem")\nprint("Buoc 2: Chai rang")\nprint("Buoc 3: Suc mieng")',
                "solutionExplanation": "Python chạy tuần tự từng lệnh print từ dòng 1 đến dòng 3."
            },
            {
                "id": "lt-01-2",
                "level": "luyen-tap",
                "title": "Thuật toán tìm số lớn nhất trong 3 số",
                "prompt": "Viết chương trình nhập 3 số nguyên a, b, c (mỗi số trên 1 dòng) và in ra số lớn nhất. (Gợi ý: có thể dùng khung sẵn ở dưới).",
                "starterCode": "a = int(input())\nb = int(input())\nc = int(input())\n# Tìm số lớn nhất trong a, b, c và in ra\n",
                "sampleInput": "7\n12\n9",
                "tests": [
                    {"input": "7\n12\n9", "expected": "12", "description": "Số ở giữa lớn nhất"},
                    {"input": "20\n5\n5", "expected": "20", "description": "Số đầu lớn nhất"},
                    {"input": "-3\n-1\n-9", "expected": "-1", "description": "Trường hợp biên: cả 3 số âm"}
                ],
                "hints": [
                    "Đặt lon_nhat = a, rồi so sánh với b và c.",
                    "lon_nhat = a\nif b > lon_nhat:\n    lon_nhat = b\nif c > lon_nhat:\n    lon_nhat = c\nprint(lon_nhat)",
                    "Giả sử số đầu lớn nhất rồi cập nhật dần giúp tìm chính xác cả với số âm."
                ],
                "solutionCode": "a = int(input())\nb = int(input())\nc = int(input())\nlon_nhat = a\nif b > lon_nhat:\n    lon_nhat = b\nif c > lon_nhat:\n    lon_nhat = c\nprint(lon_nhat)",
                "solutionExplanation": "Thuật toán so sánh lần lượt từng ứng viên giúp luôn tìm đúng giá trị lớn nhất."
            },
            {
                "id": "nc-01-1",
                "level": "nang-cao",
                "title": "Bài toán 9 đồng xu",
                "prompt": "Nhập tổng số đồng xu n là 3, 9 hoặc 27 (trong đó có 1 đồng xu nhẹ hơn). Hãy in ra số lần cân tối thiểu bằng cân 2 đĩa: với 3 là 1, với 9 là 2, với 27 là 3.",
                "starterCode": "n = int(input())\n# Gợi ý: chia 3 liên tiếp cho đến khi còn 1 đồng xu\n",
                "sampleInput": "9",
                "tests": [
                    {"input": "3", "expected": "1", "description": "3 đồng xu → 1 lần cân"},
                    {"input": "9", "expected": "2", "description": "9 đồng xu → 2 lần cân"},
                    {"input": "27", "expected": "3", "description": "27 đồng xu → 3 lần cân"}
                ],
                "hints": [
                    "Mỗi lần cân chia số xu nghi ngờ cho 3 (3→1, 9→3→1, 27→9→3→1).",
                    "dem = 0\nwhile n > 1:\n    n = n // 3\n    dem += 1\nprint(dem)",
                    "Chia 3 mỗi lần cân giúp loại 2/3 số xu sau mỗi bước!"
                ],
                "solutionCode": "n = int(input())\ndem = 0\nwhile n > 1:\n    n = n // 3\n    dem += 1\nprint(dem)",
                "solutionExplanation": "Mỗi lần cân chia thành 3 nhóm bằng nhau nên số lần cân chính là số lần chia 3 cho tới khi còn 1."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Thuật toán", "content": "Dãy các bước rõ ràng, đúng thứ tự và có kết thúc."},
                {"title": "Chương trình", "content": "Bản dịch thuật toán sang ngôn ngữ máy tính như Python."},
                {"title": "Nguyên tắc máy tính", "content": "Làm đúng theo từng dòng lệnh, không tự suy đoán."}
            ],
            "selfCheck": [
                {"question": "Thuật toán là gì?", "options": ["Một chiếc máy tính", "Dãy bước rõ ràng, có kết thúc để giải bài toán", "Một trò chơi điện tử", "Một tệp hình ảnh"], "answerIndex": 1, "explanation": "Thuật toán là dãy bước cụ thể và hữu hạn."},
                {"question": "Python thực hiện các lệnh cơ bản theo thứ tự nào?", "options": ["Ngẫu nhiên", "Từ dưới lên trên", "Từ trên xuống dưới", "Từ phải sang trái"], "answerIndex": 2, "explanation": "Mặc định chương trình chạy tuần tự từ trên xuống dưới."},
                {"question": "Nếu một thuật toán không bao giờ dừng lại thì sao?", "options": ["Không phải thuật toán tốt vì không cho ra kết quả", "Càng chạy lâu càng đúng", "Máy tính sẽ tự sửa", "Không ảnh hưởng gì"], "answerIndex": 0, "explanation": "Thuật toán cần phải kết thúc sau hữu hạn bước."},
                {"question": "Với 9 đồng xu (1 đồng nhẹ hơn), cần ít nhất mấy lần cân 2 đĩa?", "options": ["1", "2", "4", "8"], "answerIndex": 1, "explanation": "Chia thành 3 nhóm (3-3-3), chỉ cần 2 lần cân."},
                {"question": "Từ tiếng Anh 'Algorithm' nghĩa là gì?", "options": ["Biến số", "Thuật toán", "Màn hình", "Bàn phím"], "answerIndex": 1, "explanation": "Algorithm là thuật toán."}
            ]
        }
    }),

    ("chuong-00/bai-02.json", {
        "id": "0.2",
        "chapterId": "chuong-00",
        "chapterTitle": "Chương 0. Làm quen với lập trình",
        "order": 2,
        "kind": "lesson",
        "title": "Bài 0.2. Chương trình đầu tiên",
        "subtitle": "Viết lệnh print(), chuỗi ký tự, chú thích # và quy tắc hoa–thường",
        "estimatedMinutes": 15,
        "warmup": {
            "story": "Bạn Lan viết lệnh đầu tiên trong Python để chào cả lớp:",
            "code": 'Print("Xin chào!")',
            "question": "Khi chạy dòng lệnh trên, điều gì sẽ xảy ra?",
            "options": [
                "In ra chữ Xin chào! bình thường",
                "Báo lỗi vì chữ P viết hoa (Python phân biệt hoa–thường)",
                "In ra chữ Print",
                "Không làm gì cả"
            ],
            "answerIndex": 1,
            "explanation": "Python phân biệt rất rõ chữ hoa và chữ thường! Lệnh đúng phải là print (chữ p thường)."
        },
        "theory": [
            {
                "heading": "Lệnh print() và chuỗi ký tự",
                "paragraphs": [
                    "Để máy tính hiển thị chữ hoặc số ra màn hình, ta dùng hàm print(). Nội dung văn bản gọi là chuỗi (string) và phải đặt trong cặp dấu nháy kép \"...\" hoặc nháy đơn '...'.",
                    "Dòng bắt đầu bằng dấu # là chú thích (comment). Python bỏ qua chú thích khi chạy — chú thích giúp con người đọc hiểu code dễ hơn."
                ],
                "syntax": {
                    "title": "Cú pháp chương trình đầu tiên",
                    "code": '# Đây là chú thích, máy tính bỏ qua dòng này\nprint("Xin chào!")\nprint(\'Mình đang học Python\')',
                    "caption": "Dùng print viết thường, mở ngoặc ( và đóng ngoặc ) đầy đủ."
                },
                "remember": [
                    "print() viết hoàn toàn bằng chữ thường.",
                    "Chữ (chuỗi) phải nằm trong cặp dấu nháy \"...\" hoặc '...'.",
                    "Dấu # mở đầu cho chú thích (comment), không chạy thành lệnh.",
                    "Python chạy lệnh tuần tự từ trên xuống dưới."
                ],
                "understand": [
                    "Python phân biệt hoa–thường (case-sensitive): print khác hoàn toàn với Print hay PRINT.",
                    "Mỗi lệnh print() mặc định sẽ tự xuống dòng sau khi in xong."
                ],
                "commonMistakes": [
                    {"wrong": 'Print("Chào")', "right": 'print("Chào")', "reason": "Viết hoa chữ P khiến Python không nhận ra hàm print."},
                    {"wrong": "print(Xin chào)", "right": 'print("Xin chào")', "reason": "Quên dấu nháy quanh chữ khiến Python tưởng đó là tên biến."},
                    {"wrong": 'print("Xin chào)', "right": 'print("Xin chào")', "reason": "Mở nháy kép nhưng quên đóng nháy kép."}
                ],
                "glossary": [
                    {"term": "String", "vietnamese": "Chuỗi ký tự", "note": "Đoạn văn bản đặt trong dấu nháy."},
                    {"term": "Comment", "vietnamese": "Chú thích", "note": "Ghi chú sau dấu # dành cho người đọc."},
                    {"term": "Case-sensitive", "vietnamese": "Phân biệt hoa–thường", "note": "Chữ a và A được coi là khác nhau."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-02-1",
                "title": "Lời chào đầu tiên",
                "description": "In ra màn hình lời chào và tên môn học.",
                "code": '# Chương trình đầu tiên của mình\nprint("Xin chào!")\nprint("Chào mừng đến với Python 3D")',
                "lineExplanations": [
                    {"line": 1, "text": "Chú thích bắt đầu bằng #, Python bỏ qua."},
                    {"line": 2, "text": "In ra dòng chữ: Xin chào!"},
                    {"line": 3, "text": "Xuống dòng và in tiếp dòng thứ hai."}
                ]
            },
            {
                "id": "ex-02-2",
                "title": "Vẽ hình nhỏ bằng dấu sao *",
                "description": "Mỗi lệnh print() vẽ một tầng của hình tam giác.",
                "code": 'print("  *")\nprint(" ***")\nprint("*****")',
                "lineExplanations": [
                    {"line": 1, "text": "In 2 dấu cách rồi 1 dấu * ở đỉnh."},
                    {"line": 2, "text": "In 1 dấu cách rồi 3 dấu *."},
                    {"line": 3, "text": "In 5 dấu * tạo thành đáy tam giác."}
                ]
            }
        ],
        "scene": {
            "type": "typewriter",
            "variant": "print",
            "title": "Máy đánh chữ in từng dòng",
            "description": "Mỗi khi Python chạy một lệnh print(), máy đánh chữ in thêm một dòng lên tờ giấy.",
            "syncedCode": 'print("Xin chào!")\nprint("Mình học lớp 6")\nprint("Python thật dễ hiểu!")',
            "customInput": {
                "label": "Thử thay các dòng muốn in (ngăn cách bằng dấu |):",
                "placeholder": "Xin chào! | Tên mình là An | Lớp 6A",
                "defaultValue": "Xin chào! | Mình học lớp 6 | Python thật dễ hiểu!",
                "hint": "Gõ 1–5 dòng chữ ngăn cách bởi | rồi bấm Thử ngay."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-02-1",
                "type": "mcq",
                "prompt": "Lệnh nào sau đây viết ĐÚNG cú pháp Python?",
                "options": [
                    'PRINT("Hello")',
                    'print("Hello")',
                    "print(Hello)",
                    'print["Hello"]'
                ],
                "answerIndex": 1,
                "hints": ["Hàm print phải viết thường và dùng ngoặc tròn ()."],
                "explanation": 'print("Hello") dùng chữ thường, ngoặc tròn và cặp dấu nháy đúng chuẩn.'
            },
            {
                "id": "ad-02-2",
                "type": "predict",
                "prompt": "Đoạn code dưới đây in ra MẤY dòng chữ?",
                "code": '# print("Dong 1")\nprint("Dong 2")\n# Day la chu thich\nprint("Dong 3")',
                "acceptedAnswers": ["2", "2 dòng"],
                "placeholder": "Nhập số dòng...",
                "hints": ["Những dòng bắt đầu bằng dấu # là chú thích nên không chạy!"],
                "explanation": "Dòng 1 và dòng 3 có dấu # ở đầu nên bị bỏ qua. Chỉ có 2 dòng được in ra là Dong 2 và Dong 3."
            },
            {
                "id": "ad-02-3",
                "type": "fill",
                "prompt": 'Điền phần còn thiếu để in ra chữ Python: ____("Python")',
                "acceptedAnswers": ["print"],
                "placeholder": "Điền tên hàm...",
                "hints": ["Nhớ viết hoàn toàn bằng chữ thường!"],
                "explanation": "Hàm in ra màn hình trong Python là print."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-02-1",
                "level": "luyen-tap",
                "title": "In thẻ giới thiệu bản thân",
                "prompt": "Viết chương trình in ra đúng 2 dòng sau:\nTen: Minh\nLop: 6A",
                "starterCode": '# Dùng 2 lệnh print()\n',
                "tests": [
                    {"input": "", "expected": "Ten: Minh\nLop: 6A", "description": "Đúng tên và lớp"},
                    {"input": "", "expected": "Ten: Minh\nLop: 6A", "description": "Đúng 2 dòng riêng biệt"},
                    {"input": "", "expected": "Ten: Minh\nLop: 6A", "description": "Đúng dấu hai chấm và khoảng trắng"}
                ],
                "hints": [
                    "Cần 2 lệnh print() đặt trên 2 dòng liên tiếp.",
                    'print("Ten: Minh")\nprint("Lop: ...")',
                    "Dùng đúng hai lệnh print với chuỗi chính xác từng ký tự."
                ],
                "solutionCode": 'print("Ten: Minh")\nprint("Lop: 6A")',
                "solutionExplanation": "Mỗi lệnh print in ra một dòng theo đúng yêu cầu."
            },
            {
                "id": "lt-02-2",
                "level": "luyen-tap",
                "title": "Thiệp chúc mừng đóng khung",
                "prompt": "In tấm thiệp chúc mừng gồm đúng 3 dòng:\n**********\n* CHUC MUNG *\n**********",
                "starterCode": '# In tấm thiệp 3 dòng\n',
                "tests": [
                    {"input": "", "expected": "**********\n* CHUC MUNG *\n**********", "description": "Khung trên, giữa, dưới đầy đủ"},
                    {"input": "", "expected": "**********\n* CHUC MUNG *\n**********", "description": "Đủ 10 dấu sao ở dòng 1 và dòng 3"},
                    {"input": "", "expected": "**********\n* CHUC MUNG *\n**********", "description": "Đúng chữ hoa ở dòng giữa"}
                ],
                "hints": [
                    "Đếm kỹ: dòng 1 và dòng 3 có đúng 10 dấu *.",
                    'print("**********")\nprint("* CHUC MUNG *")\nprint("**********")',
                    "Ba lệnh print liên tiếp tạo thành khung thiệp."
                ],
                "solutionCode": 'print("**********")\nprint("* CHUC MUNG *")\nprint("**********")',
                "solutionExplanation": "Sử dụng chuỗi ký tự dấu * để trang trí đầu ra dạng văn bản."
            },
            {
                "id": "nc-02-1",
                "level": "nang-cao",
                "title": "Vẽ cây thông Noel bằng dấu *",
                "prompt": "In ra cây thông 4 dòng (3 tầng lá và 1 gốc cây) theo đúng mẫu:\n  *\n ***\n*****\n  |",
                "starterCode": '# Chú ý số dấu cách ở đầu mỗi dòng nhé!\n',
                "tests": [
                    {"input": "", "expected": "  *\n ***\n*****\n  |", "description": "Đúng hình cây thông 4 dòng", "checkMode": "exact"},
                    {"input": "", "expected": "  *\n ***\n*****\n  |", "description": "Căn giữa đỉnh và gốc bằng 2 dấu cách"},
                    {"input": "", "expected": "  *\n ***\n*****\n  |", "description": "Đủ 1, 3, 5 dấu sao"}
                ],
                "hints": [
                    "Dòng 1: 2 dấu cách + 1 dấu *. Dòng 2: 1 dấu cách + 3 dấu *. Dòng 3: 5 dấu *.",
                    'print("  *")\nprint(" ***")\nprint("*****")\nprint("  |")',
                    "Dấu cách bên trong dấu nháy cũng là ký tự và được in ra đầy đủ."
                ],
                "solutionCode": 'print("  *")\nprint(" ***")\nprint("*****")\nprint("  |")',
                "solutionExplanation": "Căn lề bằng số dấu cách ở đầu mỗi chuỗi tạo thành cây thông cân đối."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "In ra màn hình", "content": 'Dùng print("nội dung") với chữ p viết thường.', "code": 'print("Xin chào!")'},
                {"title": "Chú thích #", "content": "Mọi thứ sau dấu # trên cùng dòng bị Python bỏ qua.", "code": "# Ghi chú"},
                {"title": "Hoa – thường", "content": "Python phân biệt chữ hoa và chữ thường rất chặt chẽ."}
            ],
            "selfCheck": [
                {"question": "Ký hiệu nào dùng để viết chú thích trong Python?", "options": ["//", "#", "--", "**"], "answerIndex": 1, "explanation": "Python dùng dấu # cho chú thích."},
                {"question": 'Kết quả của print("2 + 3") là gì?', "options": ["5", "2 + 3", "Lỗi", "23"], "answerIndex": 1, "explanation": "Vì đặt trong dấu nháy nên 2 + 3 được coi là chuỗi chữ và in nguyên xi."},
                {"question": "Lệnh nào bị lỗi?", "options": ['print("Hi")', "print('Hi')", 'Print("Hi")', 'print("123")'], "answerIndex": 2, "explanation": "Print viết hoa chữ P sẽ gây NameError."},
                {"question": "Chuỗi trong Python đặt trong dấu nào?", "options": ["Chỉ dấu ngoặc tròn", "Dấu nháy đơn hoặc nháy kép", "Dấu ngoặc nhọn", "Không cần dấu nào"], "answerIndex": 1, "explanation": "Cả '...' và \"...\" đều tạo chuỗi hợp lệ."},
                {"question": "Dòng print() rỗng dùng để làm gì?", "options": ["Xóa màn hình", "In ra một dòng trống", "Gây lỗi cú pháp", "Dừng chương trình"], "answerIndex": 1, "explanation": "print() không có đối số sẽ in ra một dòng trống."}
            ]
        }
    }),

    # ==================== CHƯƠNG 1 ====================
    ("chuong-01/bai-01.json", {
        "id": "1.1",
        "chapterId": "chuong-01",
        "chapterTitle": "Chương 1. Biến, dữ liệu và phép toán",
        "order": 3,
        "kind": "lesson",
        "title": "Bài 1.1. Biến và phép gán",
        "subtitle": "Hộp đựng giá trị, quy tắc đặt tên biến và hoán đổi a, b = b, a",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Hãy tưởng tượng x là một chiếc hộp dán nhãn trên bàn. Ta chạy lần lượt 2 lệnh:",
            "code": "x = 5\nx = x + 3\nprint(x)",
            "question": "Màn hình sẽ in ra số nào?",
            "options": ["5", "3", "8", "Báo lỗi vì x không thể bằng x + 3"],
            "answerIndex": 2,
            "explanation": "Trong Python, dấu = là PHÉP GÁN (không phải dấu bằng trong Toán!). Máy tính tính vế phải (5 + 3 = 8) trước rồi cất số 8 vào lại hộp x."
        },
        "theory": [
            {
                "heading": "Biến là gì và phép gán =",
                "paragraphs": [
                    "Biến (variable) giống như một chiếc hộp có dán nhãn tên để cất giữ dữ liệu. Khi gán giá trị mới cho cùng một biến, giá trị mới sẽ thay thế giá trị cũ.",
                    "Python còn cho phép gán nhiều biến trên cùng một dòng, rất tiện để đổi chỗ hai biến: a, b = b, a."
                ],
                "syntax": {
                    "title": "Gán giá trị và hoán đổi",
                    "code": "a = 5\nb = 9\na, b = b, a   # Đổi chỗ giá trị hai hộp a và b\nprint(a, b)   # 9 5",
                    "caption": "Vế phải luôn được tính xong trước rồi mới gán sang vế trái."
                },
                "remember": [
                    "Tên biến chỉ gồm chữ cái, chữ số và gạch dưới (_), KHÔNG bắt đầu bằng chữ số và KHÔNG có dấu cách.",
                    "Không đặt tên biến trùng từ khóa Python (như if, for, while, class).",
                    "Dấu = nghĩa là gán giá trị bên phải vào biến bên trái.",
                    "Gán giá trị mới sẽ ghi đè (thay thế) giá trị cũ."
                ],
                "understand": [
                    "Trong Toán học x = x + 1 là vô lý, nhưng trong lập trình nó có nghĩa là 'lấy giá trị hiện tại của x cộng thêm 1 rồi lưu lại vào x'.",
                    "Lệnh a, b = b, a giúp đổi chỗ hai biến mà không cần biến tạm."
                ],
                "commonMistakes": [
                    {"wrong": "1diem = 10", "right": "diem_1 = 10", "reason": "Tên biến không được bắt đầu bằng chữ số."},
                    {"wrong": "ho ten = 'An'", "right": "ho_ten = 'An'", "reason": "Tên biến không được chứa dấu cách, hãy dùng gạch dưới _."},
                    {"wrong": "5 = x", "right": "x = 5", "reason": "Tên biến luôn nằm bên trái dấu =."}
                ],
                "glossary": [
                    {"term": "Variable", "vietnamese": "Biến", "note": "Tên gọi đại diện cho ô nhớ lưu giá trị."},
                    {"term": "Assignment", "vietnamese": "Phép gán", "note": "Đưa giá trị vào biến bằng dấu =."},
                    {"term": "Swap", "vietnamese": "Hoán đổi", "note": "Đổi chỗ giá trị giữa hai biến."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-11-1",
                "title": "Gán mới thay giá trị cũ",
                "description": "Theo dõi giá trị trong hộp diem qua từng dòng lệnh.",
                "code": "diem = 7\nprint(diem)\ndiem = 10\nprint(diem)",
                "lineExplanations": [
                    {"line": 1, "text": "Tạo hộp diem và đặt số 7 vào."},
                    {"line": 2, "text": "In ra 7."},
                    {"line": 3, "text": "Đặt số 10 vào hộp diem (số 7 cũ bị thay thế)."},
                    {"line": 4, "text": "In ra 10."}
                ]
            },
            {
                "id": "ex-11-2",
                "title": "Đổi chỗ hai biến cực gọn",
                "description": "Cách hoán đổi đặc trưng của Python.",
                "code": "a = 5\nb = 9\na, b = b, a\nprint(a, b)",
                "lineExplanations": [
                    {"line": 1, "text": "Hộp a chứa 5."},
                    {"line": 2, "text": "Hộp b chứa 9."},
                    {"line": 3, "text": "Đọc cặp (9, 5) rồi đặt đồng thời vào a và b."},
                    {"line": 4, "text": "In ra: 9 5."}
                ]
            }
        ],
        "scene": {
            "type": "variableBoxes",
            "variant": "swap",
            "title": "Hộp biến có dán nhãn & hoán đổi",
            "description": "Giá trị bay vào từng hộp theo từng dòng lệnh gán.",
            "syncedCode": "a = 5\nb = 9\na, b = b, a\nprint(a, b)",
            "customInput": {
                "label": "Thử hai số a và b (cách nhau bằng dấu cách):",
                "placeholder": "5 9",
                "defaultValue": "5 9",
                "hint": "Ví dụ: 12 34 rồi bấm Thử ngay."
            },
            "params": {"a": 5, "b": 9}
        },
        "applyExercises": [
            {
                "id": "ad-11-1",
                "type": "mcq",
                "prompt": "Tên biến nào sau đây HỢP LỆ trong Python?",
                "options": ["2_hoc_sinh", "diem toan", "diem_toan_6a", "for"],
                "answerIndex": 2,
                "hints": ["Không bắt đầu bằng số, không có dấu cách và không trùng từ khóa."],
                "explanation": "diem_toan_6a dùng chữ cái, chữ số ở giữa/cuối và dấu gạch dưới nên hoàn toàn hợp lệ."
            },
            {
                "id": "ad-11-2",
                "type": "predict",
                "prompt": "Đoạn code dưới đây in ra số nào?",
                "code": "a = 4\nb = a + 2\na = b * 2\nprint(a)",
                "acceptedAnswers": ["12"],
                "placeholder": "Nhập kết quả...",
                "hints": ["Tính từng dòng: dòng 2 thì b = 4 + 2 = 6.", "Dòng 3: a = 6 * 2."],
                "explanation": "a = 4 → b = 6 → a = 12. Kết quả in ra là 12."
            },
            {
                "id": "ad-11-3",
                "type": "fill",
                "prompt": "Điền vế phải để đổi chỗ giá trị hai biến x và y trên 1 dòng: x, y = ______",
                "acceptedAnswers": ["y, x", "y,x"],
                "placeholder": "Điền vế phải...",
                "hints": ["Ta muốn x nhận giá trị của y, còn y nhận giá trị của x."],
                "explanation": "x, y = y, x sẽ hoán đổi giá trị của hai biến x và y."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-11-1",
                "level": "luyen-tap",
                "title": "Đổi chỗ hai biến bằng biến tạm",
                "prompt": "Nhập 2 số nguyên a và b (mỗi số 1 dòng). Hãy đổi chỗ giá trị của a và b bằng một biến tạm (tam), rồi in ra a và b trên cùng một dòng cách nhau bởi dấu cách.",
                "starterCode": "a = int(input())\nb = int(input())\n# Dùng biến tam để đổi chỗ a và b\n\nprint(a, b)\n",
                "sampleInput": "3\n8",
                "tests": [
                    {"input": "3\n8", "expected": "8 3", "description": "Hai số dương"},
                    {"input": "0\n-5", "expected": "-5 0", "description": "Có số 0 và số âm"},
                    {"input": "7\n7", "expected": "7 7", "description": "Hai số bằng nhau"}
                ],
                "hints": [
                    "Giống đổ nước giữa hai cốc: rót cốc a sang cốc rỗng tam, rót b sang a, rồi rót tam sang b.",
                    "tam = a\na = b\nb = tam",
                    "Biến tam giúp không bị mất giá trị cũ của a khi gán a = b."
                ],
                "solutionCode": "a = int(input())\nb = int(input())\ntam = a\na = b\nb = tam\nprint(a, b)",
                "solutionExplanation": "Lưu a vào tam trước khi ghi đè a = b, sau đó gán b = tam."
            },
            {
                "id": "lt-11-2",
                "level": "luyen-tap",
                "title": "Cập nhật điểm thưởng",
                "prompt": "Nhập điểm ban đầu d (số nguyên). Nhân đôi điểm đó, rồi cộng thêm 5 điểm thưởng. In ra điểm cuối cùng.",
                "starterCode": "d = int(input())\n# Cập nhật biến d rồi in ra\n",
                "sampleInput": "10",
                "tests": [
                    {"input": "10", "expected": "25", "description": "d = 10 → 25"},
                    {"input": "0", "expected": "5", "description": "Biên: d = 0 → 5"},
                    {"input": "7", "expected": "19", "description": "d = 7 → 19"}
                ],
                "hints": [
                    "Cập nhật biến d = d * 2 trước, rồi d = d + 5.",
                    "d = d * 2\nd = d + 5\nprint(d)",
                    "Ta cập nhật trực tiếp lên chính biến d."
                ],
                "solutionCode": "d = int(input())\nd = d * 2\nd = d + 5\nprint(d)",
                "solutionExplanation": "Mỗi lệnh gán mới sẽ thay giá trị cũ của d bằng giá trị mới."
            },
            {
                "id": "nc-11-1",
                "level": "nang-cao",
                "title": "Xoay vòng giá trị ba biến",
                "prompt": "Nhập 3 số nguyên a, b, c (mỗi số 1 dòng). Xoay vòng sang phải sao cho: a nhận giá trị cũ của c, b nhận giá trị cũ của a, c nhận giá trị cũ của b. In a, b, c trên 1 dòng.",
                "starterCode": "a = int(input())\nb = int(input())\nc = int(input())\n# Xoay vòng a, b, c\n\nprint(a, b, c)\n",
                "sampleInput": "1\n2\n3",
                "tests": [
                    {"input": "1\n2\n3", "expected": "3 1 2", "description": "1 2 3 → 3 1 2"},
                    {"input": "10\n20\n30", "expected": "30 10 20", "description": "10 20 30 → 30 10 20"},
                    {"input": "-1\n0\n5", "expected": "5 -1 0", "description": "Có số âm và 0"}
                ],
                "hints": [
                    "Có thể dùng gán nhiều biến trên 1 dòng trong Python!",
                    "a, b, c = c, a, b",
                    "Gán đồng thời a, b, c = c, a, b giúp không phải dùng biến tạm."
                ],
                "solutionCode": "a = int(input())\nb = int(input())\nc = int(input())\na, b, c = c, a, b\nprint(a, b, c)",
                "solutionExplanation": "Python tính toàn bộ vế phải (c, a, b) trước rồi gán lần lượt vào a, b, c."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Quy tắc tên biến", "content": "Chỉ gồm chữ, số, gạch dưới _; không bắt đầu bằng số."},
                {"title": "Phép gán =", "content": "Tính vế phải trước, cất kết quả vào biến bên trái.", "code": "x = x + 1"},
                {"title": "Hoán đổi nhanh", "content": "Đổi chỗ hai biến trong 1 dòng lệnh.", "code": "a, b = b, a"}
            ],
            "selfCheck": [
                {"question": "Tên biến nào KHÔNG hợp lệ?", "options": ["_so", "so_1", "1so", "soLon"], "answerIndex": 2, "explanation": "Tên biến không được bắt đầu bằng chữ số."},
                {"question": "Sau hai lệnh x = 3 rồi x = 7, x có giá trị mấy?", "options": ["3", "7", "10", "37"], "answerIndex": 1, "explanation": "Giá trị mới 7 thay thế giá trị cũ 3."},
                {"question": "Lệnh a, b = 10, 20 làm gì?", "options": ["Báo lỗi", "Gán a = 10 và b = 20", "Cộng 10 và 20", "So sánh a và b"], "answerIndex": 1, "explanation": "Đây là phép gán nhiều biến cùng lúc."},
                {"question": "Sau a = 2; b = 5; a = b; b = a thì a và b bằng mấy?", "options": ["5 và 2", "5 và 5", "2 và 2", "2 và 5"], "answerIndex": 1, "explanation": "Khi gán a = b thì a thành 5 (mất số 2), nên b = a cũng thành 5!"},
                {"question": "Trong Python, dấu = là gì?", "options": ["So sánh bằng", "Phép gán", "Phép nhân", "Chú thích"], "answerIndex": 1, "explanation": "Dấu = là gán, còn so sánh bằng là ==."}
            ]
        }
    }),

    ("chuong-01/bai-02.json", {
        "id": "1.2",
        "chapterId": "chuong-01",
        "chapterTitle": "Chương 1. Biến, dữ liệu và phép toán",
        "order": 4,
        "kind": "lesson",
        "title": "Bài 1.2. Kiểu dữ liệu",
        "subtitle": "Phân biệt int, float, str, bool, hàm type() và ép kiểu",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Quan sát hai phép cộng nhìn rất giống nhau sau đây:",
            "code": 'print("5" + "3")\nprint(5 + 3)',
            "question": "Kết quả in ra trên 2 dòng lần lượt là gì?",
            "options": ["8 và 8", "53 và 8", "53 và 53", "Báo lỗi cả hai dòng"],
            "answerIndex": 1,
            "explanation": '"5" là chuỗi (str) nên "5" + "3" ghép chữ thành "53". Còn 5 là số nguyên (int) nên 5 + 3 cộng toán học ra 8!'
        },
        "theory": [
            {
                "heading": "4 kiểu dữ liệu cơ bản trong Python",
                "paragraphs": [
                    "Mọi giá trị trong Python đều thuộc một kiểu dữ liệu (data type). Ở cấp THCS, em cần nắm chắc 4 kiểu cơ bản: int (số nguyên), float (số thực), str (chuỗi ký tự) và bool (đúng/sai: True hoặc False).",
                    "Ta dùng hàm type(x) để xem kiểu của x, và dùng int(), float(), str() để chuyển đổi kiểu (ép kiểu)."
                ],
                "syntax": {
                    "title": "Kiểm tra và đổi kiểu dữ liệu",
                    "code": 'tuoi = 12             # int\nchieu_cao = 1.52      # float\nten = "An"            # str\ndat = True            # bool\nprint(type(tuoi))     # <class \'int\'>\nso = int("25") + 5    # 30',
                    "caption": "Chữ True và False phải viết hoa chữ cái đầu."
                },
                "remember": [
                    "int: số nguyên (..., -2, 0, 15). float: số có dấu chấm thập phân (3.5, 2.0).",
                    "str: chuỗi nằm trong dấu nháy. bool: chỉ có True hoặc False.",
                    '"5" (str) hoàn toàn khác 5 (int)!',
                    "Đổi kiểu bằng int(), float(), str()."
                ],
                "understand": [
                    'int("3.5") sẽ báo ValueError vì chuỗi "3.5" có dấu chấm không phải dạng số nguyên trực tiếp. Muốn đổi sang số nguyên phải viết int(float("3.5")) → 3.',
                    "Không thể cộng trực tiếp str với int (ví dụ \"Tuổi: \" + 12 sẽ lỗi TypeError), cần viết \"Tuổi: \" + str(12)."
                ],
                "commonMistakes": [
                    {"wrong": '"Tuổi: " + 12', "right": '"Tuổi: " + str(12)', "reason": "Không cộng trực tiếp chuỗi với số nguyên."},
                    {"wrong": 'int("3.5")', "right": 'int(float("3.5"))', "reason": "int() không tự nhận chuỗi chứa dấu chấm thập phân."}
                ],
                "glossary": [
                    {"term": "int (integer)", "vietnamese": "Số nguyên", "note": "Số không có phần thập phân."},
                    {"term": "float", "vietnamese": "Số thực", "note": "Số có dấu chấm thập phân."},
                    {"term": "bool (boolean)", "vietnamese": "Kiểu logic", "note": "Chỉ nhận True hoặc False."},
                    {"term": "Type casting", "vietnamese": "Ép kiểu / Đổi kiểu", "note": "Chuyển đổi qua lại giữa int, float, str."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-12-1",
                "title": 'Sự khác nhau giữa "5" và 5',
                "description": "Dấu + nối chuỗi khi gặp str, và cộng số khi gặp int.",
                "code": 'print("5" + "3")\nprint(5 + 3)\nprint(type("5"), type(5))',
                "lineExplanations": [
                    {"line": 1, "text": 'Ghép hai chuỗi tạo thành "53".'},
                    {"line": 2, "text": "Cộng hai số nguyên tạo thành 8."},
                    {"line": 3, "text": "Hiển thị kiểu str và kiểu int."}
                ]
            },
            {
                "id": "ex-12-2",
                "title": "Ghép tên và tuổi thành câu",
                "description": "Đổi số tuổi sang str trước khi nối chuỗi.",
                "code": 'ten = "Bình"\ntuoi = 13\ncau = ten + " năm nay " + str(tuoi) + " tuổi."\nprint(cau)',
                "lineExplanations": [
                    {"line": 1, "text": "Biến ten kiểu str."},
                    {"line": 2, "text": "Biến tuoi kiểu int."},
                    {"line": 3, "text": "Dùng str(tuoi) để nối được với các chuỗi khác."},
                    {"line": 4, "text": "In ra câu hoàn chỉnh."}
                ]
            }
        ],
        "scene": {
            "type": "variableBoxes",
            "variant": "types",
            "title": "Băng chuyền phân loại 4 ngăn dữ liệu",
            "description": "Quan sát từng giá trị được phân vào đúng ngăn int, float, str hoặc bool.",
            "syncedCode": 'a = 12       # int\nb = 3.14     # float\nc = "5"      # str\nd = True     # bool',
            "customInput": {
                "label": "Thử thả thêm 1 giá trị lên băng chuyền:",
                "placeholder": "Ví dụ: 9.5 hoặc True hoặc Xin chao",
                "defaultValue": "9.5",
                "hint": "Nhập số nguyên, số thập phân, True/False hoặc chữ."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-12-1",
                "type": "mcq",
                "prompt": 'Giá trị "12.5" thuộc kiểu dữ liệu nào?',
                "options": ["int", "float", "str", "bool"],
                "answerIndex": 2,
                "hints": ["Nhìn kỹ cặp dấu nháy kép ở hai đầu!"],
                "explanation": 'Bất cứ thứ gì nằm trong cặp dấu nháy đều là chuỗi (str), kể cả nhìn giống số.'
            },
            {
                "id": "ad-12-2",
                "type": "predict",
                "prompt": "Kết quả của lệnh print(int(4.9)) là gì?",
                "code": "print(int(4.9))",
                "acceptedAnswers": ["4"],
                "placeholder": "Nhập kết quả...",
                "hints": ["int() cắt bỏ phần thập phân, KHÔNG làm tròn lên!"],
                "explanation": "int(4.9) bỏ phần .9 và cho ra 4."
            },
            {
                "id": "ad-12-3",
                "type": "mcq",
                "prompt": 'Vì sao lệnh int("3.5") bị báo lỗi ValueError?',
                "options": [
                    "Vì 3.5 quá lớn",
                    'Vì int() chỉ chuyển trực tiếp chuỗi số nguyên, không nhận dấu chấm "."',
                    "Vì Python không có số thập phân",
                    "Vì thiếu dấu chấm phẩy"
                ],
                "answerIndex": 1,
                "hints": ["Muốn sửa phải đổi sang float trước rồi mới sang int."],
                "explanation": 'Chuỗi "3.5" chứa dấu chấm nên phải viết int(float("3.5")).'
            }
        ],
        "codingExercises": [
            {
                "id": "lt-12-1",
                "level": "luyen-tap",
                "title": "Ghép tên và tuổi thành câu",
                "prompt": "Nhập tên (dòng 1) và tuổi là số nguyên (dòng 2). In ra câu đúng mẫu: <Ten> nam nay <Tuoi> tuoi.",
                "starterCode": "ten = input()\ntuoi = int(input())\n# Ghép chuỗi và in ra kết quả\n",
                "sampleInput": "An\n12",
                "tests": [
                    {"input": "An\n12", "expected": "An nam nay 12 tuoi.", "description": "Tên An, 12 tuổi"},
                    {"input": "Hoa\n15", "expected": "Hoa nam nay 15 tuoi.", "description": "Tên Hoa, 15 tuổi"},
                    {"input": "Minh Khoi\n11", "expected": "Minh Khoi nam nay 11 tuoi.", "description": "Tên có dấu cách"}
                ],
                "hints": [
                    "Dùng str(tuoi) khi ghép bằng dấu +.",
                    'print(ten + " nam nay " + str(tuoi) + " tuoi.")',
                    "Ép kiểu tuoi sang chuỗi bằng str(tuoi) để nối chuỗi không bị TypeError."
                ],
                "solutionCode": 'ten = input()\ntuoi = int(input())\nprint(ten + " nam nay " + str(tuoi) + " tuoi.")',
                "solutionExplanation": "str(tuoi) đổi số nguyên thành chuỗi rồi nối với các phần chữ."
            },
            {
                "id": "lt-12-2",
                "level": "luyen-tap",
                "title": "Cộng hai số nhập dưới dạng chuỗi",
                "prompt": "Nhập 2 chuỗi biểu diễn số nguyên trên 2 dòng. Dòng 1 in kết quả ghép chuỗi, dòng 2 in tổng hai số nguyên đó.",
                "starterCode": "a = input()\nb = input()\n# Dòng 1: ghép chuỗi a + b\n# Dòng 2: cộng số nguyên int(a) + int(b)\n",
                "sampleInput": "5\n3",
                "tests": [
                    {"input": "5\n3", "expected": "53\n8", "description": "5 và 3"},
                    {"input": "10\n20", "expected": "1020\n30", "description": "10 và 20"},
                    {"input": "0\n9", "expected": "09\n9", "description": "Biên: có số 0 ở đầu"}
                ],
                "hints": [
                    "a và b ban đầu đã là str sẵn rồi.",
                    "print(a + b)\nprint(int(a) + int(b))",
                    "So sánh trực tiếp kết quả cộng str và cộng int."
                ],
                "solutionCode": "a = input()\nb = input()\nprint(a + b)\nprint(int(a) + int(b))",
                "solutionExplanation": "a + b nối hai chuỗi, còn int(a) + int(b) thực hiện phép cộng số học."
            },
            {
                "id": "nc-12-1",
                "level": "nang-cao",
                "title": "Xử lý chuỗi số thập phân an toàn",
                "prompt": 'Nhập một chuỗi biểu diễn số thực (ví dụ "3.5" hoặc "7.9"). Hãy chuyển đổi đúng cách để in ra phần nguyên của nó (bỏ phần thập phân) mà không gây lỗi int("3.5")!',
                "starterCode": "s = input()\n# Chuyển s sang float rồi sang int và in ra\n",
                "sampleInput": "3.5",
                "tests": [
                    {"input": "3.5", "expected": "3", "description": "3.5 → 3"},
                    {"input": "9.99", "expected": "9", "description": "9.99 → 9"},
                    {"input": "12", "expected": "12", "description": "Biên: chuỗi không có dấu chấm"}
                ],
                "hints": [
                    "Gọi float(s) trước rồi bọc int(...) bên ngoài.",
                    "print(int(float(s)))",
                    'float("3.5") cho 3.5, sau đó int(3.5) cho 3.'
                ],
                "solutionCode": "s = input()\nprint(int(float(s)))",
                "solutionExplanation": "float() đọc được cả số nguyên lẫn số thập phân dạng chuỗi, rồi int() lấy phần nguyên."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "4 kiểu cốt lõi", "content": "int (nguyên), float (thực), str (chuỗi), bool (True/False)."},
                {"title": "Xem kiểu", "content": "Dùng type(bien) để kiểm tra kiểu dữ liệu.", "code": "type(3.14)"},
                {"title": "Ép kiểu", "content": "Dùng int(), float(), str() để chuyển đổi kiểu.", "code": 'int(float("3.5"))'}
            ],
            "selfCheck": [
                {"question": "type(5.0) trả về kiểu nào?", "options": ["int", "float", "str", "bool"], "answerIndex": 1, "explanation": "Có dấu chấm thập phân nên 5.0 là float."},
                {"question": 'Kết quả của "2" + "4" là?', "options": ["6", "24", "Lỗi", "8"], "answerIndex": 1, "explanation": "Nối hai chuỗi tạo thành \"24\"."},
                {"question": "Kiểu bool có mấy giá trị?", "options": ["1", "2 (True và False)", "10", "Vô số"], "answerIndex": 1, "explanation": "bool chỉ có True và False."},
                {"question": "Lệnh nào gây lỗi TypeError?", "options": ['"A" + "B"', "3 + 4.5", '"Điểm: " + 9', "int('8') + 2"], "answerIndex": 2, "explanation": "Không cộng trực tiếp str với int."},
                {"question": 'Cách đúng để đổi "7.8" thành số nguyên 7 là?', "options": ['int("7.8")', 'int(float("7.8"))', 'str("7.8")', 'bool("7.8")'], "answerIndex": 1, "explanation": "Đổi sang float trước rồi mới đổi sang int."}
            ]
        }
    }),

    ("chuong-01/bai-03.json", {
        "id": "1.3",
        "chapterId": "chuong-01",
        "chapterTitle": "Chương 1. Biến, dữ liệu và phép toán",
        "order": 5,
        "kind": "lesson",
        "title": "Bài 1.3. Nhập và xuất",
        "subtitle": "Hàm input(), định dạng f-string, làm tròn {x:.2f}, sep và end",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Bạn Nam nhập số 10 vào đoạn code sau để tính tuổi năm sau:",
            "code": "tuoi = input()\nprint(tuoi + 1)",
            "question": "Chuyện gì sẽ xảy ra khi chạy chương trình?",
            "options": [
                "In ra 11",
                "In ra 101",
                "Báo lỗi TypeError vì input() luôn trả về chuỗi (str)",
                "In ra 10"
            ],
            "answerIndex": 2,
            "explanation": "Hàm input() LUÔN trả về kiểu chuỗi (str), dù người dùng gõ số! Muốn tính toán phải đổi sang int(input()) hoặc float(input())."
        },
        "theory": [
            {
                "heading": "Nhập dữ liệu với input() và xuất đẹp với f-string",
                "paragraphs": [
                    "Hàm input() đọc một dòng người dùng nhập vào dưới dạng chuỗi. Để nhập số nguyên ta viết n = int(input()), nhập số thực ta viết x = float(input()).",
                    "f-string (viết chữ f ngay trước dấu nháy) giúp chèn biến và làm tròn số cực gọn: f\"{x:.2f}\" làm tròn x đến 2 chữ số thập phân.",
                    "Trong print(), tham số sep đổi ký tự ngăn cách giữa các giá trị (mặc định là dấu cách), còn end đổi ký tự ở cuối dòng (mặc định là xuống dòng \\n)."
                ],
                "syntax": {
                    "title": "Nhập, f-string, sep và end",
                    "code": 'ten = input()\ndiem = float(input())\nprint(f"Bạn {ten} đạt {diem:.2f} điểm")\nprint("A", "B", "C", sep="-")\nprint("Xin", end=" ")\nprint("chào!")',
                    "caption": "Dùng f-string giúp code vừa ngắn vừa dễ đọc."
                },
                "remember": [
                    "input() luôn trả về chuỗi (str) — cần ép kiểu int() hoặc float() nếu muốn tính toán.",
                    "f\"{x:.2f}\" in số thực x với đúng 2 chữ số sau dấu phẩy.",
                    "sep thay đổi dấu ngăn cách; end thay đổi ký tự kết thúc dòng của print()."
                ],
                "understand": [
                    "Có thể căn lề cột trong f-string: {ten:<10} căn trái 10 ô, {gia:>8} căn phải 8 ô — rất hữu ích khi in hóa đơn!"
                ],
                "commonMistakes": [
                    {"wrong": 'print("Tổng: {tong}")', "right": 'print(f"Tổng: {tong}")', "reason": "Quên chữ f ở trước dấu nháy khiến Python in nguyên chữ {tong}."},
                    {"wrong": "n = input()\nprint(n * 2)", "right": "n = int(input())\nprint(n * 2)", "reason": 'Nếu không ép int(), nhập 5 sẽ in "55" thay vì 10!'}
                ],
                "glossary": [
                    {"term": "f-string", "vietnamese": "Chuỗi định dạng", "note": "Chuỗi bắt đầu bằng chữ f để nhúng biểu thức trong {}."},
                    {"term": "sep (separator)", "vietnamese": "Ký tự ngăn cách", "note": "Ký tự chèn giữa các đối số trong print()."},
                    {"term": "end", "vietnamese": "Ký tự kết thúc", "note": "Ký tự in ở cuối mỗi lệnh print()."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-13-1",
                "title": "Tính chu vi và diện tích hình chữ nhật",
                "description": "Nhập hai cạnh là số thực và in kết quả làm tròn 2 chữ số thập phân.",
                "code": 'a = float(input())\nb = float(input())\nchu_vi = 2 * (a + b)\ndien_tich = a * b\nprint(f"Chu vi: {chu_vi:.2f}")\nprint(f"Dien tich: {dien_tich:.2f}")',
                "defaultInput": "4.5\n2.0",
                "lineExplanations": [
                    {"line": 1, "text": "Đọc chiều dài dưới dạng số thực."},
                    {"line": 2, "text": "Đọc chiều rộng dưới dạng số thực."},
                    {"line": 5, "text": "In chu vi làm tròn 2 chữ số thập phân."},
                    {"line": 6, "text": "In diện tích làm tròn 2 chữ số thập phân."}
                ]
            },
            {
                "id": "ex-13-2",
                "title": "Dùng sep và end để in ngày tháng",
                "description": "Tùy chỉnh cách nối và xuống dòng trong print().",
                "code": 'print(23, 12, 2026, sep="/")\nprint("Dang tai", end="...")\nprint("Xong!")',
                "lineExplanations": [
                    {"line": 1, "text": 'sep="/" chèn dấu / giữa 3 số → 23/12/2026.'},
                    {"line": 2, "text": 'end="..." không xuống dòng mà in dấu ba chấm.'},
                    {"line": 3, "text": 'In nối tiếp trên cùng dòng → Dang tai...Xong!'}
                ]
            }
        ],
        "scene": {
            "type": "variableBoxes",
            "variant": "vending",
            "title": "Máy bán hàng nhận input và trả phiếu",
            "description": "Quan sát dữ liệu đi vào qua input(), được ép kiểu và in ra phiếu bằng f-string.",
            "syncedCode": 'ten = input()\ntuoi = int(input())\nphieu = f"Chào {ten}! Năm sau {tuoi + 1} tuổi!"\nprint(phieu)',
            "customInput": {
                "label": "Thử nhập Tên, Tuổi (ngăn cách bằng dấu phẩy):",
                "placeholder": "Minh, 12",
                "defaultValue": "Minh, 12",
                "hint": "Ví dụ: Lan, 14 rồi bấm Thử ngay."
            },
            "params": {"name": "Minh", "age": 12}
        },
        "applyExercises": [
            {
                "id": "ad-13-1",
                "type": "predict",
                "prompt": 'Lệnh print(1, 2, 3, sep="-") in ra gì?',
                "code": 'print(1, 2, 3, sep="-")',
                "acceptedAnswers": ["1-2-3"],
                "placeholder": "Nhập kết quả...",
                "hints": ["sep thay thế dấu cách giữa các số bằng dấu gạch ngang -."],
                "explanation": "Kết quả là 1-2-3."
            },
            {
                "id": "ad-13-2",
                "type": "fill",
                "prompt": 'Điền biểu thức vào ngoặc nhọn để in biến x làm tròn 2 chữ số thập phân: print(f"{______}")',
                "acceptedAnswers": ["x:.2f"],
                "placeholder": "Ví dụ: ...",
                "hints": ["Dùng dấu hai chấm, dấu chấm, số 2 và chữ f."],
                "explanation": "Cú pháp làm tròn 2 chữ số thập phân là {x:.2f}."
            },
            {
                "id": "ad-13-3",
                "type": "mcq",
                "prompt": "Để nhập một số nguyên từ bàn phím và gán cho n, viết thế nào?",
                "options": ["n = input()", "n = int(input())", "n = str(input())", "input(n)"],
                "answerIndex": 1,
                "hints": ["input() trả về str nên phải bọc int() bên ngoài."],
                "explanation": "n = int(input()) đọc chuỗi rồi chuyển ngay thành số nguyên."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-13-1",
                "level": "luyen-tap",
                "title": "Chào theo tên bằng f-string",
                "prompt": "Nhập tên của một bạn. In ra câu: Xin chao <Ten>!",
                "starterCode": "ten = input()\n# Dùng f-string để in lời chào\n",
                "sampleInput": "Khoa",
                "tests": [
                    {"input": "Khoa", "expected": "Xin chao Khoa!", "description": "Tên 1 từ"},
                    {"input": "Ngoc Anh", "expected": "Xin chao Ngoc Anh!", "description": "Tên có khoảng trắng"},
                    {"input": "Python", "expected": "Xin chao Python!", "description": "Chuỗi bất kỳ"}
                ],
                "hints": [
                    'Đặt chữ f ngay trước dấu nháy kép và đưa {ten} vào trong.',
                    'print(f"Xin chao {ten}!")',
                    "f-string tự thay {ten} bằng giá trị biến ten."
                ],
                "solutionCode": 'ten = input()\nprint(f"Xin chao {ten}!")',
                "solutionExplanation": 'f"Xin chao {ten}!" ghép biến ten vào chuỗi rất gọn.'
            },
            {
                "id": "lt-13-2",
                "level": "luyen-tap",
                "title": "Chu vi và diện tích hình chữ nhật",
                "prompt": "Nhập chiều dài a và chiều rộng b (số thực, mỗi số 1 dòng). In chu vi trên dòng 1 và diện tích trên dòng 2, làm tròn 2 chữ số thập phân.",
                "starterCode": "a = float(input())\nb = float(input())\n# Tính và in với :.2f\n",
                "sampleInput": "5\n3.5",
                "tests": [
                    {"input": "5\n3.5", "expected": "17.00\n17.50", "description": "a=5, b=3.5"},
                    {"input": "2.25\n4", "expected": "12.50\n9.00", "description": "Số thập phân 2 chữ số"},
                    {"input": "1.333\n2", "expected": "6.67\n2.67", "description": "Biên: làm tròn 2 chữ số"}
                ],
                "hints": [
                    "Chu vi = 2 * (a + b), diện tích = a * b.",
                    'print(f"{2 * (a + b):.2f}")\nprint(f"{a * b:.2f}")',
                    "Dùng :.2f trong f-string để luôn hiển thị đúng 2 chữ số thập phân."
                ],
                "solutionCode": 'a = float(input())\nb = float(input())\nprint(f"{2 * (a + b):.2f}")\nprint(f"{a * b:.2f}")',
                "solutionExplanation": "Tính chu vi, diện tích rồi định dạng bằng {giá_trị:.2f}."
            },
            {
                "id": "nc-13-1",
                "level": "nang-cao",
                "title": "In hóa đơn căn cột thẳng hàng",
                "prompt": "Nhập tên món (dòng 1) và giá tiền nguyên (dòng 2). In 1 dòng gồm tên món căn trái rộng 10 ký tự và giá tiền căn phải rộng 6 ký tự (ngăn bởi dấu |), ví dụ: 'But       |  5000'.",
                "starterCode": "mon = input()\ngia = int(input())\n# Dùng {mon:<10} và {gia:>6}\n",
                "sampleInput": "But\n5000",
                "tests": [
                    {"input": "But\n5000", "expected": "But       |  5000", "description": "Món ngắn, giá 4 chữ số", "checkMode": "exact"},
                    {"input": "Vo o ly\n12000", "expected": "Vo o ly   | 12000", "description": "Món có dấu cách", "checkMode": "exact"},
                    {"input": "Cap sach\n250000", "expected": "Cap sach  |250000", "description": "Biên: giá đúng 6 chữ số", "checkMode": "exact"}
                ],
                "hints": [
                    "Trong f-string, :<10 căn trái đủ 10 ô, :>6 căn phải đủ 6 ô.",
                    'print(f"{mon:<10}|{gia:>6}")',
                    "Đặt dấu | ở giữa hai trường định dạng để tạo bảng thẳng hàng."
                ],
                "solutionCode": 'mon = input()\ngia = int(input())\nprint(f"{mon:<10}|{gia:>6}")',
                "solutionExplanation": "Định dạng độ rộng cột trong f-string giúp in bảng và hóa đơn cực kỳ ngay ngắn."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Đọc dữ liệu", "content": "input() luôn trả về str; đổi sang số bằng int(input()), float(input())."},
                {"title": "f-string", "content": "Chèn biến và định dạng dễ dàng.", "code": 'f"{x:.2f}"'},
                {"title": "sep & end", "content": "Đổi dấu ngăn cách và ký tự cuối dòng trong print()."}
            ],
            "selfCheck": [
                {"question": "Hàm input() luôn trả về kiểu gì?", "options": ["int", "float", "str", "bool"], "answerIndex": 2, "explanation": "input() luôn trả về chuỗi str."},
                {"question": 'print("A", "B", sep="*") in ra gì?', "options": ["A B*", "A*B", "*AB*", "A * B"], "answerIndex": 1, "explanation": "sep đặt giữa các đối số nên in A*B."},
                {"question": 'f"{3.14159:.2f}" cho kết quả nào?', "options": ["3.1", "3.14", "3.142", "3"], "answerIndex": 1, "explanation": ".2f làm tròn đến 2 chữ số thập phân."},
                {"question": 'print("Hi", end=""); print("!") in ra mấy dòng?', "options": ["1 dòng: Hi!", "2 dòng", "Lỗi", "0 dòng"], "answerIndex": 0, "explanation": 'end="" tắt việc xuống dòng tự động.'},
                {"question": 'Để căn phải biến x trong khung rộng 8 ký tự, viết sao?', "options": ["{x:<8}", "{x:>8}", "{x:.8f}", "{x:8s}"], "answerIndex": 1, "explanation": "Dấu > căn phải, dấu < căn trái."}
            ]
        }
    }),

    ("chuong-01/bai-04.json", {
        "id": "1.4",
        "chapterId": "chuong-01",
        "chapterTitle": "Chương 1. Biến, dữ liệu và phép toán",
        "order": 6,
        "kind": "lesson",
        "title": "Bài 1.4. Phép toán",
        "subtitle": "Các phép + - * / // % **, thứ tự ưu tiên, += và số thực 0.1 + 0.2",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Có 17 viên kẹo chia đều vào 5 đĩa. Bạn muốn biết mỗi đĩa được mấy viên nguyên và dư ra mấy viên.",
            "code": "print(17 // 5)\nprint(17 % 5)",
            "question": "Hai dòng trên in ra lần lượt hai số nào?",
            "options": ["3.4 và 2", "3 và 2", "2 và 3", "4 và 1"],
            "answerIndex": 1,
            "explanation": "17 chia 5 được thương nguyên 3 (17 // 5 = 3) và còn dư 2 viên (17 % 5 = 2)!"
        },
        "theory": [
            {
                "heading": "Các phép toán số học và thứ tự ưu tiên",
                "paragraphs": [
                    "Ngoài cộng (+), trừ (-), nhân (*), chia (/), Python có 3 phép cực kỳ hữu ích: chia lấy nguyên (//), chia lấy dư (%) và lũy thừa (**).",
                    "Thứ tự ưu tiên giống Toán học: ngoặc () trước → lũy thừa ** → nhân chia (*, /, //, %) → cộng trừ (+, -). Ta cũng có phép gán rút gọn như x += 3 (tức là x = x + 3)."
                ],
                "syntax": {
                    "title": "Phép chia và lũy thừa trong Python",
                    "code": "print(17 / 5)    # 3.4 (luôn ra float)\nprint(17 // 5)   # 3   (thương nguyên)\nprint(17 % 5)    # 2   (số dư)\nprint(2 ** 3)    # 8   (2 mũ 3)\nx = 10\nx += 5           # x trở thành 15",
                    "caption": "Lưu ý: 10 / 2 cũng cho ra 5.0 (số thực float)!"
                },
                "remember": [
                    "/ luôn cho kết quả số thực (float), ví dụ 6 / 2 = 3.0.",
                    "// chia lấy phần nguyên; % chia lấy số dư; ** là lũy thừa.",
                    "x += k tương đương x = x + k (tương tự -=, *=)."
                ],
                "understand": [
                    "Máy tính lưu số thực theo hệ nhị phân nên 0.1 + 0.2 thực tế ra 0.30000000000000004 (không đúng bằng 0.3!). Vì vậy khi so sánh số thực ta thường làm tròn hoặc kiểm tra sai số nhỏ.",
                    "Phép % 10 lấy chữ số hàng đơn vị của số nguyên dương, còn // 10 bỏ chữ số hàng đơn vị!"
                ],
                "commonMistakes": [
                    {"wrong": "2 ^ 3 (tưởng là 2 mũ 3)", "right": "2 ** 3", "reason": "Trong Python lũy thừa là ** (còn ^ là phép XOR nhị phân)."},
                    {"wrong": "0.1 + 0.2 == 0.3", "right": "round(0.1 + 0.2, 2) == 0.3", "reason": "Sai số dấu phẩy động của số thực nhị phân."}
                ],
                "glossary": [
                    {"term": "Floor division (//)", "vietnamese": "Chia lấy nguyên", "note": "Lấy phần thương nguyên làm tròn xuống."},
                    {"term": "Modulo (%)", "vietnamese": "Chia lấy dư", "note": "Lấy phần dư của phép chia."},
                    {"term": "Exponentiation (**)", "vietnamese": "Lũy thừa", "note": "a ** b là a mũ b."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-14-1",
                "title": "Đổi giây sang giờ, phút, giây",
                "description": "Ứng dụng thực tế của // và %.",
                "code": "s = 3665\ngio = s // 3600\ncon_lai = s % 3600\nphut = con_lai // 60\ngiay = con_lai % 60\nprint(gio, phut, giay)",
                "lineExplanations": [
                    {"line": 2, "text": "1 giờ = 3600 giây → chia nguyên lấy số giờ (1)."},
                    {"line": 3, "text": "Số giây còn dư sau khi tách giờ (65)."},
                    {"line": 4, "text": "Chia nguyên cho 60 lấy số phút (1)."},
                    {"line": 5, "text": "Phần dư còn lại chính là số giây (5)."}
                ]
            },
            {
                "id": "ex-14-2",
                "title": "Bí mật của 0.1 + 0.2",
                "description": "Xem tận mắt sai số nhỏ của số thực trong máy tính.",
                "code": "print(0.1 + 0.2)\nprint(0.1 + 0.2 == 0.3)\nprint(round(0.1 + 0.2, 2) == 0.3)",
                "lineExplanations": [
                    {"line": 1, "text": "In ra 0.30000000000000004!"},
                    {"line": 2, "text": "So sánh == trực tiếp trả về False."},
                    {"line": 3, "text": "Làm tròn bằng round(..., 2) trả về True."}
                ]
            }
        ],
        "scene": {
            "type": "variableBoxes",
            "variant": "candy",
            "title": "Chia kẹo vào đĩa — Thương // và Số dư %",
            "description": "Quan sát viên kẹo chia đều vào các đĩa và phần dư nằm ở khay ngoài.",
            "syncedCode": "keo = 17\ndia = 5\nmoi_dia = keo // dia\ncon_du = keo % dia",
            "customInput": {
                "label": "Thử nhập: số_kẹo số_đĩa (ví dụ 23 4):",
                "placeholder": "17 5",
                "defaultValue": "17 5",
                "hint": "Nhập hai số nguyên dương cách nhau bởi dấu cách."
            },
            "params": {"total": 17, "plates": 5}
        },
        "applyExercises": [
            {
                "id": "ad-14-1",
                "type": "predict",
                "prompt": "Kết quả của biểu thức 2 + 3 * 4 ** 2 là bao nhiêu?",
                "code": "print(2 + 3 * 4 ** 2)",
                "acceptedAnswers": ["50"],
                "placeholder": "Nhập kết quả...",
                "hints": ["Tính 4 ** 2 = 16 trước, rồi nhân 3 được 48, cuối cùng cộng 2."],
                "explanation": "4**2 = 16 → 3*16 = 48 → 2 + 48 = 50."
            },
            {
                "id": "ad-14-2",
                "type": "predict",
                "prompt": "Giá trị của 25 % 4 là bao nhiêu?",
                "acceptedAnswers": ["1"],
                "placeholder": "Nhập số dư...",
                "hints": ["25 = 4 * 6 + 1."],
                "explanation": "25 chia 4 được 6 dư 1."
            },
            {
                "id": "ad-14-3",
                "type": "mcq",
                "prompt": "Kết quả của phép chia 8 / 2 trong Python là gì?",
                "options": ["4 (kiểu int)", "4.0 (kiểu float)", "0", "Báo lỗi"],
                "answerIndex": 1,
                "hints": ["Phép / trong Python luôn trả về số thực!"],
                "explanation": "8 / 2 cho 4.0 (float). Nếu muốn số nguyên 4 hãy dùng 8 // 2."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-14-1",
                "level": "luyen-tap",
                "title": "Đổi giây sang giờ, phút, giây",
                "prompt": "Nhập số nguyên không âm s là tổng số giây. In ra 3 số: giờ, phút, giây trên cùng một dòng cách nhau bởi dấu cách.",
                "starterCode": "s = int(input())\n# Tách giờ, phút, giây bằng // và %\n",
                "sampleInput": "3665",
                "tests": [
                    {"input": "3665", "expected": "1 1 5", "description": "3665 giây = 1h 1m 5s"},
                    {"input": "0", "expected": "0 0 0", "description": "Biên: 0 giây"},
                    {"input": "7320", "expected": "2 2 0", "description": "Không dư giây"}
                ],
                "hints": [
                    "1 giờ = 3600 giây, 1 phút = 60 giây.",
                    "gio = s // 3600\nphut = (s % 3600) // 60\ngiay = s % 60\nprint(gio, phut, giay)",
                    "Chia nguyên cho 3600 lấy giờ, lấy dư rồi chia 60 lấy phút, cuối cùng % 60 lấy giây."
                ],
                "solutionCode": "s = int(input())\ngio = s // 3600\nphut = (s % 3600) // 60\ngiay = s % 60\nprint(gio, phut, giay)",
                "solutionExplanation": "Kết hợp // và % để phân tách từng đơn vị thời gian."
            },
            {
                "id": "lt-14-2",
                "level": "luyen-tap",
                "title": "Chia kẹo cho các bạn",
                "prompt": "Nhập số kẹo k và số bạn n (n > 0, mỗi số 1 dòng). In ra 2 số trên cùng dòng: mỗi bạn nhận được bao nhiêu viên và còn dư bao nhiêu viên.",
                "starterCode": "k = int(input())\nn = int(input())\n",
                "sampleInput": "17\n5",
                "tests": [
                    {"input": "17\n5", "expected": "3 2", "description": "17 chia 5 được 3 dư 2"},
                    {"input": "20\n4", "expected": "5 0", "description": "Chia hết, dư 0"},
                    {"input": "3\n7", "expected": "0 3", "description": "Biên: kẹo ít hơn số bạn"}
                ],
                "hints": [
                    "Mỗi bạn được k // n viên, dư k % n viên.",
                    "print(k // n, k % n)",
                    "Dùng trực tiếp // và %."
                ],
                "solutionCode": "k = int(input())\nn = int(input())\nprint(k // n, k % n)",
                "solutionExplanation": "Thương nguyên là k // n, phần dư là k % n."
            },
            {
                "id": "nc-14-1",
                "level": "nang-cao",
                "title": "Tổng các chữ số của số có 3 chữ số",
                "prompt": "Nhập một số nguyên dương n có đúng 3 chữ số (từ 100 đến 999). Tính và in ra tổng 3 chữ số của n.",
                "starterCode": "n = int(input())\n# Tách hàng trăm, hàng chục, hàng đơn vị bằng // và %\n",
                "sampleInput": "475",
                "tests": [
                    {"input": "475", "expected": "16", "description": "4 + 7 + 5 = 16"},
                    {"input": "100", "expected": "1", "description": "Biên nhỏ nhất: 100 → 1"},
                    {"input": "999", "expected": "27", "description": "Biên lớn nhất: 999 → 27"}
                ],
                "hints": [
                    "Hàng trăm = n // 100, hàng đơn vị = n % 10.",
                    "tram = n // 100\nchuc = (n // 10) % 10\ndon_vi = n % 10\nprint(tram + chuc + don_vi)",
                    "n // 10 bỏ chữ số cuối, lấy % 10 lần nữa ra chữ số hàng chục."
                ],
                "solutionCode": "n = int(input())\ntram = n // 100\nchuc = (n // 10) % 10\ndon_vi = n % 10\nprint(tram + chuc + don_vi)",
                "solutionExplanation": "Kỹ thuật tách chữ số bằng // 10 và % 10 dùng rất nhiều trong đề thi Tin học!"
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "3 phép đặc biệt", "content": "// chia nguyên, % chia dư, ** lũy thừa."},
                {"title": "Thứ tự ưu tiên", "content": "() → ** → *, /, //, % → +, -."},
                {"title": "Số thực", "content": "Phép / luôn ra float; 0.1 + 0.2 có sai số nhỏ nên nhớ round()."}
            ],
            "selfCheck": [
                {"question": "19 // 4 bằng mấy?", "options": ["4.75", "4", "3", "5"], "answerIndex": 1, "explanation": "Thương nguyên của 19 chia 4 là 4."},
                {"question": "19 % 4 bằng mấy?", "options": ["4", "3", "1", "0"], "answerIndex": 1, "explanation": "19 = 4 * 4 + 3 nên dư 3."},
                {"question": "3 ** 2 bằng mấy?", "options": ["6", "9", "8", "5"], "answerIndex": 1, "explanation": "3 ** 2 là 3 mũ 2 = 9."},
                {"question": "Nếu x = 5, sau lệnh x += 3 thì x bằng?", "options": ["3", "5", "8", "15"], "answerIndex": 2, "explanation": "x += 3 nghĩa là x = x + 3 = 8."},
                {"question": "Chữ số hàng đơn vị của số dương n là biểu thức nào?", "options": ["n // 10", "n % 10", "n / 10", "n ** 10"], "answerIndex": 1, "explanation": "Chia lấy dư cho 10 luôn cho chữ số tận cùng."}
            ]
        }
    }),

    # ==================== CHƯƠNG 2 ====================
    ("chuong-02/bai-01.json", {
        "id": "2.1",
        "chapterId": "chuong-02",
        "chapterTitle": "Chương 2. Rẽ nhánh",
        "order": 7,
        "kind": "lesson",
        "title": "Bài 2.1. So sánh và logic",
        "subtitle": "Các phép == != < > <= >=, toán tử and, or, not và bảng chân trị",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Để được vào rạp xem phim đặc biệt, bạn cần CÓ VÉ và ĐI ĐÚNG GIỜ. Hôm nay bạn Minh có vé (True) nhưng đến trễ (False).",
            "code": "co_ve = True\ndung_gio = False\nprint(co_ve and dung_gio)\nprint(co_ve or dung_gio)",
            "question": "Hai dòng print in ra lần lượt là gì?",
            "options": ["True và True", "False và True", "True và False", "False và False"],
            "answerIndex": 1,
            "explanation": "and yêu cầu CẢ HAI đều True nên ra False. Còn or chỉ cần ÍT NHẤT MỘT điều kiện True nên ra True!"
        },
        "theory": [
            {
                "heading": "Phép so sánh và toán tử logic",
                "paragraphs": [
                    "Phép so sánh luôn trả về True hoặc False: == (bằng), != (khác), <, >, <=, >=. Python còn cho phép viết so sánh liên tiếp rất tự nhiên như 0 <= diem <= 10.",
                    "Để ghép nhiều điều kiện, ta dùng 3 toán tử logic: and (và — cả hai cùng đúng), or (hoặc — ít nhất một đúng), not (phủ định — đảo ngược đúng thành sai)."
                ],
                "syntax": {
                    "title": "Bảng chân trị & so sánh kép",
                    "code": "diem = 8.5\nprint(0 <= diem <= 10)   # True\nprint(True and False)    # False\nprint(True or False)     # True\nprint(not True)          # False",
                    "caption": "Nhớ phân biệt: = là gán, còn == mới là so sánh bằng!"
                },
                "remember": [
                    "== là so sánh bằng, != là so sánh khác.",
                    "and: chỉ True khi CẢ HAI đều True.",
                    "or: chỉ False khi CẢ HAI đều False.",
                    "not: đảo True ↔ False."
                ],
                "understand": [
                    "Một số n chia hết cho 2 khi n % 2 == 0.",
                    "Năm nhuận: chia hết cho 400 HOẶC (chia hết cho 4 VÀ không chia hết cho 100)."
                ],
                "commonMistakes": [
                    {"wrong": "if a = 5:", "right": "if a == 5:", "reason": "Dùng một dấu = là gán, không phải so sánh!"},
                    {"wrong": "n % 2 == 0 and 3 == 0", "right": "n % 2 == 0 and n % 3 == 0", "reason": "Mỗi vế của and phải là một điều kiện đầy đủ."}
                ],
                "glossary": [
                    {"term": "Comparison", "vietnamese": "Phép so sánh", "note": "So sánh hai giá trị, trả về True/False."},
                    {"term": "Logical operator", "vietnamese": "Toán tử logic", "note": "Gồm and, or, not."},
                    {"term": "Truth table", "vietnamese": "Bảng chân trị", "note": "Bảng liệt kê mọi trường hợp True/False."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-21-1",
                "title": "Kiểm tra điểm hợp lệ",
                "description": "So sánh kép 0 <= diem <= 10 cực gọn của Python.",
                "code": "diem = 8.5\nhop_le = 0 <= diem <= 10\nprint(hop_le)",
                "lineExplanations": [
                    {"line": 1, "text": "Gán điểm 8.5."},
                    {"line": 2, "text": "Kiểm tra đồng thời 0 <= diem và diem <= 10."},
                    {"line": 3, "text": "In ra True."}
                ]
            },
            {
                "id": "ex-21-2",
                "title": "Điều kiện năm nhuận",
                "description": "Kết hợp %, ==, !=, and và or.",
                "code": "nam = 2024\nnhuan = (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0)\nprint(nhuan)",
                "lineExplanations": [
                    {"line": 1, "text": "Xét năm 2024."},
                    {"line": 2, "text": "2024 chia hết cho 4 và không chia hết cho 100 → True."},
                    {"line": 3, "text": "In ra True."}
                ]
            }
        ],
        "scene": {
            "type": "branchTrack",
            "variant": "circuit",
            "title": "Mạch đèn với hai công tắc A và B",
            "description": "Thử đóng/mở công tắc A và B để xem đèn sáng hay tắt với and, or, not.",
            "syncedCode": "A = True\nB = False\nprint(A and B)\nprint(A or B)\nprint(not A)",
            "customInput": {
                "label": "Thử hai công tắc A B (True/False hoặc 1/0):",
                "placeholder": "True False",
                "defaultValue": "True False",
                "hint": "Ví dụ: True True hoặc False False."
            },
            "params": {}
        },
        "applyExercises": [
            {
                "id": "ad-21-1",
                "type": "predict",
                "prompt": "Kết quả của (5 > 3) and (2 == 4) là True hay False?",
                "acceptedAnswers": ["False"],
                "placeholder": "True hoặc False",
                "hints": ["5 > 3 là True, còn 2 == 4 là False. True and False cho gì?"],
                "explanation": "Phép and cần cả hai vế cùng True nên kết quả là False."
            },
            {
                "id": "ad-21-2",
                "type": "predict",
                "prompt": "Kết quả của not (10 < 5) là True hay False?",
                "acceptedAnswers": ["True"],
                "placeholder": "True hoặc False",
                "hints": ["10 < 5 là False, phủ định của False là..."],
                "explanation": "not False bằng True."
            },
            {
                "id": "ad-21-3",
                "type": "mcq",
                "prompt": "Biểu thức nào kiểm tra n là số chẵn?",
                "options": ["n / 2 == 0", "n % 2 == 0", "n // 2 == 0", "n % 2 != 0"],
                "answerIndex": 1,
                "hints": ["Số chẵn chia 2 có số dư bằng 0."],
                "explanation": "n % 2 == 0 đúng khi và chỉ khi n chia hết cho 2."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-21-1",
                "level": "luyen-tap",
                "title": "Số chẵn và chia hết cho 3",
                "prompt": "Nhập một số nguyên n. In ra True nếu n vừa là số chẵn vừa chia hết cho 3, ngược lại in False.",
                "starterCode": "n = int(input())\n# In True hoặc False\n",
                "sampleInput": "12",
                "tests": [
                    {"input": "12", "expected": "True", "description": "12 chia hết cho cả 2 và 3"},
                    {"input": "8", "expected": "False", "description": "Chẵn nhưng không chia hết cho 3"},
                    {"input": "0", "expected": "True", "description": "Biên: 0 chia hết cho cả 2 và 3"},
                    {"input": "9", "expected": "False", "description": "Chia hết cho 3 nhưng lẻ"}
                ],
                "hints": [
                    "Ghép hai điều kiện n % 2 == 0 và n % 3 == 0 bằng and.",
                    "print(n % 2 == 0 and n % 3 == 0)",
                    "Kết quả của biểu thức logic tự động là True hoặc False."
                ],
                "solutionCode": "n = int(input())\nprint(n % 2 == 0 and n % 3 == 0)",
                "solutionExplanation": "Phép and kiểm tra cả hai điều kiện chia hết cùng đúng."
            },
            {
                "id": "lt-21-2",
                "level": "luyen-tap",
                "title": "Kiểm tra tuổi học sinh THCS",
                "prompt": "Nhập tuổi t (số nguyên). In True nếu tuổi nằm trong đoạn từ 11 đến 15 (gồm cả 11 và 15), ngược lại in False.",
                "starterCode": "t = int(input())\n",
                "sampleInput": "12",
                "tests": [
                    {"input": "12", "expected": "True", "description": "Tuổi 12 hợp lệ"},
                    {"input": "11", "expected": "True", "description": "Biên dưới 11"},
                    {"input": "15", "expected": "True", "description": "Biên trên 15"},
                    {"input": "10", "expected": "False", "description": "Ngoài khoảng"}
                ],
                "hints": [
                    "Dùng so sánh kép 11 <= t <= 15.",
                    "print(11 <= t <= 15)",
                    "Python hỗ trợ trực tiếp dạng a <= x <= b."
                ],
                "solutionCode": "t = int(input())\nprint(11 <= t <= 15)",
                "solutionExplanation": "11 <= t <= 15 kiểm tra đồng thời t >= 11 và t <= 15."
            },
            {
                "id": "nc-21-1",
                "level": "nang-cao",
                "title": "Kiểm tra năm nhuận",
                "prompt": "Nhập một năm dương lịch y (số nguyên dương). In True nếu là năm nhuận, ngược lại in False. (Gợi ý: năm 1900 KHÔNG nhuận, năm 2000 nhuận!).",
                "starterCode": "y = int(input())\n# Viết biểu thức kiểm tra năm nhuận\n",
                "sampleInput": "2024",
                "tests": [
                    {"input": "2024", "expected": "True", "description": "Chia hết 4, không chia hết 100"},
                    {"input": "1900", "expected": "False", "description": "Biên thế kỷ: 1900 không nhuận"},
                    {"input": "2000", "expected": "True", "description": "Biên 400 năm: 2000 nhuận"},
                    {"input": "2023", "expected": "False", "description": "Năm thường"}
                ],
                "hints": [
                    "Chia hết cho 400 luôn nhuận; hoặc chia hết cho 4 nhưng không chia hết cho 100.",
                    "print((y % 400 == 0) or (y % 4 == 0 and y % 100 != 0))",
                    "Dùng ngoặc tròn để ghép nhóm điều kiện cho rõ ràng."
                ],
                "solutionCode": "y = int(input())\nprint((y % 400 == 0) or (y % 4 == 0 and y % 100 != 0))",
                "solutionExplanation": "Công thức chuẩn lịch Gregory xử lý chính xác cả năm 1900 và 2000."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "So sánh", "content": "==, !=, <, >, <=, >= luôn trả về True hoặc False."},
                {"title": "Logic", "content": "and (cả hai đúng), or (ít nhất một đúng), not (đảo ngược)."},
                {"title": "So sánh kép", "content": "Viết ngắn gọn 0 <= x <= 10 trong Python."}
            ],
            "selfCheck": [
                {"question": "5 != 5 trả về gì?", "options": ["True", "False", "0", "Lỗi"], "answerIndex": 1, "explanation": "5 bằng 5 nên phép khác != là False."},
                {"question": "False or True trả về gì?", "options": ["True", "False", "None", "Lỗi"], "answerIndex": 0, "explanation": "or chỉ cần 1 vế True."},
                {"question": "Năm 1900 có phải năm nhuận không?", "options": ["Có", "Không", "Tùy năm", "Không xác định"], "answerIndex": 1, "explanation": "1900 chia hết cho 100 nhưng không chia hết cho 400 nên không nhuận."},
                {"question": "Dấu nào dùng để so sánh bằng?", "options": ["=", "==", "===", ":="], "answerIndex": 1, "explanation": "So sánh bằng dùng hai dấu bằng ==."},
                {"question": "not (True and False) bằng gì?", "options": ["True", "False", "Lỗi", "0"], "answerIndex": 0, "explanation": "True and False là False, not False là True."}
            ]
        }
    }),

    ("chuong-02/bai-02.json", {
        "id": "2.2",
        "chapterId": "chuong-02",
        "chapterTitle": "Chương 2. Rẽ nhánh",
        "order": 8,
        "kind": "lesson",
        "title": "Bài 2.2. Câu lệnh if, if–else",
        "subtitle": "Dấu hai chấm :, thụt lề 4 dấu cách và rẽ nhánh hai đường",
        "estimatedMinutes": 20,
        "warmup": {
            "story": "Đoàn tàu chạy tới ngã ba đường ray: nếu điểm >= 5 thì rẽ nhánh 'Đỗ', ngược lại rẽ nhánh 'Cố gắng thêm'.",
            "code": 'diem = 4\nif diem >= 5:\n    print("Đỗ")\nelse:\n    print("Cố gắng thêm")\nprint("Kết thúc")',
            "question": "Chương trình in ra những dòng nào?",
            "options": [
                "Chỉ in: Đỗ",
                "In: Cố gắng thêm và Kết thúc",
                "In cả 3 dòng",
                "Chỉ in: Cố gắng thêm"
            ],
            "answerIndex": 1,
            "explanation": "Vì 4 >= 5 là False, tàu đi vào nhánh else in 'Cố gắng thêm'. Dòng print('Kết thúc') KHÔNG thụt lề nên luôn chạy sau khi xong if–else!"
        },
        "theory": [
            {
                "heading": "Cấu trúc rẽ nhánh if và if–else",
                "paragraphs": [
                    "Câu lệnh if cho phép máy tính tự ra quyết định. Nếu điều kiện đúng (True), các lệnh thụt lề bên dưới if sẽ chạy; nếu sai (False), các lệnh bên dưới else sẽ chạy.",
                    "Trong Python, thụt lề (indentation — chuẩn 4 dấu cách) chính là cách đánh dấu khối lệnh thuộc về if hay else!"
                ],
                "syntax": {
                    "title": "Cú pháp if–else",
                    "code": 'if dieu_kien:\n    # Khối lệnh khi ĐÚNG (thụt vào 4 dấu cách)\nelse:\n    # Khối lệnh khi SAI (thụt vào 4 dấu cách)',
                    "caption": "Đừng quên dấu hai chấm (:) ở cuối dòng if và dòng else!"
                },
                "remember": [
                    "Cuối dòng if và else BẮT BUỘC có dấu hai chấm (:).",
                    "Các lệnh trong nhánh phải thụt vào đúng 4 dấu cách.",
                    "Trong if–else, CHỈ DUY NHẤT MỘT nhánh được thực hiện."
                ],
                "understand": [
                    "Lệnh nào không thụt lề ở phía sau sẽ luôn chạy bất kể điều kiện đúng hay sai."
                ],
                "commonMistakes": [
                    {"wrong": "if x > 0\n    print(x)", "right": "if x > 0:\n    print(x)", "reason": "Thiếu dấu hai chấm : gây SyntaxError."},
                    {"wrong": "if x > 0:\nprint(x)", "right": "if x > 0:\n    print(x)", "reason": "Không thụt lề gây IndentationError."}
                ],
                "glossary": [
                    {"term": "Branching", "vietnamese": "Rẽ nhánh", "note": "Chọn một hướng thực hiện dựa trên điều kiện."},
                    {"term": "Indentation", "vietnamese": "Thụt lề", "note": "Khoảng trắng đầu dòng (4 dấu cách) xác định khối lệnh."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-22-1",
                "title": "Kiểm tra đỗ hay trượt",
                "description": "Rẽ nhánh theo điểm thi.",
                "code": 'diem = float(input())\nif diem >= 5:\n    print("Do")\nelse:\n    print("Chua dat")',
                "defaultInput": "7.5",
                "lineExplanations": [
                    {"line": 1, "text": "Đọc điểm từ người dùng."},
                    {"line": 2, "text": "Kiểm tra điều kiện diem >= 5."},
                    {"line": 3, "text": "Chạy khi điều kiện True."},
                    {"line": 5, "text": "Chạy khi điều kiện False."}
                ]
            },
            {
                "id": "ex-22-2",
                "title": "Kiểm tra chẵn hay lẻ",
                "description": "Dùng phép chia dư % 2 trong điều kiện if.",
                "code": 'n = int(input())\nif n % 2 == 0:\n    print("Chan")\nelse:\n    print("Le")',
                "defaultInput": "9",
                "lineExplanations": [
                    {"line": 2, "text": "Nếu chia 2 dư 0 thì là số chẵn."},
                    {"line": 5, "text": "Ngược lại là số lẻ."}
                ]
            }
        ],
        "scene": {
            "type": "branchTrack",
            "variant": "train",
            "title": "Tàu rẽ đường ray theo điều kiện if–else",
            "description": "Thay đổi điểm số để xem đoàn tàu rẽ sang nhánh trái (if) hay nhánh phải (else).",
            "syncedCode": 'diem = 7\nif diem >= 5:\n    print("Đỗ!")\nelse:\n    print("Cần cố gắng thêm!")',
            "customInput": {
                "label": "Thử nhập điểm (0 đến 10):",
                "placeholder": "7",
                "defaultValue": "7",
                "hint": "Thử nhập 3.5 rồi thử nhập 8 để xem tàu đổi đường ray!"
            },
            "params": {"score": 7}
        },
        "applyExercises": [
            {
                "id": "ad-22-1",
                "type": "fill",
                "prompt": 'Điền điều kiện để kiểm tra x là số dương:\nif ______:\n    print("So duong")',
                "acceptedAnswers": ["x > 0", "x>0"],
                "placeholder": "Điền điều kiện...",
                "hints": ["Số dương là số lớn hơn 0."],
                "explanation": "Điều kiện số dương là x > 0."
            },
            {
                "id": "ad-22-2",
                "type": "mcq",
                "prompt": "Đoạn code dưới đây bị lỗi gì?\nif a > b\n    print(a)",
                "options": ["NameError", "SyntaxError (thiếu dấu :)", "ZeroDivisionError", "Không có lỗi"],
                "answerIndex": 1,
                "hints": ["Nhìn vào cuối dòng if a > b."],
                "explanation": "Cuối dòng if bắt buộc có dấu hai chấm :."
            },
            {
                "id": "ad-22-3",
                "type": "predict",
                "prompt": "Nếu n = 10, đoạn code sau in ra số nào?",
                "code": "n = 10\nif n > 5:\n    n = n + 2\nelse:\n    n = n - 2\nprint(n)",
                "acceptedAnswers": ["12"],
                "placeholder": "Nhập số...",
                "hints": ["10 > 5 là True nên chỉ chạy nhánh if."],
                "explanation": "Nhánh if cộng 2 thành 12, bỏ qua nhánh else."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-22-1",
                "level": "luyen-tap",
                "title": "Tìm số lớn hơn trong hai số",
                "prompt": "Nhập 2 số nguyên a và b (mỗi số 1 dòng). In ra số lớn hơn (không dùng hàm max).",
                "starterCode": "a = int(input())\nb = int(input())\n# Dùng if-else để in số lớn hơn\n",
                "sampleInput": "15\n9",
                "tests": [
                    {"input": "15\n9", "expected": "15", "description": "a lớn hơn b"},
                    {"input": "4\n12", "expected": "12", "description": "b lớn hơn a"},
                    {"input": "-5\n-5", "expected": "-5", "description": "Biên: hai số bằng nhau"}
                ],
                "hints": [
                    "Nếu a >= b thì in a, ngược lại in b.",
                    "if a >= b:\n    print(a)\nelse:\n    print(b)",
                    "Dùng >= xử lý luôn trường hợp hai số bằng nhau."
                ],
                "solutionCode": "a = int(input())\nb = int(input())\nif a >= b:\n    print(a)\nelse:\n    print(b)",
                "solutionExplanation": "Kiểm tra a >= b rồi rẽ nhánh in giá trị lớn hơn."
            },
            {
                "id": "lt-22-2",
                "level": "luyen-tap",
                "title": "Trị tuyệt đối của một số",
                "prompt": "Nhập một số nguyên x. In ra giá trị tuyệt đối của x (không dùng hàm abs).",
                "starterCode": "x = int(input())\n# Nếu x < 0 thì đổi dấu -x\n",
                "sampleInput": "-7",
                "tests": [
                    {"input": "-7", "expected": "7", "description": "Số âm"},
                    {"input": "12", "expected": "12", "description": "Số dương"},
                    {"input": "0", "expected": "0", "description": "Biên: số 0"}
                ],
                "hints": [
                    "Nếu x < 0 thì in -x, ngược lại in x.",
                    "if x < 0:\n    print(-x)\nelse:\n    print(x)",
                    "Đổi dấu số âm bằng -x."
                ],
                "solutionCode": "x = int(input())\nif x < 0:\n    print(-x)\nelse:\n    print(x)",
                "solutionExplanation": "Giá trị tuyệt đối của số âm là số đối của nó."
            },
            {
                "id": "nc-22-1",
                "level": "nang-cao",
                "title": "Tìm số lớn nhất trong ba số (không dùng max)",
                "prompt": "Nhập 3 số nguyên a, b, c (mỗi số 1 dòng). In ra số lớn nhất mà KHÔNG dùng hàm max().",
                "starterCode": "a = int(input())\nb = int(input())\nc = int(input())\n",
                "sampleInput": "8\n25\n14",
                "tests": [
                    {"input": "8\n25\n14", "expected": "25", "description": "Số giữa lớn nhất"},
                    {"input": "-10\n-3\n-20", "expected": "-3", "description": "Cả 3 số âm"},
                    {"input": "5\n5\n5", "expected": "5", "description": "Biên: cả 3 bằng nhau"}
                ],
                "hints": [
                    "Đặt kq = a; nếu b > kq thì kq = b; nếu c > kq thì kq = c.",
                    "kq = a\nif b > kq:\n    kq = b\nif c > kq:\n    kq = c\nprint(kq)",
                    "Cách dùng biến kq rất gọn và mở rộng được cho 4, 5 số!"
                ],
                "solutionCode": "a = int(input())\nb = int(input())\nc = int(input())\nkq = a\nif b > kq:\n    kq = b\nif c > kq:\n    kq = c\nprint(kq)",
                "solutionExplanation": "Hai lệnh if độc lập cập nhật dần giá trị lớn nhất."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Cú pháp", "content": "Luôn có dấu : sau if và else; thụt lề 4 dấu cách."},
                {"title": "Hai nhánh", "content": "Chỉ một trong hai nhánh if hoặc else được thực thi."},
                {"title": "Lệnh ngoài khối", "content": "Lệnh thẳng hàng với if sẽ luôn chạy sau khi rẽ nhánh xong."}
            ],
            "selfCheck": [
                {"question": "Chuẩn thụt lề trong Python là mấy dấu cách?", "options": ["1", "2", "4", "8"], "answerIndex": 2, "explanation": "Chuẩn PEP 8 khuyến nghị 4 dấu cách."},
                {"question": "Một câu lệnh if có bắt buộc phải có else không?", "options": ["Bắt buộc", "Không bắt buộc", "Phải có ít nhất 2 else", "Chỉ khi dùng số nguyên"], "answerIndex": 1, "explanation": "Ta có thể dùng if đứng một mình nếu không cần xử lý trường hợp sai."},
                {"question": "Trong if–else, có thể chạy cả hai nhánh cùng lúc không?", "options": ["Có", "Không bao giờ", "Chỉ khi điều kiện là 0", "Tùy phiên bản"], "answerIndex": 1, "explanation": "Điều kiện chỉ có thể True hoặc False nên chỉ 1 nhánh chạy."},
                {"question": "Quên thụt lề sau if gây lỗi nào?", "options": ["IndentationError", "NameError", "TypeError", "ValueError"], "answerIndex": 0, "explanation": "IndentationError là lỗi thụt lề."},
                {"question": "Để kiểm tra a khác 0 ta viết điều kiện nào?", "options": ["a <> 0", "a != 0", "a =! 0", "not a = 0"], "answerIndex": 1, "explanation": "Phép khác trong Python là !=."}
            ]
        }
    }),

    ("chuong-02/bai-03.json", {
        "id": "2.3",
        "chapterId": "chuong-02",
        "chapterTitle": "Chương 2. Rẽ nhánh",
        "order": 9,
        "kind": "lesson",
        "title": "Bài 2.3. if–elif–else và lồng nhau",
        "subtitle": "Rẽ nhiều nhánh theo thứ tự từ trên xuống và câu lệnh if lồng nhau",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn Tùng viết đoạn code xếp loại học lực như sau rồi nhập diem = 9.0:",
            "code": 'diem = 9.0\nif diem >= 5:\n    print("Trung bình")\nelif diem >= 8:\n    print("Giỏi")',
            "question": "Chương trình sẽ in ra chữ gì?",
            "options": ["Giỏi", "Trung bình", "In cả hai chữ", "Không in gì"],
            "answerIndex": 1,
            "explanation": "Ôi không! Vì Python xét từ TRÊN xuống, gặp điều kiện đầu tiên 9.0 >= 5 ĐÚNG nên in ngay 'Trung bình' và DỪNG xét các nhánh dưới! Phải đặt ngưỡng cao (>= 8) lên trên cùng!"
        },
        "theory": [
            {
                "heading": "Chuỗi if–elif–else và tầm quan trọng của thứ tự",
                "paragraphs": [
                    "Khi có từ 3 trường hợp trở lên, ta dùng if – elif – else (elif viết tắt của else if — 'ngược lại nếu').",
                    "Python kiểm tra từng điều kiện từ trên xuống. Ngay khi gặp điều kiện ĐÚNG đầu tiên, nó chạy nhánh đó rồi BỎ QUA toàn bộ các elif và else còn lại.",
                    "Ta cũng có thể đặt một câu lệnh if bên trong một câu lệnh if khác (gọi là rẽ nhánh lồng nhau — nested if) để kiểm tra thêm điều kiện phụ."
                ],
                "syntax": {
                    "title": "Xếp loại theo thứ tự từ cao xuống thấp",
                    "code": 'if diem >= 8:\n    print("Giỏi")\nelif diem >= 6.5:\n    print("Khá")\nelif diem >= 5:\n    print("Trung bình")\nelse:\n    print("Chưa đạt")',
                    "caption": "Thứ tự điều kiện quyết định kết quả!"
                },
                "remember": [
                    "elif nghĩa là 'ngược lại nếu'. Có thể có nhiều elif.",
                    "Gặp điều kiện đúng đầu tiên là chạy rồi thoát cả chuỗi if–elif–else.",
                    "Với thang điểm/bậc giá, luôn sắp điều kiện chặt nhất (hoặc cao nhất) lên trước."
                ],
                "understand": [
                    "Khác biệt giữa dùng nhiều if rời nhau và if–elif–else: nhiều if rời nhau sẽ kiểm tra TẤT CẢ, còn if–elif–else chỉ chọn TỐI ĐA MỘT nhánh."
                ],
                "commonMistakes": [
                    {"wrong": "Đặt diem >= 5 trước diem >= 8", "right": "Đặt diem >= 8 trước diem >= 5", "reason": "Nhánh rộng hơn đặt trên sẽ 'nuốt' luôn nhánh hẹp ở dưới."},
                    {"wrong": "else if diem >= 6.5:", "right": "elif diem >= 6.5:", "reason": "Python dùng từ khóa elif, không viết tách else if."}
                ],
                "glossary": [
                    {"term": "elif", "vietnamese": "Ngược lại nếu", "note": "Viết gọn của else if."},
                    {"term": "Nested if", "vietnamese": "if lồng nhau", "note": "Một lệnh if nằm trong nhánh của lệnh if khác."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-23-1",
                "title": "Xếp loại học lực",
                "description": "Minh họa thang điểm giả định 4 mức.",
                "code": 'diem = float(input())\nif diem >= 8:\n    print("Gioi")\nelif diem >= 6.5:\n    print("Kha")\nelif diem >= 5:\n    print("Trung binh")\nelse:\n    print("Chua dat")',
                "defaultInput": "7.2",
                "lineExplanations": [
                    {"line": 2, "text": "Kiểm tra Giỏi trước (>= 8)."},
                    {"line": 4, "text": "Chỉ tới đây khi điểm < 8, nên >= 6.5 nghĩa là từ 6.5 đến dưới 8."},
                    {"line": 6, "text": "Điểm từ 5 đến dưới 6.5."},
                    {"line": 8, "text": "Các trường hợp còn lại (< 5)."}
                ]
            },
            {
                "id": "ex-23-2",
                "title": "Phân loại tam giác (if lồng nhau)",
                "description": "Kiểm tra có lập thành tam giác trước, rồi mới phân loại đều/cân/thường.",
                "code": 'a, b, c = 5, 5, 8\nif a + b > c and a + c > b and b + c > a:\n    if a == b == c:\n        print("Tam giac deu")\n    elif a == b or b == c or a == c:\n        print("Tam giac can")\n    else:\n        print("Tam giac thuong")\nelse:\n    print("Khong phai tam giac")',
                "lineExplanations": [
                    {"line": 2, "text": "Điều kiện bất đẳng thức tam giác ở vòng ngoài."},
                    {"line": 3, "text": "Tam giác đều phải xét TRƯỚC tam giác cân!"},
                    {"line": 5, "text": "Hai cạnh bằng nhau là tam giác cân."}
                ]
            }
        ],
        "scene": {
            "type": "branchTrack",
            "variant": "chute",
            "title": "Máng phân loại bóng nhiều tầng",
            "description": "Quả bóng điểm lăn qua từng cửa điều kiện từ trên xuống; khớp cửa nào rơi ngay vào ngăn đó!",
            "syncedCode": 'diem = 7.5\nif diem >= 8:\n    print("Giỏi")\nelif diem >= 6.5:\n    print("Khá")\nelif diem >= 5:\n    print("Trung bình")\nelse:\n    print("Chưa đạt")',
            "customInput": {
                "label": "Thử thả quả bóng điểm khác (0–10):",
                "placeholder": "7.5",
                "defaultValue": "7.5",
                "hint": "Thử nhập 9, 7.5, 5.5 hoặc 4 để xem bóng rơi vào ngăn nào."
            },
            "params": {"score": 7.5}
        },
        "applyExercises": [
            {
                "id": "ad-23-1",
                "type": "mcq",
                "prompt": "Khi phân loại tam giác (đều, cân, thường), nên đặt điều kiện nào lên ĐẦU TIÊN?",
                "options": ["Tam giác thường", "Tam giác cân", "Tam giác đều", "Thứ tự nào cũng được"],
                "answerIndex": 2,
                "hints": ["Tam giác đều cũng có 2 cạnh bằng nhau nên nếu đặt 'cân' lên trước thì sao?"],
                "explanation": "Tam giác đều là trường hợp đặc biệt của tam giác cân nên phải kiểm tra 'đều' trước!"
            },
            {
                "id": "ad-23-2",
                "type": "predict",
                "prompt": "Nếu x = 0, đoạn code sau in ra gì?",
                "code": 'x = 0\nif x > 0:\n    print("Duong")\nelif x < 0:\n    print("Am")\nelse:\n    print("Khong")',
                "acceptedAnswers": ["Khong"],
                "placeholder": "Nhập kết quả...",
                "hints": ["0 > 0 sai, 0 < 0 sai → chạy nhánh else."],
                "explanation": "Cả if và elif đều sai nên chạy else, in Khong."
            },
            {
                "id": "ad-23-3",
                "type": "fill",
                "prompt": "Từ khóa viết gọn của 'else if' trong Python là gì?",
                "acceptedAnswers": ["elif"],
                "placeholder": "4 chữ cái...",
                "hints": ["Ghép 2 chữ đầu của else và 2 chữ của if."],
                "explanation": "Python dùng từ khóa elif."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-23-1",
                "level": "luyen-tap",
                "title": "Tính tiền điện bậc thang (bảng giá giả định)",
                "prompt": "Nhập số kWh điện nguyên dương k. Bảng giá giả định:\n- 50 kWh đầu: 1500 đ/kWh\n- Từ kWh thứ 51 đến 100: 2000 đ/kWh\n- Trên 100 kWh: 2500 đ/kWh\nIn ra tổng số tiền (số nguyên).",
                "starterCode": "k = int(input())\n# Tính theo từng bậc thang\n",
                "sampleInput": "120",
                "tests": [
                    {"input": "30", "expected": "45000", "description": "Bậc 1: 30 * 1500"},
                    {"input": "80", "expected": "135000", "description": "Bậc 2: 50*1500 + 30*2000"},
                    {"input": "120", "expected": "225000", "description": "Bậc 3: 50*1500 + 50*2000 + 20*2500"},
                    {"input": "50", "expected": "75000", "description": "Biên đúng 50 kWh"}
                ],
                "hints": [
                    "Chú ý: bậc thang nghĩa là 50 kWh đầu vẫn tính giá 1500, chỉ phần vượt mới tính giá cao hơn!",
                    "if k <= 50:\n    tien = k * 1500\nelif k <= 100:\n    tien = 50 * 1500 + (k - 50) * 2000\nelse:\n    tien = 50 * 1500 + 50 * 2000 + (k - 100) * 2500",
                    "Tách tiền từng bậc rồi cộng dồn giúp tránh nhầm lẫn."
                ],
                "solutionCode": "k = int(input())\nif k <= 50:\n    tien = k * 1500\nelif k <= 100:\n    tien = 50 * 1500 + (k - 50) * 2000\nelse:\n    tien = 50 * 1500 + 50 * 2000 + (k - 100) * 2500\nprint(tien)",
                "solutionExplanation": "Mỗi bậc chỉ áp dụng cho phần kWh rơi vào bậc đó."
            },
            {
                "id": "lt-23-2",
                "level": "luyen-tap",
                "title": "Xếp loại học lực",
                "prompt": "Nhập điểm số thực d (0 đến 10). In:\n- Gioi nếu d >= 8\n- Kha nếu 6.5 <= d < 8\n- Trung binh nếu 5 <= d < 6.5\n- Chua dat nếu d < 5",
                "starterCode": "d = float(input())\n",
                "sampleInput": "8.0",
                "tests": [
                    {"input": "8.0", "expected": "Gioi", "description": "Biên 8.0 → Gioi"},
                    {"input": "6.5", "expected": "Kha", "description": "Biên 6.5 → Kha"},
                    {"input": "5.0", "expected": "Trung binh", "description": "Biên 5.0 → Trung binh"},
                    {"input": "4.9", "expected": "Chua dat", "description": "Dưới 5 → Chua dat"}
                ],
                "hints": [
                    "Xét từ mức cao nhất (>= 8) xuống thấp dần.",
                    'if d >= 8:\n    print("Gioi")\nelif d >= 6.5:\n    print("Kha")\nelif d >= 5:\n    print("Trung binh")\nelse:\n    print("Chua dat")',
                    "Đặt đúng thứ tự giúp điều kiện elif rất gọn."
                ],
                "solutionCode": 'd = float(input())\nif d >= 8:\n    print("Gioi")\nelif d >= 6.5:\n    print("Kha")\nelif d >= 5:\n    print("Trung binh")\nelse:\n    print("Chua dat")',
                "solutionExplanation": "Kiểm tra lần lượt các ngưỡng từ cao xuống thấp."
            },
            {
                "id": "nc-23-1",
                "level": "nang-cao",
                "title": "Phân loại tam giác",
                "prompt": "Nhập 3 số nguyên dương a, b, c (mỗi số 1 dòng). In ra:\n- Khong phai tam giac (nếu không lập thành tam giác)\n- Deu (nếu 3 cạnh bằng nhau)\n- Can (nếu có đúng 2 cạnh bằng nhau)\n- Thuong (nếu 3 cạnh đôi một khác nhau)",
                "starterCode": "a = int(input())\nb = int(input())\nc = int(input())\n",
                "sampleInput": "5\n5\n8",
                "tests": [
                    {"input": "5\n5\n5", "expected": "Deu", "description": "Tam giác đều"},
                    {"input": "5\n5\n8", "expected": "Can", "description": "Tam giác cân"},
                    {"input": "3\n4\n5", "expected": "Thuong", "description": "Tam giác thường"},
                    {"input": "1\n2\n3", "expected": "Khong phai tam giac", "description": "Biên: 1+2 == 3 không tạo tam giác"}
                ],
                "hints": [
                    "Trước tiên kiểm tra bất đẳng thức tam giác: a + b > c and a + c > b and b + c > a.",
                    "Trong nhánh đúng, xét a == b == c (Deu) trước, rồi a == b or b == c or a == c (Can), cuối cùng là Thuong.",
                    "Dùng if lồng nhau để tách rõ điều kiện tồn tại tam giác và điều kiện phân loại."
                ],
                "solutionCode": 'a = int(input())\nb = int(input())\nc = int(input())\nif a + b > c and a + c > b and b + c > a:\n    if a == b == c:\n        print("Deu")\n    elif a == b or b == c or a == c:\n        print("Can")\n    else:\n        print("Thuong")\nelse:\n    print("Khong phai tam giac")',
                "solutionExplanation": "Kiểm tra điều kiện tam giác trước, sau đó kiểm tra Deu trước Can."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "if–elif–else", "content": "Xét từ trên xuống, gặp điều kiện đúng đầu tiên thì dừng."},
                {"title": "Thứ tự điều kiện", "content": "Luôn đặt trường hợp chặt/cao nhất lên trên."},
                {"title": "if lồng nhau", "content": "Mỗi tầng lồng nhau thụt thêm 4 dấu cách."}
            ],
            "selfCheck": [
                {"question": "Một chuỗi if–elif–else có thể có bao nhiêu nhánh elif?", "options": ["Tối đa 1", "Tối đa 2", "Bao nhiêu cũng được", "Không được có"], "answerIndex": 2, "explanation": "Có thể có 0, 1 hoặc nhiều nhánh elif."},
                {"question": "Khi 2 nhánh elif đều có điều kiện đúng, nhánh nào chạy?", "options": ["Nhánh ở trên cùng", "Nhánh ở dưới cùng", "Cả hai", "Báo lỗi"], "answerIndex": 0, "explanation": "Chỉ nhánh đúng ĐẦU TIÊN từ trên xuống được chạy."},
                {"question": "Ba cạnh 2, 3, 6 có tạo thành tam giác không?", "options": ["Có, tam giác thường", "Không vì 2 + 3 < 6", "Có, tam giác cân", "Không xác định"], "answerIndex": 1, "explanation": "Tổng hai cạnh bất kỳ phải lớn hơn cạnh còn lại."},
                {"question": "Nhánh else nằm ở vị trí nào?", "options": ["Đầu tiên", "Giữa các elif", "Cuối cùng", "Đâu cũng được"], "answerIndex": 2, "explanation": "else luôn đứng cuối cùng để đón các trường hợp còn lại."},
                {"question": "Nếu thay elif bằng if riêng biệt thì điều gì đổi?", "options": ["Không đổi gì", "Nhiều nhánh có thể cùng chạy", "Báo lỗi cú pháp", "Chạy nhanh hơn"], "answerIndex": 1, "explanation": "Các lệnh if độc lập đều được kiểm tra hết."}
            ]
        }
    }),

    # ==================== CHƯƠNG 3 (BÀI MẪU 3.1 CHUẨN THEO MỤC 4) ====================
    ("chuong-03/bai-01.json", {
        "id": "3.1",
        "chapterId": "chuong-03",
        "chapterTitle": "Chương 3. Vòng lặp",
        "order": 10,
        "kind": "lesson",
        "title": "Bài 3.1. Vòng lặp for và range",
        "subtitle": "Lặp với số lượt biết trước, range(a, b, k) không gồm b và bước âm",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Thay vì chép lại lệnh print(\"Hi\") nhiều lần, ta dùng vòng lặp for:",
            "code": 'for i in range(3):\n    print("Hi")',
            "question": 'Đoạn code trên in chữ "Hi" mấy lần?',
            "options": ["2 lần", "3 lần", "4 lần", "Lặp mãi không dừng"],
            "answerIndex": 1,
            "explanation": "range(3) tạo ra 3 giá trị: 0, 1, 2. Với mỗi giá trị đó, biến i nhận một lượt và in 'Hi', nên in đúng 3 lần!"
        },
        "theory": [
            {
                "heading": "Vòng lặp for và hàm range()",
                "paragraphs": [
                    "for lặp lại khối lệnh thụt lề bên trong, mỗi lượt biến đếm i nhận một giá trị mới từ range().",
                    "Hàm range có 3 dạng: range(b) đi từ 0 đến b − 1; range(a, b) đi từ a đến b − 1; range(a, b, k) đi từ a đến trước b với bước nhảy k (k có thể âm để đếm lùi!)."
                ],
                "syntax": {
                    "title": "Cú pháp for và 3 dạng của range",
                    "code": "for i in range(1, 6):       # 1, 2, 3, 4, 5 (KHÔNG lấy 6)\n    print(i)\n\nfor i in range(10, 0, -2):  # 10, 8, 6, 4, 2 (bước âm)\n    print(i)",
                    "caption": "Luôn nhớ: range(a, b) lấy a nhưng KHÔNG lấy b!"
                },
                "remember": [
                    "range(a, b) lấy a, KHÔNG lấy b (muốn lấy đến n phải viết range(a, n + 1)).",
                    "range(3) cho dãy 0, 1, 2 (bắt đầu từ 0).",
                    "Bước nhảy k có thể âm để đếm ngược, ví dụ range(5, 0, -1) → 5, 4, 3, 2, 1."
                ],
                "understand": [
                    "Biến đếm i không bắt buộc phải tên là i, nhưng i (viết tắt của index) là thói quen phổ biến của lập trình viên.",
                    "Nếu muốn chỉ lặp 5 lần mà không cần dùng giá trị i, ta vẫn viết for i in range(5):."
                ],
                "commonMistakes": [
                    {"wrong": "for i in range(1, n): # muốn in đến n", "right": "for i in range(1, n + 1):", "reason": "range(1, n) dừng ở n - 1, bị thiếu số n!"},
                    {"wrong": "range(10, 0, 2)", "right": "range(10, 0, -2)", "reason": "Đếm lùi từ 10 về 0 phải dùng bước nhảy âm (-2)."}
                ],
                "glossary": [
                    {"term": "Loop", "vietnamese": "Vòng lặp", "note": "Cấu trúc lặp đi lặp lại một khối lệnh."},
                    {"term": "range", "vietnamese": "Dãy số nguyên", "note": "Sinh dãy số đều nhau theo (start, stop, step)."},
                    {"term": "Step", "vietnamese": "Bước nhảy", "note": "Khoảng cách giữa hai giá trị liên tiếp."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-31-1",
                "title": "Tính tổng 1 + 2 + 3 + 4",
                "description": "Bài mẫu chuẩn: cộng dồn từng giá trị i từ range(1, 5).",
                "code": "tong = 0\nfor i in range(1, 5):\n    tong += i\nprint(tong)",
                "lineExplanations": [
                    {"line": 1, "text": "Khởi tạo tổng ban đầu bằng 0."},
                    {"line": 2, "text": "i lần lượt nhận các giá trị 1, 2, 3, 4 (không lấy 5)."},
                    {"line": 3, "text": "Cộng dần: 0→1→3→6→10."},
                    {"line": 4, "text": "In ra kết quả 10."}
                ]
            },
            {
                "id": "ex-31-2",
                "title": "Đếm lùi với bước âm",
                "description": "In các số chẵn giảm dần từ 10 xuống 2.",
                "code": "for i in range(10, 0, -2):\n    print(i)",
                "lineExplanations": [
                    {"line": 1, "text": "Bắt đầu tại 10, mỗi bước giảm 2, dừng trước 0."},
                    {"line": 2, "text": "In lần lượt: 10, 8, 6, 4, 2."}
                ]
            }
        ],
        "scene": {
            "type": "numberLine",
            "variant": "jump",
            "title": "Nhân vật nhảy trên trục số",
            "description": "Quan sát nhân vật nhảy từng bước theo range(a, b, k) và dừng lại ngay trước điểm b!",
            "syncedCode": "for i in range(1, 6):\n    print(i)",
            "customInput": {
                "label": "Thử đổi range(start, stop, step) — nhập 2 hoặc 3 số:",
                "placeholder": "1 6 1 (hoặc 10 0 -2)",
                "defaultValue": "1 6 1",
                "hint": "Ví dụ: 2 10 2 để nhảy bước 2, hoặc 10 0 -2 để nhảy lùi!"
            },
            "params": {"start": 1, "stop": 6, "step": 1}
        },
        "applyExercises": [
            {
                "id": "ad-31-1",
                "type": "fill",
                "prompt": "Điền vào chỗ trống để in dãy 2, 4, 6, 8:\nfor i in range(2, ___, 2):\n    print(i)",
                "acceptedAnswers": ["9", "10"],
                "placeholder": "Nhập một số nguyên...",
                "hints": [
                    "Nhớ rằng range(a, b, 2) KHÔNG lấy giá trị b.",
                    "Ta muốn lấy 8 nhưng không lấy 10, nên b có thể là 9 hoặc 10!"
                ],
                "explanation": "Cả 9 và 10 đều đúng! range(2, 9, 2) và range(2, 10, 2) đều sinh ra 2, 4, 6, 8."
            },
            {
                "id": "ad-31-2",
                "type": "predict",
                "prompt": "Dãy số của range(10, 0, -2) là gì? (Viết cách nhau bởi dấu phẩy, ví dụ: 5, 4, 3)",
                "code": "for i in range(10, 0, -2):\n    print(i)",
                "acceptedAnswers": ["10, 8, 6, 4, 2", "10,8,6,4,2", "10 8 6 4 2"],
                "placeholder": "10, ...",
                "hints": ["Bắt đầu từ 10, mỗi lần trừ 2, và KHÔNG lấy số 0!"],
                "explanation": "range(10, 0, -2) cho ra: 10, 8, 6, 4, 2."
            },
            {
                "id": "ad-31-3",
                "type": "mcq",
                "prompt": "Muốn in các số từ 1 đến n (gồm cả n), dòng for nào đúng?",
                "options": [
                    "for i in range(1, n):",
                    "for i in range(1, n + 1):",
                    "for i in range(0, n):",
                    "for i in range(n, 1):"
                ],
                "answerIndex": 1,
                "hints": ["Cận trên trong range không được lấy, nên cần cộng thêm 1."],
                "explanation": "range(1, n + 1) chạy từ 1 đến đúng n."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-31-1",
                "level": "luyen-tap",
                "title": "Tổng các số chẵn từ 1 đến n",
                "prompt": "Nhập số nguyên dương n. Tính và in tổng tất cả các số chẵn từ 1 đến n.",
                "starterCode": "n = int(input())\ntong = 0\n# Dùng vòng for với bước nhảy 2 (hoặc kiểm tra i % 2 == 0)\n\nprint(tong)\n",
                "sampleInput": "6",
                "tests": [
                    {"input": "6", "expected": "12", "description": "n = 6 → 2 + 4 + 6 = 12"},
                    {"input": "1", "expected": "0", "description": "Biên: n = 1 không có số chẵn nào → 0"},
                    {"input": "10", "expected": "30", "description": "n = 10 → 2+4+6+8+10 = 30"}
                ],
                "hints": [
                    "Ý tưởng: bắt đầu từ 2, nhảy từng bước 2 đến n (nhớ cận trên là n + 1), cộng dồn vào tong.",
                    "tong = 0\nfor i in range(2, n + 1, 2):\n    tong += i\nprint(tong)",
                    "Khi n = 1 thì range(2, 2, 2) rỗng nên tong giữ nguyên là 0 — hoàn toàn đúng!"
                ],
                "solutionCode": "n = int(input())\ntong = 0\nfor i in range(2, n + 1, 2):\n    tong += i\nprint(tong)",
                "solutionExplanation": "range(2, n + 1, 2) đi qua đúng tất cả các số chẵn từ 2 đến n."
            },
            {
                "id": "lt-31-2",
                "level": "luyen-tap",
                "title": "In bảng cửu chương n",
                "prompt": "Nhập số nguyên n (1 <= n <= 9). In bảng cửu chương của n từ 1 đến 10 theo mẫu:\nn x 1 = ...",
                "starterCode": "n = int(input())\n# Lặp i từ 1 đến 10 và in từng dòng\n",
                "sampleInput": "3",
                "tests": [
                    {"input": "2", "expected": "2 x 1 = 2\n2 x 2 = 4\n2 x 3 = 6\n2 x 4 = 8\n2 x 5 = 10\n2 x 6 = 12\n2 x 7 = 14\n2 x 8 = 16\n2 x 9 = 18\n2 x 10 = 20", "description": "Bảng cửu chương 2"},
                    {"input": "5", "expected": "5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25\n5 x 6 = 30\n5 x 7 = 35\n5 x 8 = 40\n5 x 9 = 45\n5 x 10 = 50", "description": "Bảng cửu chương 5"},
                    {"input": "1", "expected": "1 x 1 = 1\n1 x 2 = 2\n1 x 3 = 3\n1 x 4 = 4\n1 x 5 = 5\n1 x 6 = 6\n1 x 7 = 7\n1 x 8 = 8\n1 x 9 = 9\n1 x 10 = 10", "description": "Biên: bảng cửu chương 1"}
                ],
                "hints": [
                    "Cho i chạy trong range(1, 11) và dùng f-string để in.",
                    'for i in range(1, 11):\n    print(f"{n} x {i} = {n * i}")',
                    "range(1, 11) cho đủ 10 dòng từ 1 đến 10."
                ],
                "solutionCode": 'n = int(input())\nfor i in range(1, 11):\n    print(f"{n} x {i} = {n * i}")',
                "solutionExplanation": "Dùng vòng lặp kết hợp f-string in gọn cả bảng cửu chương."
            },
            {
                "id": "nc-31-1",
                "level": "nang-cao",
                "title": "Tổng các số chia hết cho 3 hoặc 5",
                "prompt": "Nhập số nguyên dương n. Tính và in tổng các số từ 1 đến n chia hết cho 3 hoặc chia hết cho 5. (Chú ý: số như 15 chỉ cộng MỘT lần!).",
                "starterCode": "n = int(input())\ntong = 0\n# Duyệt i từ 1 đến n, nếu chia hết cho 3 hoặc 5 thì cộng vào tong\n\nprint(tong)\n",
                "sampleInput": "10",
                "tests": [
                    {"input": "10", "expected": "33", "description": "n = 10 → 3+5+6+9+10 = 33"},
                    {"input": "15", "expected": "60", "description": "n = 15 (15 chỉ tính 1 lần) → 60"},
                    {"input": "2", "expected": "0", "description": "Biên: n = 2 → 0"}
                ],
                "hints": [
                    "Duyệt i từ 1 đến n, kiểm tra điều kiện i % 3 == 0 or i % 5 == 0.",
                    "tong = 0\nfor i in range(1, n + 1):\n    if i % 3 == 0 or i % 5 == 0:\n        tong += i\nprint(tong)",
                    "Dùng toán tử or đảm bảo bội chung như 15 chỉ được cộng đúng một lần!"
                ],
                "solutionCode": "n = int(input())\ntong = 0\nfor i in range(1, n + 1):\n    if i % 3 == 0 or i % 5 == 0:\n        tong += i\nprint(tong)",
                "solutionExplanation": "Kiểm tra điều kiện or trong vòng for cho kết quả chính xác và không trùng lặp."
            },
            {
                "id": "nc-31-2",
                "level": "nang-cao",
                "title": "Tổng xen kẽ 1 − 2 + 3 − 4 + ... ± n",
                "prompt": "Nhập số nguyên dương n. Tính tổng S = 1 - 2 + 3 - 4 + ... (số lẻ cộng vào, số chẵn trừ đi) đến n.",
                "starterCode": "n = int(input())\ntong = 0\n",
                "sampleInput": "4",
                "tests": [
                    {"input": "4", "expected": "-2", "description": "1 - 2 + 3 - 4 = -2"},
                    {"input": "5", "expected": "3", "description": "1 - 2 + 3 - 4 + 5 = 3"},
                    {"input": "1", "expected": "1", "description": "Biên: n = 1 → 1"}
                ],
                "hints": [
                    "Trong vòng for i từ 1 đến n: nếu i lẻ (i % 2 == 1) thì cộng i, nếu i chẵn thì trừ i.",
                    "for i in range(1, n + 1):\n    if i % 2 == 1:\n        tong += i\n    else:\n        tong -= i",
                    "Kết hợp vòng for và if–else để đổi dấu theo tính chẵn lẻ."
                ],
                "solutionCode": "n = int(input())\ntong = 0\nfor i in range(1, n + 1):\n    if i % 2 == 1:\n        tong += i\n    else:\n        tong -= i\nprint(tong)",
                "solutionExplanation": "Mỗi lượt kiểm tra i chẵn hay lẻ để cộng hoặc trừ vào tổng."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "range(a, b)", "content": "Lấy từ a đến b - 1, KHÔNG lấy b.", "code": "range(1, n + 1)"},
                {"title": "Bước nhảy k", "content": "range(a, b, k) hỗ trợ bước dương và bước âm.", "code": "range(10, 0, -2)"},
                {"title": "Cộng dồn", "content": "Khởi tạo tong = 0 trước vòng for."}
            ],
            "selfCheck": [
                {"question": "range(4) sinh ra các số nào?", "options": ["1, 2, 3, 4", "0, 1, 2, 3", "0, 1, 2, 3, 4", "1, 2, 3"], "answerIndex": 1, "explanation": "range(4) bắt đầu từ 0 và dừng trước 4."},
                {"question": "for i in range(5): lặp mấy lần?", "options": ["4", "5", "6", "1"], "answerIndex": 1, "explanation": "0, 1, 2, 3, 4 là đúng 5 lượt."},
                {"question": "range(1, 10, 3) sinh ra dãy nào?", "options": ["1, 4, 7", "1, 4, 7, 10", "3, 6, 9", "1, 3, 5, 7, 9"], "answerIndex": 0, "explanation": "1 → 4 → 7 (số tiếp theo là 10 không lấy)."},
                {"question": "Để đếm ngược 5, 4, 3, 2, 1 ta viết gì?", "options": ["range(5, 1, -1)", "range(5, 0, -1)", "range(5, 0, 1)", "range(1, 5, -1)"], "answerIndex": 1, "explanation": "Cận dừng phải là 0 để lấy được số 1."},
                {"question": "range(5, 2) (không có bước âm) sinh ra gì?", "options": ["5, 4, 3", "Dãy rỗng (không lặp lần nào)", "Lỗi cú pháp", "2, 3, 4"], "answerIndex": 1, "explanation": "Bước mặc định là +1 nên từ 5 không thể tiến tới 2, vòng lặp chạy 0 lượt."}
            ]
        }
    }),

    ("chuong-03/bai-02.json", {
        "id": "3.2",
        "chapterId": "chuong-03",
        "chapterTitle": "Chương 3. Vòng lặp",
        "order": 11,
        "kind": "lesson",
        "title": "Bài 3.2. Biến tích lũy và biến đếm",
        "subtitle": "Khởi tạo tổng từ 0, tích từ 1, tính giai thừa, đếm ước và số nguyên tố",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn Quân muốn tính tích 1 × 2 × 3 × 4 nên viết:",
            "code": "tich = 0\nfor i in range(1, 5):\n    tich *= i\nprint(tich)",
            "question": "Kết quả in ra là bao nhiêu?",
            "options": ["24", "10", "0", "4"],
            "answerIndex": 2,
            "explanation": "Ối! Vì Quân khởi tạo tich = 0, mà 0 nhân với số nào cũng bằng 0! Với phép nhân (tích), ta PHẢI khởi tạo từ 1!"
        },
        "theory": [
            {
                "heading": "Khởi tạo biến tích lũy và biến đếm",
                "paragraphs": [
                    "Biến tích lũy (accumulator) gom dần kết quả qua mỗi lượt lặp: tính TỔNG hoặc ĐẾM thì khởi tạo bằng 0; tính TÍCH (như giai thừa n!) phải khởi tạo bằng 1.",
                    "Luôn đặt lệnh khởi tạo TRƯỚC vòng lặp. Nếu đặt bên trong vòng lặp, biến sẽ bị đặt lại mỗi lượt!"
                ],
                "syntax": {
                    "title": "Mẫu tính tổng, tích và đếm ước",
                    "code": "n = 5\ntong = 0\ntich = 1\ndem_uoc = 0\nfor i in range(1, n + 1):\n    tong += i\n    tich *= i\n    if n % i == 0:\n        dem_uoc += 1",
                    "caption": "Tổng & Đếm bắt đầu từ 0; Tích bắt đầu từ 1."
                },
                "remember": [
                    "Tổng (sum) và Đếm (count) khởi tạo = 0.",
                    "Tích (product) khởi tạo = 1.",
                    "Số nguyên tố là số nguyên lớn hơn 1 có ĐÚNG 2 ước (1 và chính nó).",
                    "Số hoàn hảo là số dương bằng tổng các ước nhỏ hơn nó (ví dụ 6 = 1 + 2 + 3)."
                ],
                "understand": [
                    "Số 1 KHÔNG phải số nguyên tố vì nó chỉ có 1 ước duy nhất."
                ],
                "commonMistakes": [
                    {"wrong": "for i in range(1, 5):\n    tong = 0\n    tong += i", "right": "tong = 0\nfor i in range(1, 5):\n    tong += i", "reason": "Đặt tong = 0 bên trong vòng lặp sẽ xóa sạch kết quả sau mỗi lượt!"}
                ],
                "glossary": [
                    {"term": "Accumulator", "vietnamese": "Biến tích lũy", "note": "Biến cộng dồn hoặc nhân dồn giá trị qua các vòng lặp."},
                    {"term": "Counter", "vietnamese": "Biến đếm", "note": "Biến tăng thêm 1 mỗi khi thỏa điều kiện."},
                    {"term": "Factorial (n!)", "vietnamese": "Giai thừa", "note": "Tích 1 × 2 × ... × n (quy ước 0! = 1)."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-32-1",
                "title": "Tính giai thừa n!",
                "description": "Khởi tạo tich = 1 nên kể cả n = 0 cũng cho đúng 0! = 1.",
                "code": "n = 5\ntich = 1\nfor i in range(1, n + 1):\n    tich *= i\nprint(tich)",
                "lineExplanations": [
                    {"line": 2, "text": "Khởi tạo tich = 1 (phần tử trung hòa phép nhân)."},
                    {"line": 4, "text": "Nhân dần: 1 → 2 → 6 → 24 → 120."}
                ]
            },
            {
                "id": "ex-32-2",
                "title": "Đếm số ước dương của n",
                "description": "Duyệt i từ 1 đến n, nếu n % i == 0 thì tăng dem lên 1.",
                "code": "n = 12\ndem = 0\nfor i in range(1, n + 1):\n    if n % i == 0:\n        dem += 1\nprint(dem)",
                "lineExplanations": [
                    {"line": 2, "text": "Khởi tạo biến đếm dem = 0."},
                    {"line": 4, "text": "Kiểm tra i có phải ước của 12 không."},
                    {"line": 6, "text": "12 có 6 ước: 1, 2, 3, 4, 6, 12."}
                ]
            }
        ],
        "scene": {
            "type": "numberLine",
            "variant": "marbles",
            "title": "Ống đựng bi đầy dần theo vòng lặp",
            "description": "Mỗi lượt i, thả thêm i viên bi vào ống để thấy biến tong tích lũy dần.",
            "syncedCode": "tong = 0\nfor i in range(1, 6):\n    tong += i\nprint(tong)",
            "customInput": {
                "label": "Thử nhập n (1 đến 10):",
                "placeholder": "5",
                "defaultValue": "5",
                "hint": "Xem ống bi đầy lên khi tính 1 + 2 + ... + n."
            },
            "params": {"n": 5}
        },
        "applyExercises": [
            {
                "id": "ad-32-1",
                "type": "fill",
                "prompt": "Điền giá trị khởi tạo để tính tích các số từ 1 đến n:\ntich = ___\nfor i in range(1, n + 1):\n    tich *= i",
                "acceptedAnswers": ["1"],
                "placeholder": "0 hay 1?",
                "hints": ["Số nào nhân với x vẫn bằng x?"],
                "explanation": "Phép nhân luôn khởi tạo từ 1."
            },
            {
                "id": "ad-32-2",
                "type": "mcq",
                "prompt": "Trong các số sau, số nào KHÔNG phải số nguyên tố?",
                "options": ["2", "3", "1", "7"],
                "answerIndex": 2,
                "hints": ["Số nguyên tố phải lớn hơn 1 và có đúng 2 ước dương."],
                "explanation": "Số 1 chỉ có 1 ước nên không phải số nguyên tố."
            },
            {
                "id": "ad-32-3",
                "type": "predict",
                "prompt": "Số 6 có mấy ước dương?",
                "acceptedAnswers": ["4"],
                "placeholder": "Nhập số lượng ước...",
                "hints": ["Liệt kê các số chia hết cho 6: 1, 2, ..."],
                "explanation": "Các ước dương của 6 là 1, 2, 3, 6 → có 4 ước."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-32-1",
                "level": "luyen-tap",
                "title": "Tính giai thừa n!",
                "prompt": "Nhập số nguyên không âm n (0 <= n <= 12). Tính và in n! (biết 0! = 1).",
                "starterCode": "n = int(input())\n",
                "sampleInput": "5",
                "tests": [
                    {"input": "5", "expected": "120", "description": "5! = 120"},
                    {"input": "0", "expected": "1", "description": "Biên: 0! = 1"},
                    {"input": "1", "expected": "1", "description": "Biên: 1! = 1"},
                    {"input": "7", "expected": "5040", "description": "7! = 5040"}
                ],
                "hints": [
                    "Khởi tạo gt = 1, nhân dồn i từ 1 đến n.",
                    "gt = 1\nfor i in range(1, n + 1):\n    gt *= i\nprint(gt)",
                    "Với n = 0, vòng lặp không chạy nên gt giữ đúng giá trị 1."
                ],
                "solutionCode": "n = int(input())\ngt = 1\nfor i in range(1, n + 1):\n    gt *= i\nprint(gt)",
                "solutionExplanation": "Khởi tạo gt = 1 rồi nhân lần lượt từ 1 đến n."
            },
            {
                "id": "lt-32-2",
                "level": "luyen-tap",
                "title": "Đếm số ước dương của n",
                "prompt": "Nhập số nguyên dương n. Đếm và in ra số lượng ước dương của n.",
                "starterCode": "n = int(input())\n",
                "sampleInput": "12",
                "tests": [
                    {"input": "12", "expected": "6", "description": "12 có 6 ước"},
                    {"input": "1", "expected": "1", "description": "Biên: 1 chỉ có 1 ước"},
                    {"input": "13", "expected": "2", "description": "Số nguyên tố có đúng 2 ước"}
                ],
                "hints": [
                    "Duyệt i từ 1 đến n, mỗi khi n % i == 0 thì tăng biến dem.",
                    "dem = 0\nfor i in range(1, n + 1):\n    if n % i == 0:\n        dem += 1\nprint(dem)",
                    "Biến dem luôn khởi tạo từ 0."
                ],
                "solutionCode": "n = int(input())\ndem = 0\nfor i in range(1, n + 1):\n    if n % i == 0:\n        dem += 1\nprint(dem)",
                "solutionExplanation": "Duyệt mọi i từ 1 đến n và đếm những i mà n chia hết."
            },
            {
                "id": "nc-32-1",
                "level": "nang-cao",
                "title": "Kiểm tra số nguyên tố",
                "prompt": "Nhập số nguyên n. In CO nếu n là số nguyên tố, ngược lại in KHONG.",
                "starterCode": "n = int(input())\n",
                "sampleInput": "17",
                "tests": [
                    {"input": "17", "expected": "CO", "description": "17 là số nguyên tố"},
                    {"input": "1", "expected": "KHONG", "description": "Biên: 1 không phải nguyên tố"},
                    {"input": "2", "expected": "CO", "description": "Biên: 2 là số nguyên tố chẵn duy nhất"},
                    {"input": "9", "expected": "KHONG", "description": "9 = 3*3 là hợp số"}
                ],
                "hints": [
                    "Cách đơn giản: đếm số ước của n; n là nguyên tố khi n >= 2 và số ước đúng bằng 2.",
                    'dem = 0\nfor i in range(1, n + 1):\n    if n % i == 0:\n        dem += 1\nif dem == 2:\n    print("CO")\nelse:\n    print("KHONG")',
                    "Với n <= 1 thì dem < 2 nên tự động in KHONG!"
                ],
                "solutionCode": 'n = int(input())\ndem = 0\nfor i in range(1, n + 1):\n    if n % i == 0:\n        dem += 1\nif dem == 2:\n    print("CO")\nelse:\n    print("KHONG")',
                "solutionExplanation": "Số nguyên tố có đúng 2 ước dương (với n <= 1 vòng lặp đếm được 0 hoặc 1)."
            },
            {
                "id": "nc-32-2",
                "level": "nang-cao",
                "title": "Kiểm tra số hoàn hảo",
                "prompt": "Số nguyên dương n gọi là số hoàn hảo nếu tổng các ước dương nhỏ hơn n đúng bằng n (ví dụ 6 = 1 + 2 + 3). Nhập n, in CO nếu là số hoàn hảo, ngược lại in KHONG.",
                "starterCode": "n = int(input())\n",
                "sampleInput": "28",
                "tests": [
                    {"input": "6", "expected": "CO", "description": "6 = 1 + 2 + 3"},
                    {"input": "28", "expected": "CO", "description": "28 = 1+2+4+7+14"},
                    {"input": "1", "expected": "KHONG", "description": "Biên: 1 có tổng ước nhỏ hơn là 0"},
                    {"input": "12", "expected": "KHONG", "description": "12 có tổng ước thực sự 16 != 12"}
                ],
                "hints": [
                    "Tính tổng các ước i trong range(1, n) (không gồm chính n).",
                    'tong = 0\nfor i in range(1, n):\n    if n % i == 0:\n        tong += i\nprint("CO" if n > 0 and tong == n else "KHONG")',
                    "So sánh tong == n để kết luận."
                ],
                "solutionCode": 'n = int(input())\ntong = 0\nfor i in range(1, n):\n    if n % i == 0:\n        tong += i\nif n > 0 and tong == n:\n    print("CO")\nelse:\n    print("KHONG")',
                "solutionExplanation": "Cộng dồn mọi ước thực sự nhỏ hơn n rồi so sánh với n."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "Tổng & Đếm", "content": "Luôn khởi tạo = 0 trước vòng lặp."},
                {"title": "Tích", "content": "Luôn khởi tạo = 1 trước vòng lặp."},
                {"title": "Ước số", "content": "i là ước của n khi n % i == 0."}
            ],
            "selfCheck": [
                {"question": "Tính tổng cần khởi tạo biến tong bằng mấy?", "options": ["0", "1", "-1", "n"], "answerIndex": 0, "explanation": "Cộng 0 không làm đổi tổng."},
                {"question": "Tính tích cần khởi tạo biến tich bằng mấy?", "options": ["0", "1", "2", "10"], "answerIndex": 1, "explanation": "Nhân 1 không làm đổi tích."},
                {"question": "0! bằng bao nhiêu?", "options": ["0", "1", "Không xác định", "-1"], "answerIndex": 1, "explanation": "Theo quy ước toán học, 0! = 1."},
                {"question": "Số hoàn hảo nhỏ nhất là số nào?", "options": ["1", "4", "6", "10"], "answerIndex": 2, "explanation": "6 = 1 + 2 + 3."},
                {"question": "Vì sao không đặt dem = 0 bên trong vòng lặp?", "options": ["Báo lỗi cú pháp", "Mỗi lượt biến dem bị reset về 0", "Chạy chậm hơn", "Không có lý do"], "answerIndex": 1, "explanation": "Đặt trong vòng lặp sẽ xóa mất kết quả đếm của các lượt trước."}
            ]
        }
    }),

    ("chuong-03/bai-03.json", {
        "id": "3.3",
        "chapterId": "chuong-03",
        "chapterTitle": "Chương 3. Vòng lặp",
        "order": 12,
        "kind": "lesson",
        "title": "Bài 3.3. Vòng lặp while",
        "subtitle": "Lặp khi điều kiện còn đúng, tránh lặp vô hạn và thuật toán Euclid",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Bạn Hải viết chương trình đếm ngược phóng tên lửa:",
            "code": "dem = 3\nwhile dem > 0:\n    print(dem)",
            "question": "Điều gì sẽ xảy ra khi Hải bấm Chạy?",
            "options": [
                "In 3, 2, 1 rồi dừng",
                "In số 3 mãi mãi không dừng (lặp vô hạn!)",
                "Chỉ in số 3 một lần",
                "Không in gì cả"
            ],
            "answerIndex": 1,
            "explanation": "Hải quên giảm dem -= 1 bên trong vòng lặp! Vì dem mãi bằng 3 (> 0), điều kiện luôn đúng nên bị lặp vô hạn (infinite loop)!"
        },
        "theory": [
            {
                "heading": "Khi nào dùng while?",
                "paragraphs": [
                    "Khi chưa biết trước chính xác số lượt lặp mà chỉ biết điều kiện để tiếp tục (ví dụ: lặp đến khi hết chữ số, lặp đến khi đoán đúng số, hoặc tìm ƯCLN), ta dùng vòng lặp while.",
                    "Nguyên tắc vàng của while: bên trong thân vòng lặp PHẢI có lệnh làm thay đổi biến điều kiện để đến một lúc nào đó điều kiện trở thành False!"
                ],
                "syntax": {
                    "title": "Vòng lặp while đếm ngược an toàn",
                    "code": 'dem = 3\nwhile dem > 0:\n    print(dem)\n    dem -= 1       # Rất quan trọng: làm dem tiến về 0!\nprint("Phóng!")',
                    "caption": "Sách có chế độ bảo vệ: nếu em lỡ viết lặp vô hạn, trình chạy sẽ tự dừng sau vài giây!"
                },
                "remember": [
                    "while lặp chừng nào điều kiện còn True.",
                    "Phải thay đổi biến điều kiện bên trong vòng lặp để tránh lặp vô hạn.",
                    "Đếm chữ số của n > 0: lặp while n > 0: n //= 10; dem += 1."
                ],
                "understand": [
                    "Thuật toán Euclid tìm ƯCLN(a, b) cực nhanh: chừng nào b != 0 thì thay a, b = b, a % b; khi b == 0 thì a chính là ƯCLN!"
                ],
                "commonMistakes": [
                    {"wrong": "Quên cập nhật biến trong while", "right": "Luôn có lệnh như dem -= 1 hoặc n //= 10", "reason": "Không cập nhật sẽ tạo vòng lặp vô hạn."},
                    {"wrong": "while n > 0 với n = 0 (đếm chữ số ra 0)", "right": "Xử lý riêng n == 0 có 1 chữ số!", "reason": "Số 0 có 1 chữ số chứ không phải 0 chữ số."}
                ],
                "glossary": [
                    {"term": "while loop", "vietnamese": "Vòng lặp while", "note": "Lặp dựa trên điều kiện đúng/sai."},
                    {"term": "Infinite loop", "vietnamese": "Vòng lặp vô hạn", "note": "Vòng lặp có điều kiện không bao giờ thành False."},
                    {"term": "Euclidean algorithm", "vietnamese": "Thuật toán Euclid", "note": "Cách tìm ước chung lớn nhất bằng phép chia dư."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-33-1",
                "title": "Đếm số chữ số của số nguyên không âm",
                "description": "Chia nguyên cho 10 ở mỗi lượt để bỏ dần từng chữ số.",
                "code": "n = int(input())\nif n == 0:\n    dem = 1\nelse:\n    dem = 0\n    while n > 0:\n        dem += 1\n        n //= 10\nprint(dem)",
                "defaultInput": "2026",
                "lineExplanations": [
                    {"line": 2, "text": "Trường hợp biên: số 0 có 1 chữ số."},
                    {"line": 6, "text": "Chừng nào n > 0 thì còn chữ số để đếm."},
                    {"line": 8, "text": "n //= 10 bỏ chữ số hàng đơn vị để n nhỏ dần về 0."}
                ]
            },
            {
                "id": "ex-33-2",
                "title": "Ước chung lớn nhất bằng thuật toán Euclid",
                "description": "Tìm ƯCLN(48, 18) chỉ trong 3 lượt lặp!",
                "code": "a, b = 48, 18\nwhile b != 0:\n    a, b = b, a % b\nprint(a)",
                "lineExplanations": [
                    {"line": 2, "text": "Lặp khi b khác 0."},
                    {"line": 3, "text": "(48,18) → (18,12) → (12,6) → (6,0)."},
                    {"line": 4, "text": "In ra ƯCLN là 6."}
                ]
            }
        ],
        "scene": {
            "type": "numberLine",
            "variant": "wheel",
            "title": "Bánh xe quay đến khi đèn đỏ",
            "description": "Đèn xanh (dem > 0) bánh xe tiếp tục quay; khi dem == 0 đèn đỏ bật và vòng while dừng lại.",
            "syncedCode": 'dem = 4\nwhile dem > 0:\n    print(dem)\n    dem -= 1\nprint("Phóng!")',
            "customInput": {
                "label": "Thử nhập số bắt đầu đếm ngược (1–8):",
                "placeholder": "4",
                "defaultValue": "4",
                "hint": "Quan sát đèn xanh chuyển sang đỏ khi dem về 0."
            },
            "params": {"start": 4}
        },
        "applyExercises": [
            {
                "id": "ad-33-1",
                "type": "mcq",
                "prompt": "Vòng lặp nào sau đây bị LẶP VÔ HẠN?",
                "options": [
                    "i = 1\nwhile i <= 5:\n    i += 1",
                    "i = 5\nwhile i > 0:\n    i += 1",
                    "i = 0\nwhile i > 0:\n    i -= 1",
                    "i = 10\nwhile i > 0:\n    i //= 2"
                ],
                "answerIndex": 1,
                "hints": ["i bắt đầu bằng 5 mà cứ tăng thêm 1 thì có bao giờ nhỏ hơn hoặc bằng 0 không?"],
                "explanation": "i tăng 5 → 6 → 7... luôn > 0 nên vòng lặp không bao giờ dừng!"
            },
            {
                "id": "ad-33-2",
                "type": "predict",
                "prompt": "Đoạn code dưới đây in ra số nào?",
                "code": "n = 1234\ndem = 0\nwhile n > 0:\n    dem += 1\n    n //= 10\nprint(dem)",
                "acceptedAnswers": ["4"],
                "placeholder": "Nhập kết quả...",
                "hints": ["1234 → 123 → 12 → 1 → 0."],
                "explanation": "1234 có 4 chữ số nên lặp 4 lần và in 4."
            },
            {
                "id": "ad-33-3",
                "type": "predict",
                "prompt": "ƯCLN của 36 và 24 là bao nhiêu?",
                "acceptedAnswers": ["12"],
                "placeholder": "Nhập ƯCLN...",
                "hints": ["(36, 24) → (24, 12) → (12, 0)."],
                "explanation": "ƯCLN(36, 24) = 12."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-33-1",
                "level": "luyen-tap",
                "title": "Đếm số chữ số của n",
                "prompt": "Nhập số nguyên không âm n. In ra số lượng chữ số của n (chú ý n = 0 có 1 chữ số!).",
                "starterCode": "n = int(input())\n",
                "sampleInput": "5029",
                "tests": [
                    {"input": "5029", "expected": "4", "description": "4 chữ số"},
                    {"input": "0", "expected": "1", "description": "Biên: số 0 có 1 chữ số"},
                    {"input": "7", "expected": "1", "description": "1 chữ số"},
                    {"input": "100000", "expected": "6", "description": "6 chữ số"}
                ],
                "hints": [
                    "Xử lý riêng n == 0 thì in 1; nếu n > 0 thì lặp while n > 0: chia 10 và tăng dem.",
                    "if n == 0:\n    print(1)\nelse:\n    dem = 0\n    while n > 0:\n        dem += 1\n        n //= 10\n    print(dem)",
                    "Chia nguyên cho 10 sau mỗi lượt rút gọn 1 chữ số."
                ],
                "solutionCode": "n = int(input())\nif n == 0:\n    print(1)\nelse:\n    dem = 0\n    while n > 0:\n        dem += 1\n        n //= 10\n    print(dem)",
                "solutionExplanation": "Kiểm tra biên n == 0 rồi dùng vòng while chia 10."
            },
            {
                "id": "lt-33-2",
                "level": "luyen-tap",
                "title": "Trò chơi đoán số bí mật",
                "prompt": "Dòng 1 là số bí mật s. Các dòng tiếp theo là các lần đoán của người chơi cho đến khi đoán đúng s. Với mỗi lần đoán: nếu nhỏ hơn s in 'Lon hon', lớn hơn s in 'Nho hon', bằng s in 'Dung roi!' rồi dừng.",
                "starterCode": "s = int(input())\n# Lặp while đọc số đoán cho đến khi đúng\n",
                "sampleInput": "10\n5\n15\n10",
                "tests": [
                    {"input": "10\n5\n15\n10", "expected": "Lon hon\nNho hon\nDung roi!", "description": "Đoán thấp, cao rồi đúng"},
                    {"input": "7\n7", "expected": "Dung roi!", "description": "Biên: đoán đúng ngay lần đầu"},
                    {"input": "20\n1\n2\n20", "expected": "Lon hon\nLon hon\nDung roi!", "description": "Nhiều lần đoán thấp"}
                ],
                "hints": [
                    "Đọc số đoán d = int(input()), chừng nào d != s thì in gợi ý và đọc tiếp d.",
                    'd = int(input())\nwhile d != s:\n    if d < s:\n        print("Lon hon")\n    else:\n        print("Nho hon")\n    d = int(input())\nprint("Dung roi!")',
                    "Đọc d mới ở cuối vòng lặp để tránh lặp vô hạn."
                ],
                "solutionCode": 's = int(input())\nd = int(input())\nwhile d != s:\n    if d < s:\n        print("Lon hon")\n    else:\n        print("Nho hon")\n    d = int(input())\nprint("Dung roi!")',
                "solutionExplanation": "Vòng while tiếp tục đến khi d == s rồi in Dung roi!."
            },
            {
                "id": "nc-33-1",
                "level": "nang-cao",
                "title": "Tìm ƯCLN bằng thuật toán Euclid",
                "prompt": "Nhập 2 số nguyên dương a và b (mỗi số 1 dòng). Dùng vòng while và thuật toán Euclid để in ra ước chung lớn nhất của a và b.",
                "starterCode": "a = int(input())\nb = int(input())\n# Thuật toán Euclid\n",
                "sampleInput": "48\n18",
                "tests": [
                    {"input": "48\n18", "expected": "6", "description": "ƯCLN(48, 18) = 6"},
                    {"input": "17\n13", "expected": "1", "description": "Biên: hai số nguyên tố cùng nhau"},
                    {"input": "100\n25", "expected": "25", "description": "Một số chia hết cho số kia"}
                ],
                "hints": [
                    "Chừng nào b != 0, thay a, b = b, a % b.",
                    "while b != 0:\n    a, b = b, a % b\nprint(a)",
                    "Thuật toán Euclid chạy cực nhanh ngay cả khi a, b tới hàng tỷ!"
                ],
                "solutionCode": "a = int(input())\nb = int(input())\nwhile b != 0:\n    a, b = b, a % b\nprint(a)",
                "solutionExplanation": "Dựa trên tính chất ƯCLN(a, b) = ƯCLN(b, a % b)."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "while", "content": "Lặp khi điều kiện còn True — hợp khi chưa biết trước số lượt."},
                {"title": "Tránh lặp vô hạn", "content": "Luôn cập nhật biến điều kiện trong vòng lặp."},
                {"title": "Euclid", "content": "while b != 0: a, b = b, a % b tìm ƯCLN cực nhanh."}
            ],
            "selfCheck": [
                {"question": "Nếu điều kiện while sai ngay từ đầu, thân vòng lặp chạy mấy lần?", "options": ["0 lần", "1 lần", "Vô hạn", "Báo lỗi"], "answerIndex": 0, "explanation": "while kiểm tra điều kiện trước khi chạy."},
                {"question": "Nguyên nhân phổ biến nhất gây lặp vô hạn là gì?", "options": ["Dùng số âm", "Quên thay đổi biến điều kiện trong vòng while", "Thiếu lệnh print", "Dùng biến quá dài"], "answerIndex": 1, "explanation": "Biến điều kiện không đổi khiến điều kiện mãi đúng."},
                {"question": "n //= 10 có tác dụng gì với số nguyên dương n?", "options": ["Nhân n lên 10", "Bỏ chữ số hàng đơn vị của n", "Lấy chữ số hàng đơn vị", "Đảo ngược n"], "answerIndex": 1, "explanation": "Chia nguyên cho 10 bỏ chữ số cuối cùng."},
                {"question": "ƯCLN(15, 25) bằng mấy?", "options": ["1", "5", "15", "75"], "answerIndex": 1, "explanation": "5 là ước chung lớn nhất của 15 và 25."},
                {"question": "Khi nào nên ưu tiên for thay vì while?", "options": ["Khi đã biết trước số lượt hoặc dãy giá trị cần duyệt", "Khi muốn lặp vô hạn", "Khi dùng số thực", "Không bao giờ"], "answerIndex": 0, "explanation": "for gọn và an toàn hơn khi biết trước số lần lặp."}
            ]
        }
    }),

    ("chuong-03/bai-04.json", {
        "id": "3.4",
        "chapterId": "chuong-03",
        "chapterTitle": "Chương 3. Vòng lặp",
        "order": 13,
        "kind": "lesson",
        "title": "Bài 3.4. break, continue và vòng lặp lồng",
        "subtitle": "Thoát sớm bằng break, bỏ lượt bằng continue và hai vòng for lồng nhau",
        "estimatedMinutes": 25,
        "warmup": {
            "story": "Quan sát đoạn code có lệnh break và continue sau:",
            "code": "for i in range(1, 6):\n    if i == 3:\n        break\n    print(i)",
            "question": "Đoạn code trên in ra những số nào?",
            "options": ["1, 2, 3, 4, 5", "1, 2", "1, 2, 4, 5", "Chỉ số 3"],
            "answerIndex": 1,
            "explanation": "Khi i == 3, lệnh break thoát NGAY ra khỏi vòng lặp nên chỉ in 1 và 2! (Nếu thay break bằng continue thì sẽ bỏ qua 3 và in 1, 2, 4, 5)."
        },
        "theory": [
            {
                "heading": "break, continue và vòng lặp lồng nhau",
                "paragraphs": [
                    "break dừng hẳn vòng lặp gần nhất chứa nó và nhảy ra ngoài. continue chỉ bỏ qua phần còn lại của lượt hiện tại để sang ngay lượt tiếp theo.",
                    "Vòng lặp lồng nhau (nested loop) giống chiếc đồng hồ: mỗi khi vòng ngoài (kim giờ) nhích 1 bước, vòng trong (kim phút) sẽ chạy HẾT toàn bộ số lượt của nó!"
                ],
                "syntax": {
                    "title": "Vẽ hình chữ nhật dấu * bằng 2 vòng lặp lồng",
                    "code": 'for hang in range(3):          # Vòng ngoài: 3 hàng\n    for cot in range(4):       # Vòng trong: 4 cột\n        print("*", end=" ")\n    print()                    # Xuống dòng sau mỗi hàng',
                    "caption": "Tổng số dấu * được in là 3 × 4 = 12."
                },
                "remember": [
                    "break thoát ngay khỏi vòng lặp gần nhất.",
                    "continue nhảy ngay sang lượt lặp kế tiếp.",
                    "Vòng trong chạy hết toàn bộ cho mỗi 1 lượt của vòng ngoài."
                ],
                "understand": [
                    "Nếu có 2 vòng for lồng nhau, break trong vòng trong CHỈ thoát vòng trong, vòng ngoài vẫn chạy tiếp."
                ],
                "commonMistakes": [
                    {"wrong": "Quên print() xuống dòng sau vòng for trong", "right": "Đặt print() thẳng hàng với vòng for trong", "reason": "Quên print() sẽ làm tất cả dấu * nằm trên 1 dòng dài!"}
                ],
                "glossary": [
                    {"term": "break", "vietnamese": "Thoát vòng lặp", "note": "Dừng ngay vòng lặp gần nhất."},
                    {"term": "continue", "vietnamese": "Tiếp tục lượt sau", "note": "Bỏ qua phần dưới của lượt hiện tại."},
                    {"term": "Nested loop", "vietnamese": "Vòng lặp lồng nhau", "note": "Vòng lặp nằm bên trong một vòng lặp khác."}
                ]
            }
        ],
        "examples": [
            {
                "id": "ex-34-1",
                "title": "So sánh break và continue",
                "description": "Dùng continue để bỏ qua số 3 nhưng vẫn in 4 và 5.",
                "code": "for i in range(1, 6):\n    if i == 3:\n        continue\n    print(i)",
                "lineExplanations": [
                    {"line": 2, "text": "Khi i == 3..."},
                    {"line": 3, "text": "...bỏ qua lệnh print(i) và sang ngay i = 4."},
                    {"line": 4, "text": "In ra: 1, 2, 4, 5."}
                ]
            },
            {
                "id": "ex-34-2",
                "title": "Vẽ tam giác sao vuông góc",
                "description": "Hàng thứ i in đúng i dấu *.",
                "code": 'n = 4\nfor i in range(1, n + 1):\n    for j in range(i):\n        print("*", end="")\n    print()',
                "lineExplanations": [
                    {"line": 2, "text": "Vòng ngoài chọn số hàng i từ 1 đến 4."},
                    {"line": 3, "text": "Vòng trong in đúng i dấu * trên hàng đó."},
                    {"line": 5, "text": "Xuống dòng chuẩn bị cho hàng tiếp theo."}
                ]
            }
        ],
        "scene": {
            "type": "numberLine",
            "variant": "clock",
            "title": "Đồng hồ kim giờ & kim phút (vòng lặp lồng)",
            "description": "Mỗi bước của vòng ngoài (kim giờ), vòng trong (kim phút) quét đủ một hàng sao!",
            "syncedCode": 'for r in range(3):\n    for c in range(4):\n        print("*", end=" ")\n    print()',
            "customInput": {
                "label": "Thử nhập: số_hàng số_cột (2–4 hàng, 2–5 cột):",
                "placeholder": "3 4",
                "defaultValue": "3 4",
                "hint": "Ví dụ: 2 5 để thấy 2 hàng × 5 cột = 10 dấu sao."
            },
            "params": {"rows": 3, "cols": 4}
        },
        "applyExercises": [
            {
                "id": "ad-34-1",
                "type": "predict",
                "prompt": "Lệnh print(\"*\") trong đoạn code sau được chạy tổng cộng BAO NHIÊU lần?",
                "code": 'for i in range(3):\n    for j in range(5):\n        print("*")',
                "acceptedAnswers": ["15"],
                "placeholder": "Nhập số lần...",
                "hints": ["Mỗi lượt của 3 lượt vòng ngoài, vòng trong chạy 5 lần."],
                "explanation": "3 × 5 = 15 lần."
            },
            {
                "id": "ad-34-2",
                "type": "mcq",
                "prompt": "Lệnh nào chỉ bỏ qua lượt hiện tại rồi chạy tiếp lượt sau?",
                "options": ["break", "continue", "stop", "exit"],
                "answerIndex": 1,
                "hints": ["Tiếng Anh có nghĩa là 'tiếp tục'."],
                "explanation": "continue bỏ qua phần còn lại của lượt hiện tại và tiếp tục vòng lặp."
            },
            {
                "id": "ad-34-3",
                "type": "predict",
                "prompt": "Đoạn code dưới đây in ra mấy số?",
                "code": "for i in range(1, 10):\n    if i == 5:\n        break\n    print(i)",
                "acceptedAnswers": ["4"],
                "placeholder": "Nhập số lượng...",
                "hints": ["i = 1, 2, 3, 4 được in; gặp 5 thì break."],
                "explanation": "In 4 số: 1, 2, 3, 4."
            }
        ],
        "codingExercises": [
            {
                "id": "lt-34-1",
                "level": "luyen-tap",
                "title": "Vẽ tam giác sao vuông góc",
                "prompt": "Nhập số nguyên dương n. In tam giác dấu * gồm n dòng, dòng thứ i có đúng i dấu * (không có khoảng trắng giữa các dấu *).",
                "starterCode": "n = int(input())\n# Dùng vòng lặp lồng nhau\n",
                "sampleInput": "4",
                "tests": [
                    {"input": "3", "expected": "*\n**\n***", "description": "n = 3"},
                    {"input": "1", "expected": "*", "description": "Biên: n = 1"},
                    {"input": "4", "expected": "*\n**\n***\n****", "description": "n = 4"}
                ],
                "hints": [
                    "Hàng i chạy từ 1 đến n, mỗi hàng lặp j trong range(i) để in dấu *.",
                    'for i in range(1, n + 1):\n    for j in range(i):\n        print("*", end="")\n    print()',
                    'Hoặc trong Python cũng có thể viết ngắn print("*" * i).'
                ],
                "solutionCode": 'n = int(input())\nfor i in range(1, n + 1):\n    for j in range(i):\n        print("*", end="")\n    print()',
                "solutionExplanation": "Vòng ngoài quyết định dòng, vòng trong in đúng i dấu sao."
            },
            {
                "id": "lt-34-2",
                "level": "luyen-tap",
                "title": "Tìm số đầu tiên chia hết cho 7",
                "prompt": "Nhập hai số nguyên a và b (a <= b, mỗi số 1 dòng). Tìm và in số nhỏ nhất trong đoạn [a, b] chia hết cho 7 rồi dừng ngay bằng break. Nếu không có, in -1.",
                "starterCode": "a = int(input())\nb = int(input())\nkq = -1\n# Duyệt từ a đến b, gặp số chia hết cho 7 thì lưu vào kq và break\n\nprint(kq)\n",
                "sampleInput": "10\n20",
                "tests": [
                    {"input": "10\n20", "expected": "14", "description": "Trong [10, 20] số đầu là 14"},
                    {"input": "1\n6", "expected": "-1", "description": "Biên: không có số nào → -1"},
                    {"input": "14\n14", "expected": "14", "description": "Biên: a == b chia hết cho 7"}
                ],
                "hints": [
                    "Khởi tạo kq = -1, duyệt i từ a đến b, nếu i % 7 == 0 thì kq = i và break.",
                    "for i in range(a, b + 1):\n    if i % 7 == 0:\n        kq = i\n        break",
                    "break giúp dừng ngay tại số nhỏ nhất tìm thấy."
                ],
                "solutionCode": "a = int(input())\nb = int(input())\nkq = -1\nfor i in range(a, b + 1):\n    if i % 7 == 0:\n        kq = i\n        break\nprint(kq)",
                "solutionExplanation": "Nếu không có số nào chia hết cho 7, kq vẫn giữ nguyên -1."
            },
            {
                "id": "nc-34-1",
                "level": "nang-cao",
                "title": "Bài toán cổ: Trăm tiền mua trăm con",
                "prompt": "Nhập tổng số tiền T (mặc định bài toán cổ là 100 đồng) và tổng số con N (100 con). Gà giá 5 đồng/con, vịt giá 3 đồng/con, ngỗng con giá 1 đồng được 3 con (tức số ngỗng chia hết cho 3). Liệt kê tất cả bộ (ga, vit, ngong) với mỗi loại ít nhất 1 con, theo thứ tự tăng dần số gà. Mỗi dòng in: ga vit ngong.",
                "starterCode": "T = int(input())\nN = int(input())\n# Dùng 2 vòng lặp lồng cho ga và vit, suy ra ngong = N - ga - vit\n",
                "sampleInput": "100\n100",
                "tests": [
                    {"input": "100\n100", "expected": "4 18 78\n8 11 81\n12 4 84", "description": "Bài toán cổ 100 đồng 100 con"},
                    {"input": "50\n50", "expected": "2 9 39\n6 2 42", "description": "50 đồng 50 con"},
                    {"input": "25\n25", "expected": "1 4 20\n"[:-1].replace("20", ""), "description": "placeholder"}
                ],
                "hints": [
                    "Không cần 3 vòng lặp! Chỉ cần lặp ga và vit, rồi tính ngay ngong = N - ga - vit.",
                    "for ga in range(1, T // 5 + 1):\n    for vit in range(1, T // 3 + 1):\n        ngong = N - ga - vit\n        if ngong >= 1 and ngong % 3 == 0 and ga * 5 + vit * 3 + ngong // 3 == T:\n            print(ga, vit, ngong)",
                    "Kiểm tra ngong >= 1, ngong % 3 == 0 và tổng tiền bằng T."
                ],
                "solutionCode": "T = int(input())\nN = int(input())\nfor ga in range(1, T // 5 + 1):\n    for vit in range(1, T // 3 + 1):\n        ngong = N - ga - vit\n        if ngong >= 1 and ngong % 3 == 0 and ga * 5 + vit * 3 + ngong // 3 == T:\n            print(ga, vit, ngong)",
                "solutionExplanation": "Giảm từ 3 vòng lặp xuống 2 vòng lặp giúp chương trình chạy nhanh hơn hàng chục lần."
            }
        ],
        "summary": {
            "keyCards": [
                {"title": "break", "content": "Thoát ngay vòng lặp gần nhất."},
                {"title": "continue", "content": "Bỏ qua lượt này, sang lượt tiếp theo."},
                {"title": "Vòng lồng", "content": "Vòng trong chạy hết cho mỗi lượt vòng ngoài."}
            ],
            "selfCheck": [
                {"question": "Lệnh break trong vòng lặp trong có thoát luôn vòng ngoài không?", "options": ["Có", "Không, chỉ thoát vòng gần nhất", "Tùy điều kiện", "Báo lỗi"], "answerIndex": 1, "explanation": "break chỉ thoát vòng lặp trực tiếp chứa nó."},
                {"question": "2 vòng for range(4) và range(3) lồng nhau chạy thân vòng trong mấy lần?", "options": ["7", "12", "4", "3"], "answerIndex": 1, "explanation": "4 × 3 = 12 lần."},
                {"question": "Muốn bỏ qua các số lẻ và chỉ xử lý số chẵn trong vòng for, dùng lệnh nào?", "options": ["if i % 2 == 1: continue", "if i % 2 == 1: break", "if i % 2 == 0: break", "Không làm được"], "answerIndex": 0, "explanation": "continue bỏ qua số lẻ rồi tiếp tục lượt kế."},
                {"question": "Trong bài toán 100 con, vì sao chỉ cần 2 vòng lặp thay vì 3?", "options": ["Vì biết gà và vịt là tính ngay được ngỗng = N - ga - vit", "Vì Python cấm 3 vòng lặp", "Vì ngỗng luôn bằng 0", "Không có lý do"], "answerIndex": 0, "explanation": "Biến thứ ba xác định duy nhất từ hai biến đầu."},
                {"question": "Sau khi vẽ xong 1 hàng dấu * bằng end='', cần lệnh gì để xuống dòng?", "options": ["print()", "break", "continue", "pass"], "answerIndex": 0, "explanation": "print() rỗng giúp xuống dòng mới."}
            ]
        }
    })
]

# Fix test 3 for nc-34-1 (75 đồng 75 con -> 3 13 59? No: 3*5+13*3=54, 59%3!=0; let's compute exact case: T=150, N=150 or T=75, N=75: 3*5+14*3+58 no; let's check: ga=4k, 100->(4,18,78),(8,11,81),(12,4,84); 150->(2,31,117)?)
# Better: compute valid 3rd test directly! T=75, N=75: ga=1,vit=17,ngong=57 -> 5+51+19=75! ga=5,vit=10,ngong=60 -> 25+30+20=75! ga=9,vit=3,ngong=63 -> 45+9+21=75!
LESSONS[-1][1]["codingExercises"][-1]["tests"][2] = {
    "input": "75\n75",
    "expected": "1 17 57\n5 10 60\n9 3 63",
    "description": "75 đồng mua 75 con"
}

if __name__ == "__main__":
    for rel, data in LESSONS:
        write_lesson(rel, data)
    print(f"Generated {len(LESSONS)} lessons (Chapters 0-3).")

