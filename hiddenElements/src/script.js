// Selenium Hidden Elements Lab interactions
const revealButton = document.querySelector("#revealButton");
const hiddenActionButton = document.querySelector("#hiddenActionButton");
const buttonFeedback = document.querySelector("#buttonFeedback");

revealButton.addEventListener("click", () => {
  hiddenActionButton.classList.remove("is-hidden");
  revealButton.textContent = "Button revealed";
  buttonFeedback.textContent = "The hidden button is now visible. You can click it.";
});

hiddenActionButton.addEventListener("click", () => {
  buttonFeedback.textContent = "Success! The hidden action button was clicked.";
});

const profileForm = document.querySelector("#profileForm");
const formFeedback = document.querySelector("#formFeedback");

profileForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const username = document.querySelector("#username").value.trim();
  if (!username) {
    formFeedback.textContent = "Please enter a username before submitting.";
    return;
  }
  formFeedback.textContent = `Form submitted for ${username}. Hidden user ID: ${
    document.querySelector("#hiddenUserId").value
  }.`;
});

const loadMessageButton = document.querySelector("#loadMessageButton");
const dynamicSlot = document.querySelector("#dynamicSlot");
let messageTimer;

loadMessageButton.addEventListener("click", () => {
  clearTimeout(messageTimer);
  dynamicSlot.innerHTML = '<p class="empty-state">Loading message...</p>';
  loadMessageButton.disabled = true;
  loadMessageButton.textContent = "Loading...";
  messageTimer = setTimeout(() => {
    dynamicSlot.innerHTML = '<p class="dynamic-message" id="dynamicMessage">The delayed message is now visible. Your explicit wait can finish.</p>';
    loadMessageButton.disabled = false;
    loadMessageButton.textContent = "Load delayed message";
  }, 2000);
});

const dropdownTrigger = document.querySelector("#dropdownTrigger");
const dropdownMenu = document.querySelector("#dropdownMenu");
const dropdownFeedback = document.querySelector("#dropdownFeedback");

dropdownTrigger.addEventListener("click", () => {
  const isOpening = dropdownMenu.classList.contains("is-hidden");
  dropdownMenu.classList.toggle("is-hidden");
  dropdownTrigger.setAttribute("aria-expanded", String(isOpening));
});

dropdownMenu.addEventListener("click", (event) => {
  const option = event.target.closest("[data-option]");
  if (!option) return;
  dropdownFeedback.textContent = `You selected: ${option.dataset.option}`;
  dropdownMenu.classList.add("is-hidden");
  dropdownTrigger.setAttribute("aria-expanded", "false");
});

// Close the dropdown when clicking outside it.
document.addEventListener("click", (event) => {
  if (!event.target.closest(".dropdown-wrap")) {
    dropdownMenu.classList.add("is-hidden");
    dropdownTrigger.setAttribute("aria-expanded", "false");
  }
});
