
const destinationCards = document.querySelectorAll("#destination .dest");

function filterDestinations(category) {
    destinationCards.forEach(card => {
        const cardCategory = card.dataset.category;

        if (category === "All" || cardCategory === category) {
            card.style.display = "";
        } else {
            card.style.display = "none";
        }
    });
}

document.querySelector("#all").addEventListener("click", () => {
    filterDestinations("All");
});

document.querySelector("#Waterfall").addEventListener("click", () => {
    filterDestinations("Waterfall");
});

document.querySelector("#Wild").addEventListener("click", () => {
    filterDestinations("Wildlife");
});

document.querySelector("#Dam").addEventListener("click", () => {
    filterDestinations("Dams");
});

document.querySelector("#Temple").addEventListener("click", () => {
    filterDestinations("Temple");
});
