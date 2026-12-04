# Kiểm thử v10 (tìm sân mới): python3 tools/guide/test_v10.py <thư mục repo> <ptc|smart> [cổng]
import json, sys, threading, http.server, functools, os
from playwright.sync_api import sync_playwright
ROOT, KIND = sys.argv[1], sys.argv[2]; PORT = int(sys.argv[3]) if len(sys.argv) > 3 else 8830
srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
T = os.path.dirname(os.path.abspath(__file__)); errs = []; seen = {"web": None, "direct": None}
PAR = [4,4,3,4,5,3,4,4,5,4,4,3,4,5,4,4,3,5]; Y = [380,350,170,330,500,160,400,390,480,340,390,180,360,520,370,400,150,470]
COURSE = {"found": True, "name": "Sân Thử Nghiệm", "club": "Test Golf Club", "area": "Hải Dương", "combos": [{"label": "A+B", "par": PAR, "yards": Y, "si": list(range(1, 19)), "tees": [["White", sum(Y), "70.1/125"], ["Blue", 6600, "72.0/130"]]},
          {"label": "B+C", "par": PAR[:17], "yards": Y, "si": None, "tees": []}], "notes": "Nguồn mâu thuẫn ở lỗ 5", "sources": [{"title": "GolfPass", "url": "https://www.golfpass.com/x"}]}
def ok(c, m):
    print(("OK  " if c else "FAIL") + " " + m)
    if not c: errs.append(m)
def worker(route):
    h = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "Content-Type", "Content-Type": "application/json"}
    if route.request.method == "OPTIONS": return route.fulfill(status=204, headers=h)
    b = json.loads(route.request.post_data or "{}"); p = b.get("prompt", "")
    if b.get("web"): seen["web"] = b; txt = "Here is what I found:\n```json\n" + json.dumps(COURSE, ensure_ascii=False) + "\n```"
    elif "THÔNG TIN SÂN" in p: txt = json.dumps(dict(COURSE, combos=[COURSE["combos"][0]], sources=[]), ensure_ascii=False)
    elif b.get("images"): txt = json.dumps({"course": None, "course_name": "Sân Lạ Golf Club", "date": None, "players": [{"name": "Tôi", "scores": PAR, "unsure": [], "hdc": None, "total_ok": True}]}, ensure_ascii=False)
    else: txt = "OK"
    route.fulfill(status=200, headers=h, body=json.dumps({"text": txt, "stop": "end_turn"}))
