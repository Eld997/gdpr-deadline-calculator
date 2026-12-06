# -*- coding: utf-8 -*-
"""
GDPR Request Deadline Calculator

Calculates the response deadline for a data subject request under Art. 12(3) GDPR:
- one month from receipt of the request,
- extendable by two further months (complexity / number of requests),
- counted as in EDPB Guidelines 01/2022 (paras 157-162), which apply
  Regulation (EEC, Euratom) No 1182/71:
    * request on 5 March  -> deadline 5 April
    * request on 31 August -> deadline 30 September (no 31 September)
    * if the last day is a Saturday, Sunday or public holiday,
      the deadline moves to the next working day.

Runs on Python 2.7 and Python 3.
"""
from __future__ import print_function, division

import calendar
from datetime import date, datetime, timedelta

try:
    read_line = raw_input  # Python 2.7
except NameError:
    read_line = input      # Python 3


# ---------------------------------------------------------------------------
# Public holidays (Greece). Edit this section to match your controller's
# country and working calendar.
# ---------------------------------------------------------------------------
FIXED_HOLIDAYS = [
    (1, 1),    # New Year's Day
    (1, 6),    # Epiphany
    (3, 25),   # Independence Day
    (5, 1),    # Labour Day
    (8, 15),   # Assumption of Mary
    (10, 28),  # Ohi Day
    (12, 25),  # Christmas Day
    (12, 26),  # Synaxis of the Theotokos
]

# Moveable holidays, as days counted from Orthodox Easter Sunday.
MOVEABLE_HOLIDAYS = [
    -48,  # Clean Monday
    -2,   # Good Friday
    1,    # Easter Monday
    50,   # Whit Monday (Agiou Pnevmatos)
]


def orthodox_easter(year):
    """Orthodox Easter Sunday (Meeus Julian algorithm), valid for 1900-2099."""
    a = year % 4
    b = year % 7
    c = year % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    month = (d + e + 114) // 31
    day = (d + e + 114) % 31 + 1
    julian_date = date(year, month, day)
    return julian_date + timedelta(days=13)  # Julian -> Gregorian


def public_holidays(year):
    holidays = set()
    for month, day in FIXED_HOLIDAYS:
        holidays.add(date(year, month, day))
    easter = orthodox_easter(year)
    for offset in MOVEABLE_HOLIDAYS:
        holidays.add(easter + timedelta(days=offset))
    return holidays


def is_working_day(day):
    if day.weekday() >= 5:  # 5 = Saturday, 6 = Sunday
        return False
    return day not in public_holidays(day.year)


# ---------------------------------------------------------------------------
# Deadline calculation
# ---------------------------------------------------------------------------
def add_months(start, months):
    """Same day number N months later; if that day does not exist,
    the last day of that month (e.g. 31 August + 1 month = 30 September)."""
    month_index = start.month - 1 + months
    year = start.year + month_index // 12
    month = month_index % 12 + 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(start.day, last_day))


def next_working_day(day):
    while not is_working_day(day):
        day += timedelta(days=1)
    return day


def deadlines(received):
    standard = add_months(received, 1)
    extended = add_months(received, 3)  # one month + two further months
    return {
        "standard_raw": standard,
        "standard": next_working_day(standard),
        "extended_raw": extended,
        "extended": next_working_day(extended),
    }


# ---------------------------------------------------------------------------
# User interface
# ---------------------------------------------------------------------------
REQUEST_TYPES = [
    ("Access", "Art. 15"),
    ("Rectification", "Art. 16"),
    ("Erasure", "Art. 17"),
    ("Restriction of processing", "Art. 18"),
    ("Data portability", "Art. 20"),
    ("Objection", "Art. 21"),
]

DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def fmt(day):
    return "%s %s" % (DAY_NAMES[day.weekday()], day.strftime("%d/%m/%Y"))


def ask_date(prompt):
    while True:
        answer = read_line(prompt).strip()
        try:
            received = datetime.strptime(answer, "%d/%m/%Y").date()
        except ValueError:
            print("Please use the format DD/MM/YYYY, e.g. 05/03/2026.")
            continue
        if not 1900 <= received.year <= 2099:
            print("Please enter a year between 1900 and 2099.")
            continue
        return received


def ask_request_type():
    print("Type of request:")
    for number, (name, article) in enumerate(REQUEST_TYPES, start=1):
        print("  %d. %s (%s GDPR)" % (number, name, article))
    while True:
        answer = read_line("Choose 1-%d: " % len(REQUEST_TYPES)).strip()
        if answer.isdigit() and 1 <= int(answer) <= len(REQUEST_TYPES):
            return REQUEST_TYPES[int(answer) - 1]
        print("Please enter a number from the list.")


def explain_shift(raw, final):
    if raw == final:
        return ""
    return "  (falls on %s, a non-working day -> moved to the next working day)" % fmt(raw)


def main():
    print("=== GDPR request deadline calculator (Art. 12(3) GDPR) ===")
    print()
    name, article = ask_request_type()
    received = ask_date("Date the request was received (DD/MM/YYYY): ")
    result = deadlines(received)

    today = date.today()
    days_left = (result["standard"] - today).days

    print()
    print("Request:            %s (%s GDPR)" % (name, article))
    print("Received:           %s" % fmt(received))
    print("Standard deadline:  %s%s" % (fmt(result["standard"]),
                                        explain_shift(result["standard_raw"], result["standard"])))
    print("Extended deadline:  %s%s" % (fmt(result["extended"]),
                                        explain_shift(result["extended_raw"], result["extended"])))
    print()
    print("If you need the extension, inform the data subject of it and of the")
    print("reasons for the delay by %s at the latest." % fmt(result["standard"]))
    print()
    if days_left > 0:
        print("Days left until the standard deadline: %d" % days_left)
    elif days_left == 0:
        print("The standard deadline is TODAY.")
    else:
        print("The standard deadline passed %d day(s) ago." % -days_left)
    print()
    print("Reminder: the one-month period is a maximum. Art. 12(3) requires a reply")
    print("'without undue delay', so answer earlier whenever you can.")


if __name__ == "__main__":
    main()
