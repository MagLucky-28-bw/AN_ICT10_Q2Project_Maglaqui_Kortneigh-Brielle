from pyscript import document, when

# List of members from Seatwork 1.
club_members = [
    "Khloe Pineda",
    "Joseph Reto",
    "Mandi Smith",
    "Mark Silverstone",
    "Diego Silang"
]


@when("submit", "#member-form")
def check_member(event):
    # Stop the form from reloading the webpage.
    event.preventDefault()

    # Get the names and combine them into one full name.
    first_name = document.getElementById("first-name").value.strip().title()
    last_name = document.getElementById("last-name").value.strip().title()
    full_name = first_name + " " + last_name

    # Check membership and select the message using True or False.
    is_member = full_name in club_members
    messages = {
        True: (f"Congratulations {full_name}! "
               "You are now part of the ICT club."),
        False: f"Sorry {full_name}, your name is not on the list."
    }

    # Show the selected message on the page.
    document.getElementById("result").textContent = messages[is_member]


# Enable the button once Python is ready.
document.getElementById("check-button").disabled = False
document.getElementById("loading").hidden = True
