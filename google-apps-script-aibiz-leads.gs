// AIBIZ – nhận lead từ form aibiz.com.vn: ghi Google Sheet, email báo lead mới cho chủ web,
// và tự gửi tài liệu miễn phí cho người đăng ký có chọn nhận tài liệu + điền email hợp lệ.
// Cập nhật: 04/12/2026.
//
// Đang chạy trong project Apps Script "AIBIZ Leads" (gắn với Google Sheet có tab "AIBIZ Leads").
// Giữ nguyên 10 cột cũ của Sheet, các cột mới nối thêm phía sau.
// Trước khi dán vào Apps Script: điền NOTIFY_EMAIL (email nhận báo lead).
// SỬA CODE SAU NÀY: Triển khai -> Quản lý các lần triển khai -> sửa (bút chì) -> Phiên bản: Phiên bản mới
//   -> Triển khai. Làm vậy để GIỮ NGUYÊN URL đang dùng trên website.

var SPREADSHEET_ID = '';          // để trống khi script gắn trực tiếp vào Sheet (cách cài ở trên)
var SHEET_NAME = 'AIBIZ Leads';
var NOTIFY_EMAIL = '';            // điền email nhận báo lead (để trống = không gửi email báo)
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

// 10 cột đầu giữ đúng thứ tự Sheet cũ; từ cột 11 là cột mới.
var HEADERS = [
  'Thời gian', 'Họ và tên', 'Doanh nghiệp', 'Chức vụ', 'Số điện thoại', 'Email', 'Nhu cầu quan tâm',
  'Biết đến từ đâu', 'Nội dung cần tư vấn', 'Trang gửi form',
  'Tài liệu đăng ký', 'Đã gửi tài liệu', 'Đồng ý xử lý dữ liệu', 'utm_source', 'utm_medium', 'utm_campaign', 'Referrer'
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
    if (sheet.getLastRow() === 0) {
      sheet.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]);
      sheet.setFrozenRows(1);
    } else if (sheet.getLastColumn() < HEADERS.length) {
      // Chỉ bổ sung tiêu đề cho các cột mới, không ghi đè tiêu đề cũ
      var from = Math.max(sheet.getLastColumn(), 10) + 1;
      sheet.getRange(1, from, 1, HEADERS.length - from + 1).setValues([HEADERS.slice(from - 1)]);
    }

    var guideSent = false;
    if (guideKey && emailOk) {
      try { sendGuide_(email, name, GUIDES[guideKey]); guideSent = true; } catch (_) {}
    }

    var row = [
      new Date(), name, clean_(data.company, 120), clean_(data.title, 80),
      "'" + phone.replace(/^'/, ''), email, clean_(data.need, 60), clean_(data.source, 60),
      clean_(data.message, 2000), clean_(data.pageUrl, 200),
      guideKey ? GUIDES[guideKey].title : '', guideKey ? (guideSent ? 'Đã gửi' : 'Chưa gửi được') : '',
      data.consent === 'yes' ? 'Có' : '', clean_(data.utm_source, 100), clean_(data.utm_medium, 100),
      clean_(data.utm_campaign, 100), clean_(data.referrer, 200)
    ];
    sheet.appendRow(row);
    lock.releaseLock();

    if (NOTIFY_EMAIL) try {
      MailApp.sendEmail({
        to: NOTIFY_EMAIL,
        subject: '[AIBIZ] Lead mới: ' + name + ' – ' + (row[2] || 'chưa ghi doanh nghiệp'),
        body: 'Có đăng ký mới từ aibiz.com.vn\n\n' +
          'Họ tên: ' + name + '\nDoanh nghiệp: ' + row[2] + '\nChức vụ: ' + row[3] +
          '\nĐiện thoại: ' + phone + '\nEmail: ' + email + '\nNhu cầu: ' + row[6] +
          '\nBiết đến từ: ' + row[7] + '\nNội dung: ' + row[8] +
          '\nTài liệu đăng ký: ' + (row[10] || 'không') + (row[11] ? ' (' + row[11] + ')' : '') +
          '\nUTM: ' + [row[13], row[14], row[15]].join(' / ') + '\nTrang gửi: ' + row[9] +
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
  var opts = {
    to: email,
    name: 'AIBIZ – AI for Business Growth',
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
  };
  if (NOTIFY_EMAIL) opts.replyTo = NOTIFY_EMAIL;
  MailApp.sendEmail(opts);
}
