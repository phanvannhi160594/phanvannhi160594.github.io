import re

with open('index.html', encoding='utf-8') as f:
    html = f.read()
original = html

# Hero buttons
old_hero = '<div class="poster-actions"><a href="https://youtube.com/@namifarm" target="_blank" rel="noopener">▶ Xem YouTube</a><a class="alt" href="assets/poster-atuan-farm.jpg">Xem poster</a></div>'
new_hero = '<div class="poster-actions"><a href="https://www.facebook.com/Phanvannhi1605" target="_blank" rel="noopener" style="background:#1877f2;color:#fff">▶ Xem Facebook</a><a class="alt" href="https://youtube.com/@namifarm" target="_blank" rel="noopener">Xem thêm</a></div>'
if old_hero in html:
    html = html.replace(old_hero, new_hero)
assert '▶ Xem Facebook</a>' in html and 'https://www.facebook.com/Phanvannhi1605' in html
html = html.replace('<a class="alt" href="#video-noi-bat">Xem thêm</a>', '<a class="alt" href="https://youtube.com/@namifarm" target="_blank" rel="noopener">Xem thêm</a>'); assert 'https://youtube.com/@namifarm" target="_blank" rel="noopener">Xem thêm</a>' in html

# Poster main image: use the light WebP version
html = html.replace('src="assets/poster-atuan-farm-web.webp" width="1200" height="675"', 'src="assets/banner-atuan-farm-1600.webp" srcset="assets/banner-atuan-farm-900.webp 900w, assets/banner-atuan-farm-1600.webp 1600w" sizes="(max-width:700px) 100vw, 1200px" width="1600" height="900"'); html = html.replace('src="assets/poster-atuan-farm.jpg"', 'src="assets/banner-atuan-farm-1600.webp" srcset="assets/banner-atuan-farm-900.webp 900w, assets/banner-atuan-farm-1600.webp 1600w" sizes="(max-width:700px) 100vw, 1200px" width="1600" height="900" decoding="async"'); html = html.replace('<link rel="preload" as="image" href="assets/poster-atuan-farm-web.webp" fetchpriority="high">', '<link rel="preload" as="image" imagesrcset="assets/banner-atuan-farm-900.webp 900w, assets/banner-atuan-farm-1600.webp 1600w" imagesizes="(max-width:700px) 100vw, 1200px" fetchpriority="high">'); html = html.replace('http://anhtuanhaynoi.com/assets/poster-atuan-farm.jpg', 'https://anhtuanhaynoi.com/assets/banner-atuan-farm-1600.webp'); html = html.replace('alt="Tuấn và Phúc Py trước nhà quê miền Tây"', 'alt="Banner ATUAN FARM — Anh Tuấn Hay Nói — Hài miền Tây Tuấn &amp; Phúc Py — anhtuanhaynoi.com"'); html = html.replace('<figcaption>Tuấn &amp; Phúc Py 🌾</figcaption>', ''); html = html if 'responsive-v2' in html else html.replace('</head>', '<style>/*responsive-v2*/html,body{overflow-x:hidden}img{max-width:100%}main{max-width:1200px}.hero{background-image:radial-gradient(700px 420px at 15% 0%,rgba(255,232,163,.55),transparent 60%),radial-gradient(700px 420px at 90% 110%,rgba(45,157,95,.65),transparent 60%),linear-gradient(135deg,#14532d,#1c7a43 55%,#2d9d5f)!important}.poster{max-width:1200px;display:block}.poster-photo{margin-top:22px}.poster-photo .main{width:100%;height:auto;object-fit:contain}.poster-actions{flex-wrap:wrap}.fv .fv-track{align-items:stretch}.fv .fv-card{display:flex;flex-direction:column}.fv .fv-body{flex:1;display:flex;flex-direction:column}.fv .fv-body h3{min-height:69px}.fv .fv-views{margin-top:auto}.fv .fv-btn{height:48px;display:flex;align-items:center;justify-content:center;padding:0 12px}@media(max-width:700px){.hero{padding:36px 14px 30px}.avatar{width:104px;height:104px}.poster{padding:18px 14px;text-align:center}.poster h2{font-size:34px}.poster p{font-size:16px}.poster-actions a{flex:1 1 130px;text-align:center;padding:13px 10px}.stats{flex-wrap:nowrap;gap:8px}.stat{min-width:0;flex:1;padding:12px 6px}.stat b{font-size:21px}.stat span{font-size:11px}main{padding:24px 14px 44px}h2{font-size:24px}.links{grid-template-columns:1fr}.char-row{flex-wrap:nowrap;gap:12px}.char{width:50%}.char-photo{width:min(36vw,148px);height:min(36vw,148px)}.fv .fv-card{flex-basis:min(68vw,260px)}.card{padding:18px}}</style></head>', 1); html = html if '<p data-stat-updated' in html else re.sub(r'</div>\s*</header>', '<p data-stat-updated style="position:relative;z-index:1;margin:10px 0 0;font-size:13px;opacity:.92">Cập nhật số theo dõi: 20/12/2026</p></div></header>', html, count=1)

