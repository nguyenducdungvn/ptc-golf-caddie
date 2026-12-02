# Dựng lại tài liệu hướng dẫn PDF và kiểm thử v8

Cần Python Playwright + Chromium. Đường dẫn trong script giả định hai repo nằm cạnh nhau ở /home/claude (sửa nếu khác) và Chromium ở /opt/pw-browsers/chromium-1243.

1. Tạo ảnh thử: `python3 make_test_images.py` (card.jpg, face.jpg, bad.heic – ảnh giả, không phải ảnh thật của ai).
2. Chụp màn hình: `python3 cap.py ../../ 8781 p` (PHATECO) và `python3 cap.py ../../../smart-caddie 8782 s`.
3. Tạo PDF: `python3 make_guide.py ptc` và `python3 make_guide.py smart` → chép ra `HUONG-DAN-SU-DUNG.pdf` ở gốc mỗi repo.
4. Kiểm thử ảnh/AI (giả lập máy chủ): `python3 test_v8.py <thư mục repo> 8765` – phải ra "LỖI: không".
