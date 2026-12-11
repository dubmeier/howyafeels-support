// The get-the-app page's only script (index.html loads it; the CSP allows only same-site scripts,
// so editing the constants below is safe).
(function () {
  // At launch, set APP_STORE_URL to the App Store page (custom product page with its
  // ppid, if any). Every card ever shared then forwards there. PROVIDER_TOKEN is the
  // App Store "pt" provider token, if App Store Connect gives one.
  var APP_STORE_URL = "";
  var PROVIDER_TOKEN = "";
  // Before launch, optionally a public TestFlight link for people who want in early.
  var TESTFLIGHT_URL = "";

  // Only the app's own card kinds pass through: never anything else from the URL.
  var KINDS = ["heads-up", "called-it", "sky-report", "invite", "storm-watch"];
  var ct = new URLSearchParams(window.location.search).get("ct");
  if (KINDS.indexOf(ct) === -1) ct = null;

  if (APP_STORE_URL) {
    try {
      var target = new URL(APP_STORE_URL);
      if (target.protocol === "https:" && target.hostname === "apps.apple.com") {
        if (ct) target.searchParams.set("ct", ct);
        if (PROVIDER_TOKEN) target.searchParams.set("pt", PROVIDER_TOKEN);
        window.location.replace(target.toString());
        return;
      }
    } catch (e) { /* fall through to the page below */ }
  }
  if (TESTFLIGHT_URL) {
    var beta = document.getElementById("beta");
    beta.querySelector("a").href = TESTFLIGHT_URL;
    beta.hidden = false;
  }
})();
