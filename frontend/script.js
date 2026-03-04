async function fetchCountries() {
    const country = document.getElementById("country").value;
    const region = document.getElementById("region").value;
    const population = document.getElementById("population").value;

    let url = "http://127.0.0.1:8000/countries/?";

    if (country) url += `country=${country}&`;
    if (region) url += `region=${region}&`;
    if (population) url += `population=${population}&`;

    try {
        const response = await fetch(url);
        const data = await response.json();

        displayResults(data);
    } catch (error) {
        console.error("Error fetching data:", error);
    }
}

function displayResults(countries) {
    const resultsDiv = document.getElementById("results");
    resultsDiv.innerHTML = "";

    if (countries.length === 0) {
        resultsDiv.innerHTML = "<p>No results found.</p>";
        return;
    }

    countries.forEach(country => {
        const card = document.createElement("div");
        card.className = "card";
        card.innerHTML = `
            <h3>${country.country}</h3>
            <p><strong>Capital:</strong> ${country.capital}</p>
            <p><strong>Population:</strong> ${country.population}</p>
            <p><strong>Region:</strong> ${country.region}</p>
        `;
        resultsDiv.appendChild(card);
    });
}