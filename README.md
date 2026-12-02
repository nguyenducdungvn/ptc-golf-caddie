# PHATECO Golf Caddie

Caddy riêng trên điện thoại của sếp: ghi điểm từng lỗ, tư vấn chiến thuật và chọn gậy, thông tin sân thật, lịch sử và biểu đồ phong độ, bạn chơi, caddy, túi gậy, kế hoạch trước trận, chế độ tập trung khi đang chơi.

**Địa chỉ:** https://golf.phateco.vn (dự phòng: https://nguyenducdungvn.github.io/ptc-golf-caddie/)

## 📱 Cài lên điện thoại (làm một lần, cần có mạng)

### iPhone / iPad
1. Mở **Safari** (bắt buộc Safari), vào **golf.phateco.vn**.
2. Bấm nút **Chia sẻ** (hình vuông có mũi tên lên, ở thanh dưới).
3. Kéo xuống, chọn **Thêm vào MH chính** → **Thêm**.
4. Từ nay mở bằng biểu tượng **PTC Golf** trên màn hình chính – chạy toàn màn hình, dùng được khi mất sóng trên sân.

### Android
1. Mở **Chrome**, vào **golf.phateco.vn**.
2. Bấm **Cài đặt** trên thông báo hiện ra, hoặc menu **⋮** → **Cài đặt ứng dụng** / **Thêm vào màn hình chính**.
3. Mở bằng biểu tượng **PTC Golf**.

### Lần đầu mở
**Mục khác → Cài đặt người dùng → Sửa thông tin**: nhập tên, năm sinh, điểm HDC. Dữ liệu mẫu tự xoá khi sếp nhập dữ liệu thật.

## 💾 Dữ liệu & đổi điện thoại
- Mọi dữ liệu lưu **ngay trên điện thoại của sếp** (mỗi máy một hồ sơ), không gửi đi đâu.
- **Đổi máy:** Mục khác → Sao lưu → *Tải tệp sao lưu* (hoặc *Sao chép mã*) → gửi cho chính mình qua Zalo/email → máy mới: *Khôi phục từ tệp/mã*.
- Xoá biểu tượng app hoặc xoá dữ liệu trình duyệt có thể làm mất dữ liệu → nên sao lưu định kỳ.

## 🤖 PHATECO Caddie AI (tuỳ chọn)
Đọc ảnh bảng điểm, nhận diện túi gậy, tư vấn lỗ bằng Claude. Khóa Claude API **chỉ nằm ở máy chủ** (`backend/`), điện thoại dùng mã truy cập cá nhân. Hướng dẫn cài: [backend/README.md](backend/README.md).

## 🌐 Gắn tên miền golf.phateco.vn (anh Dũng/quản trị tên miền làm một lần)
1. Trong trang quản lý DNS của **phateco.vn**, thêm bản ghi: `CNAME` · tên `golf` · giá trị `nguyenducdungvn.github.io`.
2. GitHub repo → **Settings → Pages**: Deploy from a branch, `main`, thư mục `/ (root)`; Custom domain `golf.phateco.vn`; tick **Enforce HTTPS**. (Đã bật.)

## 🛠 Cập nhật ứng dụng
Sửa mã trong `src/` → `python3 build.py <phiên-bản-mới>` → commit & push. Điện thoại nhận bản mới khi mở app có mạng (đóng hẳn rồi mở lại).

## Cấu trúc
- `src/` mã nguồn (shell.html, courses.js – dữ liệu sân có nguồn, app.js, features.js, v4.js, vendor/qrcode-generator MIT)
- `index.html`, `sw.js`, `manifest.webmanifest`, `icons/` ở gốc: bản PWA đã đóng gói (GitHub Pages phục vụ gốc repo) – tạo bằng `build.py`, không sửa tay
- `backend/` máy chủ AI (Cloudflare Worker)
- `logo/` biểu tượng theo 5 màu · `tools/make_pwa.py` công cụ đóng gói

## Nguồn dữ liệu
Par/yard/chỉ số khó các sân: GolfPass, GolfingRecord, 18Birdies, Golfasian, Vinpearl (tra cứu 02/12/2026), Vân Trì và Vũ Yên Đầm lầy đã đối chiếu bảng điểm in. Hình lỗ là minh hoạ giả định. Lời khuyên sức khoẻ chỉ là gợi ý chung.
