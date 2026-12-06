# GDPR Request Deadline Calculator

A command-line tool in Python that calculates the response deadline for a data subject request under **Art. 12(3) GDPR**, following the counting rules in **EDPB Guidelines 01/2022 on the right of access** (version 2.1, paras 157–162).

Built by a Data Protection Officer as a practical tool for handling data subject requests.

## What it does

You choose the type of request (access, rectification, erasure, restriction, portability, objection) and enter the date it was received. The tool shows:

- the **standard deadline** (one month),
- the **extended deadline** (two further months, for complex or numerous requests),
- the date by which you must **inform the data subject** about an extension and the reasons for it,
- how many days are left until the standard deadline.

## The legal rules it applies

| Rule | Source |
|---|---|
| Reply without undue delay and at the latest within one month of receipt | Art. 12(3) GDPR; EDPB Guidelines 01/2022, para 157 |
| The period may be extended by two further months, taking into account the complexity and number of requests; the data subject must be informed within the first month, with the reasons | Art. 12(3) GDPR; para 162 |
| Periods are counted under Regulation (EEC, Euratom) No 1182/71 | para 160 |
| Request on 5 March → deadline 5 April | para 160, Example 32 |
| Request on 31 August → deadline 30 September (no 31 September) | para 160, Example 33 |
| If the last day is a Saturday, Sunday or public holiday → next working day | para 161 |

**Assumption:** the extended deadline is calculated as three months from receipt (one month plus two further months), with the same end-of-month and working-day rules.

**Public holidays:** the tool uses the Greek national public holidays, including the moveable ones based on Orthodox Easter (Clean Monday, Good Friday, Easter Monday, Whit Monday). Edit `FIXED_HOLIDAYS` and `MOVEABLE_HOLIDAYS` at the top of `gdpr_deadline.py` to match your organisation's country and working calendar.

> This tool supports, but does not replace, legal assessment. The one-month period is a maximum: reply earlier whenever you can.

## Try it in your browser

**Live version:** https://eld997.github.io/gdpr-deadline-calculator/

The web version runs the same Python code directly in the browser with [PyScript](https://pyscript.net/), so there is no server and nothing you enter leaves your device. The first load takes a few seconds while Python starts.

How it is built:

- `gdpr_deadline.py` holds all the legal logic and is shared by the command-line and web versions.
- `index.html` is the page (form and styling).
- `main.py` connects the form to the functions in `gdpr_deadline.py`.
- `pyscript.json` tells PyScript to load `gdpr_deadline.py` into the browser.

## How to run on the command line

Requires Python 2.7 or Python 3. No external packages.

```bash
python gdpr_deadline.py
```

Example:

```
=== GDPR request deadline calculator (Art. 12(3) GDPR) ===

Type of request:
  1. Access (Art. 15 GDPR)
  ...
Choose 1-6: 1
Date the request was received (DD/MM/YYYY): 05/03/2026

Request:            Access (Art. 15 GDPR)
Received:           Thu 05/03/2026
Standard deadline:  Mon 06/04/2026  (falls on Sun 05/04/2026, a non-working day -> moved to the next working day)
Extended deadline:  Fri 05/06/2026

If you need the extension, inform the data subject of it and of the
reasons for the delay by Mon 06/04/2026 at the latest.
```

## Tests

The tests check the program against the EDPB worked examples:

```bash
python -m unittest test_gdpr_deadline
```

## Python concepts used

Functions, `while` / `for` loops, `if` conditions, lists and sets, the `datetime` and `calendar` modules, input validation with `try` / `except`, and unit tests with `unittest`.

## Source

EDPB, *Guidelines 01/2022 on data subject rights – Right of access*, version 2.1, adopted 28 March 2023:
https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-012022-data-subject-rights-right-access_en

---

## Ελληνικά

Εργαλείο γραμμής εντολών σε Python που υπολογίζει την προθεσμία απάντησης σε αίτημα υποκειμένου (άρθ. 12 παρ. 3 ΓΚΠΔ): έναν μήνα από την παραλαβή, με δυνατότητα παράτασης κατά δύο ακόμη μήνες. Ακολουθεί τον τρόπο υπολογισμού των Κατευθυντήριων Γραμμών 01/2022 του ΕΣΠΔ: αν η τελευταία ημέρα πέφτει σε Σαββατοκύριακο ή αργία, η προθεσμία μεταφέρεται στην επόμενη εργάσιμη. Λαμβάνει υπόψη τις ελληνικές αργίες, μαζί με τις κινητές που εξαρτώνται από το Πάσχα.
