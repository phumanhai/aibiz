/* Nút Zalo: trên máy tính thử mở thẳng Zalo PC (zalo://zalo.me/...), không có app thì mở zalo.me như cũ.
   Trên điện thoại giữ link https://zalo.me/... vì link này vốn mở thẳng app Zalo. */
(function () {
  var Z = window.AibizZalo = {
    nav: function (u) { window.location.href = u; },
    open: function (u) { window.open(u, '_blank', 'noopener'); },
    wait: 1500
  };
  var isMobile = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent) ||
    (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent));
  if (isMobile) return;
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="https://zalo.me/"]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
    e.preventDefault();
    var web = a.href;
    var opened = false;
    function mark() { opened = true; }
    window.addEventListener('blur', mark);
    document.addEventListener('visibilitychange', mark);
    Z.nav(web.replace('https://', 'zalo://'));
    setTimeout(function () {
      window.removeEventListener('blur', mark);
      document.removeEventListener('visibilitychange', mark);
      if (!opened) Z.open(web);
    }, Z.wait);
  });
})();
