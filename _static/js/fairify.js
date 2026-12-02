// Render <pre class="mermaid"> blocks with the bundled mermaid.min.js.
document.addEventListener("DOMContentLoaded", function () {
  if (window.mermaid && document.querySelector("pre.mermaid")) {
    window.mermaid.initialize({ startOnLoad: false, theme: "default" });
    window.mermaid.init(undefined, document.querySelectorAll("pre.mermaid"));
  }
});
