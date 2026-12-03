// AIBIZ – nhận lead từ form aibiz.com.vn: ghi Google Sheet, email báo lead mới cho chủ web,
// và tự gửi tài liệu miễn phí cho người đăng ký có chọn nhận tài liệu + điền email hợp lệ.
// Cập nhật: 04/12/2026.
//
// CÀI ĐẶT (làm một lần, xem README mục "Form đăng ký & tài liệu miễn phí"):
//   1. Tạo Google Sheet mới tên "AIBIZ Leads" -> Tiện ích mở rộng -> Apps Script.
//   2. Xóa code mẫu, dán toàn bộ file này, bấm Lưu.
//   3. Triển khai -> Tùy chọn triển khai mới -> Loại: Ứng dụng web
//      Thực thi với tư cách: Tôi · Người có quyền truy cập: Bất kỳ ai -> Triển khai -> cấp quyền.
//   4. Sao chép URL Ứng dụng web (đuôi /exec) gửi lại để gắn vào index.html.
// SỬA CODE SAU NÀY: Triển khai -> Quản lý các lần triển khai -> sửa (bút chì) -> Phiên bản: Phiên bản mới
//   -> Triển khai. Làm vậy để GIỮ NGUYÊN URL đang dùng trên website.

var SPREADSHEET_ID = '';          // để trống khi script gắn trực tiếp vào Sheet (cách cài ở trên)
var SHEET_NAME = 'Leads';
var NOTIFY_EMAIL = '';            // để trống = gửi về chính tài khoản Google sở hữu script
var ZALO_URL = 'https://zalo.me/0983423822';
var SITE_URL = 'https://aibiz.com.vn';

// Danh sách tài liệu miễn phí. Thêm tài liệu mới: upload PDF vào thư mục tai-lieu/ và thêm 1 dòng ở đây.
var GUIDES = {
  checklist: {
    title: 'Checklist chọn workflow AI đầu tiên cho SME',
    url: SITE_URL + '/tai-lieu/checklist-chon-workflow-ai-dau-tien.pdf',
    items: ['10 câu tự đánh giá mức sẵn sàng', 'Ma trận ưu tiên tác động × độ dễ',
            '12 workflow SME thường bắt đầu', 'Checklist sẵn sàng, mẫu đề bài 1 trang và kế hoạch chạy thử 4 tuần']
  }
};

var HEADERS = [
  'Thoi gian', 'Ho va ten', 'Doanh nghiep', 'Chuc vu', 'So dien thoai', 'Email', 'Nhu cau quan tam',
  'Biet den AIBIZ tu dau', 'Noi dung', 'Tai lieu dang ky', 'Da gui tai lieu', 'Dong y xu ly du lieu',
  'utm_source', 'utm_medium', 'utm_campaign', 'Referrer', 'Trang gui'
];

function clean_(v, max) {
  v = (v === undefined || v === null) ? '' : String(v).trim();
  if (/^[=+\-@]/.test(v)) v = "'" + v;   // chặn chèn công thức bảng tính qua form
  return v.slice(0, max || 200);
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function readData_(e) {
  // Nhận cả JSON (website mới) lẫn form thường (phòng khi có trang cũ còn gửi kiểu cũ)
  if (e && e.postData && e.postData.contents) {
    try { return JSON.parse(e.postData.contents); } catch (_) {}
  }
  return (e && e.parameter) || {};
}

function doGet() {
  return json_({ ok: true, service: 'AIBIZ leads' });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    var data = readData_(e);
    if (data.website) return json_({ ok: true });   // ô bẫy chống spam

    var name = clean_(data.name, 80);
    var phone = clean_(data.phone, 20);
    if (name.length < 2 || phone.replace(/\D/g, '').length < 9) {
      return json_({ ok: false, error: 'missing_required' });
    }
    var email = clean_(data.email, 120);
    var guideKey = GUIDES[data.guide] ? String(data.guide) : '';
    var emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email);

    lock.waitLock(10000);
    var ss = SPREADSHEET_ID ? SpreadsheetApp.openById(SPREADSHEET_ID) : SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sheet.getLastRow() === 0 || sheet.getLastColumn() < HEADERS.length) {
      sheet.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]);
      sheet.setFrozenRows(1);
    }

    var guideSent = false;
    if (guideKey && emailOk) {
      try { sendGuide_(email, name, GUIDES[guideKey]); guideSent = true; } catch (_) {}
    }

    var row = [
      new Date(), name, clean_(data.company, 120), clean_(data.title, 80),
      "'" + phone.replace(/^'/, ''), email, clean_(data.need, 60), clean_(data.source, 60),
      clean_(data.message, 2000), guideKey ? GUIDES[guideKey].title : '', guideSent ? 'Co' : '',
      data.consent === 'yes' ? 'Co' : '', clean_(data.utm_source, 100), clean_(data.utm_medium, 100),
      clean_(data.utm_campaign, 100), clean_(data.referrer, 200), clean_(data.pageUrl, 200)
    ];
    sheet.appendRow(row);
    lock.releaseLock();

    try {
      MailApp.sendEmail({
        to: NOTIFY_EMAIL || Session.getEffectiveUser().getEmail(),
        subject: '[AIBIZ] Lead mới: ' + name + ' – ' + (row[2] || 'chưa ghi doanh nghiệp'),
        body: 'Có đăng ký mới từ aibiz.com.vn\n\n' +
          'Họ tên: ' + name + '\nDoanh nghiệp: ' + row[2] + '\nChức vụ: ' + row[3] +
          '\nĐiện thoại: ' + phone + '\nEmail: ' + email + '\nNhu cầu: ' + row[6] +
          '\nBiết đến từ: ' + row[7] + '\nNội dung: ' + row[8] +
          '\nTài liệu đăng ký: ' + (row[9] || 'không') + (guideKey ? (guideSent ? ' (đã gửi)' : ' (CHƯA gửi được)') : '') +
          '\nUTM: ' + [row[12], row[13], row[14]].join(' / ') +
          '\n\nMở Google Sheet: ' + ss.getUrl()
      });
    } catch (_) {}   // lỗi email không làm mất lead: lead đã nằm trong Sheet

    return json_({ ok: true, guide: guideSent });
  } catch (err) {
    try { lock.releaseLock(); } catch (_) {}
    return json_({ ok: false, error: 'server_error' });
  }
}

