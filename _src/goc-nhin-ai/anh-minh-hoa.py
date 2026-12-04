"""Tạo 6 ảnh minh họa SVG (1200x675, bảng màu C) cho mục Góc nhìn AI -> assets/goc-nhin-ai/."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / 'assets' / 'goc-nhin-ai'
OUT.mkdir(parents=True, exist_ok=True)

NAVY, DEEP, SOFT = '#12263F', '#0B1A2C', '#1E3A5A'
MOSS, LIGHT, TINT = '#2F6B4F', '#8DBFA3', '#E6F0EA'
IVORY, SAND, LINE, PAPER, WHITE = '#F4F2EC', '#E9E6DC', '#D8D4C8', '#FAF9F5', '#FFFFFF'
MUTED = '#55606A'
FONT = "font-family=\"'Be Vietnam Pro','Segoe UI',Arial,sans-serif\""

def svg(body, label):
    grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="675" />' for x in range(40, 1200, 40)) + \
           ''.join(f'<line x1="0" y1="{y}" x2="1200" y2="{y}" />' for y in range(40, 675, 40))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-label="{label}">
<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{MOSS}"/></marker></defs>
<rect width="1200" height="675" fill="{IVORY}"/>
<g stroke="{SAND}" stroke-width="1">{grid}</g>
{body}
</svg>
'''

def box(x, y, w, h, fill=WHITE, stroke=LINE, r=22, sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def text(x, y, s, size=26, fill=NAVY, weight=700, anchor='middle'):
    s = s.replace('&', '&amp;')
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def arrow(x1, y1, x2, y2, dash=False):
    d = ' stroke-dasharray="8 8"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MOSS}" stroke-width="4" stroke-linecap="round" marker-end="url(#ar)"{d}/>'

def badge(cx, cy, n, fill=MOSS, r=26):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>' + text(cx, cy + 9, n, 26, WHITE, 800)

# 1. Bắt đầu ứng dụng AI: 4 bước
steps = [('Liệt kê', 'việc lặp lại'), ('Chấm điểm,', 'chọn 1–3 việc'), ('Chạy thử', '4 tuần'), ('Đo hiệu quả', '& mở rộng')]
b = ''
for i, (a, c) in enumerate(steps):
    x = 70 + i * 275
    hl = i == 3
    b += box(x, 210, 230, 260, NAVY if hl else WHITE, NAVY if hl else LINE)
    b += badge(x + 115, 270, str(i + 1), LIGHT if hl else MOSS)
    b += text(x + 115, 345, a, 28, WHITE if hl else NAVY, 800) + text(x + 115, 382, c, 24, LIGHT if hl else MUTED, 600)
    if i < 3:
        b += arrow(x + 236, 340, x + 268, 340)
for k, hgt in enumerate([24, 38, 54]):
    b += f'<rect x="{915 + k * 30}" y="{448 - hgt}" width="20" height="{hgt}" rx="4" fill="{LIGHT}"/>'
b += text(600, 130, 'Bắt đầu từ bài toán, không bắt đầu từ công cụ', 34, NAVY, 800)
b += text(600, 560, 'AI soạn – người duyệt · đo bằng chỉ số đơn giản', 24, MOSS, 700)
(OUT / '01-bat-dau-ung-dung-ai.svg').write_text(svg(b, 'Bốn bước bắt đầu ứng dụng AI'), encoding='utf-8')

# 2. Lộ trình 30–90 ngày
b = text(600, 120, 'Lộ trình triển khai AI 30–90 ngày', 36, NAVY, 800)
b += f'<line x1="120" y1="300" x2="1080" y2="300" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>'
b += f'<line x1="120" y1="300" x2="760" y2="300" stroke="{MOSS}" stroke-width="10" stroke-linecap="round"/>'
phases = [('Ngày 1–30', 'Chẩn đoán', 'chọn bài toán, chỉ số'), ('Ngày 31–60', 'MVP chạy thật', 'dữ liệu thật, phạm vi nhỏ'), ('Ngày 61–90', 'Đo & chuyển giao', 'chuẩn hóa, mở rộng')]
for i, (d, t1, t2) in enumerate(phases):
    cx = 200 + i * 400
    b += f'<circle cx="{cx}" cy="300" r="26" fill="{NAVY if i == 2 else MOSS}" stroke="{IVORY}" stroke-width="6"/>'
    b += box(cx - 165, 360, 330, 190, NAVY if i == 2 else WHITE, NAVY if i == 2 else LINE)
    b += text(cx, 410, d, 24, LIGHT if i == 2 else MOSS, 800)
    b += text(cx, 458, t1, 30, WHITE if i == 2 else NAVY, 800)
    b += text(cx, 500, t2, 22, '#C9D3CE' if i == 2 else MUTED, 600)
    b += text(cx, 250, ['01', '02', '03'][i], 22, MUTED, 700)
(OUT / '02-lo-trinh-30-90-ngay.svg').write_text(svg(b, 'Lộ trình ba chặng 30–90 ngày'), encoding='utf-8')

# 3. AI Agent cho sales & marketing
b = text(600, 90, 'AI Agent: mục tiêu, hướng dẫn, công cụ, giới hạn', 32, NAVY, 800)
cx, cy = 600, 370
nodes = [('Lead mới', 250, 230), ('CRM', 250, 370), ('Nội dung', 250, 510), ('Email nháp', 950, 230), ('Nhắc follow-up', 950, 370), ('Báo cáo tuần', 950, 510)]
for name, x, y in nodes:
    b += f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="{LIGHT}" stroke-width="4" stroke-dasharray="10 8"/>'
for name, x, y in nodes:
    b += box(x - 120, y - 38, 240, 76, WHITE, LINE, 38) + text(x, y + 9, name, 24, NAVY, 700)
b += f'<circle cx="{cx}" cy="{cy}" r="118" fill="{NAVY}"/><circle cx="{cx}" cy="{cy}" r="138" fill="none" stroke="{MOSS}" stroke-width="4"/>'
b += text(cx, cy - 4, 'AI Agent', 38, WHITE, 800) + text(cx, cy + 36, 'sales & marketing', 22, LIGHT, 600)
b += box(470, 570, 260, 64, MOSS, MOSS, 32) + text(600, 611, 'Người duyệt', 26, WHITE, 800)
b += arrow(600, 512, 600, 562)
(OUT / '03-ai-agent-sales-marketing.svg').write_text(svg(b, 'AI Agent kết nối lead, CRM, nội dung, email, nhắc việc và báo cáo'), encoding='utf-8')

# 4. Workflow tự động hóa
b = text(600, 110, 'Sự kiện → AI xử lý → ghi nhận & thông báo', 34, NAVY, 800)
for i, s in enumerate(['Form website', 'Email mới', 'Lịch 8h thứ Hai']):
    y = 220 + i * 130
    b += box(70, y, 260, 84, WHITE, LINE, 20) + text(200, y + 52, s, 24, NAVY, 700)
    b += arrow(336, y + 42, 450, 340)
b += box(460, 250, 280, 180, NAVY, NAVY, 26) + text(600, 325, 'AI xử lý', 34, WHITE, 800) + text(600, 370, 'phân loại · tóm tắt · soạn', 22, LIGHT, 600)
for i, s in enumerate(['Google Sheet', 'CRM', 'Báo người phụ trách']):
    y = 220 + i * 130
    b += arrow(746, 340, 860, y + 42)
    b += box(870, y, 270, 84, TINT, LIGHT, 20) + text(1005, y + 52, s, 22 if len(s) > 14 else 24, NAVY, 700)
b += text(600, 600, 'n8n · Make · Zapier', 24, MOSS, 700)
(OUT / '04-workflow-tu-dong-hoa.svg').write_text(svg(b, 'Luồng tự động hóa có bước AI xử lý'), encoding='utf-8')

# 5. Mô hình OPC
import math
b = text(600, 70, 'OPC – công ty tinh gọn vận hành bằng AI', 34, NAVY, 800)
cx, cy = 600, 395
b += f'<circle cx="{cx}" cy="{cy}" r="200" fill="none" stroke="{LIGHT}" stroke-width="3" stroke-dasharray="10 10"/>'
b += f'<circle cx="{cx}" cy="{cy}" r="108" fill="{TINT}" stroke="{MOSS}" stroke-width="3"/>'
b += f'<circle cx="{cx}" cy="{cy - 48}" r="24" fill="{NAVY}"/><path d="M{cx - 42} {cy + 12} q42 -50 84 0" fill="{NAVY}"/>'
b += text(cx, cy + 50, 'Người điều hành', 22, NAVY, 800)
blocks = ['Sản phẩm & dữ liệu', 'Marketing', 'Bán hàng', 'Vận hành & CSKH', 'Tài chính & báo cáo']
for i, s in enumerate(blocks):
    ang = -math.pi / 2 + i * 2 * math.pi / 5
    x, y = cx + 300 * math.cos(ang) * 1.25, cy + 222 * math.sin(ang)
    w = 270
    b += box(x - w / 2, y - 36, w, 72, NAVY if i == 0 else WHITE, NAVY if i == 0 else LINE, 36)
    b += text(x, y + 9, s, 23, WHITE if i == 0 else NAVY, 700)
b += text(cx, cy + 150, 'AI + tự động hóa + dữ liệu', 20, MOSS, 700)
(OUT / '05-mo-hinh-opc.svg').write_text(svg(b, 'Mô hình OPC với năm khối vận hành'), encoding='utf-8')

# 6. Dùng AI an toàn
b = text(600, 100, 'Dùng AI an toàn: phân loại dữ liệu trước khi dùng', 34, NAVY, 800)
b += f'<path d="M300 170 L440 220 L440 350 Q440 470 300 540 Q160 470 160 350 L160 220 Z" fill="{NAVY}"/>'
b += f'<path d="M240 350 L285 395 L370 300" fill="none" stroke="{LIGHT}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
tiers = [('Công khai', 'website, catalogue', 'Dùng thoải mái', TINT, LIGHT, NAVY), ('Nội bộ', 'quy trình, kế hoạch', 'Công cụ AI đã duyệt', WHITE, LINE, NAVY), ('Nhạy cảm', 'dữ liệu cá nhân, lương', 'Không đưa vào AI', SOFT, SOFT, WHITE)]
for i, (t1, t2, t3, f, s, c) in enumerate(tiers):
    y = 190 + i * 125
    b += box(520, y, 600, 100, f, s, 20)
    b += text(550, y + 44, t1, 28, c, 800, 'start') + text(550, y + 78, t2, 20, LIGHT if c == WHITE else MUTED, 600, 'start')
    b += text(1095, y + 60, t3, 22, LIGHT if c == WHITE else MOSS, 800, 'end')
b += text(300, 600, 'Ẩn danh · phân quyền · AI soạn – người duyệt', 22, MOSS, 700)
(OUT / '06-dung-ai-an-toan.svg').write_text(svg(b, 'Ba mức dữ liệu khi dùng AI'), encoding='utf-8')
print('ok', sorted(p.name for p in OUT.iterdir()))
