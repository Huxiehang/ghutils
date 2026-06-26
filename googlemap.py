url_vt='https://www.google.com/maps/vt/pb=!1m5!1m4!1i{z}!2i{x}!3i{y}!4i128!2m2!1e1!3i1008!3m9!2szh-CN!3shk!5e1105!12m1!1e4!12m1!1e47!12m1!1e3!4e0!5m1!1e0!23i1368782!23i1368785!23i4861626!23i10211310!23i1381938!23i47054629!23i47029525!23i72272233!23i72272234!23i72272236!23i10212276!23i94278263!23i72458815!23i10211069!23i94243289!23i94255677!23i72860224!23i10211515!23i94260020!23i100799651!23i72549439'
url='https://www.google.com/maps/vt/pb=!1m5!1m4!1i{z}!2i{x}!3i{y}!4i128!2m2!1e0!3i781999999!3m7!2szh-CN!3shk!5e1105!12m1!1e47!12m1!1e3!4e0!5m1!1e0!23i1368782!23i1368785!23i4861626!23i10211310!23i1381938!23i47054629!23i47029525!23i72272233!23i72272234!23i72272236!23i10212276!23i94278263!23i72458815!23i10211069!23i94243289!23i94255677!23i72860224!23i10211515!23i94260020!23i100799651!23i72549439'

# url='https://tile.openstreetmap.org/{z}/{x}/{y}.png'
root=r'E:\csq\osm2pgsql-bin\CityCLR\tiles_g'
proxies={
    'http':'http://127.0.0.1:7897',
    'https':'http://127.0.0.1:7897'
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "image/webp,image/apng,image/*,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Referer": "https://www.openstreetmap.org/",
    "Cache-Control": "max-age=0",
    "DNT": "1",
    "Connection": "keep-alive"
}

from concurrent.futures import ThreadPoolExecutor
import requests,os

def fetch_url(url,fn):
    try:
        r = requests.get(url, headers=headers, timeout=10,proxies=proxies) # headers
        with open(fn,'wb') as f:
            f.write(r.content)
        return url, r.status_code, r.content
    except Exception as e:
        return url, None, str(e)

def thread_fetch(grid,z):
    files=[]
    with ThreadPoolExecutor(max_workers=32) as executor:
        for x,y in grid.reshape(2,-1).T:
            fn=os.path.join(root,f"{z}//{x}_{y}.png")
            files.append(fn)
            if not os.path.exists(fn):
                # executor.submit(fetch_url, url.format(x=x,y=y,z=z+1),fn) # z+1 for osm
                executor.submit(fetch_url, url.format(x=x,y=y,z=z),fn)
    return files