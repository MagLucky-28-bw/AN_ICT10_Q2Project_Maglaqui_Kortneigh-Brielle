from pyscript import document, when

# Each symbol has a tuple containing the name, atomic number and mass.
elements = {
    "H": ("Hydrogen", 1, 1.008),
    "He": ("Helium", 2, 4.0026),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "F": ("Fluorine", 9, 18.998),
    "Ne": ("Neon", 10, 20.180),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Cl": ("Chlorine", 17, 35.45),
    "Ar": ("Argon", 18, 39.948),
    "Se": ("Selenium", 34, 78.971),
    "Br": ("Bromine", 35, 79.904),
    "Kr": ("Krypton", 36, 83.798),
    "I": ("Iodine", 53, 126.904),
    "Xe": ("Xenon", 54, 131.293),
    "Rn": ("Radon", 86, "[222]")
}


@when("submit", "#element-form")
def check_element(event):
    event.preventDefault()

    # Get the symbol and make its capitalization consistent.
    symbol = document.getElementById("element-symbol").value.strip().title()

    # Find the element. Use a default tuple when it is not in the dictionary.
    details = elements.get(symbol, ("Element not found", "-", "-"))

    # Display the three values from the tuple, together with the symbol.
    document.getElementById("symbol-result").textContent = symbol
    document.getElementById("name-result").textContent = details[0]
    document.getElementById("number-result").textContent = str(details[1])
    document.getElementById("mass-result").textContent = str(details[2])


# Enable the button once Python is ready.
document.getElementById("check-button").disabled = False
document.getElementById("loading").hidden = True
