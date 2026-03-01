from pyscript import display, document

def sign_up(e):
    output = document.getElementById("output")
#We will use this so that old messages will be cleared once the user changes their answer
    output.innerText = ""

    registered = document.querySelector('input[name="registered"]:checked')
    clearance = document.querySelector('input[name="clearance"]:checked')
# or is used in this function. This means that either of the conditions must be "true" or "yes" in this case
    if not registered or not clearance:
        output.innerText = "Please fill out all requirements." #This will pop up if the user clicks no in any of the checkboxes
        return

    registered = registered.value
    clearance = clearance.value
    section = document.getElementById("section_intrams").value
#if the user clicks yes, this will be used
#This uses "and", so it's going to be strict; the user will need to have BOTH yes in the checkbox
    if registered == "yes" and clearance == "yes":
        output.innerText = "Good job! You're signed in\nCongratulations! You are " + {
            "Emerald": "Red Bulldogs",
            #key          #value
#were using key values for the teams instead
            "Ruby": "Blue Bears",
            "Sapphire": "Yellow Tigers",
            "Topaz": "Green Hornets",
            "Jade": "Red Bulldogs"
        }.get(section, "Unknown Team") + " 🏆"
#if user doesn't click both yes, this will appear
    else:
        output.innerText = "Please complete the requirements."
        return