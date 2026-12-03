# AIBIZ Landing Page

Landing page tinh cho AIBIZ - AI for Business Growth. Trang duoc toi uu theo huong B2B SaaS premium cho SME/CEO, tap trung vao thong diep bien AI thanh workflow, AI Agent, Automation va dashboard co the do luong.

## Cau truc du an

- `index.html` - trang landing page chinh, gom HTML/CSS/JS noi bo.
- `google-apps-script-aibiz-leads.gs` - Google Apps Script nhan lead: ghi Google Sheet, email bao lead, tu gui tai lieu mien phi.
- `tai-lieu/` - tai lieu mien phi (PDF) gui cho nguoi dang ky; nguon HTML o `_src/`.
- `assets/` - toan bo logo, anh minh hoa va QR Zalo dang duoc trang su dung.

## Asset dang duoc su dung

Thu muc `assets/` hien chi giu cac file dang duoc `index.html` tham chieu:

- `logo-aibiz.webp` - logo tren header/footer.
- `hero-lo-trinh-ai.svg` - so do lo trinh AI (hero).
- `audit-ai-30-phut.svg` - so do buoi Audit AI 30 phut.
- `visual-ai-marketing.webp` - nhom AI Marketing/Content.
- `visual-ai-sales.webp` - nhom AI Sales/Lead Pipeline.
- `visual-ai-automation.webp` - nhom Workflow Automation.
- `visual-ai-hr.webp` - nhom HR AI Assistant.
- `visual-ai-knowledge.webp` - nhom Knowledge Hub.
- `visual-ai-dashboard.webp` - nhom Business Dashboard.
- `opc-business-os.svg` - so do OPC Business OS.
- `ngo-phu-manh-2026.webp` - anh chuyen gia.
- `zalo-qr.png` - QR Zalo so 098 342 3822.

## Noi dung va tinh nang chinh

- Hero B2B premium voi headline 3 dong, CTA Audit AI mien phi 30 phut va visual AI Growth Operating System.
- Muc "Sau buoi Audit AI" co 4 khoi tuong tac: hover, click active, ripple va ho tro phim Enter/Space.
- Muc Audit AI 30 phut voi anh AI Audit Score va 4 dau ra ro rang.
- 6 nhom AI Business cho SME: Marketing, Sales, Automation, HR, Knowledge Hub va Dashboard.
- OPC Business OS voi anh minh hoa rieng.
- Goi giai phap, quy trinh trien khai, chuyen gia, FAQ, form dang ky va CTA cuoi trang.
- Nut Chat Zalo noi va QR Zalo trong khu vuc lien he.

## Thong tin lien he hien tai

- Chuyen gia: Ngo Phu Manh - AI Business Architect.
- Email: `phumanhai@gmail.com`.
- Mobile/Zalo: `098 342 3822`.
- Link Zalo: `https://zalo.me/983423822`.
- QR Zalo dang dung: `assets/zalo-qr.png`.
- Website hien thi tren footer: `www.aibiz.com.vn`.

## Form đăng ký & tài liệu miễn phí

Form `#leadForm` gửi JSON (Content-Type `text/plain`) tới Apps Script Web App ở biến `GOOGLE_SCRIPT_URL` trong `index.html`
và đọc phản hồi `{ ok, guide }`. Người đăng ký tick "Gửi tôi tài liệu miễn phí" + điền email sẽ được script tự gửi link PDF;
trang cũng hiện link tải ngay.

**Cài Apps Script (một lần):**

1. Tạo Google Sheet mới tên `AIBIZ Leads` bằng tài khoản muốn nhận lead.
2. Trong Sheet: Tiện ích mở rộng -> Apps Script. Xóa code mẫu, dán toàn bộ `google-apps-script-aibiz-leads.gs`, bấm Lưu.
3. Triển khai -> Tùy chọn triển khai mới -> Loại: Ứng dụng web. Thực thi với tư cách: Tôi. Người có quyền truy cập: Bất kỳ ai.
4. Bấm Triển khai, cấp quyền (Sheet + gửi email). Sao chép URL Ứng dụng web (đuôi `/exec`).
5. Thay URL đó vào `const GOOGLE_SCRIPT_URL` trong `index.html`.

Email báo lead gửi về chính tài khoản Google sở hữu script (biến `NOTIFY_EMAIL` để trống).
Sửa script sau này: Triển khai -> Quản lý các lần triển khai -> sửa -> Phiên bản mới -> Triển khai (giữ nguyên URL).

**Thêm tài liệu mới:** in PDF vào `tai-lieu/`, thêm một mục vào `GUIDES` trong script và thêm lựa chọn trên form.

**In lại PDF checklist** (Windows, từ thư mục repo):

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --no-pdf-header-footer --allow-file-access-from-files "--print-to-pdf=$PWD	ai-lieu\checklist-chon-workflow-ai-dau-tien.pdf" "file:///$($PWD -replace '\','/')/_src/checklist-workflow-ai.html"
```

## Deploy GitHub Pages

Day len nhanh `main` cua repo `phumanhai/aibiz` (GitHub Pages tu deploy). Bat Settings -> Pages -> Deploy from branch -> main/root.

## Ghi chu bao tri

- Khong xoa asset neu van con duoc `index.html` goi bang `src="assets/..."` hoac `url(assets/...)`.
- Khi thay anh moi, nen giu nguyen ten file asset hien co de tranh sua HTML.
- Neu thay anh hero ben phai, uu tien anh vuong 1:1 de khong bi crop.
- Neu thay anh Audit AI, uu tien anh ngang 16:9.
- Sau moi thay doi lon, nen kiem tra lai desktop va mobile, dac biet hero, muc Sau buoi Audit AI va form lead.