function esc_(v) {
  return String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function sendGuide_(email, name, guide) {
  var hi = 'Chào anh/chị ' + name + ',';
  MailApp.sendEmail({
    to: email,
    name: 'AIBIZ – AI for Business Growth',
    replyTo: NOTIFY_EMAIL || Session.getEffectiveUser().getEmail(),
    subject: 'Tài liệu anh/chị đã đăng ký: ' + guide.title,
    body: hi + '\n\nCảm ơn anh/chị đã đăng ký nhận tài liệu tại aibiz.com.vn.\n\n' +
      'Tải tài liệu "' + guide.title + '" (PDF): ' + guide.url + '\n\n' +
      'Tài liệu gồm: ' + guide.items.join('; ') + '.\n\n' +
      'Sau khi làm checklist, nếu cần người cùng chọn đúng điểm bắt đầu, anh/chị có thể đăng ký buổi Audit AI 30 phút miễn phí: ' +
      SITE_URL + '/#lien-he\n\nCần trao đổi thêm, anh/chị trả lời email này hoặc nhắn Zalo 098 342 3822: ' + ZALO_URL +
      '\n\nNgô Phú Mạnh\nAIBIZ – AI for Business Growth\n' + SITE_URL,
    htmlBody:
      '<div style="font-family:Segoe UI,Arial,sans-serif;font-size:15px;line-height:1.6;color:#1E2A2F;max-width:560px">' +
      '<p>' + esc_(hi) + '</p>' +
      '<p>Cảm ơn anh/chị đã đăng ký nhận tài liệu tại aibiz.com.vn. Tài liệu <b>' + esc_(guide.title) + '</b> (PDF) gồm:</p>' +
      '<ul>' + guide.items.map(function (i) { return '<li>' + esc_(i) + '</li>'; }).join('') + '</ul>' +
      '<p style="margin:24px 0"><a href="' + guide.url + '" style="background:#2F6B4F;color:#fff;text-decoration:none;' +
      'padding:12px 22px;border-radius:999px;font-weight:600">Tải tài liệu (PDF)</a></p>' +
      '<p>Sau khi làm checklist, nếu cần người cùng chọn đúng điểm bắt đầu, anh/chị có thể đăng ký ' +
      '<a href="' + SITE_URL + '/#lien-he" style="color:#2F6B4F">buổi Audit AI 30 phút miễn phí</a>.</p>' +
      '<p>Cần trao đổi thêm, anh/chị trả lời email này hoặc nhắn <a href="' + ZALO_URL + '" style="color:#2F6B4F">Zalo 098 342 3822</a>.</p>' +
      '<p>Ngô Phú Mạnh<br>AIBIZ – AI for Business Growth<br><a href="' + SITE_URL + '" style="color:#2F6B4F">aibiz.com.vn</a></p></div>'
  });
}
