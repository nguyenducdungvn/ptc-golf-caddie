# PHATECO Golf Caddie – Tài liệu bàn giao (bản 10, 04/12/2026)

## 1. Bối cảnh
- Chủ dự án: anh Nguyễn Đức Dũng (PHATECO, phateco.com). Anh Dũng không chơi golf; anh ghi nhận và hỗ trợ các sếp chơi golf.
- Người dùng cuối: các sếp PHATECO, dùng trên điện thoại (Android và iPhone).
- Ngôn ngữ: tiếng Việt.

## 2. Mục tiêu (đã chốt thêm ở phiên này)
1. Ứng dụng chạy trên cả Android và iPhone (dạng PWA – chỉ làm khi bản xem thử đã tốt, theo yêu cầu anh Dũng).
2. **Lưu trữ:** mặc định lưu ngay trên máy của sếp (chạy khi mất mạng); có sao lưu/khôi phục để chuyển sang điện thoại mới; tuỳ chọn lưu lâu dài vào Google Sheet trong tài khoản Google của chính sếp.
3. Đăng nhập @phateco.com và Claude API qua backend (giai đoạn sau). Khóa API chỉ ở backend.
4. **Dữ liệu mẫu:** chỉ để một bộ mẫu tham khảo; khi người dùng nhập dữ liệu thật vào mục nào thì mẫu ở mục đó tự xoá.
5. Trận hôm nay / trận sắp tới phải hiện thông tin sân dự kiến (par, yard từng lỗ) và hình minh hoạ lỗ; sân thiếu dữ liệu thì vẽ minh hoạ giả định.
6. Mọi thông tin (caddy, bạn chơi, trận, hồ sơ) phải **sửa được**.

## 3. Hiện trạng – bản xem thử v2 (đã làm phiên này)
- Link xem thử (riêng tư, chỉ anh Dũng thấy cho đến khi chia sẻ): https://claude.ai/artifact/Bb5kcKdbgD6RWXX3t81vcF (slug `55bd9a6d-3e40-4347-8752-0b4f0735ea40`).
- Tệp nguồn: `phateco-golf-caddie-preview.html` (một tệp HTML tự chứa). Logo: `logo-icon.svg`, `logo-icon.png` (512 px).
- Viết lại từ đầu (không vá demo cũ). Cấu trúc:
  - `COURSES` – 13 sân/tổ hợp thật của 7 cụm sân các sếp hay chơi (xem `Du-lieu-san-golf.md`).
  - Trạng thái `S` lưu localStorage khóa `phateco-gc-v2`: `profiles`, `rounds` (điểm tuyệt đối từng lỗ, không còn chuỗi "s" kẹp), `upcoming`, `friends`, `groups`, `caddies`, `notes` (khóa `pid|sân` và `pid|sân|lỗ`), `bags`, `acc`, `customCourses`, `live`.
  - Mọi bản ghi có `pid` (hồ sơ) và `demo` (cờ dữ liệu mẫu). Hàm `realize(col)` xoá mẫu khi thêm dữ liệu thật; tạo hồ sơ thật đầu tiên thì xoá hồ sơ mẫu cùng dữ liệu của nó; nút "Xoá hết mẫu".
  - Sự kiện dùng `data-a` (click → đối tượng `A`), `data-c` (change), `data-f` (file), `data-i` (input). Form sửa chung: `form(title, fields, value, onSave, onDelete)`, xoá cần bấm 2 lần.
- Màn hình (thanh dưới): Tổng quan · Trận (Hôm nay / Sắp tới / Ghi bảng điểm) · Lịch sử · Sân · Mục khác (Hồ sơ, Bạn chơi & khách, Caddy, Túi gậy, Học & hướng dẫn, Sao lưu).
- Tính năng mới so với demo cũ:
  - Nhiều hồ sơ người chơi (thay giả định "Tôi"); dữ liệu tách theo hồ sơ.
  - Sửa/xoá: caddy (lỗi cũ đã sửa), bạn chơi (đổi tên tự cập nhật trong lịch sử), trận đã lưu (sửa từng ô điểm, ngày, giờ, caddy, ghi chú), trận sắp tới, hồ sơ, nhóm bạn.
  - Thông tin sân thật: par, yard tee Trắng, chỉ số khó, bảng tee + rating/slope, nguồn có link; tee mặc định Trắng, đổi được trong hồ sơ (tee khác = quy đổi theo tỷ lệ tổng yard, có ghi "ước tính").
  - Hình minh hoạ từng lỗ (SVG, sinh theo par/yard; nước/bunker là giả định, có dòng chữ "minh hoạ giả định").
  - Tư vấn lỗ theo luật: par, yard, độ khó, túi gậy, lịch sử lỗ, phong độ 3 lỗ gần nhất, ghi chú của sếp.
  - Trận sắp tới → kế hoạch: giờ ngủ/dậy/ăn/đến sân/khởi động tính từ giờ tee, lưu ý theo khung giờ, lỗ khó, bạn chơi, túi gậy/phụ kiện, dải 18 lỗ của sân; nút "Bắt đầu trận này".
  - **Đọc ảnh bảng điểm bằng Claude** ngay trong trang xem thử (capability `sample` của artifact, có hỏi phép người xem); ô chưa chắc viền cam; nhập tay luôn sẵn. **Hỏi Claude về lỗ này** (tư vấn có ngữ cảnh: túi gậy, lịch sử, ghi chú). Chỉ chạy trong trang artifact của claude.ai – bản PWA sẽ thay bằng Claude API qua backend.
  - Sao lưu: tải tệp JSON (capability `downloads`), sao chép mã/dán mã để khôi phục, khôi phục từ tệp.
  - Thêm sân mới bằng cách nhập par/yard/SI từ scorecard.
  - Biểu đồ: phong độ theo trận (có đường mục tiêu), theo sân, theo loại lỗ (par 3/4/5), theo khung giờ tee; đối đầu; lỗ hay mất điểm.
- Đã kiểm thử: chạy tự động bằng jsdom (mọi tab, bắt đầu/kết thúc trận, sửa caddy, thêm caddy xoá mẫu, đổi sân 13 sân × lỗ 18, tạo hồ sơ xoá mẫu) không lỗi; chụp màn hình 390 px bằng Playwright.


