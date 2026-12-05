"""Tạo các trang mục "Góc nhìn AI" từ bài viết trong _src/goc-nhin-ai/bai-viet/.

Cách thêm bài mới:
  1. Tạo file _src/goc-nhin-ai/bai-viet/<thu-tu>-<duong-dan>.html (xem file mẫu có sẵn):
     phần đầu là các dòng "khóa: giá trị", một dòng "---", sau đó là nội dung HTML của bài
     (dùng <h2 id="..."> cho các mục để tự tạo mục lục).
  2. Đặt ảnh minh họa vào assets/goc-nhin-ai/ (tỷ lệ 16:9, nên 1200x675).
  3. Chạy:  python _src/goc-nhin-ai/build.py
     Lệnh này tạo lại goc-nhin-ai/index.html, goc-nhin-ai/<duong-dan>/index.html,
     mục "Góc nhìn AI" trên trang chủ và sitemap.xml.
"""
import html, json, math, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / '_src' / 'goc-nhin-ai' / 'bai-viet'
OUT = ROOT / 'goc-nhin-ai'
SITE = 'https://aibiz.com.vn'
SECTION = 'Góc nhìn AI'
AUTHOR = 'Ngô Phú Mạnh'
AUTHOR_TITLE = 'AI Business Architect'

def esc(s):
    return html.escape(s, quote=True)

def load_posts():
    posts = []
    for f in sorted(SRC.glob('*.html')):
        raw = f.read_text(encoding='utf-8')
        head, body = raw.split('\n---\n', 1)
        meta = {}
        for line in head.strip().splitlines():
            k, v = line.split(':', 1)
            meta[k.strip()] = v.strip()
        meta['body'] = body.strip()
        text = re.sub(r'<[^>]+>', ' ', body)
        meta['words'] = len(text.split())
        meta['minutes'] = max(3, math.ceil(meta['words'] / 220))
        meta['toc'] = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        meta['url'] = f"{SITE}/goc-nhin-ai/{meta['slug']}/"
        meta['img_url'] = f"{SITE}/assets/goc-nhin-ai/{meta['image']}"
        d = meta['date']
        meta['date_vn'] = f"{d[8:10]}/{d[5:7]}/{d[0:4]}"
        posts.append(meta)
    return posts

def header(current):
    nav = [('/', 'Trang chủ'), ('/goc-nhin-ai/', SECTION), ('/#audit-ai', 'Audit AI'), ('/#tai-lieu', 'Tài liệu miễn phí')]
    cur = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cur if h == current else ""}>{t}</a>' for h, t in nav)
    return f'''<a class="skip" href="#noi-dung">Bỏ qua, đến nội dung chính</a>
<header class="bh"><div class="bw bh-in">
<a class="bh-logo" href="/"><img src="/assets/logo-aibiz.webp" alt="AIBIZ – về trang chủ" width="169" height="160"/></a>
<nav class="bh-nav" aria-label="Điều hướng chính">{links}</nav>
<a class="bbtn" href="/#lien-he">Đăng ký Audit AI</a>
</div></header>'''

FOOTER = f'''<footer class="bf"><div class="bw">
<p><strong>AIBIZ – AI for Business Growth</strong> · Đào tạo, tư vấn và triển khai AI ứng dụng cho doanh nghiệp SME.</p>
<p><a href="/">Trang chủ</a> · <a href="/goc-nhin-ai/">{SECTION}</a> · <a href="/#faq">Câu hỏi thường gặp</a> · <a href="/chinh-sach-bao-mat.html">Chính sách bảo mật</a> · Điện thoại/Zalo <a href="https://zalo.me/0983423822" target="_blank" rel="noopener">098 342 3822</a></p>
<p>© 2026 AIBIZ.com.vn</p>
</div></footer>'''

CTA = '''<aside class="cta">
<h2>Chưa biết nên bắt đầu AI từ workflow nào?</h2>
<p>Nhận miễn phí “Checklist chọn workflow AI đầu tiên cho SME” (PDF 8 trang), hoặc đăng ký buổi Audit AI 30 phút để cùng chọn đúng điểm bắt đầu cho doanh nghiệp.</p>
<p class="cta-btns"><a class="bbtn" href="/#tai-lieu">Nhận checklist miễn phí</a><a class="bbtn ghost" href="/#lien-he">Đăng ký Audit AI 30 phút</a></p>
</aside>'''

ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "AIBIZ – AI for Business Growth", "url": f"{SITE}/", "logo": f"{SITE}/assets/icon-512.png"}

