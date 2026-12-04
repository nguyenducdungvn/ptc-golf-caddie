# Kiểm thử v9: python3 tools/guide/test_v9.py <thư mục gốc repo> <ptc|smart> [cổng]
# - điều kiện hiện lời mời ủng hộ (Caddie Rất hài lòng + trận ≥ Hài lòng)
# - mã hết hạn → thẻ cảnh báo, nút Xin gia hạn (email/SMS/Zalo), gọi /renew
# - quét mọi màn hình, mở các form, không lỗi JS
# - Smart: tiếng Anh (liệt kê chữ tiếng Việt còn sót), tip PayPal, khóa Claude API riêng (gọi thẳng, không nằm trong sao lưu)
import json, sys, threading, http.server, functools, os, re
from playwright.sync_api import sync_playwright
ROOT, KIND = sys.argv[1], sys.argv[2]; PORT = int(sys.argv[3]) if len(sys.argv) > 3 else 8790
srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
T = os.path.dirname(os.path.abspath(__file__)); errs = []; MODE = {"ask": "ok"}; seen = {"renew": 0, "direct": None, "lang": None}
VI = re.compile(r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]", re.I)
def ok(c, m):
    print(("OK  " if c else "FAIL") + " " + m)
    if not c: errs.append(m)
def worker(route):
    h = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "Content-Type", "Content-Type": "application/json"}
    if route.request.method == "OPTIONS": return route.fulfill(status=204, headers=h)
    b = json.loads(route.request.post_data or "{}"); seen["lang"] = b.get("lang")
    if route.request.url.endswith("/renew"): seen["renew"] += 1; return route.fulfill(status=200, headers=h, body='{"ok":true}')
    if MODE["ask"] == "expired": return route.fulfill(status=403, headers=h, body=json.dumps({"error": "expired", "who": "khach1", "until": "2026-11-30"}))
    until = "2026-12-08" if MODE["ask"] == "soon" else "2027-06-30"
    route.fulfill(status=200, headers=h, body=json.dumps({"text": "OK", "stop": "end_turn", "who": "khach1", "until": until}))
def anthropic(route):
    h = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*", "Content-Type": "application/json"}
    if route.request.method == "OPTIONS": return route.fulfill(status=204, headers=h)
    seen["direct"] = dict(route.request.headers)
    route.fulfill(status=200, headers=h, body=json.dumps({"content": [{"type": "text", "text": "OK"}], "stop_reason": "end_turn"}))
def crawl(pg, label):
    """Đi qua mọi màn hình + mở form; trả về chữ hiển thị để kiểm tra ngôn ngữ"""
    texts = []
    def grab():
        texts.extend(pg.evaluate("""()=>{const o=[];const w=document.createTreeWalker(document.body,4);let n;while(n=w.nextNode()){const p=n.parentNode;if(!p||/SCRIPT|STYLE|TEXTAREA/.test(p.nodeName))continue;const t=n.nodeValue.trim();if(t&&p.offsetParent!==null)o.push(t)}
          document.querySelectorAll('[placeholder]').forEach(e=>o.push(e.getAttribute('placeholder')));return o}"""))
    for st in ["UI.tab='home'", "UI.tab='play';UI.sub.play='live'", "UI.tab='play';UI.sub.play='up'", "UI.tab='play';UI.sub.play='scan';UI.scan=null",
               "UI.tab='hist'", "UI.tab='course'", "UI.tab='more';UI.sub.more='menu'"] + ["UI.tab='more';UI.sub.more='%s'" % s for s in ["prof", "fr", "cd", "bag", "learn", "data"]]:
        pg.evaluate(st + ";render()"); pg.wait_for_timeout(120); grab()
    # mở vài form sửa / tạo
    for js in ["A.editProf()", "UI.tab='play';UI.sub.play='up';render();A.addUp&&A.addUp()", "UI.tab='hist';render();(document.querySelector('#main [data-a=openRound]')||{click(){}}).click()",
               "UI.tab='more';UI.sub.more='cd';render();(document.querySelector('[data-a=addCaddie]')||{click(){}}).click()",
               "UI.tab='more';UI.sub.more='fr';render();(document.querySelector('[data-a=addFriend]')||{click(){}}).click()", "rateSheet((mine('rounds')[0]||{}).id)"]:
        try: pg.evaluate(js); pg.wait_for_timeout(150); grab(); pg.evaluate("closeSheet()")
        except Exception as e: errs.append(label + " form: " + str(e)[:120])
    # bắt đầu trận + ghi 1 lỗ
    try:
        pg.evaluate("UI.tab='play';UI.sub.play='live';render()"); b = pg.locator("[data-a=startLive],[data-a=start]").first
        if b.count(): b.click(); pg.wait_for_timeout(200); grab(); pg.evaluate("S.focus&&(S.focus.on=false);render()")
    except Exception as e: errs.append(label + " start: " + str(e)[:120])
    return texts
