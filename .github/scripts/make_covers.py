import io, os, re, html, urllib.request, urllib.parse
from PIL import Image, ImageOps, ImageFilter

UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36', 'Referer': 'https://www.facebook.com/', 'Accept': 'image/avif,image/webp,image/*,*/*;q=0.8'}

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read()

def fetch_image(url):
    return ImageOps.exif_transpose(Image.open(io.BytesIO(fetch(url)))).convert('RGB')

def facebook_thumb(reel_id):
    url = 'https://www.facebook.com/plugins/video.php?href=' + urllib.parse.quote('https://www.facebook.com/reel/' + reel_id, safe='') + '&show_text=false&width=405'
    page = html.unescape(fetch(url).decode('utf-8', 'ignore').replace('\\/', '/'))
    candidates = re.findall(r'https://scontent[^"\' ]+\.jpg[^"\' ]*', page)
    candidates = [c for c in candidates if 'profile' not in c and 's320x320' not in c]
    print('facebook', reel_id, 'thumb candidates', len(candidates))
    if not candidates:
        raise RuntimeError('no facebook thumbnail found')
        exec(chr(10).join(["def safe(c):"," try:","  return fetch_image(c)"," except Exception as e:","  print('candidate failed',repr(e))"]), globals()); imgs=[im for im in map(safe, list(dict.fromkeys(candidates))[:20]) if im]; print('facebook candidate sizes',[im.size for im in imgs]); return min(imgs, key=lambda im: abs(im.width/im.height-0.5625))

exec(chr(10).join(["def facebook_thumb(reel_id, _orig=facebook_thumb):"," import subprocess, json"," try:","  out=subprocess.check_output(['yt-dlp','--no-warnings','-J','https://www.facebook.com/reel/'+reel_id],text=True,timeout=90)","  thumb=json.loads(out).get('thumbnail')","  print('yt-dlp thumb',thumb)","  return fetch_image(thumb) if thumb else _orig(reel_id)"," except Exception as e:","  print('yt-dlp failed',repr(e)); return _orig(reel_id)"]),globals()) 
def tiktok_thumb(video_id):
    for url in ['https://www.tiktok.com/embed/v2/' + video_id, 'https://www.tiktok.com/@namifarm/video/' + video_id]:
        try:
            page = html.unescape(fetch(url).decode('utf-8', 'ignore').replace('\\/', '/').replace('\\u002F', '/'))
        except Exception as e:
            print('tiktok fetch failed', url, repr(e))
            continue
        candidates = re.findall(r'https://[^"\' ]*tiktokcdn[^"\' ]+\.(?:jpeg|jpg|webp)[^"\' ]*', page)
        candidates = [c for c in candidates if 'avatar' not in c]
        exec(chr(10).join(["import re as _re","_m=_re.search(r'property=\"og:image\" content=\"([^\"]+)\"',page) or _re.search(r'\"originCover\":\"([^\"]+)\"',page) or _re.search(r'\"cover\":\"([^\"]+)\"',page)","print('tiktok og cover',_m.group(1)[:160] if _m else None)","candidates[:]=[_m.group(1)] if _m else candidates"]),globals(),locals()); print('tiktok', video_id, url, 'thumb candidates', len(candidates))
        if candidates:
            return min([fetch_image(c) for c in list(dict.fromkeys(candidates))[:8]], key=lambda im: im.width/im.height)
    page = fetch('https://anhtuanhaynoi.blogspot.com/').decode('utf-8', 'ignore')
    imgs = re.findall(r'<img[^>]+>', page)
    print('blogspot img tags', len(imgs))
    for tag in imgs:
        print('blogspot img', tag[:300])
    raise RuntimeError('no tiktok thumbnail found')

exec(chr(10).join(["def tiktok_thumb(video_id, _orig=tiktok_thumb):"," import subprocess, json"," try:","  out=subprocess.check_output(['yt-dlp','--no-warnings','-J','https://www.tiktok.com/@namifarm/video/'+video_id],text=True,timeout=90)","  thumb=json.loads(out).get('thumbnail')","  print('yt-dlp tiktok thumb',thumb)","  return fetch_image(thumb) if thumb else _orig(video_id)"," except Exception as e:","  print('yt-dlp tiktok failed',repr(e)); return _orig(video_id)"]),globals())
def save_cover(im, dst):
    im = im.crop(im.convert('L').point(lambda p: 255 if p > 18 else 0).getbbox() or (0, 0, im.width, im.height)); w, h = im.size
    target = 9 / 16
    if w / h >= 0.75:
        bg = im.resize((360, 640), Image.LANCZOS).filter(ImageFilter.GaussianBlur(24))
        fg = im.copy()
        fg.thumbnail((360, 640), Image.LANCZOS)
        bg.paste(fg, ((360 - fg.width) // 2, (640 - fg.height) // 2))
        out = bg
    elif w / h > target:
        nw = int(h * target); x = (w - nw) // 2
        out = im.crop((x, 0, x + nw, h)).resize((360, 640), Image.LANCZOS)
    else:
        nh = int(w / target); y = max(0, (h - nh) // 3)
        out = im.crop((0, y, w, y + nh)).resize((360, 640), Image.LANCZOS)
    out.save(dst, 'WEBP', quality=72, method=6)
    print(dst, out.size, os.path.getsize(dst), 'bytes')

def make(dst, getter):
    try:
        save_cover(getter(), dst)
    except Exception as e:
        print('FAILED cover', dst, repr(e))

make('assets/video-fb-tho-sua-ong-nuoc.webp', lambda: facebook_thumb('1649024480224502'))
make('assets/video-fb-vit-lon.webp', lambda: facebook_thumb('1646975490808337'))
make('assets/video-fb-dao-hoa.webp', lambda: facebook_thumb('1156619250623766'))
make('assets/video-fb-cau-ca.webp', lambda: facebook_thumb('1599867701905595'))
make('assets/video-tt-tuan-nay-la-lam.webp', lambda: tiktok_thumb('7512139164393950471'))
make('assets/video-tt-lai-la-anh-tuan.webp', lambda: tiktok_thumb('7512088329102331143'))
make('assets/video-tt-yeu-a-tuan.webp', lambda: tiktok_thumb('7511921624107535624'))
make('assets/video-tt-tren-thong-kinh-su.webp', lambda: tiktok_thumb('7512065930529099015'))
make('assets/video-yt-mien-tay-mua-nuoc-lu.webp', lambda: fetch_image('https://i.ytimg.com/vi/vOtOwB_ZnoY/hqdefault.jpg'))
make('assets/video-yt-karaoke-bai-ca-dat-phuong-nam.webp', lambda: fetch_image('https://i.ytimg.com/vi/kwwSC8EmJuc/hqdefault.jpg'))
make('assets/video-yt-karaoke-dia-mien-tay.webp', lambda: fetch_image('https://i.ytimg.com/vi/ZleO6XzD88I/hqdefault.jpg'))
make('assets/video-yt-karaoke-ve-day-ben-nhau.webp', lambda: fetch_image('https://i.ytimg.com/vi/hq_G5J4cDlc/hqdefault.jpg'))
