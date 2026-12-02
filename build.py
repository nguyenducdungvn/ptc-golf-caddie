#!/usr/bin/env python3
"""Dựng lại ứng dụng: ghép src/ thành một index.html rồi đóng gói PWA vào docs/ (GitHub Pages).
Dùng: python3 build.py 4.0.1   (số phiên bản mới – để điện thoại tự nhận bản cập nhật)"""
import subprocess, sys, os, shutil
V = sys.argv[1] if len(sys.argv) > 1 else "4.0.0"
h = open("src/shell.html", encoding="utf8").read()
for k, f in [("/*COURSES*/", "src/courses.js"), ("/*QR*/", "src/vendor/qrcode-generator-1.4.4.min.js"), ("/*APP*/", "src/app.js"), ("/*FEAT*/", "src/features.js"), ("/*V4*/", "src/v4.js")]:
    h = h.replace(k, open(f, encoding="utf8").read(), 1)
h = h.replace("<title>PHATECO Golf Caddie</title>", '<title>PHATECO Golf Caddie</title>\n<meta name="description" content="Caddy riêng của sếp – ghi điểm, tư vấn từng lỗ, lịch sử, sân golf, túi gậy, caddy.">', 1)
os.makedirs("build", exist_ok=True); open("build/app.html", "w", encoding="utf8").write(h)
subprocess.run([sys.executable, "-I", "tools/make_pwa.py", "build/app.html", "--out", "build/pwa", "--name", "PHATECO Golf Caddie", "--short", "PTC Golf",
                "--color", "#6E3F17", "--bg", "#F2F5FA", "--icon", "logo/logo-tho.png", "--version", V, "--lang", "vi"], check=True)
keep = {"CNAME", ".nojekyll"}
for f in os.listdir("docs"):
    if f not in keep: p = os.path.join("docs", f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for f in os.listdir("build/pwa"):
    if f.endswith(".md"): continue
    s = os.path.join("build/pwa", f); d = os.path.join("docs", f)
    shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy(s, d)
print("Xong – docs/ đã sẵn sàng. Commit & push để cập nhật golf.phateco.vn")
