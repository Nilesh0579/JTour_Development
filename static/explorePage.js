
const destinationContainer = document.querySelector("#destination");

if (destinationContainer) {

    // Get all destination links
    const destinationLinks = Array.from(
        destinationContainer.querySelectorAll(":scope > a")
    );

    // Store original order
    destinationLinks.forEach((link, index) => {
        link.dataset.originalIndex = index;
    });

    let activeCategory = "All";

    // Filter destinations
    function filterDestinations(category) {
        activeCategory = category;

        destinationLinks.forEach(link => {
            const card = link.querySelector(".dest");
            const cardCategory = card.dataset.category;

            if (category === "All" || cardCategory === category) {
                link.style.display = "";
            } else {
                link.style.display = "none";
            }
        });
    }

    // Category button events
    const categories = {
        all: "All",
        Waterfall: "Waterfall",
        Wild: "Wildlife",
        Dam: "Dams",
        Temple: "Temple",
        Hill_Station:"Hill Station",
    };

    Object.entries(categories).forEach(([buttonId, category]) => {
        const button = document.getElementById(buttonId);

        if (button) {
            button.addEventListener("click", () => {
                filterDestinations(category);
            });
        }
    });

    // Sorting destinations
    const sortSelect = document.querySelector("#sortDestinations");

    if (sortSelect) {
        sortSelect.addEventListener("change", () => {

            const sortValue = sortSelect.value;

            const sortedLinks = [...destinationLinks];

            sortedLinks.sort((a, b) => {
                const cardA = a.querySelector(".dest");
                const cardB = b.querySelector(".dest");

                const nameA = cardA.dataset.name.toLowerCase();
                const nameB = cardB.dataset.name.toLowerCase();

                const feeA = parseFloat(cardA.dataset.fee);
                const feeB = parseFloat(cardB.dataset.fee);

                switch (sortValue) {
                    case "name_asc":
                        return nameA.localeCompare(nameB);

                    case "name_desc":
                        return nameB.localeCompare(nameA);

                    case "fee_asc":
                        return feeA - feeB;

                    case "fee_desc":
                        return feeB - feeA;

                    default:
                        return Number(a.dataset.originalIndex) -
                               Number(b.dataset.originalIndex);
                }
            });

            // Reorder destination cards
            sortedLinks.forEach(link => {
                destinationContainer.appendChild(link);
            });

            // Keep the selected category filter active
            filterDestinations(activeCategory);
        });
    }
}