## 3b. Cập nhật bản 3 (02/12/2026, chiều)
**Đã làm**
- **Cài đặt người dùng** (Mục khác → Cài đặt người dùng): tên, năm sinh (dương lịch), "sinh trước Tết âm lịch?", HDC hiện tại, mục tiêu, tee, bật/tắt lời mời ủng hộ, ảnh.
- **Màu ứng dụng + logo theo mệnh** (ngũ hành nạp âm, quan niệm dân gian – chỉ tham khảo). Hàm `menh(year,beforeTet)` dùng bảng 30 nạp âm; `THEME` 5 hành; `applyTheme()` đổi biến CSS `--b/--b2/--r` và vẽ lại logo. Mặc định tuổi 1969 (Kỷ Dậu – Đại Trạch Thổ – mệnh Thổ). Các sếp: 1969 Thổ · 1975 Ất Mão – Đại Khê Thủy (Thủy) · 1976 Bính Thìn – Sa Trung Thổ · 1977 Đinh Tỵ – Sa Trung Thổ. Tệp logo 5 màu: `Logo/logo-{tho,thuy,kim,moc,hoa}.svg/png`.
- **Xưng hô "sếp"** thay "anh" trong toàn ứng dụng; các nút "Hỏi Claude" → **"Hỏi PHATECO Caddie"**.
- **Trận sắp tới:** ô tìm tên người chơi cùng (lọc ngay trong danh sách).
- **Bạn chơi:** tab theo nhóm + "Tất cả", biểu đồ điểm TB (sếp vs từng bạn), bảng trận chung / thắng / thua / hoà / chênh TB (gross, từ các trận đã lưu có cả hai người); xoá nhóm tự tạo.
- **Chế độ tập trung** (nút 🎯 ở đầu trang): ẩn thanh điều hướng, biểu đồ, dữ liệu mẫu, tư vấn lỗ kế tiếp và nút hỏi AI; chỉ còn ghi điểm + tư vấn lỗ hiện tại. Tự bật khi bắt đầu trận, tự tắt sau giờ tee + 4 giờ 30 phút (`EST_MIN=270`) hoặc khi kết thúc trận; sếp tắt được bất cứ lúc nào.
- **Đánh giá sau trận & mời ủng hộ:** bấm "Kết thúc & lưu" → 2 câu hỏi (trận đấu; PHATECO Caddie phục vụ) 4 mức + góp ý, kèm nhắc cảm ơn caddy thật. Chỉ khi chọn "Rất hài lòng" (mức cao nhất) mới hiện lời mời "mời Dũng một ly cà phê" – tối đa 1 lần/14 ngày, tắt được trong cài đặt. Mức 50.000 / 100.000 / 200.000 / tuỳ sếp → **mã VietQR động có sẵn số tiền** (tạo ngay trong máy theo chuẩn EMVCo, thư viện qrcode-generator 1.4.4 MIT nhúng sẵn), nút mở app ngân hàng (deeplink dl.vietqr.io: BIDV, VietinBank, MB, ACB, OCB), sao chép STK; nút "Cảm ơn em, để khi khác nhé". Ứng dụng KHÔNG xác minh được đã chuyển tiền – nút "đã nhận tấm lòng" chỉ để cảm ơn. Đánh giá lưu ở `S.feedback`, xem tại Sao lưu → Đánh giá & góp ý.
- Tài khoản nhận: BIDV 3210256468 – Nguyễn Đức Dũng (giải mã từ ảnh `About/QR N.D.Dung BIDV.jpg` bằng OpenCV, chạy offline). Tên hiển thị "Nguyễn Đức Dũng" lấy theo tên tệp – cần anh Dũng xác nhận.
- **OCR bảng điểm cũ chạy offline trên máy anh Dũng:** `Tools/ocr_bang_diem.py` (Tesseract 4.1.1 vie+eng + OpenCV; dữ liệu `vie.traineddata` tải từ GitHub tessdata_best về `~/tess` trong máy ảo Cowork), `Tools/nhan_dien_san.py` (đoán sân bằng cách so dãy yard in sẵn + từ khoá), kết quả: `Bang diem cu/Bang-diem-cu-OCR.md`, bộ nhớ đệm `Tools/ocr_cache.json`. Chạy nhiều lượt vì mỗi lệnh tối đa ~3 phút: `OCR_BUDGET=140 python3 Tools/ocr_bang_diem.py "Bang diem cu" "Bang diem cu/Bang-diem-cu-OCR.md" ~/tess`.
- Kết quả OCR: chữ in đọc tốt, **chữ/số viết tay không đọc được** (Tesseract không hợp chữ viết tay). Đã nhận ra sân của 16/20 ảnh: Vân Trì (5), Vũ Yên Đầm lầy (3, khớp 18/18 yard → xác nhận dữ liệu), Vũ Yên Hồ (2), Đồi Rồng (4), **Silk Path Đông Triều (2 ảnh – sân không nằm trong danh sách 7 sân)**; 4 ảnh chưa rõ (031026a, 041026, 221125a, "Bang diem golt").
- **Sửa dữ liệu Vân Trì theo bảng điểm in:** lỗ 9 = 509 yd, lỗ 15 = 318 yd (GolfPass ghi 506/303); tổng 6.032 yd khớp tee Regular.

**Tồn tại**
- Điểm từng lỗ và tên người chơi viết tay trên 20 ảnh chưa số hoá. Phương án: (a) anh Dũng nhập tay theo ảnh; (b) đính kèm ảnh vào chat để trợ lý đọc; (c) dùng nút "PHATECO Caddie đọc ảnh" trong ứng dụng (cần mạng, gửi ảnh cho Claude). Cả (b) và (c) không còn là offline.
- Silk Path Đông Triều chưa có trong `COURSES` (chưa tra dữ liệu thật).
- Deeplink ngân hàng chỉ dùng 5 mã app đã thấy trong tài liệu VietQR; Vietcombank/Techcombank chưa kiểm chứng mã app nên chưa đưa vào. Deeplink cần thử trên điện thoại thật.
- Màu theo mệnh: tính theo năm âm lịch; ai sinh tháng 1–2 dương lịch phải chọn đúng "sinh trước Tết".
- Lưu ý đạo đức: lời mời ủng hộ do nhân viên gửi tới lãnh đạo qua ứng dụng công ty – nên hỏi ý kiến lãnh đạo/quy định nội bộ trước khi bật cho tất cả; hiện đã giới hạn tần suất và có nút tắt.

**Kinh nghiệm**
- `classList.toggle(name, undefined)` sẽ đảo trạng thái – luôn ép kiểu boolean (`!!`).
- Giá trị lấy từ `<select>` là chuỗi: `"0"` vẫn là truthy → so sánh `=== "1"`.
- Tiến trình nền (`nohup … &`) trong device_bash bị dừng khi lệnh kết thúc → chia việc thành lượt < 3 phút, có bộ nhớ đệm.
- device_stage_files hay làm rớt kết nối với ảnh lớn; xử lý ngay trên máy anh Dũng bằng device_bash.

## 3c. Cập nhật bản 4 (02/12/2026, tối)
**Đã làm**
- **Mỗi điện thoại = 1 hồ sơ** (mỗi sếp một máy): bỏ danh sách hồ sơ, bỏ thêm/xoá hồ sơ.
- **Mệnh chạy ngầm:** không hiển thị mệnh/màu hợp/ghi chú màu ở bất kỳ đâu; app tự tính mệnh từ năm sinh (mọi năm, theo bảng nạp âm) và đổi màu + logo trong app. Biểu tượng trên màn hình chính (manifest) cố định màu Thổ – không đổi theo người được.
- **Xưng hô trong lời mời ủng hộ** (anh Dũng sinh 1977, hằng số `DUNG_YEAR`): sếp sinh trước 1977 → "em Dũng"; cùng 1977 → tên có "Hưởng/Huong" → "ông Dũng", còn lại "bạn Dũng"; sinh sau 1977 → "anh Dũng". Hàm `dungCall()` trong `src/v4.js`.
- Tiêu đề phụ: "Caddy riêng của sếp".
- **Túi gậy:** chọn hãng (Honma, Titleist, Callaway, TaylorMade, Ping, Mizuno, Srixon, Cleveland, XXIO, Yamaha, PXG, Cobra, Bridgestone, Wilson, Majesty, Epon, Ben Hogan, Odyssey, Scotty Cameron, Khác) + mẫu cho từng gậy, đặt nhanh một hãng cho cả bộ, **chụp ảnh để AI nhận diện** (cần kết nối AI; gậy chưa chắc được đánh dấu).
- **Sân:** khi chọn sân hiện biểu đồ điểm của sếp ở sân đó (số trận, TB, tốt nhất, đường phong độ) + biểu đồ 18 lỗ (gậy trên par TB, đỏ = hay mất gậy); ghi chú từng lỗ như cũ.
- **Người chơi cùng:** chip có nút × để bỏ, ô thêm tên mới (tự thêm vào danh sách bạn chơi) – ở màn Bắt đầu trận, trong trận đang chơi, và trong form Trận sắp tới.
- **Kết nối AI:** Mục khác → Cài đặt người dùng → *Kết nối PHATECO Caddie AI* (địa chỉ máy chủ + mã truy cập cá nhân). **Không có ô nhập khóa Claude API trên điện thoại** – theo quy tắc dự án số 4; khóa nhập ở máy chủ `backend/worker.js` (Cloudflare Worker, biến bí mật `ANTHROPIC_API_KEY`, `ACCESS_CODES`). Trong trang xem thử claude.ai thì dùng Claude trực tiếp.
- **Chuyên đề học** viết lại có nguồn: Strokes Gained (Broadie/Columbia, Titleist, Practical Golf), DECADE (Golf Digest, USGA PDF, GOLF.com), WHS (USGA), Luật Golf 2023 (USGA, R&A). Tra cứu 02/12/2026.
- **GitHub:** đã push https://github.com/nguyenducdungvn/ptc-golf-caddie (nhánh `main`): `src/`, `docs/` (PWA đã đóng gói, có `CNAME` = golf.phateco.vn, `.nojekyll`), `backend/`, `logo/`, `tools/make_pwa.py`, `build.py`, `README.md` (hướng dẫn cài lên iPhone/Android, gắn tên miền, cập nhật).
- PWA kiểm thử: manifest, biểu tượng, service worker, chạy khi tắt mạng – đạt (`test_pwa.js` ok=true).

