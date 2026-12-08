from pyscript import document

# Personal information from my previous Things About Me activity.
first_name = "Kortneigh"
favorite_color = "Purple"
favorite_fruits = {"Mango", "Grape", "Mangosteen", "Banana", "Kiwi"}
travel_places = ["South Korea", "Japan", "USA"]

# Use an f-string to place the Python values inside HTML paragraphs.
output = f"""
<p><strong>Name:</strong> {first_name}</p>
<p><strong>Favorite Color:</strong> {favorite_color}</p>
<p><strong>Favorite Fruits:</strong> {", ".join(sorted(favorite_fruits))}</p>
<p><strong>Places I Want to Visit:</strong> {", ".join(travel_places)}</p>
"""

# Display my personal information on the page.
document.getElementById("output").innerHTML = output
