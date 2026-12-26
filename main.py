
from html import escape
from pyscript import document


# PERSONEL VERIFICATION

conductors = {

    "Foxington Express": "Foxington Eskela",

    "Delas Fonso Bullet": "Alfonso Bourse",

    "Elly Tu Cargo": "Elly Tu Lares Aliana"

}


def check_member(event):

    train_name = document.getElementById("check_first").value.strip()

    conductor_name = document.getElementById("check_last").value.strip()


    assigned_conductor = conductors.get(train_name)


    if (
        assigned_conductor is not None
        and assigned_conductor.casefold() == conductor_name.casefold()
    ):

        message = (
            f"Welcome aboard! The personel record for "
            f"{escape(conductor_name)} has been confirmed."
        )

    else:

        message = (
            "Verification unsuccessful. The entered train and "
            "conductor combination is not in the authorised registry."
        )


    document.getElementById("check_result").innerHTML = message


# CARGO DISPATCH

cargo_registry = {

    "Foxington Express": (
        "Foxington Eskela",
        "Agricultural Freight",
        "Fresh fruits and vegetables",
        101
    ),

    "Delas Fonso Bullet": (
        "Alfonso Bourse",
        "Postal Transportation",
        "Letters and correspondence",
        102
    ),

    "Elly Tu Cargo": (
        "Elly Tu Lares Aliana",
        "Unassigned",
        "Cargo details pending registration",
        103
    )

}


def element_checker(event):

    train_name = document.getElementById("element_name").value.strip()


    result = cargo_registry.get(
        train_name,
        ("Unassigned", "Unknown Service", "No cargo record found", "--")
    )


    conductor, cargo_type, cargo_details, registry_number = result


    safe_train = escape(train_name)

    safe_conductor = escape(conductor)

    safe_cargo_type = escape(cargo_type)

    safe_cargo_details = escape(cargo_details)

    safe_registry_number = escape(str(registry_number))


    output = f"""
    <strong>TRAIN:</strong> {safe_train}<br>

    <strong>CONDUCTOR:</strong> {safe_conductor}<br>

    <strong>CARGO TYPE:</strong> {safe_cargo_type}<br>

    <strong>CONTENTS:</strong> {safe_cargo_details}<br>

    <strong>REGISTRY NUMBER:</strong> {safe_registry_number}
    """


    document.getElementById("result").innerHTML = output


# STAFF REGISTRY

staff_registry = []


def add_member(event):

    first_name = document.getElementById("first_name").value.strip()

    last_name = document.getElementById("last_name").value.strip()

    staff_role = document.getElementById("staff_role").value


    full_name = " ".join(f"{first_name} {last_name}".split())


    # CHECK NAME

    if not first_name or not last_name:

        document.getElementById("output").innerHTML = (
            "Registration unsuccessful. Please enter both a first "
            "name and a last name."
        )

        return


    # CHECK ROLES

    if staff_role not in ["Conductor", "Engineer"]:

        document.getElementById("output").innerHTML = (
            "Registration unsuccessful. Please select a valid position."
        )

        return


    # ADD PERSONEL

    staff_registry.append({

        "name": full_name,

        "role": staff_role

    })


    # DISPLAY PERSONEAL

    staff_list = ""


    for member in staff_registry:

        safe_name = escape(member["name"])

        safe_role = escape(member["role"])


        staff_list += (
            f"<p><strong>{safe_name}</strong>"
            f" — {safe_role}</p>"
        )


    document.getElementById("output").innerHTML = f"""

    <strong>REGISTRATION SUCCESSFUL</strong>

    <br><br>

    Total Registered Personel: {len(staff_registry)}

    <hr>

    {staff_list}

    """
    # References to the things I used to do this
    # https://www.youtube.com/watch?v=-u3vE84Wo_U. Chat Gpt How to fix if you don't know how to connect three different parts of a html to one another (No answer it doesnt work it broke mid use :[), https://www.youtube.com/watch?v=MYFgtnKMDp4&list=PLpwngcHZlPac0R1SCOLMRu6FBZTTuEyF2, Chatgpt how to fix circle to make a stamp?, I got help from a friend to help me code because it kept on breaking.