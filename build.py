#!/usr/bin/env python3
"""Dựng lại ứng dụng: ghép src/ thành một index.html rồi đóng gói PWA ra gốc repo (GitHub Pages phục vụ thư mục gốc).
Dùng: python3 build.py 4.0.1   (số phiên bản mới – để điện thoại tự nhận bản cập nhật)"""
import subprocess, sys, os, shutil
V = sys.argv[1] if len(sys.argv) > 1 else "4.0.0"
h = open("src/shell.html", encoding="utf8").read()
for k, f in [("/*COURSES*/", "src/courses.js"), ("/*SAMPLES*/", "src/samples.js"), ("/*QR*/", "src/vendor/qrcode-generator-1.4.4.min.js"), ("/*APP*/", "src/app.js"), ("/*FEAT*/", "src/features.js"), ("/*V4*/", "src/v4.js"), ("/*V5*/", "src/v5.js"), ("/*V6*/", "src/v6.js"), ("/*V7*/", "src/v7.js"), ("/*V8*/", "src/v8.js"), ("/*V9*/", "src/v9.js"), ("/*V10*/", "src/v10.js")]:
    h = h.replace(k, open(f, encoding="utf8").read(), 1)
h = h.replace("__VER__", V)
h = h.replace("<title>PHATECO Golf Caddie</title>", '<title>PHATECO Golf Caddie</title>\n<meta name="description" content="Caddy riêng của sếp – ghi điểm, tư vấn từng lỗ, lịch sử, sân golf, túi gậy, caddy.">', 1)
os.makedirs("build", exist_ok=True); open("build/app.html", "w", encoding="utf8").write(h)
subprocess.run([sys.executable, "-I", "tools/make_pwa.py", "build/app.html", "--out", "build/pwa", "--name", "PHATECO Golf Caddie", "--short", "PTC Golf",
                "--color", "#6E3F17", "--bg", "#F2F5FA", "--icon", "logo/logo-tho.png", "--version", V, "--lang", "vi"], check=True)
# Xuất bản ở GỐC repo (GitHub Pages: Deploy from branch main, thư mục / (root))
for f in ["index.html", "manifest.webmanifest", "sw.js", "_headers"]:
    shutil.copy(os.path.join("build/pwa", f), f)
if os.path.isdir("icons"): shutil.rmtree("icons")
shutil.copytree("build/pwa/icons", "icons")
open("CNAME", "w").write("golf.phateco.vn\n"); open(".nojekyll", "w").write("")
print("Xong – index.html, sw.js, manifest, icons/ ở gốc repo đã sẵn sàng. Commit & push để cập nhật golf.phateco.vn")
