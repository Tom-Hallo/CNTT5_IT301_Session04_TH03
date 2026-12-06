PHÂN TÍCH BÀI TẬP J&T EXPRESS
1. Mục tiêu
Chương trình quản lý bưu kiện đơn giản bằng giao diện dòng lệnh. Người dùng có thể kiểm tra mã vận đơn, tính chữ số kiểm tra, nhận bưu kiện, kiểm tra một lô mã đối tác và xem danh sách bưu kiện đã nhận.

Mã vận đơn có dạng JT + 10 chữ số. Chín chữ số đầu là phần mã chính, chữ số cuối là chữ số kiểm tra theo thuật toán Luhn.
2. Phân tích đầu vào và đầu ra
Hàm	Đầu vào	Đầu ra
clean(text)	Chuỗi mã có thể có chữ thường, dấu cách hoặc dấu gạch nối	Chuỗi viết hoa và bỏ dấu cách, dấu gạch nối
luhn_sum(text, double)	Chuỗi chữ số và trạng thái nhân đôi	Tổng các chữ số sau khi xử lý Luhn
calculate_check_digit(first_nine)	9 chữ số đầu	Chữ số kiểm tra; None nếu sai dữ liệu
check_code(code)	Mã vận đơn	True nếu hợp lệ, ngược lại False
receive_parcel(parcels, code, recipient)	Danh sách, mã và tên người nhận	Cặp kết quả thành công/thất bại và thông báo
invalid_codes(codes)	Chuỗi các mã ngăn cách bằng dấu phẩy hoặc danh sách mã	Danh sách mã không hợp lệ
validate_batch(codes)	Chuỗi mã đối tác	Thông báo tổng số mã hợp lệ và danh sách mã sai


3. Các trường hợp biên
- Chuỗi rỗng hoặc chỉ có dấu cách.
- Mã thiếu tiền tố JT.
- Mã có ký tự không phải chữ số ở phần số.
- Mã có số lượng chữ số không đúng.
- Mã có chữ số kiểm tra sai.
- Mã đã tồn tại trong danh sách nhận.
- Tên người nhận bị bỏ trống.
- Lô mã đối tác rỗng hoặc có mã sai.
- Người dùng nhập lựa chọn menu không phải số từ 1 đến 5.
Các hàm xử lý dữ liệu trả kết quả và thông báo, không tự gọi input() hoặc print().
4. Luồng xử lý chính
1. Khởi tạo danh sách bằng make_parcels().
2. Hiển thị menu.
3. Đọc lựa chọn của người dùng.
4. Gọi hàm nghiệp vụ tương ứng.
5. Hiển thị kết quả.
6. Lặp lại menu cho đến khi người dùng chọn 5.
5. Giả mã
Kiểm tra mã vận đơn
Chuẩn hóa mã
Nếu độ dài không đúng hoặc tiền tố không phải JT: trả về sai
Lấy phần chữ số
Nếu có ký tự không phải số: trả về sai
Tính tổng Luhn
Nếu tổng chia hết cho 10: trả về đúng
Ngược lại: trả về sai
Nhận bưu kiện
Chuẩn hóa mã
Nếu thiếu tên người nhận: báo lỗi
Nếu mã không hợp lệ: báo lỗi
Duyệt danh sách bưu kiện
    Nếu mã đã tồn tại: báo trùng
Thêm mã và tên người nhận vào danh sách
Trả về thành công
Kiểm tra lô mã
Tách chuỗi theo dấu phẩy
Gọi hàm đệ quy kiểm tra từng mã
Đếm số mã hợp lệ
In thông báo tổng số mã hợp lệ
Nếu có mã sai thì liệt kê theo thứ tự ban đầu
6. Đệ quy
Ba hàm clean, luhn_sum và invalid_codes được viết bằng đệ quy, không dùng vòng lặp.
Hàm clean
- Trường hợp cơ sở: chỉ số đã bằng độ dài chuỗi, trả về chuỗi rỗng.
- Bước đệ quy: xét ký tự hiện tại. Nếu là dấu cách hoặc - thì bỏ qua; nếu không thì ghép ký tự vào kết quả và xử lý phần sau.
- Điều kiện dừng: chỉ số tăng thêm 1 sau mỗi lần gọi nên cuối cùng đạt độ dài chuỗi.
Hàm luhn_sum
- Trường hợp cơ sở: chuỗi rỗng, trả về 0.
- Bước đệ quy: lấy chữ số cuối, có thể nhân đôi theo cờ double, sau đó gọi lại với chuỗi bỏ chữ số cuối và đảo cờ.
- Điều kiện dừng: mỗi lần gọi bỏ đi một ký tự nên chuỗi cuối cùng rỗng.
Hàm invalid_codes
- Trường hợp cơ sở: danh sách không còn phần tử, trả về danh sách rỗng.
- Bước đệ quy: kiểm tra mã đầu tiên, tạo kết quả nếu mã sai rồi ghép với kết quả của phần danh sách còn lại.
- Điều kiện dừng: mỗi lần gọi bỏ phần tử đầu tiên nên danh sách ngắn dần về 0.
7. Truy vết luhn_sum("8402193752", False)
Hàm xử lý từ phải sang trái. Chữ số cuối cùng không nhân đôi; sau mỗi chữ số, trạng thái nhân đôi được đảo.
Lần	Chuỗi còn lại	Chữ số lấy ra	Nhân đôi?	Giá trị cộng
1	8402193752	2	Không	2
2	840219375	5	Có	1
3	84021937	7	Không	7
4	8402193	3	Có	6
5	840219	9	Không	9
6	84021	1	Có	2
7	8402	2	Không	2
8	840	0	Có	0
9	84	4	Không	4
10	8	8	Có	7


Tổng là 2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40.

Lưu ý: khi tính Luhn, chữ số được nhân đôi nếu kết quả lớn hơn 9 thì trừ 9. Vì vậy kết quả truy vết của hàm là 40.
8. Chi phí sao chép của text[1:]
Trong Python, biểu thức text[1:] tạo một chuỗi mới và sao chép các ký tự còn lại. Với chuỗi có độ dài n, các lần gọi đệ quy lần lượt sao chép:

n - 1, n - 2, ..., 2, 1, 0 ký tự.

Tổng số ký tự được sao chép là:

(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2.

Do đó tổng chi phí sao chép là O(n²), dù số lần gọi đệ quy chỉ là O(n). Trong bài này, luhn_sum dùng text[:-1], có chi phí sao chép tương tự text[1:].
9. Độ phức tạp
- clean: O(n²) do ghép chuỗi đệ quy và tạo chuỗi con.
- luhn_sum: O(n²) do tạo chuỗi con ở mỗi lần gọi.
- invalid_codes: phụ thuộc tổng độ dài các mã; mỗi mã được kiểm tra một lần, ngoài chi phí tạo danh sách con khi đệ quy.
- check_code: O(n²) do gọi luhn_sum trên chuỗi chữ số.
- receive_parcel: O(p + n²), với p là số bưu kiện đang lưu và n là độ dài mã.
10. Kết luận
Chương trình tách phần giao diện trong main.py và phần xử lý nghiệp vụ trong van_don.py. Các hàm đệ quy có điều kiện dừng rõ ràng. Dữ liệu đầu vào được kiểm tra trước khi thêm vào danh sách để tránh mã sai hoặc mã trùng.