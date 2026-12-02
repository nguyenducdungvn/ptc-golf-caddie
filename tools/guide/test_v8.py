import json, sys, threading, http.server, functools, time, os
from playwright.sync_api import sync_playwright
ROOT = sys.argv[1]; PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8765
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
class Q(H.func):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Q, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
T = os.path.dirname(os.path.abspath(__file__))
errs = []; calls = {"n": 0, "fail": 0, "sizes": []}
REPLY = '```json\n{"course":null,"date":null,"players":[{"name":"Tùng","scores":[5,4,6,5,4,5,3,6,5,4,5,4,6,5,4,5,3,6],"unsure":[2,7],"hdc":14,"total_ok":true},{"name":"Ngư","scores":[4,4,5,5,4,6,3,5,5,4,5,4,5,5,4,5,4,6],"unsure":[],"hdc":16,"total_ok":false}]}\n```'
def handle(route):
    if route.request.method == "OPTIONS":
        return route.fulfill(status=204, headers={"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Allow-Methods": "POST"})
    body = json.loads(route.request.post_data or "{}"); calls["n"] += 1
    if body.get("images"): calls["sizes"].append(len(body["images"][0]) * 3 // 4 // 1024)
    if calls["fail"] > 0:
        calls["fail"] -= 1; return route.abort("failed")
    txt = "OK" if not body.get("images") else REPLY
    route.fulfill(status=200, headers={"Access-Control-Allow-Origin": "*", "Content-Type": "application/json"}, body=json.dumps({"text": txt, "stop": "end_turn"}))
def ok(c, m):
    print(("OK  " if c else "FAIL") + " " + m)
    if not c: errs.append(m)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    ctx = b.new_context(viewport={"width": 390, "height": 800}, device_scale_factor=2, has_touch=True)
    pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append("JS: " + str(e)))
    pg.route("**/ask", handle)
    pg.goto("http://127.0.0.1:%d/index.html" % PORT); pg.wait_for_timeout(800)
    ok(pg.locator("text=Mới dùng ứng dụng").count() == 1, "thẻ hướng dẫn ở Tổng quan")
    pg.screenshot(path=T + "/s1_home.png")
    # --- ảnh đại diện ---
    pg.evaluate("UI.tab='more';UI.sub.more='prof';render()"); pg.click("text=Sửa thông tin")
    pg.set_input_files(".phbox input[type=file]:not([name])", T + "/face.jpg"); pg.wait_for_selector("#crop canvas")
    pg.screenshot(path=T + "/s2_crop_face.png")
    pg.fill("#crop .zr", "2"); pg.dispatch_event("#crop .zr", "input")
    box = pg.locator("#crop canvas").bounding_box(); cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    pg.mouse.move(cx, cy); pg.mouse.down(); pg.mouse.move(cx + 40, cy + 30, steps=5); pg.mouse.up()
    pg.click("#crop [data-k=ok]"); ok(pg.locator(".phv img").count() == 1, "xem trước ảnh đã cắt")
    pg.click("#fsave"); pg.wait_for_timeout(200)
    ph = pg.evaluate("me().photo||''"); ok(ph.startswith("data:image/jpeg") and len(ph) < 120000, "lưu ảnh đại diện %d ký tự" % len(ph))
    ok(pg.locator("#who img").count() == 1, "ảnh hiện ở đầu trang")
    # xoá ảnh
    pg.click("text=Sửa thông tin"); pg.click(".phbox [data-k=del]"); pg.click("#fsave"); pg.wait_for_timeout(100)
    ok(pg.evaluate("me().photo") == "", "xoá ảnh đại diện")
    # --- ảnh HEIC hỏng ---
    pg.evaluate("UI.tab='play';UI.sub.play='scan';UI.scan=null;render()")
    pg.set_input_files("input[data-f=scanImg]", T + "/bad.heic"); pg.wait_for_timeout(600)
    ok("HEIC" in pg.inner_text("#toast"), "báo lỗi ảnh HEIC: " + pg.inner_text("#toast")[:60])
    # --- chưa có mã AI: cắt ảnh, nhập tay ---
    pg.set_input_files("input[data-f=scanImg]", T + "/card.jpg"); pg.wait_for_selector("#crop canvas")
    pg.screenshot(path=T + "/s3_crop_doc.png")
    box = pg.locator("#crop canvas").bounding_box()
    pg.mouse.move(box["x"] + 2, box["y"] + 2); pg.mouse.down(); pg.mouse.move(box["x"] + 30, box["y"] + box["height"] * .2, steps=5); pg.mouse.up()
    pg.click("#crop [data-k=rot]"); pg.click("#crop [data-k=rot]"); pg.click("#crop [data-k=rot]"); pg.click("#crop [data-k=rot]")
    pg.click("#crop [data-k=ok]"); pg.wait_for_timeout(300)
    ok(pg.locator("img.sp").count() == 1 and "Chưa kết nối" in pg.inner_text("main"), "ảnh bảng điểm không có AI")
    # --- có mã AI: tự gửi ---
    pg.evaluate("S.ai={code:'test'};save()")
    pg.set_input_files("input[data-f=scanImg]", T + "/card.jpg"); pg.wait_for_selector("#crop canvas"); pg.click("#crop [data-k=ok]")
    pg.wait_for_selector("text=Đã đọc 2 người chơi", timeout=15000)
    pg.screenshot(path=T + "/s4_read.png", full_page=True)
    ok(calls["sizes"][-1] <= 460, "ảnh gửi %d KB" % calls["sizes"][-1])
    ok(pg.evaluate("UI.scan.pl.length") == 2 and pg.evaluate("UI.scan.pl[0].h") == 14, "điểm + HDC đã điền")
    ok("chưa khớp" in pg.inner_text("main"), "báo tổng chưa khớp")
    # sửa ô: không nhảy trang
    pg.evaluate("window.scrollTo(0,400)"); y0 = pg.evaluate("scrollY")
    inp = pg.locator("input.sn").nth(2); inp.click(); inp.fill("7"); pg.wait_for_timeout(150)
    ok(pg.evaluate("UI.scan.pl[0].s[2]") == 7, "ô điểm cập nhật")
    ok(pg.evaluate("scrollY") > 100, "không nhảy về đầu trang (y=%s→%s)" % (y0, pg.evaluate("scrollY")))
    ok(pg.evaluate("document.activeElement.classList.contains('sn')"), "tự sang ô kế tiếp")
    # --- mạng lỗi lần đầu → gửi lại ảnh nhỏ hơn ---
    calls["fail"] = 1; n0 = calls["n"]
    pg.evaluate("UI.scan.read=0;render()"); pg.click("[data-a=aiRead]")
    pg.wait_for_selector("text=Đã đọc 2 người chơi", timeout=20000)
    ok(calls["n"] - n0 == 2 and calls["sizes"][-1] <= 145, "lỗi mạng → gửi lại %d KB" % calls["sizes"][-1])
    # --- mất mạng → chờ → có mạng tự gửi ---
    ctx.set_offline(True); pg.evaluate("UI.scan.read=0;render()"); pg.click("[data-a=aiRead]"); pg.wait_for_timeout(300)
    ok("mất mạng" in pg.inner_text("main"), "báo mất mạng, giữ ảnh")
    pg.screenshot(path=T + "/s5_offline.png")
    n0 = calls["n"]; ctx.set_offline(False); pg.wait_for_timeout(2500)
    ok(calls["n"] > n0 and "Đã đọc" in pg.inner_text("main"), "có mạng tự gửi lại")
    # lưu trận
    pg.click("[data-a=scSave]"); pg.wait_for_timeout(200)
    if pg.locator("[data-a=scSave]").count(): pg.click("[data-a=scSave]"); pg.wait_for_timeout(200)
    ok(pg.evaluate("S.rounds.filter(r=>r.note&&/ảnh/.test(r.note)).length") >= 1, "lưu trận từ ảnh")
    # --- nhập trận cũ: hàng chờ 2 ảnh ---
    pg.evaluate("A.goOld()"); pg.set_input_files("input[data-f=oldImgs]", [T + "/card.jpg", T + "/card.jpg"]); pg.wait_for_selector("#crop canvas"); pg.click("#crop [data-k=ok]")
    pg.wait_for_selector("text=Đã đọc 2 người chơi", timeout=15000)
    ok("Phiếu" in pg.inner_text("main"), "hàng chờ phiếu cũ")
    # --- kiểm tra kết nối + hướng dẫn ---
    pg.evaluate("UI.tab='more';UI.sub.more='prof';UI.scan=null;render()")
    pg.click("[data-a=aiTest]"); pg.wait_for_timeout(500); ok("Kết nối tốt" in pg.inner_text("main"), "kiểm tra kết nối")
    pg.evaluate("UI.sub.more='learn';render()"); ok(pg.locator("details").count() > 12, "hướng dẫn trong app")
    pg.screenshot(path=T + "/s6_guide.png", full_page=True)
    # túi gậy
    pg.evaluate("UI.sub.more='bag';render()"); pg.set_input_files("input[data-f=bagImg]", T + "/face.jpg"); pg.wait_for_timeout(1500)
    ok(pg.evaluate("UI.bagMsg||''") != "", "túi gậy: " + pg.evaluate("UI.bagMsg||''")[:50])
    b.close()
srv.shutdown()
print("LỖI:", errs if errs else "không")
