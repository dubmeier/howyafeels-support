// Plays the short app clips (index.html and tour/). Without this script each clip is a still
// picture with the browser's own video controls. With it, a clip plays when it scrolls into view,
// runs twice, then rests. It never starts by itself for people who ask for less motion or less data.
(function () {
  var RUNS = 2;
  var clips = Array.prototype.slice.call(document.querySelectorAll("video.clip"));
  if (!clips.length || !("IntersectionObserver" in window)) return;

  var calm = window.matchMedia("(prefers-reduced-motion: reduce)");
  function mayStart() {
    return !calm.matches && !(navigator.connection && navigator.connection.saveData);
  }

  var states = new Map();

  clips.forEach(function (video) {
    var button = document.createElement("button");
    var state = { runs: 0, held: false };   // held: the person paused it, or it has had its runs
    states.set(video, state);
    button.type = "button";
    button.className = "clip-button";
    video.controls = false;
    video.muted = true;
    video.insertAdjacentElement("afterend", button);

    function label() {
      var word = !video.paused ? "Pause" : state.runs >= RUNS ? "Play again" : "Play";
      button.textContent = word;
      button.setAttribute("aria-label", word + ": " + video.dataset.name);
    }
    state.start = function () {
      var p = video.play();
      if (p) p.catch(label);                // e.g. iPhone Low Power Mode: the picture and Play stay
    };

    video.addEventListener("play", label);
    video.addEventListener("pause", label);
    video.addEventListener("ended", function () {
      state.runs += 1;
      if (state.runs < RUNS) state.start();
      else { state.held = true; label(); }
    });
    video.addEventListener("error", function () { button.hidden = true; });
    button.addEventListener("click", function () {
      if (video.paused) {
        if (state.runs >= RUNS) state.runs = 0;
        state.held = false;
        state.start();
      } else {
        state.held = true;
        video.pause();
      }
    });
    label();
  });

  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      var state = states.get(entry.target);
      if (!entry.isIntersecting) entry.target.pause();
      else if (!state.held && mayStart()) state.start();
    });
  }, { threshold: 0.5 });
  clips.forEach(function (video) { seen.observe(video); });
})();
