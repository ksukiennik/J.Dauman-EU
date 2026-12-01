/* J. Dauman & Co — dauman.co */

/* ====== FILL IN BEFORE GO-LIVE ======
   Forms have no server back end yet. Until one is connected (CRM / form service),
   submitting opens the visitor's email app with the message ready to send to this address. */
const CONFIG = {
  leadEmail: "LEADS_EMAIL@dauman.co"
};
/* =================================== */

(function () {
  const burger = document.querySelector(".burger");
  const nav = document.getElementById("nav");
  if (burger && nav) {
    burger.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open);
      burger.textContent = open ? "Close" : "Menu";
    });
  }

  document.querySelectorAll(".has-mega > .mtoggle").forEach(btn => {
    btn.addEventListener("click", () => {
      const li = btn.parentElement;
      const open = !li.classList.contains("open");
      document.querySelectorAll(".has-mega.open").forEach(o => {
        o.classList.remove("open");
        o.querySelector(".mtoggle").setAttribute("aria-expanded", "false");
      });
      if (open) li.classList.add("open");
      btn.setAttribute("aria-expanded", open);
    });
  });
  document.addEventListener("click", e => {
    if (!e.target.closest(".has-mega")) {
      document.querySelectorAll(".has-mega.open").forEach(o => {
        o.classList.remove("open");
        o.querySelector(".mtoggle").setAttribute("aria-expanded", "false");
      });
    }
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") document.querySelectorAll(".has-mega.open").forEach(o => o.classList.remove("open"));
  });

  document.querySelectorAll("form[data-lead]").forEach(form => {
    form.addEventListener("submit", e => {
      e.preventDefault();
      const f = new FormData(form);
      const lines = [];
      for (const [k, v] of f.entries()) {
        if (k === "consent" || !String(v).trim()) continue;
        lines.push(`${k}: ${v}`);
      }
      lines.push("", `Page: ${location.pathname}`);
      const subject = `${form.dataset.lead} – ${f.get("Name") || ""}`;
      window.location.href = `mailto:${CONFIG.leadEmail}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\n"))}`;
      setTimeout(() => { window.location.href = "/thank-you/"; }, 800);
    });
  });
})();