**Tồn tại / anh Dũng cần làm**
1. **Bật GitHub Pages** (công cụ của em không có quyền gọi API Pages, trình duyệt tích hợp không kết nối được): repo → Settings → Pages → Deploy from a branch → `main` + `/docs` → Save → Custom domain `golf.phateco.vn` → Enforce HTTPS.
2. **DNS:** thêm bản ghi `CNAME golf → nguyenducdungvn.github.io` ở nơi quản lý tên miền phateco.vn.
3. Cài máy chủ AI theo `backend/README.md` (tạo khóa API + đặt hạn mức chi tiêu).
4. Công cụ OCR (`Tools/` trong thư mục máy anh) chưa đưa lên GitHub.
5. Mã truy cập AI nằm trong tệp sao lưu JSON của sếp – không gửi tệp sao lưu cho người khác.

**Kinh nghiệm**
- Proxy phiên làm việc chặn API GitHub Pages (403) → bật Pages phải làm tay.
- Playwright Node trong máy ảo cần `executablePath:/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`; test_pwa.js ghi ảnh ra thư mục cha của thư mục kiểm thử – xoá trước khi commit.
- Ghi đè hàm cũ bằng gán lại (`vCourse=function…`) hoạt động vì `render()` tra tên hàm lúc gọi.

## 3d. Cập nhật bản 5 (03/12/2026)
**Đã làm**
- **Xoá kết quả OCR cũ** (`Bang diem cu/Bang-diem-cu-OCR.md`, `Tools/ocr_cache.json`). **Đọc lại 20 ảnh đã crop bằng mắt**, phóng to chỗ khó, cộng từng 9 lỗ đối chiếu tổng ghi trên phiếu → `Bang diem cu/Bang-diem-cu.md` (18 trận; 031026a và 300826a là ảnh trùng phiếu). Quy ước: phiếu ghi số gậy trên par; **Δ = birdie (−1)** (suy từ tổng 6 phiếu); ô khoanh tròn tuỳ phiếu (ghi chú từng trận).
- **Dữ liệu sân từ phiếu in:** Đồi Rồng đủ 3 sân A/B/C → tổ hợp `DGLAB`, `DGLBC`, `DGLCA` (mã cũ `DGL` tự quy về `DGLAB`); Vân Trì: chỉ số khó + rating/slope theo phiếu (White 69.1/138); Đồ Sơn: chỉ số khó + White 69.5/130; Vũ Yên: sửa chỉ số khó 9 lỗ sau cả 2 sân; **thêm Silk Path Đông Triều** (`SPDT`, Faldo, White 71.6/142).
- **Dữ liệu mẫu = 18 trận thật** (`src/samples.js`). Trước khi nhận, ứng dụng xem từ góc của người xuất hiện nhiều nhất (Tùng). Thẻ “Sếp có trong các bảng điểm mẫu không?” ở Tổng quan → chọn tên → xác nhận → các trận có tên đó thành dữ liệu thật của sếp, người khác vào nhóm “Bạn chơi”, trận không có sếp bị xoá; HDC hồ sơ = HDC gần nhất trên phiếu. Có nút “Tôi không có trong danh sách”.
- **Trận chưa đủ 18 lỗ:** điểm chỉ tính lỗ đã chơi; biểu đồ phong độ chỉ dùng trận đủ 18 lỗ; thống kê theo sân/thời gian quy về 18 lỗ; đối đầu so trên các lỗ cả hai cùng chơi.
- **HDC ước tính** (WHS giản lược: score differential với CR/Slope tee Trắng, giới hạn net double bogey, bảng số trận 3–20) hiện trên Tổng quan – chỉ tham khảo.
- **Lời mời ủng hộ:** nguyên nhân “trận mới không hiện” là giới hạn 1 lần/14 ngày. Nay mặc định **mỗi trận** khi sếp chọn “Rất hài lòng”; cài đặt cho chọn Mỗi trận / 14 ngày / Không hiện.
- **Chọn người chơi cùng** (màn Bắt đầu trận và form Trận sắp tới): mỗi tên hiện luôn “x trận · thắng – thua – hoà”.
- **So sánh bạn chơi:** tab nhóm có nút **+** (thêm người ngay trong tab, hoặc chuyển người có sẵn vào nhóm) và **×** (xoá nhóm, trừ Bạn thân/Khách hàng thân); nút “+ Nhóm”; **biểu đồ đường 12 tháng gần nhất** (gậy trên par quy về 18 lỗ, sếp + tối đa 5 bạn); bảng trận/thắng/thua/hoà/chênh.
- **Chính tả:** thống nhất dùng **“caddie”** (R&A và USGA dùng “caddie” trong Luật Golf) – sửa toàn bộ giao diện và mã.
- Cải tiến khi tự dùng thử: nút “Điền par cho người chưa nhập ở lỗ này”; lịch sử ghi rõ số lỗ, bạn cùng chơi, nhãn “cần kiểm tra”, ảnh nguồn; người chơi chính trong trận mới mang tên sếp thay vì “Tôi”; thẻ dữ liệu mẫu gọn hơn.
- **Xuất bản:** anh Dũng đã bật GitHub Pages từ **gốc repo** (golf.phateco.vn đang chạy nhưng hiển thị README). Đã đổi `build.py` để xuất PWA ra **gốc repo** (index.html, sw.js, manifest, icons/, CNAME, .nojekyll) và bỏ thư mục `docs/`. Phiên bản 5.0.0.

**Tồn tại**
- 11 câu hỏi về tên/ngày trong `Bang diem cu/Bang-diem-cu.md` (Ngư, Tuấn/Tuân, Luận, Phước, Dương, Giang, Chất, người thứ 2 phiếu “golt 1”, ngày 2 phiếu không ghi, 031026 vs 031026b, T.Anh vs Văn Anh).
- 2 phiếu “Bang diem golt” độ phân giải thấp – vài tổng lệch 1–2 gậy.
- Rating/slope Vũ Yên in trên các phiếu không thống nhất (67.2/123 và 69.1/127 đổi chỗ giữa 2 sân).

**Kinh nghiệm**
- Đọc chữ viết tay: không dùng OCR; thu nhỏ ảnh còn 1.800 px trên máy anh Dũng → device_stage_files (lần này chạy tốt) → đọc từng ảnh, phóng to vùng khó, luôn cộng đối chiếu tổng.
- Bản PWA phục vụ ở gốc repo; nếu đổi nguồn Pages sang /docs phải sửa lại build.py.

