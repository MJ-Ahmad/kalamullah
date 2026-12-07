// service-worker.js
// يُحمَّل في الصفحات كسكربت عادي ليسجّل نفسه، ويعمل في المتصفح كـ Service Worker.
// أُزيل معالج fetch الفارغ: كان يجبر المتصفح على تمرير كل طلب عبر الـ Worker بلا فائدة فيبطئ الصفحات.
if (typeof window !== 'undefined' && 'serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('/service-worker.js').catch(function () {});
  });
}
if (typeof self !== 'undefined' && typeof window === 'undefined') {
  self.addEventListener('install', function () { self.skipWaiting(); });
  self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
}
