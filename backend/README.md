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

## Biết mã của ai bị lộ, giới hạn số máy (nên làm)
1. Cloudflare → **Storage & databases → Workers KV → Create** → tên `caddie-kv`.
2. Worker → **Settings → Bindings → Add → KV namespace** → Variable name `CADDIE_KV`, chọn `caddie-kv` → Deploy.
3. (Tuỳ chọn) thêm Text `MAX_DEVICES` (mặc định 2 máy/mã), `DAILY_LIMIT` (mặc định 80 lượt/mã/ngày), Secret `ADMIN_CODE` (mã quản trị riêng).
4. Xem thống kê: mở `https://<worker>.nddzungx.workers.dev/stats?admin=<ADMIN_CODE>` → mỗi người dùng trên mấy máy, mỗi ngày bao nhiêu lượt. Dấu hiệu lộ mã: số máy vượt số máy thật của người đó, số lượt tăng bất thường, lượt dùng vào giờ người đó không chơi.
5. Người đổi điện thoại (máy mới bị chặn “quá nhiều máy”): mở `/reset?admin=<ADMIN_CODE>&who=<tên>` để xoá danh sách máy cũ.
6. Lộ mã: đổi mã của người đó trong `ACCESS_CODES` → Deploy. Lộ khóa Claude API: xoá khóa trên Claude Console, tạo khóa mới, dán lại vào Worker.
- Không gắn KV thì Worker vẫn chạy, chỉ ghi Logs (tên + mã máy + số token) – xem ở Worker → Observability/Logs.

## Cập nhật mã máy chủ ngày 03/12/2026 (bản app 6.3.0 / Smart 1.2.0) – nên làm
App mới vẫn chạy với mã máy chủ cũ, nhưng mã mới giúp đọc ảnh ổn định hơn và báo lỗi rõ hơn:
- `max_tokens` 4000 khi có ảnh (trước 1500), có lời dặn hệ thống "đọc cẩn thận, không bịa số".
- Trả về lý do lỗi của Claude (`detail`) và `stop` – app hiện ra để biết vì sao không đọc được.
- Chặn sớm ảnh quá lớn (`image_too_large`), nhận cả PNG.
- Tuỳ chọn biến **MODEL_VISION** (Text): model riêng cho việc đọc ảnh, ví dụ `claude-opus-5-5` nếu muốn đọc chữ viết tay chính xác hơn (đắt hơn). Không đặt = dùng MODEL.

Cách cập nhật: Cloudflare → Workers & Pages → **ptc-golf-ai** → Edit code → xoá hết, dán toàn bộ nội dung tệp `backend/worker.js` (mở bản *Raw* trên GitHub) → Deploy. Các biến bí mật giữ nguyên.
Xem nhật ký: Worker → Logs (Real-time) – mỗi lượt đọc ảnh ghi người, máy, KB ảnh, số token, `stop`; lỗi ghi `upstream` + `detail`.
