// Highlight a pie slice and its legend row together on hover
document.querySelectorAll(".breakdown").forEach((box) => {
  const parts = box.querySelectorAll("[data-slice]");
  parts.forEach((part) => {
    part.addEventListener("mouseenter", () => {
      box.classList.add("hovering");
      parts.forEach((p) => p.classList.toggle("on", p.dataset.slice === part.dataset.slice));
    });
    part.addEventListener("mouseleave", () => {
      box.classList.remove("hovering");
      parts.forEach((p) => p.classList.remove("on"));
    });
  });
});
