# Web interface for gdpr_deadline.py, run in the browser by PyScript.
# All the legal logic stays in gdpr_deadline.py; this file only connects it to the page.
from datetime import date, datetime

from js import document  # the browser's DOM, as seen from Python (Pyodide)
from pyscript import web, when

from gdpr_deadline import REQUEST_TYPES, deadlines, fmt


def show(element_id, visible):
    classes = document.getElementById(element_id).classList
    if visible:
        classes.remove("hidden")
    else:
        classes.add("hidden")


def set_text(element_id, text):
    web.page[element_id].innerText = text


def shift_note(raw):
    return "%s is a non-working day, so the deadline moves to the next working day." % fmt(raw)


@when("click", "#calculate")
def calculate(event):
    show("error", False)
    value = web.page["received"].value
    if not value:
        set_text("error", "Please choose the date the request was received.")
        show("error", True)
        show("result", False)
        return

    received = datetime.strptime(value, "%Y-%m-%d").date()
    if not 1900 <= received.year <= 2099:
        set_text("error", "Please choose a year between 1900 and 2099.")
        show("error", True)
        show("result", False)
        return

    name, article = REQUEST_TYPES[int(web.page["request-type"].value)]
    result = deadlines(received)

    set_text("out-type", "%s (%s GDPR)" % (name, article))
    set_text("out-received", fmt(received))
    set_text("out-standard", fmt(result["standard"]))
    set_text("out-extended", fmt(result["extended"]))

    for key in ("standard", "extended"):
        moved = result[key + "_raw"] != result[key]
        if moved:
            set_text("out-%s-note" % key, shift_note(result[key + "_raw"]))
        show("out-%s-note" % key, moved)

    set_text("out-notify",
             "If you need the extension, inform the data subject of it and of the reasons "
             "for the delay by %s at the latest." % fmt(result["standard"]))

    days_left = (result["standard"] - date.today()).days
    if days_left > 0:
        days_text = "%d day(s) left until the standard deadline." % days_left
    elif days_left == 0:
        days_text = "The standard deadline is today."
    else:
        days_text = "The standard deadline passed %d day(s) ago." % -days_left
    set_text("out-days", days_text)

    show("result", True)


# Python has loaded: pre-fill today's date and enable the button.
web.page["received"].value = date.today().isoformat()
button = web.page["calculate"]
button.innerText = "Calculate deadlines"
button.disabled = False
