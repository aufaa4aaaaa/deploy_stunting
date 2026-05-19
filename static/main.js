// ======= SCROLL REVEAL =======
const reveals = document.querySelectorAll('.reveal');
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, { threshold: 0, rootMargin: '0px 0px -60px 0px' });
reveals.forEach(el => observer.observe(el));

// ======= NAV SCROLL EFFECT =======
window.addEventListener('scroll', () => {
    const nav = document.querySelector('nav');
    if (window.scrollY > 20) {
        nav.style.boxShadow = '0 4px 20px rgba(86,28,36,0.1)';
    } else {
        nav.style.boxShadow = 'none';
    }
});
// DEBUG sementara — hapus setelah fix
document.querySelectorAll('.reveal').forEach(el => el.classList.add('visible'));