# Remove the small circular inset on the poster/banner
html, n_face = re.subn(r'<span class="face">.*?</span>', '', html, flags=re.S)
print('face inset removed:', n_face)
assert 'ref-tuan-character-preset' not in html

# Remove the old "Video moi nhat" section entirely
html, n_latest = re.subn(r'<section class="reveal"><h2>🎬 Video mới nhất</h2>.*?</section>', '', html, flags=re.S)
print('latest video section removed:', n_latest)
assert 'Video mới nhất' not in html
assert 'Xem tất cả video trên YouTube' not in html

videos = [
    dict(platform='facebook', badge='Facebook Reels', title='Anh thợ sửa ống nước Tuấn Ní, gọi thợ mất mặt!', views='👁 74 nghìn lượt xem', cover='assets/video-fb-tho-sua-ong-nuoc.webp', link='https://www.facebook.com/reel/1649024480224502', embed='https://www.facebook.com/plugins/video.php?href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1649024480224502&amp;show_text=false&amp;width=405&amp;autoplay=true', btn='Xem trên Facebook', cls='fv-fb', alt=None),
    dict(platform='facebook', badge='Facebook Reels', title='Ăn liền 3 hột vịt lộn “để mai có sức”', views='👁 63 nghìn lượt xem', cover='assets/video-fb-vit-lon.webp', link='https://www.facebook.com/reel/1646975490808337', embed='https://www.facebook.com/plugins/video.php?href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1646975490808337&amp;show_text=false&amp;width=405&amp;autoplay=true', btn='Xem trên Facebook', cls='fv-fb', alt=None),
    dict(platform='tiktok', badge='TikTok', title='Tuấn này lạ lắm', views='👁 15,1 nghìn lượt xem', cover='assets/video-tt-tuan-nay-la-lam.webp', link='https://www.tiktok.com/@namifarm/video/7512139164393950471', embed='https://www.tiktok.com/embed/v2/7512139164393950471?autoplay=1', btn='Xem trên TikTok', cls='fv-tt', alt=None),
    dict(platform='tiktok', badge='TikTok', title='Lại là anh Tuấn', views='👁 7.564 lượt xem', cover='assets/video-tt-lai-la-anh-tuan.webp', link='https://www.tiktok.com/@namifarm/video/7512088329102331143', embed='https://www.tiktok.com/embed/v2/7512088329102331143?autoplay=1', btn='Xem trên TikTok', cls='fv-tt', alt=None),
    dict(platform='youtube', badge='YouTube', title='Miền Tây mùa nước lũ – kỷ niệm tuổi thơ bắt cá đồng', views='👁 65 lượt xem', cover='assets/video-yt-mien-tay-mua-nuoc-lu.webp', link='https://www.youtube.com/watch?v=vOtOwB_ZnoY', embed='https://www.youtube-nocookie.com/embed/vOtOwB_ZnoY?autoplay=1&amp;rel=0', btn='Xem trên YouTube', cls='fv-yt', alt=None),
    dict(platform='youtube', badge='YouTube', title='Karaoke Bài Ca Đất Phương Nam', views='👁 1,4 nghìn lượt xem', cover='assets/video-yt-karaoke-bai-ca-dat-phuong-nam.webp', link='https://www.youtube.com/watch?v=kwwSC8EmJuc', embed='https://www.youtube-nocookie.com/embed/kwwSC8EmJuc?autoplay=1&amp;rel=0', btn='Xem trên YouTube', cls='fv-yt', alt=None),
]

