/* Painel de diagnóstico: só aparece com ?teste no endereço */
(() => {
  if (!/[?&]teste/.test(location.search)) return;
  const erros = [];
  addEventListener("error", (e) => erros.push((e.message || "erro") + " @" + (e.filename || "").split("/").pop() + ":" + e.lineno));
  addEventListener("unhandledrejection", (e) => erros.push("promise: " + e.reason));
  const mostrar = () => {
    const sim = (v) => (v ? "SIM" : "não");
    const linhas = [
      "Reduzir movimento ligado: " + sim(matchMedia("(prefers-reduced-motion: reduce)").matches),
      "Classe motion: " + sim(document.documentElement.classList.contains("motion")),
      "GSAP: " + sim(window.gsap) + "  ScrollTrigger: " + sim(window.ScrollTrigger) + "  Lenis: " + sim(window.Lenis),
      "Gatilhos de rolagem: " + (window.ScrollTrigger ? ScrollTrigger.getAll().length : 0),
      "Tela: " + innerWidth + "x" + innerHeight,
      "Erros: " + (erros.length ? erros.join(" | ") : "nenhum"),
      navigator.userAgent.replace(/^Mozilla\/5.0 /, "").slice(0, 140)
    ];
    const p = document.createElement("pre");
    p.textContent = linhas.join("\n");
    p.style.cssText = "position:fixed;z-index:9999;left:8px;right:8px;bottom:8px;margin:0;padding:10px;font:12px/1.4 monospace;white-space:pre-wrap;background:#111;color:#fff;border-radius:10px;opacity:.92";
    document.body.append(p);
  };
  addEventListener("load", () => setTimeout(mostrar, 1500));
})();