def head(title, desc, url, image, ogtype, ld):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}"/>
<link rel="canonical" href="{url}"/>
<meta name="robots" content="index, follow"/>
<meta name="theme-color" content="#12263F"/>
<link rel="icon" href="/favicon.ico?v=2" sizes="48x48"/>
<link rel="icon" type="image/png" href="/assets/favicon-32.png?v=2" sizes="32x32"/>
<link rel="icon" type="image/png" href="/assets/icon-192.png?v=2" sizes="192x192"/>
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2"/>
<meta property="og:type" content="{ogtype}"/>
<meta property="og:locale" content="vi_VN"/>
<meta property="og:site_name" content="AIBIZ"/>
<meta property="og:title" content="{esc(title)}"/>
<meta property="og:description" content="{esc(desc)}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="{image}"/>
<meta name="twitter:card" content="summary_large_image"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;700;800&amp;display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="/assets/goc-nhin-ai.css"/>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
'''

def card(p, h='h2', cls='card'):
    return (f'<article class="{cls}"><a href="/goc-nhin-ai/{p["slug"]}/">'
            f'<img src="/assets/goc-nhin-ai/{p["image"]}" alt="" width="1200" height="675" loading="lazy"/>'
            f'<span class="tag">{esc(p["tag"])}</span><{h}>{esc(p["title"])}</{h}></a>'
            f'<p>{esc(p["description"])}</p>'
            f'<p class="post-meta"><time datetime="{p["date"]}">{p["date_vn"]}</time> · {p["minutes"]} phút đọc</p></article>')

def build_index(posts):
    title = f'{SECTION} – Ứng dụng AI cho doanh nghiệp SME | AIBIZ'
    desc = 'Góc nhìn thực tế về ứng dụng AI cho CEO và chủ doanh nghiệp SME: bắt đầu từ đâu, lộ trình 30–90 ngày, AI Agent, tự động hóa, mô hình OPC và dùng AI an toàn.'
    url = f'{SITE}/goc-nhin-ai/'
    ld = {"@context": "https://schema.org", "@type": "Blog", "@id": url + "#blog", "name": f"{SECTION} – AIBIZ", "url": url,
          "description": desc, "inLanguage": "vi", "publisher": ORG,
          "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": p['url'], "datePublished": p['date']} for p in posts]}
    page = head(title, desc, url, f'{SITE}/assets/og-image.jpg', 'website', ld) + header('/goc-nhin-ai/') + f'''
<main id="noi-dung" class="bw">
<header class="blog-head"><p class="eyebrow">{SECTION}</p><h1>Ứng dụng AI cho doanh nghiệp SME, nhìn từ góc vận hành</h1>
<p>Những bài viết ngắn, thực tế dành cho CEO, chủ doanh nghiệp và đội ngũ quản lý: chọn đúng điểm bắt đầu, triển khai từng bước và đo được hiệu quả.</p></header>
<div class="cards">{"".join(card(p) for p in posts)}</div>
{CTA}
</main>
{FOOTER}
<script src="/assets/zalo-link.js?v=1" defer></script>
</body>
</html>
'''
    (OUT / 'index.html').write_text(page, encoding='utf-8', newline='\n')

def build_post(p, posts):
    by = {q['slug']: q for q in posts}
    rel = [by[s.strip()] for s in p.get('related', '').split(',') if s.strip() in by]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": p['url'] + "#article", "headline": p['title'], "description": p['description'],
         "image": p['img_url'], "datePublished": p['date'], "dateModified": p['date'], "inLanguage": "vi",
         "mainEntityOfPage": p['url'], "wordCount": p['words'],
         "author": {"@type": "Person", "@id": f"{SITE}/#expert", "name": AUTHOR, "jobTitle": AUTHOR_TITLE, "url": f"{SITE}/#chuyen-gia"},
         "publisher": ORG},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": SECTION, "item": f"{SITE}/goc-nhin-ai/"},
            {"@type": "ListItem", "position": 3, "name": p['title'], "item": p['url']}]}]}
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in p['toc'])
    related = ''.join(f'<li><a href="/goc-nhin-ai/{q["slug"]}/">{esc(q["title"])}</a></li>' for q in rel)
    page = head(f'{p["title"]} | AIBIZ', p['description'], p['url'], p['img_url'], 'article', ld) + header('') + f'''
