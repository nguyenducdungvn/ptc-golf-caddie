import sys, base64, os
from playwright.sync_api import sync_playwright
BRAND = sys.argv[1]  # "ptc" | "smart"
G = os.path.dirname(os.path.abspath(__file__))
P = BRAND == "ptc"
NAME = "PHATECO Golf Caddie" if P else "Smart Personal Caddie"
SHORT = "PHATECO Caddie" if P else "Smart Caddie"
URL = "golf.phateco.vn" if P else "caddie.gieomamsuckhoe.com"
VER = "6.3.0" if P else "1.2.0"
YOU = "sếp" if P else "bạn"; YOUc = YOU.capitalize()
ICON = "Smart Golf" if not P else "PTC Golf"
LOGO = "/home/claude/ptc-golf-caddie/logo/logo-tho.png" if P else "/home/claude/smart-caddie/brand/logo.png"
COL = "#6E3F17" if P else "#0E5A4F"; COL2 = "#B8782E" if P else "#1F8A70"
pre = "p" if P else "s"
def img(path): return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()
def shot(n, cap): return '<figure><img src="%s"><figcaption>%s</figcaption></figure>' % (img("%s/%s_%s.png" % (G, pre, n)), cap)
def sec(title, body, pic=None):
    return '<section><h2>%s</h2><div class="%s"><div class="tx">%s</div>%s</div></section>' % (title, "two" if pic else "one", body, pic or "")

claim = sec("2. Lần đầu mở ứng dụng", f"""
<p>Ứng dụng có sẵn <b>dữ liệu mẫu</b> lấy từ 18 bảng điểm thật của anh em PHATECO để {YOU} xem thử. Ở <b>Tổng quan</b>:</p>
<ol><li>Thẻ <b>“Sếp có trong các bảng điểm mẫu không?”</b> → bấm vào <b>tên của sếp</b> → kiểm tra năm sinh (điền sẵn, sửa được) → <b>Xác nhận</b>. Các trận có sếp trở thành dữ liệu thật của sếp; người cùng chơi tự vào danh sách bạn chơi.</li>
<li>Không có tên → bấm <b>“Tôi không có trong danh sách”</b>, ứng dụng xoá dữ liệu mẫu.</li>
<li>Thẻ <b>“Mới dùng ứng dụng?”</b> → <b>Xem hướng dẫn</b> (bản tóm tắt của tài liệu này nằm ngay trong ứng dụng: Mục khác → Hướng dẫn &amp; học).</li></ol>
<p class="note">Khi {YOU} nhập dữ liệu thật vào mục nào, dữ liệu mẫu ở mục đó tự xoá.</p>""", shot("home", "Tổng quan lần đầu")) if P else sec("2. Lần đầu mở ứng dụng", f"""
<p>Ứng dụng có sẵn vài trận <b>dữ liệu mẫu</b> (minh hoạ) để {YOU} xem các biểu đồ. Khi {YOU} nhập dữ liệu thật vào mục nào, mẫu ở mục đó tự xoá; hoặc bấm <b>“Xoá hết mẫu”</b> ở dải vàng đầu trang.</p>
<p>Thẻ <b>“Mới dùng ứng dụng?”</b> ở Tổng quan → <b>Xem hướng dẫn</b> (bản tóm tắt của tài liệu này nằm ngay trong ứng dụng: Mục khác → Hướng dẫn &amp; học).</p>""", shot("home", "Tổng quan lần đầu"))

