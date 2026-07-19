document.addEventListener("DOMContentLoaded", () => {
  // Intersection Observer for Section Activating and Animation Triggers
  const sections = document.querySelectorAll("section");

  const observerOptions = {
    root: null, // viewport
    threshold: 0.45 // trigger when at least 45% of the section is visible
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("active");
        console.log(`Exhibition Section Active: ${entry.target.id}`);
      } else {
        entry.target.classList.remove("active");
      }
    });
  }, observerOptions);

  sections.forEach((section) => {
    observer.observe(section);
    
    // Set up elements inside each section for fade-up animation class additions
    const headers = section.querySelectorAll(".editorial-header > *");
    headers.forEach((el, index) => {
      el.classList.add("fade-up");
      el.classList.add(`delay-${index + 1}`);
    });
    
    const summaryLayout = section.querySelector(".summary-layout > *");
    if (summaryLayout) {
      const summaryChildren = section.querySelectorAll(".summary-layout > *");
      summaryChildren.forEach((el, index) => {
        el.classList.add("fade-up");
        el.classList.add(`delay-${index + 1}`);
      });
    }
  });

  // Enable keyboard arrow scrolling for presentation ease
  window.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown" || e.key === "ArrowRight" || e.key === " ") {
      e.preventDefault();
      scrollToNextSection();
    } else if (e.key === "ArrowUp" || e.key === "ArrowLeft") {
      e.preventDefault();
      scrollToPreviousSection();
    }
  });

  function scrollToNextSection() {
    const activeSection = document.querySelector("section.active");
    if (activeSection) {
      const nextSection = activeSection.nextElementSibling;
      if (nextSection && nextSection.tagName === "SECTION") {
        nextSection.scrollIntoView({ behavior: "smooth" });
      }
    } else {
      sections[0].scrollIntoView({ behavior: "smooth" });
    }
  }

  function scrollToPreviousSection() {
    const activeSection = document.querySelector("section.active");
    if (activeSection) {
      const prevSection = activeSection.previousElementSibling;
      if (prevSection && prevSection.tagName === "SECTION") {
        prevSection.scrollIntoView({ behavior: "smooth" });
      }
    }
  }
});