def rate(pg, a, b):
    pg.evaluate("closeSheet();rateSheet((mine('rounds')[0]||{}).id)"); pg.click('[data-a=rate][data-x="a|%d"]' % a); pg.click('[data-a=rate][data-x="b|%d"]' % b)
    pg.click("[data-a=rateSend]"); pg.wait_for_timeout(100); return pg.inner_text("#modal")
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    for loc in (["vi-VN"] if KIND == "ptc" else ["vi-VN", "en-US"]):
        ctx = br.new_context(viewport={"width": 390, "height": 800}, locale=loc, has_touch=True)
        pg = ctx.new_page(); pg.on("pageerror", lambda e: errs.append("JS: " + str(e)))
        pg.route("**/ask", worker); pg.route("**/renew", worker); pg.route("https://api.anthropic.com/**", anthropic)
        pg.goto("http://127.0.0.1:%d/index.html" % PORT); pg.wait_for_timeout(700); L = "[%s %s] " % (KIND, loc)
        EN = loc.startswith("en")
        # ---- điều kiện lời mời ủng hộ ----
        pg.evaluate("me().tipOn='1';me().tipLv='4';save()")
        tipword = ("PayPal" if EN else "ly cà phê")
        ok(tipword in rate(pg, 3, 4), L + "trận Hài lòng + Caddie Rất hài lòng → hiện tip")
        ok(tipword not in rate(pg, 2, 4), L + "trận Tạm ổn + Caddie Rất hài lòng → không tip")
        ok(tipword not in rate(pg, 4, 3), L + "trận Tuyệt vời + Caddie Hài lòng → không tip (mặc định)")
        pg.evaluate("me().tipLv='3';save()"); ok(tipword in rate(pg, 1, 3), L + "cài đặt 'Caddie từ Hài lòng' → hiện tip")
        pg.evaluate("me().tipLv='4';me().tipOn='0';save()"); ok(tipword not in rate(pg, 4, 4), L + "tắt lời mời → không hiện"); pg.evaluate("me().tipOn='1';save()")
        if EN:
            rate(pg, 4, 4); pg.click('[data-a=ppAmt][data-x="5"]'); href = pg.get_attribute("a[href*=paypal]", "href") or ""
            ok("business=ndd.phateco%40gmail.com" in href and "amount=5.00" in href, L + "link PayPal: " + href[:110])
            pg.click("[data-a=ppDone]"); ok(pg.evaluate("S.feedback[S.feedback.length-1].cur") == "USD", L + "lưu tip USD")
            rate(pg, 4, 4); pg.click("[data-a=vnTip]"); ok("VietQR" in pg.inner_text("#modal") or "QR" in pg.inner_text("#modal") or "50.000" in pg.inner_text("#modal"), L + "chuyển sang VietQR")
            pg.screenshot(path=T + "/v9_%s_tip_vn.png" % KIND)
        pg.evaluate("closeSheet()")
        # ---- mã hết hạn / sắp hết hạn / gia hạn ----
        pg.evaluate("S.ai={code:'MA_THU_1234'};save();UI.tab='more';UI.sub.more='prof';render()")
        MODE["ask"] = "soon"; pg.click("[data-a=aiTest]"); pg.wait_for_timeout(400)
        ok(pg.evaluate("S.ai.until") == "2026-12-08", L + "lưu hạn dùng từ máy chủ")
        ok(pg.locator("[data-a=aiRenew]").count() >= 1, L + "nút xin gia hạn khi sắp hết hạn")
        ok(seen["lang"] == ("en" if EN else "vi"), L + "gửi ngôn ngữ cho máy chủ: %s" % seen["lang"])
        MODE["ask"] = "expired"; pg.click("[data-a=aiTest]"); pg.wait_for_timeout(400)
        ok(pg.evaluate("aiExpired()"), L + "nhận biết mã hết hạn")
        pg.evaluate("UI.tab='home';render()"); home = pg.inner_text("main")
        ok(("expired" in home) if EN else ("đã hết hạn" in home), L + "thẻ cảnh báo hết hạn ở Tổng quan")
        pg.screenshot(path=T + "/v9_%s_%s_expired.png" % (KIND, loc[:2]))
        pg.click("main [data-a=aiRenew]"); pg.wait_for_timeout(300)
        mail = pg.get_attribute("#modal a[href^=mailto]", "href") or ""
        ok(("ndd.phateco@gmail.com" if KIND == "smart" else "nddung@phateco.com") in mail and "khach1" in mail, L + "email gia hạn: " + mail[:70])
        ok(pg.locator("#modal a[href^=sms]").count() == 1, L + "nút SMS"); ok(seen["renew"] >= 1, L + "đã báo /renew cho máy chủ")
        pg.screenshot(path=T + "/v9_%s_%s_renew.png" % (KIND, loc[:2])); pg.evaluate("closeSheet()")
        MODE["ask"] = "ok"; pg.evaluate("UI.tab='more';UI.sub.more='prof';render()"); pg.click("[data-a=aiTest]"); pg.wait_for_timeout(400)
        ok(not pg.evaluate("aiExpired()"), L + "gia hạn xong (đổi ngày ở máy chủ) → dùng tiếp, không nhập lại mã")
        # ---- Smart: khóa riêng ----
        if KIND == "smart":
            pg.click('[data-a=aiMode][data-x="own"]'); pg.fill("input[data-c=ownKey]", "sk-ant-test-123"); pg.dispatch_event("input[data-c=ownKey]", "change"); pg.wait_for_timeout(200)
            pg.click("[data-a=aiTest]"); pg.wait_for_timeout(500); hd = seen["direct"] or {}
            ok(hd.get("x-api-key") == "sk-ant-test-123" and hd.get("anthropic-dangerous-direct-browser-access") == "true", L + "gọi thẳng Claude bằng khóa riêng")
            ok("sk-ant-test-123" not in pg.evaluate("JSON.stringify(S)"), L + "khóa riêng không nằm trong dữ liệu sao lưu")
            pg.screenshot(path=T + "/v9_smart_%s_ownkey.png" % loc[:2])
            pg.click("[data-a=ownKeyDel]"); pg.wait_for_timeout(100); ok(pg.evaluate("ownKey()") == "", L + "xoá khóa riêng")
        # ---- quét màn hình ----
        pg.evaluate("S.ai={};save()")
        texts = crawl(pg, L)
        if EN:
            left = sorted(set(t for t in texts if VI.search(t)))
            open(T + "/v9_en_leftover.txt", "w").write("\n".join(left))
            print(L + "chữ còn tiếng Việt: %d (xem v9_en_leftover.txt)" % len(left))
            pg.evaluate("UI.tab='home';render()"); pg.screenshot(path=T + "/v9_smart_en_home.png")
            pg.evaluate("UI.tab='more';UI.sub.more='menu';render()"); pg.screenshot(path=T + "/v9_smart_en_more.png")
            # đổi ngôn ngữ
            pg.click("#langBtn"); pg.wait_for_timeout(800); ok("Tổng quan" in pg.inner_text("nav"), L + "nút đổi sang tiếng Việt")
            pg.click("#langBtn"); pg.wait_for_timeout(800); ok("Overview" in pg.inner_text("nav"), L + "nút đổi lại tiếng Anh")
        elif KIND == "smart":
            ok(pg.locator("#langBtn").count() == 1, L + "có nút EN ở đầu trang")
        ctx.close()
    br.close()
print("LỖI:", errs if errs else "không")