## 3e. Cập nhật bản 6 (03/12/2026) – phiên bản 6.0.1
**Đã làm**
- **Sửa lỗi ô "+ Thêm" người chơi cùng hiện chữ mã JS** (nháy kép lồng trong onclick). Nay là ô nhập + nút `data-a="formAddName"`, có gợi ý tên (datalist `#dlNames`).
- **Lời mời ủng hộ:** thêm lựa chọn mức hiện: "Hài lòng trở lên" / "Chỉ khi Rất hài lòng" (`me().tipLv` 3/4, mặc định 4), bên cạnh tần suất Mỗi trận / 14 ngày / Không hiện.
- **Câu "do … phát triển":** sếp hơn tuổi anh Dũng (1977) → "em Dũng"; kém tuổi → "anh Dũng"; bằng tuổi → "Dũng" (`devCall()`). Nút cảm ơn vẫn theo xưng hô cũ (bạn/ông Dũng khi bằng tuổi).
- **Tên:** Ngư = A Ngư = Ngữ (gộp "Ngư"); T.Anh và Văn Anh là hai người khác nhau.
- **Đọc ảnh bảng điểm làm lại:** sau khi đọc hiện **bảng xác nhận**: bấm ô bất kỳ để sửa; tên người chơi có gợi ý "Có phải: …" (khớp không dấu + khoảng cách Levenshtein) hoặc đánh dấu tên mới; ô điểm chưa rõ **tô cam**; bấm "✅ Xác nhận & lưu" (còn ô cam thì phải bấm lần 2). **Nếu chọn trận đã lên kế hoạch** thì tên, sân, ngày điền sẵn, AI chỉ đọc điểm; lưu xong trận đó rời danh sách sắp tới; người mới tự vào danh sách bạn chơi.
- **Hướng dẫn lấy Claude API:** `HUONG-DAN-API-CLAUDE.md` (Console platform.claude.com → Billing, Limits, API keys; Worker; mã từng sếp; thu hồi). Cũng có mục thu gọn trong app (Cài đặt → Kết nối PHATECO Caddie AI) và cập nhật `backend/README.md`.
- **Hình minh hoạ lỗ:** vẫn là hình dáng minh hoạ (không có sơ đồ thật công khai); nhãn nay ghi rõ "par/yard thật" hay "giả định" theo độ tin cậy của sân. Muốn hình đúng thật cần yardage book/sơ đồ → anh nộp vào thư mục `San golf/`.
- **Thêm sân phía Nam (nguồn GolfPass, tra 02/12/2026):** The Bluffs Hồ Tràm `BLF` (thật, par 71, White 67.1/117); Vũng Tàu Paradise A+B/B+C/C+A `VTPAB/VTPBC/VTPCA` (một phần – SI ghép đôi chưa chắc); Tân Sơn Nhất A+B `TSNAB` (một phần, chỉ số khó 9 lỗ sau quy đổi số chẵn; dữ liệu C/D trên GolfPass trùng sân A nên chưa đưa); Thủ Đức VGCC East `VGE` (một phần – tổng yard lệch 37 so với GolfPass, 68.0/115) và West `VGW` (một phần – cộng từng lỗ 5.979 yd, GolfPass ghi 5.879). Tổng 23 sân/tổ hợp.
- **Thư mục `San golf/` trên máy anh** (D:\Cong-viec\03_Ung-dung\PHATECO Golf Caddie\San golf): mỗi sân một thư mục + `README - CACH NOP TAI LIEU SAN.md` (nộp gì, bảng hiện trạng sân nào thiếu). Sân chưa có dữ liệu: Royal Long Hải, Sonadezi Châu Đức, Sông Bé, Twin Doves, Long Thành. `Ds san golf/Du-lieu-san-golf.md` đã sinh lại từ `COURSES`.
- Kiểm thử: jsdom t.js/t2.js/t4.js không lỗi; Playwright chụp màn xác nhận; test_pwa ok=true. Đã push repo, cập nhật artifact.

**Tồn tại**
- Chưa thử đọc ảnh bằng AI thật trên golf.phateco.vn vì chưa có máy chủ Worker → cần anh làm theo HUONG-DAN-API-CLAUDE.md.
- Các tên chưa rõ khác (Tuấn/Tuân, Luận, Phước, Dương, Giang, Chất…) giữ nguyên như phiếu.
- Sân "Đồng Sông" (nếu có) chưa xác định – không tạo thư mục.

## 3f. Cập nhật bản 7 (03/12/2026) – PHATECO 6.1.0 + Smart Personal Caddie 1.0.0
**Đã làm – PHATECO (src/v7.js, đã push, golf.phateco.vn 6.1.0)**
- **Năm sinh mặc định khi nhận tên** ở thẻ “Sếp có trong các bảng điểm mẫu không?”: Ngư 1969, Tùng 1975, T. Anh 1976, Hưởng 1977 (`BIRTH_BY_NAME`, so khớp không dấu, bỏ dấu chấm/khoảng trắng). Ô năm sinh hiện ngay trong màn xác nhận, sửa được; sau này sửa ở Cài đặt người dùng.
- **Nhập bảng điểm trận cũ** (Trận → Ghi bảng điểm → tab “📚 Nhập trận cũ”, hoặc nút ở Lịch sử): chọn nhiều ảnh một lần → hàng chờ “Phiếu x/y”; mỗi phiếu AI đọc (nếu có kết nối) hoặc nhập tay → bảng xác nhận → “Xác nhận & lưu” → tự sang phiếu sau; “Bỏ qua phiếu này”. Bắt buộc ngày chơi (không cho ngày tương lai). Ô **HDC từng người** trên phiếu (AI cũng đọc HDC).
- **Trận trùng** (cùng ngày + sân): hỏi “Cập nhật trận đã có” (thay điểm người trùng tên, thêm người mới) hoặc “Lưu thành trận riêng”.
- **Cập nhật dữ liệu sau khi lưu** (`refreshDB`): thêm bạn chơi mới, HDC bạn chơi = HDC trên phiếu mới nhất, HDC của sếp cập nhật nếu phiếu có HDC sếp mới nhất theo ngày, sắp lại lịch sử theo ngày, lưu localStorage. Biểu đồ/đối đầu tính lại tự động.
- Kiểm thử Playwright (claim Tùng → 1975; ánh xạ 4 tên; nhập 2 phiếu; trùng → gộp; lưu lại sau tải) không lỗi JS.

**Đã làm – Smart Personal Caddie (repo nguyenducdungvn/smart-caddie, nhánh main)**
- Tên “Smart Personal Caddie” (sửa “Personnal” → “Personal”; tên ngắn “Smart Caddie”). Logo mới `brand/logo.svg/png`: ghim định vị + bóng golf có đường dữ liệu + tia sáng AI.
- Dùng chung `src/` với PHATECO + lớp `brand/smart.js`; `build.py` đổi tên, xưng hô sếp → bạn, bỏ bảng điểm thật/tên người PHATECO, dữ liệu mẫu ngẫu nhiên, màu xanh khi chưa có năm sinh, phần Kết nối AI chỉ ghi “liên hệ Dũng – 0983 041 223”. `CNAME` = caddie.gieomamsuckhoe.com. Worker riêng `backend/worker.js` (mặc định cho phép caddie.gieomamsuckhoe.com). Đồng bộ mã mới: `tools/sync_from_ptc.sh`.

**Tồn tại / anh Dũng cần làm**
- GitHub Pages cho smart-caddie: Settings → Pages → Deploy from branch `main` / root → Custom domain `caddie.gieomamsuckhoe.com` → Enforce HTTPS (API Pages bị proxy chặn).
- Cloudflare (nddzungx@gmail.com): DNS `CNAME caddie → nguyenducdungvn.github.io` (DNS only); Worker `ptc-golf-ai` và `smart-caddie-ai`; tự nhập Secret `ANTHROPIC_API_KEY`, `ACCESS_CODES`.
- Lời mời ủng hộ còn bật trong Smart Caddie – cần quyết định giữ hay bỏ với khách ngoài.


**Bổ sung bản 7 (6.2.0 / Smart 1.1.0)**
- Logo Smart Caddie thêm **cờ golf trên green** (nhận ra ngay là golf); tên dưới biểu tượng điện thoại “Smart Golf”; tiêu đề phụ “Caddie golf riêng của bạn”.
- App gửi kèm **mã máy ẩn danh** (`devId()`, localStorage `caddie-dev-id`, không nằm trong tệp sao lưu). Lỗi từ máy chủ hiện thông báo tiếng Việt (`AI_ERR`).
- Worker: log theo người + máy; nếu gắn KV `CADDIE_KV`: giới hạn `MAX_DEVICES` (2) máy/mã, `DAILY_LIMIT` (80) lượt/ngày, `/stats?admin=` xem thống kê, `/reset?admin=&who=` xoá máy cũ khi đổi điện thoại. Hướng dẫn: backend/README.md mục “Biết mã của ai bị lộ”.
- **Kết nối AI gọn (6.2.1 / Smart 1.1.1):** bỏ hết hướng dẫn lấy API trong app (cả thẻ “Hướng dẫn cài AI” của v6). Chỉ còn dòng “Liên hệ Dũng – SĐT 0983 041 223 để nhận mã kết nối” + ô **Mã kết nối**. Địa chỉ máy chủ điền sẵn: `https://ptc-golf-ai.nddzungx.workers.dev` / `https://smart-caddie-ai.nddzungx.workers.dev` (giấu trong “Nâng cao”) → **Worker phải đặt đúng hai tên này**.
- Một mã truy cập dùng được trên nhiều máy (mặc định tối đa 2 khi có KV). Khóa Claude API là một khóa duy nhất trên máy chủ, không ai cầm.