body = f"""
<div class="cover"><img class="logo" src="{img(LOGO)}"><h1>{NAME}</h1><p class="sub">Hướng dẫn sử dụng</p>
<p class="meta">Phiên bản {VER} · {URL} · tháng 12/2026</p>
<div class="intro"><h3>{NAME} là gì?</h3>
<p>Một “caddie bỏ túi” trên điện thoại của {YOU}: ghi điểm từng lỗ ngay trên sân, xem par – yard – độ khó và hình minh hoạ từng lỗ, gợi ý chọn gậy theo chính túi gậy và lịch sử của {YOU}. Chụp ảnh bảng điểm giấy để AI đọc giúp, theo dõi phong độ, HDC ước tính, đối đầu với bạn chơi, lập kế hoạch trước trận (giờ ngủ, giờ đến sân, khởi động).</p>
<ul><li><b>Không cần cài từ kho ứng dụng</b> – mở trang web rồi thêm vào màn hình chính.</li>
<li><b>Chạy cả khi mất sóng</b> trên sân; dữ liệu nằm ngay trên máy của {YOU}.</li>
<li><b>AI đọc ảnh, tư vấn lỗ</b> qua máy chủ riêng – {YOU} chỉ cần một mã kết nối.</li></ul></div></div>

{sec("1. Cài lên điện thoại (2 phút)", f'''
<h3>iPhone</h3><ol><li>Mở <b>Safari</b> (bắt buộc Safari), vào <b>{URL}</b>.</li><li>Bấm nút <b>Chia sẻ</b> (ô vuông có mũi tên lên) ở thanh dưới.</li><li>Kéo xuống, chọn <b>Thêm vào MH chính</b> → <b>Thêm</b>.</li></ol>
<h3>Android</h3><ol><li>Mở <b>Chrome</b>, vào <b>{URL}</b>.</li><li>Bấm <b>⋮</b> (góc trên phải) → <b>Cài đặt ứng dụng</b> hoặc <b>Thêm vào màn hình chính</b>.</li></ol>
<p>Biểu tượng <b>“{ICON}”</b> xuất hiện trên màn hình chính – từ nay mở bằng biểu tượng này như một ứng dụng bình thường.</p>
<p class="note"><b>Cập nhật:</b> ứng dụng tự nhận bản mới khi có mạng; nếu thấy chưa đổi, đóng hẳn ứng dụng rồi mở lại. Phiên bản hiện ở cuối mục Hướng dẫn trong ứng dụng.</p>''')}

{claim}

{sec("3. Cài đặt người dùng &amp; ảnh đại diện", f'''
<p><b>Mục khác → Cài đặt người dùng → ✏️ Sửa thông tin</b>: tên hiển thị, năm sinh, HDC hiện tại, mục tiêu điểm/trận, tee hay đánh, lời mời chia sẻ.</p>
<h3>Đặt ảnh đại diện</h3><ol><li>Bấm <b>📷 Chọn / chụp ảnh</b> → chụp mới hoặc chọn ảnh có sẵn.</li>
<li>Khung tròn hiện ra: <b>kéo ảnh</b> để khuôn mặt nằm giữa vòng tròn; kéo thanh <b>Phóng to</b> hoặc dùng 2 ngón tay; ảnh nằm ngang thì bấm <b>↻ Xoay</b>.</li>
<li><b>✓ Dùng ảnh này</b> → <b>Lưu</b>. Muốn sửa lại: <b>✂️ Chỉnh lại</b>; bỏ ảnh: <b>Xoá ảnh</b>.</li></ol>''', shot("face", "Cắt ảnh khuôn mặt"))}

{sec("4. Kết nối AI", f'''
<p>AI (Claude) giúp <b>đọc ảnh bảng điểm</b>, <b>nhận diện túi gậy</b> và <b>tư vấn từng lỗ</b>. Không kết nối, ứng dụng vẫn ghi điểm và tư vấn theo dữ liệu có sẵn.</p>
<ol><li>Liên hệ <b>Dũng – 0983 041 223</b> để nhận <b>mã kết nối</b> riêng.</li>
<li><b>Mục khác → Cài đặt người dùng</b> → thẻ <b>Kết nối {SHORT} AI</b> → nhập <b>Mã kết nối</b>.</li>
<li>Bấm <b>Kiểm tra kết nối</b> → thấy <b>✅ Kết nối tốt</b> là xong.</li></ol>
<p class="note">Mã dùng riêng cho {YOU}, tối đa 2 điện thoại. Không gửi mã cho người khác. Ô “Nâng cao” không cần đụng tới.</p>''', shot("ai", "Thẻ Kết nối AI"))}

{sec("5. Ghi điểm trận hôm nay", f'''
<ol><li><b>Trận → Hôm nay</b>: chọn sân, tee, giờ tee, caddie.</li>
<li>Chọn người chơi cùng: hiện sẵn 8 người {YOU} hay chơi cùng nhất; bấm <b>Xem tất cả</b> hoặc gõ tìm tên; tên mới gõ vào ô rồi <b>+ Thêm</b>.</li>
<li><b>Bắt đầu ghi điểm</b>. Chế độ <b>🎯 Tập trung</b> tự bật: màn hình gọn, chữ to, chỉ còn ghi điểm + tư vấn lỗ.</li>
<li>Mỗi lỗ: bấm <b>+ / −</b> để ghi số gậy cho từng người → <b>Lỗ sau ▶</b>. Bấm số lỗ (1–18) để nhảy nhanh.</li>
<li>Hết trận: <b>Kết thúc &amp; lưu</b> → trả lời 2 câu đánh giá ngắn.</li></ol>
<p>Phần <b>Tư vấn lỗ</b>: par, yard theo tee của {YOU}, độ khó, hình minh hoạ, gợi ý gậy theo túi gậy và lịch sử. Đã kết nối AI thì có thêm nút <b>🤖 Hỏi {SHORT}</b> (khi tắt chế độ tập trung).</p>''', shot("live", "Ghi điểm – chế độ tập trung"))}

{sec("6. Chụp bảng điểm giấy cho AI đọc", f'''
<ol><li><b>Trận → Ghi bảng điểm</b>. Nếu trận đã lên lịch, chọn ở ô <b>“Trận đã lên kế hoạch?”</b> trước – tên, sân, ngày điền sẵn, AI chỉ cần đọc điểm.</li>
<li><b>📷 Chụp / chọn ảnh bảng điểm</b>.</li>
<li>Khung cắt hiện ra: <b>kéo 4 góc vàng</b> để chỉ giữ phần có <b>tên + các ô điểm</b>; ảnh nghiêng thì <b>↻ Xoay</b>. Bấm <b>✓ Dùng ảnh này</b>.</li>
<li>Ứng dụng tự nén ảnh và gửi đi, có <b>thanh tiến trình</b> (“Đang gửi ảnh …%” → “Đang đọc phiếu…”).</li></ol>''', shot("doc", "Kéo 4 góc giữ phần bảng điểm"))}

{sec("", f'''
<ol start="5"><li>Kết quả hiện trong bảng <b>“Kết quả nhận diện”</b>: <b>ô tô cam</b> là chỗ AI chưa chắc; ô xanh = dưới par, ô đỏ = từ double bogey. Bấm ô để sửa – gõ xong một chữ số tự nhảy sang ô kế.</li>
<li>Tên người chơi: nếu là tên mới, ứng dụng gợi ý <b>“Có phải: …”</b> để chọn đúng người đã có.</li>
<li>Bấm <b>✅ Xác nhận &amp; lưu</b> (còn ô cam thì bấm thêm lần nữa để xác nhận).</li></ol>
<h3>Mẹo để AI đọc đúng</h3><ul><li>Chụp <b>thẳng từ trên xuống</b>, đủ sáng, không bóng tay/bóng điện thoại.</li><li>Đặt phiếu <b>phẳng</b>; cắt bỏ phần quảng cáo, bản đồ sân.</li><li>Chữ viết tay khó đọc → kiểm tra kỹ các ô cam.</li></ul>
<h3>Khi mạng yếu hoặc mất mạng</h3><ul><li>Ảnh luôn được nén còn khoảng <b>100–450 KB</b> (mạng yếu thì nén mạnh hơn).</li><li>Gửi lỗi/quá chậm → ứng dụng <b>tự gửi lại ảnh nhỏ hơn</b>.</li><li>Mất mạng → ảnh được <b>giữ lại và tự gửi khi có mạng</b>; hoặc bấm <b>🔁 Gửi lại</b>. Trong lúc chờ vẫn nhập tay được.</li></ul>''', shot("read", "Kết quả đọc ảnh – ô cam cần kiểm tra"))}

{sec("7. Nhập các trận cũ", f'''
<p><b>Trận → Ghi bảng điểm → 📚 Nhập trận cũ</b> (hoặc nút ở <b>Lịch sử</b>):</p>
<ol><li><b>Chọn nhiều ảnh</b> phiếu cũ cùng lúc.</li><li>Mỗi phiếu: cắt ảnh → AI đọc → kiểm tra, điền <b>ngày chơi</b> (bắt buộc) và HDC nếu có → <b>Xác nhận &amp; lưu</b> → tự chuyển sang phiếu sau. Phiếu hỏng: <b>Bỏ qua phiếu này</b>.</li>
<li>Trùng ngày + sân với trận đã có: chọn <b>Cập nhật trận đã có</b> hoặc <b>Lưu thành trận riêng</b>.</li></ol>
<p>Lưu xong, lịch sử, biểu đồ phong độ, đối đầu, danh sách bạn chơi và HDC tự cập nhật.</p>''')}

{sec("8. Trận sắp tới &amp; kế hoạch trước trận", f'''
<p><b>Trận → Sắp tới → + Thêm</b>: ngày, giờ tee, sân, caddie, người chơi cùng (mỗi tên hiện số trận, thắng–thua–hoà).</p>
<p>Bấm <b>Xem kế hoạch trước trận</b>: giờ ngủ – dậy – ăn – đến sân – khởi động tính từ giờ tee, các lỗ khó cần lưu ý, đồ mang theo, dải 18 lỗ của sân. Đến ngày bấm <b>Bắt đầu trận này</b>.</p>
<p class="note">Lời khuyên nghỉ ngơi, ăn uống chỉ là gợi ý chung, không phải tư vấn y tế.</p>''', shot("up", "Trận sắp tới"))}

{sec("9. Lịch sử, sân, bạn chơi, caddie, túi gậy", f'''
<ul><li><b>Lịch sử</b>: danh sách trận; bấm một trận để xem/sửa từng ô điểm, ngày, caddie, ghi chú (tự lưu). Biểu đồ phong độ, theo sân, theo par 3/4/5, theo giờ tee.</li>
<li><b>Sân</b>: par, yard, độ khó, rating/slope từng sân; biểu đồ điểm của {YOU} ở sân đó, lỗ hay mất gậy; ghi chú riêng cho sân/lỗ. Nhãn <b>“Số liệu thật”</b> hay <b>“ước tính”</b> cho biết độ tin cậy.</li>
<li><b>Mục khác → Bạn chơi &amp; khách</b>: nhóm, thắng–thua–hoà, chênh điểm trung bình, biểu đồ so sánh 12 tháng.</li>
<li><b>Caddie</b>: tên, sân, đánh giá, ghi chú công việc.</li>
<li><b>Túi gậy</b>: hãng, mẫu, khoảng cách từng gậy; <b>📷 Chụp túi gậy</b> để AI nhận diện hãng/mẫu.</li></ul>''', shot("menu", "Mục khác"))}

{sec("10. Sao lưu &amp; đổi điện thoại", f'''
<p>Dữ liệu nằm ngay trên điện thoại của {YOU}. Nên sao lưu định kỳ:</p>
<ol><li><b>Mục khác → Sao lưu / đổi máy → ⬇️ Tải tệp sao lưu</b>, gửi cho chính mình qua Zalo/email.</li>
<li>Máy mới: cài ứng dụng (mục 1) → cùng mục → <b>⬆️ Khôi phục từ tệp</b>.</li></ol>
<p class="note">Tệp sao lưu có mã kết nối AI – <b>không gửi cho người khác</b>. Xoá ứng dụng/xoá dữ liệu trình duyệt mà chưa sao lưu sẽ mất dữ liệu.</p>''')}

{sec("11. Hỏi nhanh – đáp gọn", f'''
<table><tr><th>Gặp chuyện gì</th><th>Làm gì</th></tr>
<tr><td>Không thấy nút “PHATECO Caddie đọc ảnh”</td><td>Chưa nhập mã kết nối – xem mục 4.</td></tr>
<tr><td>Báo “Máy không mở được ảnh (HEIC)”</td><td>Chụp lại bằng nút 📷 trong ứng dụng, hoặc chọn ảnh JPG.</td></tr>
<tr><td>AI đọc sai nhiều ô</td><td>Bấm <b>✂️ Cắt / xoay lại</b>, cắt sát phần bảng điểm, chụp thẳng và sáng hơn → <b>Đọc lại ảnh</b>.</td></tr>
<tr><td>“Mã kết nối không đúng” / “quá nhiều máy”</td><td>Liên hệ Dũng để kiểm tra hoặc xoá máy cũ.</td></tr>
<tr><td>“Đã hết lượt dùng AI hôm nay”</td><td>Giới hạn mỗi ngày để kiểm soát chi phí – hôm sau dùng tiếp, vẫn nhập tay được.</td></tr>
<tr><td>Mất sóng trên sân</td><td>Cứ ghi điểm bình thường; ảnh chờ gửi sẽ tự gửi khi có mạng.</td></tr>
<tr><td>Đổi điện thoại</td><td>Mục 10.</td></tr></table>
<h3>Riêng tư</h3><p>Điểm số, lịch chơi, caddie, ghi chú chỉ lưu trên máy của {YOU}. Chỉ khi {YOU} bấm dùng AI, ảnh/câu hỏi mới được gửi qua máy chủ để Claude xử lý; máy chủ không lưu nội dung, chỉ đếm số lượt. Số liệu sân có ghi nguồn; hình lỗ là minh hoạ.</p>
<p><b>Hỗ trợ:</b> Dũng – 0983 041 223.</p>''')}
""".replace("PHATECO Caddie", SHORT)
if not P:
    body = body.replace("Sếp", "Bạn").replace("sếp", "bạn")

