import sys,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
root,port,pre=sys.argv[1],int(sys.argv[2]),sys.argv[3]
class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",port),functools.partial(Q,directory=root));threading.Thread(target=srv.serve_forever,daemon=True).start()
REPLY='{"course":null,"date":null,"players":[{"name":"Tùng","scores":[5,4,6,5,4,5,3,6,5,4,5,4,6,5,4,5,3,6],"unsure":[2,7],"hdc":14},{"name":"Ngư","scores":[4,4,5,5,4,6,3,5,5,4,5,4,5,5,4,5,4,6],"unsure":[],"hdc":16}]}'
def h(route):
  if route.request.method=="OPTIONS":return route.fulfill(status=204,headers={"Access-Control-Allow-Origin":"*","Access-Control-Allow-Headers":"Content-Type"})
  route.fulfill(status=200,headers={"Access-Control-Allow-Origin":"*","Content-Type":"application/json"},body=json.dumps({"text":REPLY}))
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
  pg=b.new_page(viewport={"width":390,"height":780},device_scale_factor=2);pg.route("**/ask",h)
  pg.goto("http://127.0.0.1:%d/index.html"%port);pg.wait_for_timeout(600);pg.add_style_tag(content="#toast{display:none!important}")
  def shot(n,js=None,clip=None):
    if js:pg.evaluate(js);pg.wait_for_timeout(250)
    pg.evaluate("$('#toast').className=''");pg.screenshot(path="%s_%s.png"%(pre,n))
  pg.evaluate("S.guideSeen=0");shot("home","UI.tab='home';render()")
  shot("ai","UI.tab='more';UI.sub.more='prof';render();window.scrollTo(0,0)")
  pg.click("text=Sửa thông tin");pg.set_input_files(".phbox input[type=file]:not([name])","face.jpg");pg.wait_for_selector("#crop canvas");pg.fill("#crop .zr","1.6");pg.dispatch_event("#crop .zr","input");shot("face")
  pg.click("#crop [data-k=no]");pg.click("text=Huỷ")
  pg.evaluate("S.ai={code:'demo'};S.guideSeen=1;UI.tab='play';UI.sub.play='scan';UI.scan=null;render()")
  pg.set_input_files("input[data-f=scanImg]","card.jpg");pg.wait_for_selector("#crop canvas")
  bx=pg.locator("#crop canvas").bounding_box();pg.mouse.move(bx["x"]+2,bx["y"]+2);pg.mouse.down();pg.mouse.move(bx["x"]+20,bx["y"]+bx["height"]*.23,steps=4);pg.mouse.up()
  pg.mouse.move(bx["x"]+bx["width"]-2,bx["y"]+bx["height"]-2);pg.mouse.down();pg.mouse.move(bx["x"]+bx["width"]-20,bx["y"]+bx["height"]*.72,steps=4);pg.mouse.up();shot("doc")
  pg.click("#crop [data-k=ok]");pg.wait_for_selector(".sg",timeout=15000);pg.wait_for_timeout(800);pg.evaluate("document.querySelector('.sg').closest('.card').scrollIntoView()");pg.evaluate("window.scrollBy(0,-120)");shot("read")
  pg.evaluate("UI.scan=null;UI.tab='play';UI.sub.play='live';render()");pg.click("text=Bắt đầu ghi điểm");pg.wait_for_timeout(400);pg.evaluate("window.scrollTo(0,0)");shot("live")
  pg.evaluate("A.focusToggle&&0");pg.evaluate("S.live=null;S.focus&&(S.focus.on=false);UI.tab='play';UI.sub.play='up';render();window.scrollTo(0,0)");shot("up")
  pg.evaluate("UI.tab='hist';render()");shot("hist")
  pg.evaluate("UI.tab='course';render()");shot("course")
  pg.evaluate("UI.tab='more';UI.sub.more='menu';render()");shot("menu")
  b.close()
srv.shutdown()
