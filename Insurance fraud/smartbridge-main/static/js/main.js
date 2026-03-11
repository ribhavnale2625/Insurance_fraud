// Smart Bridge — Auto Insurance Claims
document.addEventListener('DOMContentLoaded', function () {

  // Mobile hamburger menu
  const hamburger = document.getElementById('hamburger');
  const navMenu = document.getElementById('navMenu');
  if (hamburger && navMenu) {
    hamburger.addEventListener('click', () => navMenu.classList.toggle('open'));
    navMenu.querySelectorAll('.nav-link').forEach(l =>
      l.addEventListener('click', () => navMenu.classList.remove('open'))
    );
  }

  // Scroll-to-top button
  const scrollTopBtn = document.getElementById('scrollTop');
  if (scrollTopBtn) {
    window.addEventListener('scroll', () => {
      scrollTopBtn.classList.toggle('visible', window.scrollY > 300);
    }, { passive: true });
    scrollTopBtn.addEventListener('click', () =>
      window.scrollTo({ top: 0, behavior: 'smooth' })
    );
  }

  // Submit loading state
  const form = document.getElementById('predictForm');
  const submitBtn = document.getElementById('submitBtn');
  if (form && submitBtn) {
    form.addEventListener('submit', () => {
      submitBtn.classList.add('loading');
      submitBtn.textContent = 'Analyzing...';
    });
  }

  // Scroll result into view after prediction
  const resultBanner = document.getElementById('resultBanner');
  if (resultBanner) {
    setTimeout(() =>
      resultBanner.scrollIntoView({ behavior: 'smooth', block: 'center' }), 300
    );
  }

});
