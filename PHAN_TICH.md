# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

Dữ liệu chính của chương trình là danh sách `lots`, mỗi phần tử là một lô `[mã lô, tên thuốc, hạn dùng]` (`str`, `str`, `str` dạng `YYYY-MM-DD`) lưu theo thứ tự nhập kho.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô theo hạn dùng (`sort_by_expiry`) | Không nhập thêm (đọc từ `lots`) | In từng lô theo hạn dùng sớm trước, cùng hạn theo mã lô tăng dần, dạng `<mã> \| <tên thuốc> \| <hạn dùng>` (nếu kho trống in `Kho trống`) | Bẫy 3 (cùng hạn): mã lô nhỏ hơn đứng trước.<br>Không sửa danh sách `lots` gốc.<br>Bẫy 5: 3.001 lô gần xếp xong chạy dưới 1 giây bằng Insertion sort. |
| 2. Nhập lô mới (`add_lot`) | `code` (`str`), `drug` (`str`), `date_text` (`str`) | Chuẩn hóa mã lô viết hoa, bỏ khoảng trắng; thêm `[mã, tên, hạn]` vào cuối `lots`; in `Đã nhập lô <mã>` | Mã lô rỗng: `Lỗi: Mã lô không được để trống`.<br>Bẫy 2 (mã trùng, kể cả viết thường như `l02` trùng `L02`): `Lỗi: Mã lô đã có: <mã>` (không đổi kho).<br>Tên thuốc rỗng: `Lỗi: Tên thuốc không được để trống`.<br>Bẫy 1 (ngày sai dạng, tháng/ngày/năm ngoài phạm vi, chữ, rỗng): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ` (không đổi kho). |
| 3. Xuất lô hết hạn trước (`next_to_sell`) | Không nhập thêm | Lấy ra khỏi `lots` lô có hạn sớm nhất (cùng hạn lấy mã nhỏ hơn); in `Xuất lô <mã> (<tên thuốc>, hạn <hạn dùng>)` | Bẫy 3: cùng hạn thì xuất lô có mã nhỏ hơn trước.<br>Bẫy 4 (kho trống): `Lỗi: Kho trống`. |
| 4. Lô đã hết hạn tính đến ngày (`expired`) | `today_text` (`str`) | In các lô có `hạn dùng < today` theo thứ tự hạn dùng tăng dần; nếu không có lô nào thì in `Không có lô hết hạn` | Bẫy 1 (ngày kiểm tra sai dạng): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`.<br>Bẫy 4 (ranh giới ngày): lô có hạn dùng bằng đúng `today` chưa tính là hết hạn. |
| 5. Thoát | Lựa chọn `"5"` (`str`) | In `Còn <len(lots)> lô trong kho. Tạm biệt!` và kết thúc chương trình | Không có lỗi. |
| Chọn menu sai | Chuỗi khác `"1"`..`"5"` | Không dừng chương trình, quay lại in menu chính | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Chương trình tách làm 2 phần: `han_dung.py` chứa các hàm nghiệp vụ (không gọi `input()`, `print()`, báo lỗi bằng `ValueError`) và `main.py` chạy vòng lặp menu đọc dữ liệu, gọi hàm và in kết quả hoặc `Lỗi: <thông báo>`.

```plaintext
Bắt đầu
  lots = make_lots()
  Lặp mãi mãi:
    In menu chính (1..5)
    Đọc choice = input().strip()

    Nếu choice == "5":
      In "Còn <len(lots)> lô trong kho. Tạm biệt!"
      Thoát vòng lặp

    Nếu choice không thuộc {"1", "2", "3", "4"}:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
      Quay lại đầu vòng lặp

    Thử (try):
      Nếu choice == "1":
        Nếu lots rỗng thì in "Kho trống"
        Ngược lại in sort_by_expiry(lots) bằng show_lots
      Nếu choice == "2":
        Đọc code, drug, date_text
        added_code = add_lot(lots, code, drug, date_text)
        In "Đã nhập lô <added_code>"
      Nếu choice == "3":
        lot = next_to_sell(lots)
        In "Xuất lô <lot[0]> (<lot[1]>, hạn <lot[2]>)"
      Nếu choice == "4":
        Đọc today_text
        rows = expired(lots, today_text)
        Nếu rows rỗng thì in "Không có lô hết hạn"
        Ngược lại in rows bằng show_lots
    Bắt ValueError as error:
      In "Lỗi: <error>"
Kết thúc
```

## 3. So sánh ngày dạng chuỗi

Khi so sánh hai chuỗi bằng toán tử `<`, `>`, Python so từng ký tự từ trái sang phải theo mã ASCII.

