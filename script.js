const menuToggle = document.querySelector(".menu-toggle");
const navLinks = document.querySelector(".nav-links");
const contactForm = document.querySelector("#contactForm");
const statusEl = document.querySelector(".form-status");

document.querySelector("#year").textContent = new Date().getFullYear();

menuToggle?.addEventListener("click", () => {
  const isOpen = navLinks.classList.toggle("open");
  menuToggle.setAttribute("aria-expanded", String(isOpen));
  menuToggle.querySelector(".material-symbols-outlined").textContent = isOpen ? "close" : "menu";
});

document.querySelectorAll(".nav-links a, .footer a").forEach((link) => {
  link.addEventListener("click", () => {
    navLinks.classList.remove("open");
    menuToggle?.setAttribute("aria-expanded", "false");
    const icon = menuToggle?.querySelector(".material-symbols-outlined");
    if (icon) icon.textContent = "menu";
  });
});

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add("visible");
      revealObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });

document.querySelectorAll(".reveal").forEach((el) => revealObserver.observe(el));

const sections = [...document.querySelectorAll("main section[id]")];
const navItems = [...document.querySelectorAll(".nav-links a")];
const activeObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    navItems.forEach((item) => {
      item.classList.toggle("active", item.getAttribute("href") === `#${entry.target.id}`);
    });
  });
}, { rootMargin: "-40% 0px -55% 0px" });

sections.forEach((section) => activeObserver.observe(section));

contactForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  statusEl.textContent = "";
  statusEl.className = "form-status";

  const formData = new FormData(contactForm);
  const payload = Object.fromEntries(formData.entries());

  if (payload.website) return;

  contactForm.classList.add("is-submitting");
  contactForm.querySelector("button").disabled = true;

  try {
    const response = await fetch("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok || !data.ok) throw new Error(data.error || "Unable to send right now.");
    contactForm.reset();
    statusEl.textContent = "Request sent. EHTI BHAI will receive it by email.";
    statusEl.classList.add("success");
  } catch (error) {
    statusEl.textContent = error.message || "Something went wrong. You can email directly instead.";
    statusEl.classList.add("error");
  } finally {
    contactForm.classList.remove("is-submitting");
    contactForm.querySelector("button").disabled = false;
  }
});
