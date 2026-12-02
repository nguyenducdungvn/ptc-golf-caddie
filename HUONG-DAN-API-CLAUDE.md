# Hướng dẫn lấy Claude API cho PHATECO Golf Caddie

Người làm: **anh Dũng** (người quản trị). Các sếp **không** nhận khóa API, chỉ nhận **địa chỉ máy chủ** + **mã truy cập riêng**.
Tra cứu: platform.claude.com/docs/en/get-api-key, ngày 02/12/2026. Tên menu trên Console có thể đổi theo thời gian.

## Vì sao phải qua máy chủ
Nếu khóa API nằm trong ứng dụng trên điện thoại, ai cầm máy hoặc mở mã trang cũng lấy được và tiêu tiền của công ty. Vì vậy khóa chỉ nằm ở máy chủ nhỏ (Cloudflare Worker, miễn phí ở mức dùng nhỏ). Mỗi sếp có một mã riêng, thu hồi được bất cứ lúc nào.

## Bước 1 – Tạo khóa API (khoảng 5 phút)
1. Vào https://platform.claude.com (Claude Console), đăng ký/đăng nhập bằng email @phateco.com.
2. **Billing**: nạp tiền trả trước (thẻ công ty).
3. **Limits**: đặt hạn mức chi tiêu mỗi tháng (gợi ý bắt đầu thấp, ví dụ 20–30 USD, rồi điều chỉnh theo thực tế).
4. **API keys** → **Create key**. Đặt tên `ptc-golf`, chọn workspace mặc định, chọn hạn dùng.
5. **Chép khóa ngay**: Console chỉ hiện một lần. Không gửi khóa qua chat, Zalo hay email; không dán vào tài liệu.

## Bước 2 – Cài máy chủ (khoảng 10 phút)
Làm theo `backend/README.md`:
1. https://dash.cloudflare.com → Workers & Pages → Create → Worker, tên `ptc-golf-ai` → Edit code → dán `backend/worker.js` → Deploy.
2. Settings → Variables and Secrets:
   - `ANTHROPIC_API_KEY` (Secret) = khóa ở bước 1
   - `ACCESS_CODES` (Secret) = `tung:mã-1,huong:mã-2,...` (mỗi sếp một mã ngẫu nhiên ≥ 16 ký tự)
   - (tuỳ chọn) `MODEL`, mặc định `claude-sonnet-5-5`
3. (Tuỳ chọn) gắn tên miền `ai.golf.phateco.vn`.

## Bước 3 – Đưa cho từng sếp
Gửi riêng cho mỗi sếp: địa chỉ máy chủ (vd `https://ai.golf.phateco.vn`) và mã của sếp đó.
Trên app: **Thêm → Cài đặt → Kết nối PHATECO Caddie AI** → nhập 2 ô → **Kiểm tra kết nối** → thấy "✅ Kết nối tốt" là xong.

## Khi có sự cố
- Sếp mất máy hoặc thôi dùng: xoá mã của sếp trong `ACCESS_CODES` rồi Deploy lại.
- Nghi lộ khóa: vào Console xoá khóa cũ, tạo khóa mới, cập nhật Secret.
- Chi phí: xem ở Console (Usage/Billing). Log của Worker chỉ ghi tên sếp và số token, không ghi nội dung.
