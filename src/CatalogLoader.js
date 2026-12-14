
let catalogElement = document.getElementById("catalog");

let catalogObj;
let pagination = 0;
const productsPerPage = 20;

async function loadCatalog() {
    const response = await fetch("/products.json");
    catalogObj = await response.json();

    loadCatalogFunction();
}

function loadCatalogFunction() {
    let limit = pagination + productsPerPage;

    while (pagination < limit && pagination < catalogObj.products.length) {
        let product = catalogObj.products[pagination];
        let productElement = createProductObject(product);

        catalogElement.appendChild(productElement);

        pagination++;
    }

    updatePaginationButton();
}

function createProductObject(product) {
    let container = document.createElement("article");

    let name = document.createElement("h3");
    name.innerText = product.name;

    let brand = document.createElement("p");
    brand.innerText = product.brand;

    let image = document.createElement("img");
    image.src = product.image;
    image.alt = product.name;

    let description = document.createElement("p");
    description.innerText = product.description;

    let price = document.createElement("p");
    price.innerText = product.price ?? "Preu no disponible";

    let quantity = document.createElement("p");
    quantity.innerText = product.quantity;

    let barcode = document.createElement("p");
    barcode.innerText = product.barcode;

    container.append(
        image, name, brand, description, price, quantity, barcode
    );
    container.classList.add("product-card");

    return container;
}

function updatePaginationButton() {
    if (pagination >= catalogObj.products.length) {
        paginationButton.remove();
    }
}

let paginationButton = document.createElement("button");
paginationButton.innerText = "Carregar més productes";
paginationButton.addEventListener("click", loadCatalogFunction);

document.body.appendChild(paginationButton);

loadCatalog().then();