def anthropic(route):
    h = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*", "Content-Type": "application/json"}
    if route.request.method == "OPTIONS": return route.fulfill(status=204, headers=h)
    seen["direct"] = json.loads(route.request.post_data)
    route.fulfill(status=200, headers=h, body=json.dumps({"content": [{"type": "text", "text": json.dumps(COURSE, ensure_ascii=False)}], "stop_reason": "end_turn"}))
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    ctx = br.new_context(viewport={"width": 390, "height": 800}, locale="vi-VN", has_touch=True)
    pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append("JS: " + str(e)))
    pg.route("**/ask", worker); pg.route("https://api.anthropic.com/**", anthropic)
    pg.goto("http://127.0.0.1:%d/index.html" % PORT); pg.wait_for_timeout(700)
    ok(pg.evaluate("!!course('SFOR') && course('SFOR').par.reduce((a,b)=>a+b)==71"), "có sân Sono Felice (par 71)")
    # không có AI: chỉ có Google + nhập tay
    pg.evaluate("UI.tab='course';render()"); pg.click("[data-a=findCourse]"); pg.wait_for_timeout(100)
    ok(pg.locator("#modal [data-a=fcGo]").count() == 0 and pg.locator("#modal [data-a=fcGoogle]").count() == 1, "chưa có AI → chỉ tìm Google / nhập tay")
    pg.evaluate("closeSheet();S.ai={code:'MA'};save();render()")
    # tìm trên mạng
    pg.click("[data-a=findCourse]"); pg.fill("#fcQ", "Sân Thử Nghiệm"); pg.click("[data-a=fcGo]"); pg.wait_for_selector("#fcClub", timeout=8000)
    ok(seen["web"] and seen["web"].get("web") is True, "gửi cờ web cho máy chủ")
    ok(pg.is_checked("#fcOn0") and not pg.is_checked("#fcOn1"), "tổ hợp thiếu par tự bỏ chọn")
    pg.screenshot(path=T + "/v10_%s_confirm.png" % KIND, full_page=False)
    pg.fill("#fcN0", "Thử Nghiệm – A+B (đã sửa)"); pg.click("[data-a=fcSave]"); pg.wait_for_timeout(200)
    c = pg.evaluate("(()=>{const k=Object.keys(S.customCourses).pop();return S.customCourses[k]})()")
    ok(c and c["n"] == "Thử Nghiệm – A+B (đã sửa)" and sum(c["par"]) == 72 and c["conf"] == "partial" and c["src"][0][1] == "https://www.golfpass.com/x", "lưu sân mới đã sửa tên, có nguồn")
    ok(pg.locator("#modal a[href^=mailto]").count() == 1, "nút gửi Dũng bổ sung danh sách chung")
    pg.click("[data-a=fcDone]"); ok("Thử Nghiệm" in pg.inner_text("main"), "tab Sân chuyển sang sân mới")
    ok(pg.evaluate("Object.keys(allCourses()).length") > 24, "sân mới có trong danh sách chọn")
    # trùng tên
    pg.click("[data-a=findCourse]"); pg.fill("#fcQ", "Vân Trì"); pg.click("[data-a=fcGo]"); pg.wait_for_timeout(200)
    ok("gần giống" in pg.inner_text("#toast"), "cảnh báo sân đã có: " + pg.inner_text("#toast")[:50]); pg.evaluate("closeSheet()")
    # đọc ảnh bảng điểm → sân lạ → lấy thông tin sân từ ảnh
    pg.evaluate("UI.tab='play';UI.sub.play='scan';UI.scan=null;render()")
    pg.set_input_files("input[data-f=scanImg]", T + "/card.jpg"); pg.wait_for_selector("#crop canvas"); pg.click("#crop [data-k=ok]")
    pg.wait_for_function("UI.scan && UI.scan.newCourse", timeout=10000)
    ok("chưa có trong danh sách" in pg.inner_text("main"), "phát hiện sân trên phiếu chưa có: " + pg.evaluate("UI.scan.newCourse"))
    pg.click("[data-a=courseFromImg]"); pg.wait_for_selector("#fcClub", timeout=8000); pg.click("[data-a=fcSave]"); pg.wait_for_timeout(200)
    nid = pg.evaluate("UI.scan.cid"); ok(pg.evaluate("course(UI.scan.cid).conf") == "real", "sân từ ảnh được chọn cho phiếu (%s)" % nid)
    pg.click("[data-a=fcDone]"); pg.screenshot(path=T + "/v10_%s_scan.png" % KIND)
    # xoá sân tự thêm (chưa có trận)
    pg.evaluate("UI.tab='course';UI.cid=Object.keys(S.customCourses)[0];render()"); pg.click("[data-a=delCourse]"); pg.click("[data-a=delCourse]"); pg.wait_for_timeout(100)
    ok(pg.evaluate("Object.keys(S.customCourses).length") == 1, "xoá sân tự thêm")
    if KIND == "smart":
        pg.evaluate("S.ai={mode:'own'};localStorage.setItem('smart-caddie-own-key','sk-ant-x');save();UI.tab='course';render()")
        pg.click("[data-a=findCourse]"); pg.fill("#fcQ", "Sân Khác Nữa"); pg.click("[data-a=fcGo]"); pg.wait_for_selector("#fcClub", timeout=8000)
        d = seen["direct"] or {}; ok(any(t.get("type", "").startswith("web_search") for t in d.get("tools", [])), "khóa riêng: gọi Claude có công cụ tìm web")
        pg.evaluate("closeSheet()")
    br.close()
print("LỖI:", errs if errs else "không")