css = f"""@page{{size:A4;margin:16mm 15mm 18mm}}
*{{box-sizing:border-box}}body{{font-family:"Noto Sans","DejaVu Sans",Arial,sans-serif;font-size:11pt;line-height:1.5;color:#1d2433;margin:0}}
.cover{{text-align:center;padding-top:18mm;page-break-after:always}}.cover .logo{{width:44mm;height:44mm;border-radius:10mm}}
.cover h1{{font-size:28pt;color:{COL};margin:8mm 0 0}}.sub{{font-size:16pt;margin:2mm 0;color:#444}}.meta{{color:#666;font-size:10.5pt}}
.intro{{text-align:left;margin:12mm 4mm 0;padding:6mm 8mm;border-radius:5mm;background:#f6f1ea;border-left:2.5mm solid {COL2}}}.intro h3{{margin:0 0 2mm;color:{COL}}}
section{{margin:0 0 6mm}}h2{{font-size:15pt;color:{COL};border-bottom:.6mm solid {COL2};padding-bottom:1.5mm;margin:0 0 3mm}}h2:empty{{display:none}}h3{{font-size:12pt;margin:3mm 0 1mm;color:{COL}}}
.two{{display:flex;gap:7mm;align-items:flex-start}}.two .tx{{flex:1}}figure{{margin:0;width:56mm;flex:none;text-align:center;break-inside:avoid}}
figure img{{width:56mm;border:.4mm solid #ccc;border-radius:4mm}}figcaption{{font-size:9pt;color:#666;margin-top:1mm}}
ol,ul{{padding-left:6mm;margin:1mm 0 2mm}}li{{margin-bottom:1mm}}p{{margin:1mm 0 2mm}}
.note{{background:#eef3f8;border-radius:3mm;padding:2.5mm 4mm;font-size:10.5pt}}h2,h3{{break-after:avoid}}.two{{break-inside:avoid}}
table{{border-collapse:collapse;width:100%;font-size:10.5pt}}th,td{{border:.3mm solid #ccc;padding:1.8mm 2.5mm;text-align:left;vertical-align:top}}th{{background:#f6f1ea}}"""
html = f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{NAME} – Hướng dẫn sử dụng</title><style>{css}</style></head><body>{body}</body></html>'
out = "%s/%s" % (G, ("PHATECO-Golf-Caddie" if P else "Smart-Personal-Caddie") + "-Huong-dan-su-dung.pdf")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"); pg = b.new_page()
    pg.set_content(html); pg.wait_for_timeout(300)
    pg.pdf(path=out, format="A4", print_background=True, display_header_footer=True, margin={"top": "16mm", "bottom": "18mm", "left": "15mm", "right": "15mm"},
           header_template="<span></span>", footer_template='<div style="font-size:8px;color:#888;width:100%%;text-align:center">%s · Hướng dẫn sử dụng · trang <span class="pageNumber"></span>/<span class="totalPages"></span></div>' % NAME)
    b.close()
print(out)
