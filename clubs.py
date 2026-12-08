from pyscript import document, when

# Predefined sets from the original Drill 2 activity.
grade7 = {"Dominic Toretto", "Brian O'Conner", "Letty Ortiz", "Johnny Tran"}
grade8 = {"Mia Torretto", "Roman Pearce", "Tej Parker", "Arturo Braga"}
grade9 = {"Han Lue", "Luke Hobbs", "Sean Boswell"}
grade10 = {"Ramsey Gordon", "Elena Neves", "Owen Shaw"}


@when("submit", "#club-form")
def add_member(event):
    event.preventDefault()

    # Get the new member's first and last name.
    fname = document.getElementById("firstName").value.strip().title()
    lname = document.getElementById("lastName").value.strip().title()
    new_person = {f"{fname} {lname}"}

    # Use the union operator to combine the sets without duplicates.
    master_set = grade7 | grade8 | grade9 | grade10 | new_person

    # Count the members and arrange the names alphabetically.
    total_count = len(master_set)
    members = "\n".join(sorted(master_set))

    # Show the combined roster and total number of members.
    output = f"All members:\n{members}\n\nTotal members: {total_count}"
    document.getElementById("output1").textContent = output


# Enable the button once Python is ready.
document.getElementById("check-button").disabled = False
document.getElementById("loading").hidden = True