## 3g. Cập nhật bản 8 (03/12/2026) – PHATECO 6.3.0 + Smart Personal Caddie 1.2.0
**Vấn đề anh Dũng báo:** chụp thử 1 ảnh nhưng AI không nhận diện được; ảnh đại diện không cho chọn phần khuôn mặt; cần chạy được khi mạng yếu.

**Nguyên nhân tìm được (không xem được log Cloudflare, không có mã thật để thử – từ môi trường của em không gọi được *.workers.dev):**
- Ảnh gửi đi 1.800 px JPEG 0,8 → thường 0,5–1,3 MB base64; không có tiến trình, không hẹn giờ, không gửi lại → mạng yếu thì treo hoặc lỗi chung "lỗi".
- Ảnh không giải mã được (HEIC, ảnh hỏng) → hàm `shrink` không có `onerror`, không báo gì.
- Phân tích JSON từ AI giòn (có ``` hoặc dấu phẩy thừa là hỏng); lỗi chỉ hiện mã khó hiểu.
- Worker `max_tokens` 1500 và không trả lý do lỗi của Claude → không biết vì sao hỏng.
- (Lỗi khác tìm thêm) Nút **Hỏi PHATECO Caddie** trong trận chỉ hiện ở trang artifact (`CAP.ai`), không hiện khi kết nối bằng mã; **sửa một ô điểm là cả trang vẽ lại, nhảy về đầu trang, mất bàn phím**.

**Đã làm – tệp mới `src/v8.js` (thêm vào SRC của cả hai build.py, dấu `/*V8*/` trong shell.html; `__VER__` thay bằng số phiên bản):**
- Đọc ảnh: `createImageBitmap(imageOrientation:"from-image")` → dự phòng `Image`; lỗi giải mã báo "ảnh HEIC/ảnh hỏng – chụp lại bằng 📷". `shrink` cũ được thay (có báo lỗi, nén theo mạng).
- Nén thích ứng `IMG_LV`: bình thường 1.568 px/≤450 KB; mạng yếu (navigator.connection 2g/3g/saveData/downlink<1,5) 1.280 px/≤240 KB; gửi lại 1.024 px/≤140 KB. 1.568 px là cạnh tối ưu của Claude (lớn hơn cũng bị thu nhỏ).
- **Khung cắt ảnh dùng chung** `openCrop(file|src, "face"|"doc", ok, huỷ)`: *face* – vòng tròn, kéo ảnh, thanh phóng to + 2 ngón, xoay → ảnh đại diện 320 px ≤70 KB; *doc* – kéo 4 góc/kéo cả khung, xoay, "Cả ảnh" → ảnh bảng điểm. Ảnh đại diện: form có xem trước tròn, ✂️ Chỉnh lại, Xoá ảnh.
- **Gửi AI** bằng XHR: thanh tiến trình tải lên → "đang đọc phiếu", hẹn giờ theo dung lượng (70 s + ~8 KB/s, tối đa 240 s); lỗi mạng/quá giờ/5xx → **tự gửi lại ảnh nhỏ hơn 1 lần**; JSON hỏng → hỏi lại 1 lần; **mất mạng → giữ ảnh, tự gửi khi có sự kiện `online`** (và thử lại mỗi 45 s, tối đa 6 lần); nút "🔁 Gửi lại". Thông báo lỗi tiếng Việt `AI_MSG` + chi tiết `detail` từ máy chủ.
- `aiAsk` viết lại một lớp duy nhất (thay chuỗi bọc v4/v7); `A.aiRead` viết lại: chụp xong + cắt xong **tự gửi đọc**; prompt mới (bỏ cột OUT/IN/TOTAL, Δ = birdie, tự cộng kiểm tổng → `total_ok`, đọc luôn HDC); lọc số ngoài 1–15; đọc xong cuộn tới bảng kết quả.
- Ô điểm (ghi bảng điểm + sửa trận trong lịch sử) cập nhật **tại chỗ**, không vẽ lại trang; gõ 1 chữ số (2–9) hoặc 2 chữ số tự sang ô kế. `render()` giữ vị trí cuộn khi vẫn ở cùng màn hình.
- Bắt đầu trận: chỉ hiện 8 người hay chơi cùng nhất (+ người đã chọn) và nút "Xem tất cả (N)"; ô tìm tên vẫn tìm toàn bộ.
- Hướng dẫn sử dụng trong app (Mục khác → **Hướng dẫn & học**, 12 mục) + thẻ "Mới dùng ứng dụng?" ở Tổng quan (`S.guideSeen`). Thông báo (toast) dài hiện lâu hơn.
- Sửa `app.js`: nút Hỏi PHATECO Caddie dùng `aiReady()`; `v4.js`: lỗi tư vấn lỗ hiện lý do.
- **Worker** (`backend/worker.js` cả hai repo): `max_tokens` 4000 khi có ảnh, lời dặn hệ thống, trả `stop` và `detail` lỗi Claude, chặn ảnh >~5 MB (`image_too_large`), nhận PNG, biến tuỳ chọn **`MODEL_VISION`**, log KB ảnh + token + stop. App mới vẫn chạy với Worker cũ. Hướng dẫn cập nhật ở cuối `backend/README.md`.
- **Tài liệu:** `HUONG-DAN-SU-DUNG.pdf` ở gốc mỗi repo (10 trang, có ảnh màn hình) → link https://golf.phateco.vn/HUONG-DAN-SU-DUNG.pdf và https://caddie.gieomamsuckhoe.com/HUONG-DAN-SU-DUNG.pdf; bản sao trong thư mục máy `Huong dan su dung/`. Công cụ dựng lại + kiểm thử: `tools/guide/` (cap.py chụp màn hình, make_guide.py tạo PDF, test_v8.py kiểm thử, make_test_images.py).
- **Kiểm thử** (Playwright, máy chủ AI giả lập, 390 px): 21/21 đạt ở cả hai bản – cắt + lưu + xoá ảnh đại diện; HEIC hỏng báo lỗi; không mã AI; có mã → tự đọc, ảnh 96 KB; điền điểm + HDC; báo tổng lệch; sửa ô không nhảy trang + tự sang ô kế; lỗi mạng → gửi lại 56 KB; mất mạng → chờ → có mạng tự gửi; lưu trận; nhập trận cũ hàng chờ; kiểm tra kết nối; túi gậy. Không lỗi JS.
- Đã push: ptc-golf-caddie `2f4667e` (6.3.0), smart-caddie `42e79a5` (1.2.0).

**Tồn tại / anh Dũng cần làm**
1. **Dán lại mã Worker mới** cho `ptc-golf-ai` và `smart-caddie-ai` (backend/README.md, mục "Cập nhật mã máy chủ ngày 03/12/2026"). Không bắt buộc nhưng nên làm để thấy lý do lỗi nếu còn.
2. **Thử lại trên điện thoại thật** với ảnh bảng điểm thật: nếu vẫn lỗi, chụp màn hình dòng báo lỗi (nay có mã + lý do) và xem Worker → Logs.
3. Chưa thử được trên iPhone/Android thật: kéo 4 góc, 2 ngón phóng to, `createImageBitmap` trên Safari cũ (đã có dự phòng).
4. Nếu chữ viết tay vẫn đọc kém: đặt `MODEL_VISION = claude-opus-5-5` (đắt hơn) và theo dõi chi phí.

## 3h. Cập nhật bản 9 (04/12/2026) – PHATECO 6.4.0 + Smart Personal Caddie 1.3.0
**Yêu cầu anh Dũng:** so sánh với vHandicap; ô tip chỉ hiện khi rất hài lòng với caddie (trận từ hài lòng trở lên); bản ngoài thêm tiếng Anh + chuyển đổi, tip PayPal (ndd.phateco@gmail.com), khách tự nhập khóa API, nút xin gia hạn mã; rà soát và đẩy cả hai bản.

**Đã làm – mã chung `src/v9.js` (thêm `/*V9*/` vào shell.html và SRC của cả hai build.py)**
- **Điều kiện lời mời ủng hộ (mặc định):** câu 2 (PHATECO/Smart Caddie phục vụ) = *Rất hài lòng* **và** câu 1 (trận đấu) ≥ *Hài lòng*. Nhãn câu 1 đổi: Chưa như ý / Tạm ổn / **Hài lòng** / Tuyệt vời. Cài đặt `tipLv`: "4" = mặc định trên; "3" = Caddie từ Hài lòng trở lên. Tần suất `tipOn` 1/14/0 như cũ. Hàm `tipOk(R)`.
- **Hạn dùng mã kết nối:** Worker trả `who`/`until` (và lỗi `expired`); app lưu `S.ai.until/who/expired`. Còn ≤7 ngày hoặc hết hạn → thẻ ở Tổng quan + trong Kết nối AI; nút **📩 Xin gia hạn** mở bảng gửi email (PHATECO: nddung@phateco.com, Smart: ndd.phateco@gmail.com), SMS, Zalo (sao chép rồi mở zalo.me/0983041223), đồng thời gọi `POST /renew`. Nội dung có tên mã, hạn cũ, 4 ký tự cuối mã, mã máy – không gửi cả mã.
- **HDC ước tính** dùng rating/slope của **đúng tee đã đánh** (trước luôn dùng tee Trắng). Thêm rating/slope tee Xanh theo vHandicap (`VHC_BLUE`): Ruby Tree 71.6/134, Dragon B+C 72.1/134, Vinpearl Marsh 73.9/141; Vân Trì 72/143 và Silk Path 73.9/147 khớp dữ liệu cũ.
- Lịch sử đánh giá hiện tip theo đơn vị (đ hoặc $).

**Worker (`backend/worker.js` cả hai repo):** `ACCESS_CODES` dạng `ten:MA[:YYYY-MM-DD]`; hết hạn → 403 `expired`; `/renew` ghi KV `renew:<ten>` (xem ở `/stats`: `han_dung`, `het_han`, `xin_gia_han`); nhận `lang` → system prompt tiếng Anh. Đã thử bằng Node (mã hết hạn, còn hạn, không hạn, renew, mã sai, stats).

**Smart Caddie riêng (`brand/v9s.js`, `brand/i18n.js`, `brand/en.tsv`)**
- **Tiếng Anh + chuyển đổi:** nút EN/VI ở đầu trang và thẻ "Ngôn ngữ / Language" ở Mục khác; lưu `smart-caddie-lang`; mặc định theo ngôn ngữ máy (vi → Tiếng Việt, khác → English). Dịch bằng từ điển ~1.000 cụm (`brand/en.tsv`, thay cụm dài trước, không cắt giữa từ, chỉ dịch chữ hiển thị/placeholder/title – không đổi dữ liệu người dùng). Chèn SAU bước đổi "sếp→bạn" trong build.py. Câu hỏi AI kèm yêu cầu trả lời tiếng Anh + Worker nhận `lang`.
- **Tip PayPal (chỉ khi tiếng Anh):** $3 / $5 / $10 / tự nhập ($1–500) → nút "Pay with PayPal" (link `cgi-bin/webscr?cmd=_xclick&business=ndd.phateco@gmail.com&currency_code=USD`), "Copy PayPal email", vẫn có lựa chọn VietQR. Lưu tip với `cur:"USD"`.
- **Khóa Claude API riêng của khách:** Cài đặt → Cách kết nối AI → "Khóa Claude API của tôi": ô khóa (localStorage `smart-caddie-own-key`, **không** nằm trong `S` nên không vào tệp sao lưu), chọn model (Sonnet/Opus/Haiku 5.5), gọi thẳng `api.anthropic.com` với `anthropic-dangerous-direct-browser-access: true`, báo lỗi khóa sai/hết tiền, nút xoá khóa. Có cảnh báo đặt hạn mức chi tiêu.
- Đầu trang hẹp: tiêu đề xuống dòng, nút EN/VI gọn (đo 360/390 px không tràn).

**Kiểm thử:** `tools/guide/test_v9.py <repo> ptc|smart` (Playwright, máy chủ AI + Anthropic giả lập): PHATECO 14/14, Smart 40/40 (vi-VN + en-US); test_v8 21/21; quét 13 màn hình + ~40 nút/form không lỗi JS. Chữ tiếng Việt còn sót ở giao diện tiếng Anh chỉ là tên riêng (sân, người, "Dũng").

**Câu hỏi anh Dũng: "mã tôi cấp hết hạn, đổi thời gian thì giá trị cũ dùng tiếp được không?"** – Có, với Worker mới: chỉ sửa ngày trong `ACCESS_CODES` rồi Deploy; mã giữ nguyên, khách không nhập lại, dữ liệu trên máy không mất. Worker cũ (đang chạy) chưa có hạn dùng – mã không bao giờ tự hết hạn cho đến khi anh xoá. Khóa Claude API (sk-ant-…) thì không tự hết hạn; chỉ dừng khi bị thu hồi hoặc hết tiền trả trước.

**So sánh với vHandicap (tra 04/12/2026, nguồn: trang App Store của vHandicap Golf + ảnh màn hình anh gửi)**
- vHandicap mạnh ở phần cộng đồng mà mình không cạnh tranh: hệ thống handicap quốc gia được VGA công nhận theo WHS, bạn cùng flight xác thực điểm, chứng chỉ handicap, xếp hạng, livescore, giải đấu, CLB, mạng xã hội, Yard Book (gói trả phí).
- PHATECO Caddie / Smart Caddie vượt ở phần cá nhân: tư vấn từng lỗ theo túi gậy + lịch sử lỗ + ghi chú riêng; AI đọc bảng điểm viết tay (kể cả phiếu ghi số trên par, ký hiệu Δ) và nhập hàng loạt trận cũ; đối đầu chi tiết với từng bạn chơi theo lỗ chung (thắng–thua–hoà, chênh quy 18 lỗ, biểu đồ 12 tháng, nhóm Bạn thân/Khách hàng thân); lỗ hay mất điểm, phong độ theo loại lỗ và khung giờ tee; kế hoạch trước trận; chế độ tập trung; chạy khi mất mạng; dữ liệu chỉ trên máy.
- Gợi ý tận dụng: vHandicap là nguồn rating/slope theo tee đáng tin (đã dùng cho tee Xanh); có thể làm "nhập từ ảnh lịch sử vHandicap" (ngày, sân, tee, gross) để đồng bộ phong độ.

**Tồn tại / anh Dũng cần làm**
1. Dán lại `backend/worker.js` vào **ptc-golf-ai** và **smart-caddie-ai** (để có hạn dùng + `/renew` + tiếng Anh). Muốn đặt hạn: thêm `:YYYY-MM-DD` sau mã trong `ACCESS_CODES`.
2. Kiểm tra **ndd.phateco@gmail.com là email đăng ký PayPal** và tài khoản nhận được tiền (tài khoản PayPal Việt Nam có thể bị giới hạn nhận thanh toán) – bấm thử "Pay with PayPal" $1 từ tài khoản khác. Em chưa thử được thanh toán thật.
3. Khách dùng khóa riêng: chưa thử với khóa thật (môi trường của em không gọi được api.anthropic.com).
4. ~~Sân Sono Felice~~ – đã thêm ở bản 10 (dữ liệu web, cần bảng điểm in để xác nhận).
5. Sếp Tùng đánh tee **Xanh** trên vHandicap → nên đặt Tee hay đánh = Xanh trong Cài đặt để HDC ước tính sát vHandicap.
6. Bản dịch tiếng Anh là dịch theo cụm – câu ghép số + chữ đôi chỗ chưa tự nhiên (vd "1 rounds"); sửa trong `brand/en.tsv` rồi build lại.

## 3i. Cập nhật bản 10 (04/12/2026) – PHATECO 6.5.0 + Smart Personal Caddie 1.4.0
**Yêu cầu:** thêm sân Sono Felice (tự tìm trên mạng); khi gặp sân chưa có thì tự tìm, người dùng xác nhận rồi tự bổ sung; dán mã Worker giúp hoặc hướng dẫn chi tiết.

**Đã làm**
- **Sân Sono Felice – Ocean/River** (`SFOR`, conf partial): par 71, yard tee Trắng 5.996, chỉ số khó theo GolfPass River/Ocean (lỗ 18 bỏ trống → suy ra 16); Blue 71.5/139 theo vHandicap, Black 74.9/142 & White 69.3/132 theo dòng Metrics GolfPass. Hole19 ghi bảng khác (par 72, 6.634 yd Black) – cần bảng điểm in để xác nhận thứ tự 2 sân 9 lỗ. Tra cứu 04/12/2026. Tổng 24 sân/tổ hợp.
- **`src/v10.js` – Tìm sân mới:** tab Sân có nút **🔎 Tìm sân mới** / **✍️ Nhập tay**. Tìm bằng AI có tìm kiếm web (`aiAsk(..., {web:true})` → Worker thêm `web_search_20250305`), trả JSON (tên, CLB, địa điểm, tối đa 3 tổ hợp 18 lỗ: par/yard/SI/tee, ghi chú mâu thuẫn, nguồn). **Bảng xác nhận** sửa được mọi ô, tổ hợp thiếu số tự bỏ chọn; bấm "Đúng, thêm sân" → `S.customCourses` (conf partial, ghi nguồn + ngày; có nút gửi email cho Dũng để đưa vào danh sách chung). Cảnh báo khi tên gần giống sân đã có. Không có AI → mở Google tìm scorecard hoặc nhập tay. Sân tự thêm xoá được nếu chưa có trận.
- **Đọc ảnh bảng điểm:** prompt xin thêm `course_name`; sân trên phiếu không có trong danh sách → thẻ "Sân trên phiếu là … chưa có trong danh sách" với nút **🏌️ Lấy thông tin sân từ ảnh này** (đọc hàng PAR/YARD/HDCP in sẵn, conf real) và **🔎 Tìm sân mới**; xác nhận xong phiếu tự chọn sân mới.
- **Worker** (cả hai repo): `web` → công cụ tìm kiếm web, `max_tokens` 4000, xử lý `pause_turn` (tối đa 3 lượt, gộp chữ các lượt), log `web` + `searches`. Thử bằng Node.
- **Smart, khóa riêng:** gọi thẳng Claude cũng có công cụ tìm web + `pause_turn`; lớp "trả lời tiếng Anh" chuyển ra ngoài cùng (trước đây đường khóa riêng bỏ qua). Từ điển en.tsv thêm chữ v10.
- Kiểm thử: `tools/guide/test_v10.py` (PHATECO 12/12, Smart 13/13), test_v8/test_v9 vẫn đạt.

**ĐÃ DÁN WORKER (04/12, chiều):** cả `ptc-golf-ai` và `smart-caddie-ai` đã chạy mã mới (kiểm: `/` → not_found, `/renew` mã giả → bad_code; biến/KV giữ nguyên). Cách làm được: trình soạn Cloudflare không nhận dán từ clipboard và API `/workers/scripts/.../content` bị chặn 403 từ trang; dùng đúng lệnh của nút Deploy: `window.fetch(PUT /api/v4/accounts/<id>/workers/services/<tên>/environments/production?include_subdomain_availability=true)` với FormData `worker.js` + `metadata` (compatibility_date, observability, bindings dạng `{name,type:"inherit"}` cho secret + kv_namespace có namespace_id, main_module). `smart-caddie-ai` vẫn **chưa có ADMIN_CODE** (/stats chưa dùng được). Claude Console chưa đăng nhập trong trình duyệt của app → bật Web search còn chờ anh Dũng.

**Claude Console (kiểm tra 05/12/2026, tổ chức "PTC_Meeting", nddung@phateco.com):** Web search + web fetch đang bật (không giới hạn tên miền); số dư $179.91; hạn mức chi tiêu $100/tháng (tổ chức và workspace Default) – anh Dũng **giữ $100**. Khóa: `ptc-golf` (đang dùng, hết hạn **02/01/2027**), `helium` (chưa dùng lần nào, hết hạn 02/01/2027 – chưa rõ là của smart-caddie-ai hay dự án khác), `LBK` (dự án khác, hết hạn 01/01/2027). Khóa **không gia hạn được** (menu chỉ có Xem mức dùng/chi phí, Tạm tắt, Xoá) → phải tạo khóa mới và thay `ANTHROPIC_API_KEY` ở cả hai Worker trước 02/01/2027. Anh Dũng quyết định để sau, xem các sếp có dùng không rồi mới thay khóa.

**Ghi chú cũ:** em đã vào được dashboard Cloudflare (đã đăng nhập nddzungx@gmail.com, thấy 2 Worker) nhưng kết nối tới trình duyệt trên máy anh bị rớt khi mở trình soạn mã → chưa dán được; đã gửi anh hướng dẫn từng bước. Lần sau: nếu tự làm, mở trang Edit code, lấy mã từ link raw GitHub bằng fetch trong trang rồi dán qua clipboard; ACCESS_CODES là Secret – không xem lại được giá trị, anh phải giữ bản danh sách mã riêng.

**Anh Dũng cần làm thêm:** bật **Web search** trên Claude Console (Settings → Privacy) – nếu không, nút "Tìm trên mạng" báo lỗi; dán Worker mới (đã gồm cả phần bản 9).

## 4. Lỗi tìm thấy ở demo cũ (golf-demo.html)
- Caddy chỉ thêm/xoá, không sửa được → đã làm form sửa.
- Biến toàn cục nạp chồng nhiều lần (vFr khai báo hai lần, hàm bọc nhiều lớp) → khó bảo trì; viết lại.
- Điểm dưới par bị kẹp về 0 trong chuỗi `s`; biểu đồ theo lỗ dùng `s` → sai với birdie. Bản mới chỉ dùng điểm tuyệt đối.
- Giả định một người "Tôi"; dữ liệu bạn chơi cố định; "Kết thúc & lưu" không xác nhận.
- Par/yard 9 sân thật là ước tính (scale từ sân giả). Bản mới dùng scorecard công khai thật.

## 5. Tồn tại / chưa làm (cập nhật bản 6)
- Máy chủ AI (Cloudflare Worker) chưa cài → app dùng tư vấn theo luật có sẵn; đọc ảnh chỉ chạy trong artifact claude.ai.
- Scorecard in còn thiếu: Long Biên (sân C mâu thuẫn par), King's Course, Sky Lake, Vũ Yên (rating/slope lệch), Silk Path, Vũng Tàu Paradise, Tân Sơn Nhất (A/B, C/D), VGCC West, và các sân miền Nam chưa có dữ liệu.
- Chỉ có tee Trắng theo từng lỗ; tee khác quy đổi tỷ lệ. Hình lỗ là minh hoạ; chưa GPS/thời tiết thật.
- Chưa đăng nhập @phateco.com, chưa Google Sheet (dữ liệu ở máy + sao lưu tệp JSON).
- 2 phiếu "golt" độ phân giải thấp lệch 1–2 gậy.

## 6. Kiến trúc mục tiêu
```
Điện thoại sếp (PWA golf.phateco.vn, offline-first, localStorage)
  ├─ Sao lưu/khôi phục tệp JSON (đổi máy)
  └─ (tuỳ chọn) Google Sheet trong Drive CỦA SẾP
Cloudflare Worker (backend/worker.js): giữ khóa Claude, mã truy cập từng sếp, hạn mức
```

## 7. Lộ trình đề xuất
- **Ngay tiếp theo (bản 9):** anh Dũng dán Worker mới cho cả hai máy chủ → thử nút Xin gia hạn (đặt một mã thử hạn hôm qua) → thử PayPal $1 → gửi link Smart Caddie (tiếng Anh) cho 1–2 khách nước ngoài.
- **Ngay tiếp theo (bản 8):** anh Dũng dán Worker mới → thử chụp bảng điểm thật trên điện thoại (cả mạng 4G yếu) → gửi PDF hướng dẫn + lời giới thiệu cho 4 sếp, phát mã kết nối.
- **Ngay tiếp theo (bản 7):** phát mã cho 3 sếp còn lại; thử đọc ảnh bảng điểm thật + nhập trận cũ trên điện thoại; xem /stats sau vài ngày; kiểm tra Smart Caddie với mã khách thật; tra dữ liệu sân Đà Nẵng/Hội An.
- Tiếp theo: anh Dũng cài Worker → thử đọc ảnh thật và tư vấn lỗ trên điện thoại 1–2 sếp.
- Nộp scorecard/sơ đồ các sân hay chơi vào `San golf/` → cập nhật số liệu và hình lỗ thật.
- Sau đó: Google Sheet + đăng nhập; thời tiết.

## 8. Quyết định đã chốt (03/12/2026) và câu hỏi còn lại
**Đã chốt**
- Mời ủng hộ: Smart Caddie (khách ngoài) giữ giống PHATECO. Bản PHATECO: anh Dũng **chưa hỏi ý lãnh đạo** – giữ nguyên vì sếp tự tắt được (Cài đặt → “Không hiện”).
- Người dùng PHATECO: 4 sếp (Ngư 1969, Tùng 1975, T. Anh 1976, Hưởng 1977); có thêm sẽ báo.
- Claude API: anh Dũng giữ, ngân sách dự kiến ≤ 50 USD/tháng → đặt Limits trên Claude Console ở mức này.
- PHATECO dùng Google Workspace @phateco.com → giai đoạn đăng nhập/Google Sheet dùng Workspace.
- Logo PHATECO hiện tại: duyệt.
- Sân ưu tiên lấy scorecard: **Hồ Tràm** (The Bluffs, có thể cả Hồ Tràm Strip), **Vũng Tàu** (Paradise), các sân **Đà Nẵng và Hội An** (chưa có trong COURSES – cần tra).

**Còn hỏi**
1. Tên chủ tài khoản BIDV hiển thị đúng “Nguyễn Đức Dũng”?
2. Đà Nẵng/Hội An cụ thể là sân nào (BRG Đà Nẵng, Montgomerie Links, Ba Na Hills, Hoiana Shores…)?

**Hạ tầng Cloudflare (tài khoản nddzungx@gmail.com)**
- Đã tạo DNS `CNAME caddie.gieomamsuckhoe.com → nguyenducdungvn.github.io` (DNS only) ngày 03/12/2026.
- Tên miền phateco.vn KHÔNG nằm trong tài khoản này (golf.phateco.vn quản lý ở nơi khác).
- Worker `smart-caddie-ai`: đã tạo, đã chạy mã mới (trả `{"error":"not_found"}` ở /). KV `caddie-kv` (id dc260a05…) đã tạo lại và nối biến `CADDIE_KV` (03/12/2026). Lần anh Dũng tạo KV trước đó không thành công (danh sách KV rỗng).
- **Sự cố 03/12:** khóa Claude bị dán nhầm vào ô *tên* biến (hiện chữ rõ trong dashboard) → phải thu hồi khóa trên Claude Console, xoá biến sai, tạo biến `ANTHROPIC_API_KEY` với khóa mới (dán vào ô *Value*). Còn thiếu `ADMIN_CODE`.
- Worker `ptc-golf-ai`: đã tạo, mã mới chạy đúng (kiểm: / → not_found, mã giả → bad_code). KV riêng `ptc-kv` (id 8ba8ec…) đã nối `CADDIE_KV`. Biến ANTHROPIC_API_KEY / ACCESS_CODES / ADMIN_CODE đã nhập; **03/12/2026 anh Dũng kết nối thử 1 sếp thành công** (Kiểm tra kết nối ✅).
- Kinh nghiệm: trình soạn mã Cloudflare (VS Code web) treo khi gõ tự động đoạn dài và tự chèn ngoặc → để anh Dũng tự dán mã từ link raw GitHub.

## 9. Kinh nghiệm (tổng kết đến bản 9)
- **Cấu trúc mã:** `src/` nhiều tệp (shell.html, courses.js, samples.js, app.js, features.js, v4.js, v5.js, v6.js) → `python3 build.py <phiên bản>` ghép + đóng gói PWA ra gốc repo. Mở rộng bằng cách khai báo lại hàm (khai báo sau thắng) hoặc bọc `var _f=f; f=function(){…}`. Sự kiện qua thuộc tính `data-a/data-c/data-f/data-i` – **không viết onclick nội dòng có chuỗi** (lỗi nháy kép bản 5).
- **Kiểm thử trước khi đẩy:** jsdom (t.js, t2.js, t4.js trong thư mục làm việc; tiến trình jsdom có thể treo vì timer – đặt timeout), Playwright chụp 390 px, `test_pwa.js` phải ok=true (cần `executablePath` chromium). Xoá ảnh pwa_test_*.png trước khi commit.
- **Xuất bản:** GitHub Pages phục vụ gốc repo (CNAME golf.phateco.vn, .nojekyll); proxy chặn API Pages → anh tự bật Pages. Artifact claude.ai slug `55bd9a6d-3e40-4347-8752-0b4f0735ea40`, capability `downloads`, `sample{images:true}`.
- **Dữ liệu sân:** mỗi sân trong `COURSES` có `conf` + `src`; GolfPass là nguồn tốt nhất cho từng lỗ nhưng hay sai/trùng ở sân nhiều tổ hợp và chỉ số khó ghép đôi → luôn cộng kiểm tổng yard, ghi "partial" khi lệch. Bảng điểm in của sân là chuẩn.
- **Ảnh viết tay:** không dùng OCR; thu nhỏ 1.800 px trên máy anh → device_stage_files → đọc bằng mắt, cộng đối chiếu tổng. Δ = birdie.
- **Máy anh Dũng:** thư mục `D:\Cong-viec\03_Ung-dung\PHATECO Golf Caddie` (`$HOME/mnt/PHATECO Golf Caddie` trong device_bash). **Không đọc `Thong tin github.txt`.** Xoá tệp cần xin quyền mỗi phiên.
- **Xưng hô:** gọi người dùng là "sếp"; anh Dũng sinh 1977; các sếp 1969/1975/1976/1977; "caddie" (không "caddy").
- **Hai repo:** sửa tính năng ở ptc-golf-caddie/src, rồi `sh tools/sync_from_ptc.sh ../ptc-golf-caddie <phiên bản>` trong smart-caddie. Tệp vN.js mới phải thêm vào SRC của cả hai build.py.
- **Cuộc trò chuyện dài sẽ bị nén ngữ cảnh** → mỗi lần làm xong cập nhật bàn giao này và nhắc anh chuyển khung chat mới.

- **Bản 9:** Dịch giao diện bằng MutationObserver + từ điển cụm (không sửa mã tiếng Việt gốc) – chữ mới phải thêm vào `brand/en.tsv`; test_v9 ghi chữ còn sót vào `tools/guide/v9_en_leftover.txt`. TEXTAREA vẫn phải dịch placeholder. Header 390 px rất chật: mỗi nút thêm phải đo bằng Playwright (`getBoundingClientRect`). Chromium headless mặc định en-US → test bản Smart phải đặt `locale`.
- **Bản 8:** `render()` vẽ lại cả trang – với ô nhập liệu phải cập nhật tại chỗ (xem `onChange` trong v8.js). Chuỗi bọc hàm nhiều lớp (aiAsk v4→v7) khó sửa: khi cần đổi tầng trong cùng thì viết lại một lớp duy nhất ở tệp mới. Môi trường của em và máy anh (device_bash) đều **không gọi được \*.workers.dev** → không tự thử Worker thật được; thử bằng máy chủ giả lập trong Playwright (`page.route("**/ask")`). Trong `<label>` có input file ẩn, bấm chữ sẽ mở chọn tệp – đặt `disabled`. Tạo PDF hướng dẫn: HTML → Chromium `page.pdf` (tiếng Việt chuẩn), ảnh màn hình chụp ẩn toast (`#toast{display:none}`).

## 10. Lời nhắc để dán vào khung chat mới
```
Tiếp tục dự án PHATECO Golf Caddie. Đọc tài liệu bàn giao bản 10 (Project: claude/PHATECO-Golf-Caddie-handover.md; hoặc HANDOVER.md trong repo nguyenducdungvn/ptc-golf-caddie; hoặc thư mục máy D:\Cong-viec\03_Ung-dung\PHATECO Golf Caddie). Mã nguồn ở src/ trong repo, dựng bằng python3 build.py <phiên bản>, app chạy ở golf.phateco.vn (hiện 6.5.0); bản cho khách ngoài ở repo nguyenducdungvn/smart-caddie (caddie.gieomamsuckhoe.com, 1.4.0). Tóm tắt hiện trạng vài dòng, nhắc các câu hỏi mục 8, rồi hỏi tôi làm việc nào tiếp. Xưng tôi là "anh Dũng", gọi người dùng app là "sếp". Không đọc tệp Thong tin github.txt.
```
