// Certificates: open the list below a card by click, tap, keyboard or mouse hover.
for (const card of document.querySelectorAll(".card:has(.panel)")) {
  const button = card.querySelector(".toggle");
  const panel = card.querySelector(".panel");
  let pinned = false;

  const show = (open) => {
    panel.hidden = open ? false : "until-found";
    button.setAttribute("aria-expanded", open);
  };

  button.addEventListener("click", () => {
    pinned = !pinned;
    show(pinned);
  });
  card.addEventListener("pointerenter", (event) => {
    if (event.pointerType === "mouse") show(true);
  });
  card.addEventListener("pointerleave", () => {
    if (!pinned) show(false);
  });
  card.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    pinned = false;
    show(false);
    button.focus();
  });
  // Using the list keeps it open.
  panel.addEventListener("click", () => {
    pinned = true;
  });
  // The browser's own "find in page" can open the list too.
  panel.addEventListener("beforematch", () => {
    pinned = true;
    button.setAttribute("aria-expanded", true);
  });
}

// Certificates without a public record: show the certificate here, its PDF one tap away.
const viewer = document.querySelector("#certificate");
for (const link of document.querySelectorAll("a.view")) {
  link.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const title = link.querySelector(".sr").textContent.trim();
    const picture = new Image(1600, 1237);
    picture.src = link.href.replace(/pdf$/, "webp");
    picture.alt = `Certificate: ${title}, awarded to Mohammed Tahri`;
    viewer.querySelector("h1").textContent = title;
    viewer.querySelector(".frame").replaceChildren(picture);
    viewer.querySelector("a").href = link.href;
    viewer.showModal();
  });
}

// Hero: the planets travel along their rings once, then rest where their labels point.
const emblem = document.querySelector(".emblem");
if (emblem && matchMedia("(prefers-reduced-motion: no-preference)").matches) {
  const unit = emblem.clientWidth / 100;
  for (const planet of emblem.querySelectorAll(".planet")) {
    const { u, v, angle } = JSON.parse(planet.dataset.ring);
    const at = (degrees) => {
      const a = (degrees * Math.PI) / 180;
      return u.map((value, i) => Math.cos(a) * value + Math.sin(a) * v[i]);
    };
    const [x0, y0] = at(angle);
    const frames = Array.from({ length: 73 }, (_, i) => {
      const [x, y, z] = at(angle - 300 + (300 * i) / 72);
      return { translate: `${(x - x0) * unit}px ${(y0 - y) * unit}px`, zIndex: z > 0 ? 3 : 1 };
    });
    planet.animate(frames, { duration: 3600, easing: "cubic-bezier(.2, .6, .2, 1)" });
  }
}

// Progress: read the numbers from the series site, so this page never shows old ones.
const progress = document.querySelector("#progress");
if (progress) {
  const page = await fetch(progress.dataset.source).then((response) => response.text());
  const text = new DOMParser().parseFromString(page, "text/html").body.textContent.replace(/\s+/g, " ");
  const phases = text.match(/(\d+)\s*of 27 phases archived/)?.[1];
  const sprints = text.match(/(\d+)\s*of 90 sprints published/)?.[1];
  const next = text.match(/Phase (\d+), ([^()]+?) \(Sprints [^)]*\), coming next/);
  if (phases && sprints && next) {
    progress.querySelector("#phases").textContent = `${phases} of 27`;
    progress.querySelector("#sprints").textContent = `${sprints} of 90`;
    progress.querySelector("#next").textContent = `Next: Phase ${next[1]}, ${next[2]}`;
    progress.querySelectorAll(".ruler i").forEach((mark, i) => {
      mark.className = i < phases ? "done" : i == phases ? "next" : "";
    });
  }
}
