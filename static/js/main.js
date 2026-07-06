document.addEventListener('DOMContentLoaded', () => {
    const toggle = document.querySelector('.menu-toggle');
    const topbar = document.querySelector('.topbar');
    if (toggle && topbar) {
        toggle.addEventListener('click', () => topbar.classList.toggle('open'));
    }
});
