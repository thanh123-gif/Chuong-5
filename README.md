BÁO CÁO TÓM TẮT: HỆ THỐNG TRUY XUẤT VẬT THỂ TỐI ƯU BẰNG THUẬT TOÁN A*
Mục tiêu là phát triển một gói phần mềm có khả năng tính toán độ tương đồng giữa hai vật thể bằng cách tìm ra chuỗi biến đổi có chi phí thấp nhất. Hệ thống phải gồm 3 thành phần chính:
I.Yêu cầu đề bài:
1. Quản lý thư viện biến đổi (TransformationLibraryManager - TLM)
- Nhiệm vụ: Xây dựng một "ngôn ngữ" (syntax) để định nghĩa các thao tác biến đổi (Ví dụ: Scale, Paint, Rotate...).
- Chức năng:
+ TLMinsert: Thêm một phép toán mới vào thư viện.
+ TLMsearch: Tìm kiếm và gọi ra một phép toán cụ thể khi cần.
2. Máy chủ hàm chi phí (CostFunctionServer - CFS)
- Nhiệm vụ: Xây dựng quy tắc tính giá tiền cho mỗi phép biến đổi.
- Chức năng:
+ Costinsert: Thiết lập đơn giá cho các hành động (Ví dụ: Sơn màu tốn 7$, Thêm khối tốn 10$).
+ EvaluateCall: Tiếp nhận một phép biến đổi và trả về con số chi phí cụ thể dựa trên các hàm đã lưu.
3. Bộ chuyển đổi vật thể (ObjectConvertor)
- Nhiệm vụ: Đây là "bộ não" của hệ thống.
- Chức năng: Tiếp nhận hai vật thể $O_1$ (Nguồn) và $O_2$ (Đích). Nó phải phối hợp với TLM và CFS để tìm ra một chuỗi các bước biến đổi sao cho tổng chi phí là nhỏ nhất.
- Thuật toán áp dụng: Đây chính là nơi bạn áp dụng A* để tìm đường đi tối ưu trong không gian trạng thái.
4. Phần thực nghiệm (Demonstration)
Sử dụng ví dụ thực tế (như hình vẽ chữ L và chữ I trong giáo trình) để chứng minh hệ thống hoạt động đúng. Phải chỉ rõ các toán tử và hàm chi phí được viết bằng cú pháp đã thiết kế.
II. Thuật toán A* trong Demo
Thay vì quét tuần tự toàn bộ ma trận, thuật toán A* tiếp cận bài toán dưới dạng Tìm kiếm trạng thái tối ưu.
1. Công thức cốt lõi
Hệ thống sử dụng hàm đánh giá:
f(n) = g(n) + h(n)
- Trong đó:
+ g(n) (Actual Cost): Tổng chi phí thực tế đã tích lũy từ các bước biến đổi trước đó (truy vấn từ CFS).
+ h(n) (Heuristic Cost): Ước lượng chi phí còn lại để đạt tới đích. Trong demo này, h(n) được tính bằng Khoảng cách Hamming (số lượng ô còn sai khác giữa hai ma trận).
2. Cơ chế vận hành (Step-by-Step)
Khởi tạo: Coi ma trận A là trạng thái bắt đầu. Tính $h(A)$.
Chọn bước đi: Tại mỗi bước, thuật toán không quét theo thứ tự dòng/cột mà sẽ chọn ô có sự sai khác gây ảnh hưởng lớn nhất đến $h(n)$.
- Thực thi toán tử:
+ Nếu ô hiện tại thừa so với B $\rightarrow$ Gọi lệnh Remove từ TLM.
+ Nếu ô hiện tại thiếu so với B $\rightarrow$ Gọi lệnh Add từ TLM.
+ Nếu ô sai màu $\rightarrow$ Gọi lệnh Paint từ TLM.
- Cập nhật: Sau mỗi thao tác, hình ảnh Vật thể A sẽ thay đổi trực tiếp trên màn hình, $g(n)$ tăng lên và $h(n)$ giảm xuống cho đến khi $h(n) = 0$.