def card(v):
    alt = ''
    if v['alt']:
        alt = f'<a class="fv-alt" href="{v["alt"][1]}" target="_blank" rel="noopener">{v["alt"][0]}</a>'
    return (
        f'<article class="fv-card" data-platform="{v["platform"]}">'
        f'<button type="button" class="fv-cover" data-embed="{v["embed"]}" aria-label="Phát video {v["title"]} ngay trên website">'
        f'<img src="{v["cover"]}" alt="Ảnh bìa video {v["title"]}" width="405" height="720" loading="lazy" decoding="async">'
        f'<span class="fv-play" aria-hidden="true">▶</span><span class="fv-badge">{v["badge"]}</span></button>'
        f'<div class="fv-body"><h3>{v["title"]}</h3><p class="fv-views">{v["views"]}</p>'
        f'<a class="fv-btn {v["cls"]}" href="{v["link"]}" target="_blank" rel="noopener">{v["btn"]}</a>{alt}</div></article>'
    )

videos = videos + [dict(platform='facebook', badge='Facebook Reels', title='Đàn ông đào hoa được khen, đàn bà bị chê, tại sao?', views='👁 20 nghìn lượt xem', cover='assets/video-fb-dao-hoa.webp', link='https://www.facebook.com/reel/1156619250623766', embed='https://www.facebook.com/plugins/video.php?href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1156619250623766&amp;show_text=false&amp;width=405&amp;autoplay=true', btn='Xem trên Facebook', cls='fv-fb', alt=None), dict(platform='facebook', badge='Facebook Reels', title='Ngồi câu từ sáng, Tuấn nói được một con... ngồi kế bên', views='👁 20 nghìn lượt xem', cover='assets/video-fb-cau-ca.webp', link='https://www.facebook.com/reel/1599867701905595', embed='https://www.facebook.com/plugins/video.php?href=https%3A%2F%2Fwww.facebook.com%2Freel%2F1599867701905595&amp;show_text=false&amp;width=405&amp;autoplay=true', btn='Xem trên Facebook', cls='fv-fb', alt=None), dict(platform='tiktok', badge='TikTok', title='Yêu a Tuấn hay nói hơn', views='👁 7.367 lượt xem', cover='assets/video-tt-yeu-a-tuan.webp', link='https://www.tiktok.com/@namifarm/video/7511921624107535624', embed='https://www.tiktok.com/embed/v2/7511921624107535624?autoplay=1', btn='Xem trên TikTok', cls='fv-tt', alt=None), dict(platform='tiktok', badge='TikTok', title='Trên thông kinh sử dưới dài một gang...', views='👁 7.353 lượt xem', cover='assets/video-tt-tren-thong-kinh-su.webp', link='https://www.tiktok.com/@namifarm/video/7512065930529099015', embed='https://www.tiktok.com/embed/v2/7512065930529099015?autoplay=1', btn='Xem trên TikTok', cls='fv-tt', alt=None), dict(platform='youtube', badge='YouTube', title='Karaoke Dìa Miền tây (Có Lời Chạy)', views='👁 156 lượt xem', cover='assets/video-yt-karaoke-dia-mien-tay.webp', link='https://www.youtube.com/watch?v=ZleO6XzD88I', embed='https://www.youtube-nocookie.com/embed/ZleO6XzD88I?autoplay=1&amp;rel=0', btn='Xem trên YouTube', cls='fv-yt', alt=None), dict(platform='youtube', badge='YouTube', title='Karaoke Về Đây Bên Nhau Beat Nhạc Trẻ Trung Sống Động (Có Lời Chạy)', views='👁 179 lượt xem', cover='assets/video-yt-karaoke-ve-day-ben-nhau.webp', link='https://www.youtube.com/watch?v=hq_G5J4cDlc', embed='https://www.youtube-nocookie.com/embed/hq_G5J4cDlc?autoplay=1&amp;rel=0', btn='Xem trên YouTube', cls='fv-yt', alt=None)]; rows = ''
for platform, heading in [('facebook', '📘 Facebook Reels'), ('tiktok', '🎵 TikTok'), ('youtube', '▶️ YouTube')]:
    cards = ''.join(card(v) for v in videos if v['platform'] == platform)
    rows += (
        f'<div class="fv-row"><div class="fv-row-head"><h3>{heading}</h3>'
        f'<div class="fv-arrows"><button type="button" data-scroll="fv-track-{platform}" data-dir="-1" aria-label="Video trước {heading}">‹</button>'
        f'<button type="button" data-scroll="fv-track-{platform}" data-dir="1" aria-label="Video tiếp {heading}">›</button></div></div>'
        f'<div class="fv-track" id="fv-track-{platform}">{cards}</div></div>'
    )

