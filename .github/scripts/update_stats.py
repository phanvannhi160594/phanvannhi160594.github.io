import json, os, re, urllib.request, urllib.parse
from datetime import date

UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36', 'Accept-Language': 'vi-VN,vi;q=0.9'}

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode('utf-8', 'ignore')

def fmt(n):
    if n >= 1000000:
        return ('%.1f' % (n / 1000000)).replace('.', ',').replace(',0', '') + 'Tr'
    if n >= 1000:
        return ('%.1f' % (n / 1000)).replace('.', ',').replace(',0', '') + 'K'
    return str(n)

with open('stats.json', encoding='utf-8') as f:
    stats = json.load(f)
changed = False

key = os.environ.get('YOUTUBE_API_KEY', '').strip()
if key:
    try:
        url = 'https://www.googleapis.com/youtube/v3/channels?part=statistics&forHandle=' + urllib.parse.quote('@namifarm') + '&key=' + urllib.parse.quote(key)
        data = json.loads(fetch(url))
        subs = int(data['items'][0]['statistics']['subscriberCount'])
        stats['youtube'].update(subscribers=subs, display=fmt(subs), source='youtube-data-api')
        changed = True
        print('youtube subscribers', subs)
    except Exception as e:
        print('youtube api failed, keeping last value', repr(e))
else:
    print('YOUTUBE_API_KEY not set, keeping last youtube value')

try:
    page = fetch('https://www.tiktok.com/@namifarm')
    m = re.search(r'"followerCount"\s*:\s*(\d+)', page)
    if m:
        followers = int(m.group(1))
        stats['tiktok'].update(followers=followers, display=fmt(followers), source='public-profile')
        changed = True
        print('tiktok followers', followers)
    else:
        print('tiktok followerCount not found, keeping last value')
except Exception as e:
    print('tiktok fetch failed, keeping last value', repr(e))

fb_token = os.environ.get('FACEBOOK_ACCESS_TOKEN', '').strip()
fb_id = os.environ.get('FACEBOOK_PAGE_ID', '').strip()
if fb_token and fb_id:
    try:
        data = json.loads(fetch('https://graph.facebook.com/v21.0/' + urllib.parse.quote(fb_id) + '?fields=followers_count&access_token=' + urllib.parse.quote(fb_token)))
        followers = int(data['followers_count'])
        stats['facebook'].update(followers=followers, display=f'{followers:,}'.replace(',', '.'), exact=True, source='facebook-graph-api')
        changed = True
        print('facebook followers exact', followers)
    except Exception as e:
        print('facebook api failed, keeping last value', repr(e))
else:
    print('FACEBOOK_ACCESS_TOKEN/FACEBOOK_PAGE_ID not set, keeping public rounded value', stats['facebook'].get('display'))

if changed:
    stats['updated_at'] = date.today().isoformat()
    with open('stats.json', 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
        f.write('\n')

with open('index.html', encoding='utf-8') as f:
    html = f.read()
original = html
fb = stats['facebook']['display']; yt = stats['youtube']['display']; tt = stats['tiktok']['display']
html = html.replace('<b>~3K</b>', f'<b data-stat="facebook">{fb}</b>')
html = html.replace('<b>~590</b>', f'<b data-stat="youtube">{yt}</b>')
html = html.replace('<b>@namifarm</b><span>♪ theo dõi TikTok</span>', f'<b data-stat="tiktok">{tt}</b><span>♪ người theo dõi TikTok</span>')
html = html.replace('Khoảng 3K người theo dõi', f'<span data-stat="facebook">{fb}</span> người theo dõi')
html = html.replace('590 người đăng ký', f'<span data-stat="youtube">{yt}</span> người đăng ký')
if 'data-stat-updated' not in html:
    html = html.replace('</div><section class="reveal characters">', '</div><p data-stat-updated style="text-align:center;color:#53665c;font-size:13px;font-weight:700;margin:8px 0 0"></p><section class="reveal characters">', 1)
script = "<script>(function(){function loadStats(){fetch('stats.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json();}).then(function(s){document.querySelectorAll('[data-stat]').forEach(function(el){var v=s[el.getAttribute('data-stat')];if(v&&v.display)el.textContent=v.display;});var u=document.querySelector('[data-stat-updated]');if(u&&s.updated_at){var p=s.updated_at.split('-');u.textContent='Cập nhật số theo dõi: '+p[2]+'/'+p[1]+'/'+p[0];}}).catch(function(){});}loadStats();setInterval(loadStats,60000);})();</script>"
if 'loadStats' not in html:
    html = html.replace('</body>', script + '</body>', 1)
if html != original:
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('index.html stats frontend updated')
