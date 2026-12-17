const menuButton = document.getElementById('menuButton');
const sidebar = document.getElementById('sidebar');
const sidebarOverlay = document.getElementById('sidebarOverlay');

function setMenu(open) {
    sidebar.classList.toggle('open', open);
    sidebarOverlay.classList.toggle('open', open);
    menuButton.setAttribute('aria-expanded', String(open));
}

menuButton.addEventListener('click', () => setMenu(!sidebar.classList.contains('open')));
sidebarOverlay.addEventListener('click', () => setMenu(false));

const searchInput = document.getElementById('courseSearch');
const courseCards = document.querySelectorAll('.course-card');

searchInput.addEventListener('input', (event) => {
    const query = event.target.value.trim().toLowerCase();
    courseCards.forEach((card) => {
        const matches = card.dataset.name.toLowerCase().includes(query);
        card.classList.toggle('hidden', !matches);
    });
});
