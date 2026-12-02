# Máy chủ AI cho PHATECO Golf Caddie (Cloudflare Worker – miễn phí ở mức dùng nhỏ)

Vì sao cần: khóa Claude API **không được** nằm trên điện thoại (ai có máy hoặc xem mã trang đều lấy được và dùng tốn tiền). Khóa chỉ nằm ở máy chủ này; mỗi sếp nhận một **mã truy cập cá nhân**.

## Cài một lần (anh Dũng làm, ~10 phút)
1. Tạo tài khoản Claude API tại https://platform.claude.com (Claude Console) → tạo **API key**, đặt **giới hạn chi tiêu/tháng** (Limits). Chi tiết: ../HUONG-DAN-API-CLAUDE.md.
2. Đăng nhập https://dash.cloudflare.com → **Workers & Pages → Create → Worker** → đặt tên `ptc-golf-ai` → **Edit code** → dán toàn bộ `worker.js` → **Deploy**.
3. Worker → **Settings → Variables and Secrets**:
   - `ANTHROPIC_API_KEY` (Secret) = khóa ở bước 1
   - `ACCESS_CODES` (Secret) = `huong:mã-dài-ngẫu-nhiên-1,tuan:mã-dài-ngẫu-nhiên-2,...` (mỗi sếp một mã, ≥ 16 ký tự)
   - (tuỳ chọn) `MODEL` = tên model muốn dùng (xem https://docs.claude.com), mặc định `claude-sonnet-5-5`
4. (Tuỳ chọn) gắn tên miền `ai.golf.phateco.vn`: Worker → Settings → Domains & Routes → Add custom domain.
5. Trên điện thoại từng sếp: **Mục khác → Cài đặt người dùng → Kết nối PHATECO Caddie AI** → nhập địa chỉ Worker (vd `https://ptc-golf-ai.<tên>.workers.dev` hoặc `https://ai.golf.phateco.vn`) và mã của sếp → **Kiểm tra kết nối**.

## Thu hồi / đổi mã
Sửa `ACCESS_CODES` rồi Deploy lại. Mã cũ hết hiệu lực ngay.

## Theo dõi chi phí
Worker → Logs: mỗi lượt ghi tên sếp + số token (không ghi nội dung). Chi phí thật xem ở console.anthropic.com.
