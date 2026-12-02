// Render <pre class="mermaid"> blocks with the bundled mermaid.min.js (v8.4).
// Labels are drawn as SVG text (htmlLabels: false), so their size does not
// change when the page is printed (e.g. by scripts/recipe_pdf.py).
document.addEventListener("DOMContentLoaded", function () {
  if (!window.mermaid || !document.querySelector("pre.mermaid")) return;
  window.mermaid.initialize({
    startOnLoad: false,
    theme: "default",
    flowchart: { htmlLabels: false, useMaxWidth: true },
  });
  var render = function () {
    window.mermaid.init(undefined, document.querySelectorAll("pre.mermaid"));
  };
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(render);
  } else {
    render();
  }
});