- **Với định dạng `YYYY-MM-DD`:** thứ tự các thành phần đi từ đơn vị lớn nhất đến nhỏ nhất (**năm -> tháng -> ngày**) và mỗi phần đều có độ dài cố định (tháng, ngày nhỏ hơn 10 đều có số `0` phía trước như `01`, `08`). Vì vậy, so sánh từ trái sang phải sẽ so năm trước; chỉ khi cùng năm mới so tiếp tháng; chỉ khi cùng tháng mới so tiếp ngày. Thứ tự so sánh chuỗi hoàn toàn trùng với thứ tự thời gian thực.
- **Với định dạng `DD/MM/YYYY`:** phần **ngày** đứng đầu tiên nên khi so chuỗi, máy tính so ngày trước mà chưa xét đến tháng và năm, dẫn tới kết quả sai lệch.

**Ví dụ:** Xét hai ngày `15/03/2026` và `01/12/2026`:
- Theo `DD/MM/YYYY`: `"01/12/2026" < "15/03/2026"` vì ký tự đầu tiên `'0' < '1'`, khiến ngày 01/12/2026 bị coi là sớm hơn 15/03/2026 (sai).
- Theo `YYYY-MM-DD`: `"2026-03-15" < "2026-12-01"` vì phần `"2026-"` bằng nhau, sang phần tháng `'0' < '1'`, nên ngày 15/03/2026 đứng trước 01/12/2026 (đúng).

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### Giải thuật từng bước

- **B1:** Tạo danh sách mới `result` bằng cách chép từng lô `[lot[0], lot[1], lot[2]]` từ `lots` để không làm đổi danh sách gốc.
- **B2:** Cho `i` chạy từ `1` đến `len(result) - 1`:
  - **B2.1:** Lưu phần tử cần chèn `cur = result[i]`, đặt `j = i - 1`.
  - **B2.2:** Trong khi `j >= 0` và `result[j]` lớn hơn `cur` (hạn dùng lớn hơn, hoặc bằng hạn dùng nhưng mã lô lớn hơn):
    - Dịch `result[j]` sang phải một vị trí: `result[j + 1] = result[j]`.
    - Giảm `j = j - 1`.
  - **B2.3:** Chèn `cur` vào vị trí đúng: `result[j + 1] = cur`.
- **B3:** Trả về `result`.

### Lưu đồ

```mermaid
flowchart TD
    A(["Bắt đầu"]) --> B["Chép từng lô từ lots sang result"]
    B --> C["i = 1"]
    C --> D{"i < len(result)?"}
    D -- "Không" --> K["Trả về result"]
    K --> L(["Kết thúc"])
    D -- "Có" --> E["cur = result[i]; j = i - 1"]
    E --> F{"j >= 0 và result[j] lớn hơn cur?"}
    F -- "Có" --> G["result[j + 1] = result[j]; j = j - 1"]
    G --> F
    F -- "Không" --> H["result[j + 1] = cur"]
    H --> I["i = i + 1"]
    I --> D
```

### Số phép so sánh trong từng trường hợp (với `n` lô)

1. **Danh sách đã xếp tăng dần (trường hợp tốt nhất):**
   Ở mỗi bước `i` từ `1` đến `n - 1`, điều kiện `result[i - 1]` lớn hơn `cur` sai ngay lập tức nên vòng `while` chỉ thực hiện đúng `1` phép so sánh rồi dừng.
   - Tổng số phép so sánh: `n - 1` (`O(n)`).

2. **Danh sách gần xếp xong (Bẫy 5: 3.000 lô đã xếp tăng dần, thêm 1 lô lệch ở cuối là `L99999` hạn `2026-01-01`, tổng `n = 3.001`):**
   - Với `2.999` lô đầu (`i = 1 .. 2999`): mỗi lô chỉ cần `1` phép so sánh -> `2.999` phép so sánh.
   - Với lô cuối lệch (`i = 3000`): dịch qua `2.999` lô rồi so thêm với phần tử đầu `L00000` (cùng ngày `2026-01-01`, mã `L00000 < L99999`) và dừng ở vị trí `1` -> `3.000` phép so sánh.
   - Tổng cộng: `2.999 + 3.000 = 5.999` phép so sánh (xấp xỉ `2n`, vẫn là `O(n)`), nên hoàn thành chỉ trong vài mili-giây, đáp ứng dễ dàng giới hạn 1 giây.

3. **Danh sách xếp ngược hoàn toàn (trường hợp xấu nhất):**
   Ở mỗi bước `i`, `cur` nhỏ hơn tất cả các phần tử phía trước nên phải so sánh và dịch đủ `i` phần tử từ `i - 1` về `0`.
   - Tổng số phép so sánh: `1 + 2 + ... + (n - 1) = n * (n - 1) / 2` (`O(n^2)`). Với `n = 3.001` sẽ tốn `3001 * 3000 / 2 = 4.501.500` phép so sánh.