section = '''<section class="reveal fv" id="video-noi-bat" aria-label="Video nổi bật"><style>.fv{scroll-margin-top:24px}.fv-head h2{margin:0}.fv-head p{margin:6px 0 0;color:#53665c;font-weight:700}.fv-row{margin-top:26px}.fv-row-head{display:flex;justify-content:space-between;align-items:center;gap:12px}.fv-row-head h3{margin:0;font-size:22px;color:#14532d}.fv-arrows{display:flex;gap:8px}.fv-arrows button{width:42px;height:42px;border-radius:50%;border:1px solid rgba(18,53,31,.18);background:#fff;color:#14532d;font-size:26px;line-height:1;cursor:pointer}.fv-track{display:flex;gap:16px;overflow-x:auto;padding:14px 2px 18px;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:thin}.fv-card{flex:0 0 238px;scroll-snap-align:start;background:#fff;border:1px solid rgba(18,53,31,.12);border-radius:22px;overflow:hidden;box-shadow:0 14px 34px rgba(18,53,31,.14)}.fv-cover{position:relative;display:block;width:100%;padding:0;border:0;aspect-ratio:9/16;background:#12351f;cursor:pointer}.fv-cover img{width:100%;height:100%;object-fit:cover;object-position:center;display:block}.fv-player{display:block;width:100%;aspect-ratio:9/16;border:0;background:#000}.fv-play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:58px;height:58px;border:3px solid #fff;box-sizing:border-box;border-radius:50%;background:rgba(0,0,0,.45);color:#fff;display:grid;place-items:center;font-size:24px;padding-left:4px}.fv-badge{position:absolute;left:12px;top:12px;background:rgba(18,53,31,.88);color:#fff;border-radius:999px;padding:6px 10px;font-size:12px;font-weight:800}.fv-body{padding:14px}.fv-body h3{font-size:17px;line-height:1.35;margin:0 0 8px;min-height:46px}.fv-views{margin:0 0 12px;color:#53665c;font-weight:700}.fv-btn{display:block;text-align:center;text-decoration:none;font-weight:900;border-radius:14px;padding:12px;color:#fff;background:#14532d}.fv-btn.fv-fb{background:#1877f2}.fv-btn.fv-tt{background:#111}.fv-btn.fv-yt{background:#e62117}.fv-alt{display:block;text-align:center;margin-top:9px;font-weight:800;color:#14532d}@media(max-width:640px){.fv-card{flex-basis:218px}.fv-arrows{display:none}}</style><div class="fv-head"><h2>🔥 Video nổi bật</h2><p>Lượt xem ghi nhận ngày 20/12/2026 · Bấm ▶ để phát ngay trên website</p></div>__ROWS__<script>(function(){document.querySelectorAll('.fv-cover').forEach(function(btn){btn.addEventListener('click',function(){var iframe=document.createElement('iframe');iframe.src=btn.getAttribute('data-embed');iframe.title=btn.getAttribute('aria-label');iframe.className='fv-player';iframe.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';iframe.allowFullscreen=true;btn.replaceWith(iframe);});});document.querySelectorAll('[data-scroll]').forEach(function(btn){btn.addEventListener('click',function(){var track=document.getElementById(btn.getAttribute('data-scroll'));if(track)track.scrollBy({left:540*Number(btn.getAttribute('data-dir')),behavior:'smooth'});});});})();</script></section>'''
section = section.replace('__ROWS__', rows)

html, n_fv = re.subn(r'<section class="reveal fv" id="video-noi-bat".*?</script></section>', lambda m: section, html, count=1, flags=re.S)
print('featured section replaced:', n_fv)
assert n_fv == 1
assert html.count('fv-row-head') >= 3
assert 'data-embed=' in html

if html != original:
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('index.html updated', len(html))
else:
    print('index.html unchanged')
