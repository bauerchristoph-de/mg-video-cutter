import sys,json,os,subprocess,urllib.parse
from playwright.sync_api import sync_playwright
DEMO=json.load(open('demo.json'))
sel=sys.argv[1:] or [d['name'] for d in DEMO]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':760})
    for d in DEMO:
        if d['name'] not in sel: continue
        n=d['name'];dur=d.get('dur',5);os.makedirs(f'L_{n}',exist_ok=True)
        pg.goto('file://'+os.getcwd()+'/lib.html?p='+urllib.parse.quote(json.dumps(d['p'])))
        for i in range(int(dur*30)):
            pg.evaluate(f'setT({i/30})');pg.screenshot(path=f'L_{n}/{i:04d}.png')
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'L_{n}/%04d.png','-c:v','libx264','-pix_fmt','yuv420p',f'L_{n}.mp4'])
        print(n,'ok')
    b.close()