<main id="noi-dung" class="bw post">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Trang chủ</a> › <a href="/goc-nhin-ai/">{SECTION}</a></nav>
<article>
<header class="post-head">
<span class="tag">{esc(p["tag"])}</span>
<h1>{esc(p["title"])}</h1>
<p class="post-meta">{AUTHOR} – {AUTHOR_TITLE} · <time datetime="{p["date"]}">{p["date_vn"]}</time> · {p["minutes"]} phút đọc</p>
<img class="post-img" src="/assets/goc-nhin-ai/{p["image"]}" alt="{esc(p["image_alt"])}" width="1200" height="675"/>
</header>
<nav class="toc" aria-label="Mục lục"><strong>Nội dung chính</strong><ol>{toc}</ol></nav>
<div class="post-body">
{p["body"]}
</div>
<div class="author"><img src="/assets/ngo-phu-manh-avatar.webp" alt="" width="64" height="64"/><p><strong>{AUTHOR}</strong> – gần 20 năm quản trị nhân sự, tái cấu trúc và hệ thống hóa doanh nghiệp; người phát triển AIBIZ, giúp doanh nghiệp SME ứng dụng AI theo bài toán kinh doanh thực tế. <a href="/#chuyen-gia">Xem hồ sơ</a></p></div>
</article>
{CTA}
{"<section class='related'><h2>Bài viết liên quan</h2><ul>" + related + "</ul></section>" if related else ""}
</main>
{FOOTER}
<script src="/assets/zalo-link.js?v=1" defer></script>
</body>
</html>
'''
    d = OUT / p['slug']
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page, encoding='utf-8', newline='\n')

def update_home(posts):
    f = ROOT / 'index.html'
    t = f.read_text(encoding='utf-8')
    a, b = '<!-- GOC-NHIN-AI:START -->', '<!-- GOC-NHIN-AI:END -->'
    cards = ''.join(card(p, 'h3', 'post-card') for p in posts[:3])
    block = f'''{a}
<section class="section sec-white" id="goc-nhin-ai">
<div class="container">
<div class="section-head reveal">
<div class="eyebrow"><span class="dot"></span>{SECTION}</div>
<h2>Bài viết mới</h2>
<p>Góc nhìn thực tế về ứng dụng AI cho doanh nghiệp SME: bắt đầu từ đâu, triển khai thế nào và đo hiệu quả ra sao.</p>
</div>
<div class="home-posts reveal">{cards}</div>
<p class="home-posts-more reveal"><a class="btn btn-secondary" href="/goc-nhin-ai/">Xem tất cả bài viết</a></p>
</div>
</section>
{b}'''
    if a in t:
        t = t[:t.index(a)] + block + t[t.index(b) + len(b):]
    else:
        anchor = '<section class="section sec-ivory" id="faq">'
        assert t.count(anchor) == 1
        t = t.replace(anchor, block + '\n' + anchor)
    f.write_text(t, encoding='utf-8', newline='\n')

def update_sitemap(posts):
    f = ROOT / 'sitemap.xml'
    t = f.read_text(encoding='utf-8')
    t = re.sub(r'\s*<url>\s*<loc>https://aibiz\.com\.vn/goc-nhin-ai/[^<]*</loc>.*?</url>', '', t, flags=re.S)
    latest = max(p['date'] for p in posts)
    urls = [(f'{SITE}/goc-nhin-ai/', latest)] + [(p['url'], p['date']) for p in posts]
    add = ''.join(f'\n  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>' for u, d in urls)
    t = t.replace('\n</urlset>', add + '\n</urlset>')
    f.write_text(t, encoding='utf-8', newline='\n')

if __name__ == '__main__':
    posts = load_posts()
    OUT.mkdir(exist_ok=True)
    build_index(posts)
    for p in posts:
        build_post(p, posts)
    update_home(posts)
    update_sitemap(posts)
    for p in posts:
        print(f"{p['slug']}: {p['words']} từ, {p['minutes']} phút, {len(p['toc'])} mục")
