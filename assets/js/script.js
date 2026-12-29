const theme = document.querySelector("header button");
function applyTheme(light) {
  document.documentElement.classList.toggle("light", light);
  theme.setAttribute("aria-pressed", String(light));
}
try {
  applyTheme(localStorage.getItem("theme") === "light");
} catch { /* Storage may be disabled. */ }
theme.hidden = false;
theme.addEventListener("click", () => {
  const light = !document.documentElement.classList.contains("light");
  applyTheme(light);
  try {
    localStorage.setItem("theme", light ? "light" : "dark");
  } catch { /* The toggle still works for this visit. */ }
});

const skills = document.querySelector(".skills");
const narrow = matchMedia("(max-width: 800px)");
function fitSidebar() {
  skills.open = !narrow.matches;
}
fitSidebar();
narrow.addEventListener("change", fitSidebar);

const nav = document.querySelector("nav");
const links = [...nav.querySelectorAll("a")];
const sections = links.map(link => document.querySelector(link.hash));
const archive = document.querySelector("#archive details");
let destination = null;
function updateNavigation() {
  const maxScroll = document.documentElement.scrollHeight - innerHeight;
  const atEnd = window.scrollY >= maxScroll - 2;
  const top = nav.offsetHeight;
  let current = sections.findLastIndex(section => section.getBoundingClientRect().top <= top + 10);

  // Several anchors can share the same scroll position near the end of the page.
  if (atEnd && destination && destination.getBoundingClientRect().top >= top - 2) {
    current = sections.indexOf(destination);
  } else if (window.scrollY <= 2) {
    current = 0;
  } else if (atEnd) {
    current = sections.length - 1;
  }
  links.forEach((link, index) => {
    if (index === Math.max(0, current)) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
}
function followHash(hash) {
  destination = sections.find(section => '#' + section.id === hash);
  if (hash === "#archive") archive.open = true;
  updateNavigation();
}
window.addEventListener("hashchange", () => followHash(location.hash));
links.forEach(link => link.addEventListener("click", event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  followHash(link.hash);
}));
window.addEventListener("scroll", () => {
  if (scrollY + innerHeight < document.documentElement.scrollHeight - 2) destination = null;
  updateNavigation();
}, { passive: true });
new ResizeObserver(updateNavigation).observe(document.querySelector("main"));
window.addEventListener("resize", updateNavigation);
followHash(location.hash);

// Keep the directory rows together while showing one README below them.
// Without JavaScript, native disclosures still work inline.
const output = document.querySelector("#project-output");
const directories = [...document.querySelectorAll(".listing details")];
const hint = document.querySelector("#projects .hint");
function showReadme() {
  const selected = directories.find(directory => directory.open);
  hint.hidden = Boolean(selected);
  output.hidden = !selected;
  const activeId = selected?.querySelector("summary").getAttribute("aria-controls");
  for (const readme of output.querySelectorAll(".readme")) {
    readme.hidden = readme.id !== activeId;
  }
}
output.querySelector("button").addEventListener("click", () => {
  const selected = directories.find(directory => directory.open);
  if (!selected) return;
  selected.open = false;
  selected.querySelector("summary").focus();
});
for (const directory of directories) {
  const readme = directory.querySelector(".readme");
  directory.querySelector("summary").setAttribute("aria-controls", readme.id);
  output.append(readme);
  directory.addEventListener("toggle", showReadme);
}
showReadme();
