"use strict";
const CARS = ["Vesper R", "Kronen CS", "Hansa Touring", "Alpine"];
const PAINTS = [["Factory", "#8a8f94", 0], ["Ice", "#3f8fd8", 170], ["Ember", "#d8602f", -35]];
const state = { car: 0, saved: 0, preview: 0, token: 0, screen: "garage", throttle: false };
// Tests replace this with a slow or failing loader.
window.loader = () => new Promise((resolve) => setTimeout(resolve, 250));
const byId = (id) => document.getElementById(id);

function show(screen) {
  state.screen = screen;
  for (const section of document.querySelectorAll("section")) {
    section.hidden = section.id !== screen;
  }
  releaseThrottle();
}

function render() {
  const file = CARS[state.car].split(" ")[0].toLowerCase();
  byId("name").textContent = CARS[state.car];
  showPicture(`cars/${file}.jpg`);
  byId("car").alt = `${CARS[state.car]} preview`;
  byId("car").style.filter = `hue-rotate(${PAINTS[state.preview][2]}deg)`;
  byId("paint").textContent = `Applied: ${PAINTS[state.saved][0]} · Showing: ${PAINTS[state.preview][0]}`;
  for (const [index, button] of [...byId("swatches").children].entries()) {
    button.setAttribute("aria-pressed", String(index === state.preview));
  }
}

// Never leave the previous car's picture under the new name while loading.
function showPicture(source) {
  const image = byId("car");
  if (image.getAttribute("src") === source) {
    return;
  }
  image.style.visibility = "hidden";
  image.onload = () => {
    image.style.visibility = "visible";
  };
  image.src = source;
}

function choose(step) {
  state.car = (state.car + step + CARS.length) % CARS.length;
  state.preview = state.saved;
  render();
}

async function race() {
  if (state.screen !== "garage" && state.screen !== "results") {
    return;
  }
  const token = ++state.token;
  byId("error").textContent = "";
  show("loading");
  try {
    await window.loader();
    finishLoad(token, "racing");
  } catch {
    finishLoad(token, "garage", "Track did not load. Press Race to retry.");
  }
}

function finishLoad(token, screen, message = "") {
  // A newer request or a back press makes this result stale.
  if (token !== state.token) {
    return;
  }
  byId("error").textContent = message;
  show(screen);
}

function quit() {
  state.token += 1;
  state.preview = state.saved;
  show("garage");
  render();
}

function releaseThrottle() {
  state.throttle = false;
  byId("speed").textContent = "0";
}

function holdThrottle() {
  if (state.screen !== "racing") {
    return;
  }
  state.throttle = true;
  byId("speed").textContent = "212";
}

function swatch([name, color], index) {
  const button = document.createElement("button");
  button.className = "swatch";
  button.style.background = color;
  button.setAttribute("aria-label", `${name} paint`);
  button.onclick = () => {
    state.preview = index;
    render();
  };
  return button;
}

function bind() {
  byId("swatches").append(...PAINTS.map(swatch));
  byId("prev").onclick = () => choose(-1);
  byId("next").onclick = () => choose(1);
  byId("apply").onclick = () => {
    state.saved = state.preview;
    render();
  };
  byId("race").onclick = race;
  byId("again").onclick = race;
  byId("back").onclick = quit;
  byId("home").onclick = quit;
  byId("finish").onclick = () => show("results");
}

function bindDevice() {
  byId("racing").addEventListener("pointerdown", (event) => {
    if (event.target.tagName !== "BUTTON") {
      holdThrottle();
    }
  });
  for (const name of ["pointerup", "pointercancel", "blur"]) {
    window.addEventListener(name, releaseThrottle);
  }
  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      quit();
    }
  });
}

bind();
bindDevice();
render();
window.appState = state;
