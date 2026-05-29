
document.addEventListener('DOMContentLoaded', () => {
    const statusDropdown = document.getElementById('status');
    const categoryDropdown = document.getElementById('category');
    const searchInput = document.getElementById('search');
    const manifestoCards = Array.from(document.querySelectorAll('.space-y-6 > div'));

    // Main filter function: combines status, search, and category
    function filterManifestos() {
        const selectedStatus = statusDropdown.value;
        const selectedCategory = categoryDropdown.value;
        const searchQuery = searchInput.value.toLowerCase();

        manifestoCards.forEach(card => {
            const cardStatus = card.querySelector('span.bg-gray-500/80')?.textContent.trim();
            const cardCategory = card.querySelector('p')?.textContent.trim(); // adjust if category is stored elsewhere
            const cardTitle = card.querySelector('h2')?.textContent.toLowerCase();
            const cardSubheading = card.querySelector('p')?.textContent.toLowerCase();

            const matchesStatus = !selectedStatus || cardStatus === selectedStatus;
            const matchesCategory = !selectedCategory || cardCategory === selectedCategory;
            const matchesSearch = cardTitle.includes(searchQuery) || cardSubheading.includes(searchQuery);

            card.style.display = (matchesStatus && matchesCategory && matchesSearch) ? 'block' : 'none';
        });
    }

    // Individual functions for HTML events (optional, calls main filter)
    function filterStatus(status) {
        filterManifestos();
    }

    function filterCategory(category) {
        filterManifestos();
    }

    function searchManifesto() {
        filterManifestos();
    }

    // Attach functions globally so HTML can call them
    window.filterStatus = filterStatus;
    window.filterCategory = filterCategory;
    window.searchManifesto = searchManifesto;
});
