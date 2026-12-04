
from cases import case_laptop
from cases import case_phishing
from cases import case_mansion


CASES = {
    "case1": case_laptop,
    "case2": case_phishing,
    "case3": case_mansion,
}

active_case_id = "case1"
active_case = CASES[active_case_id]


def set_active_case(case_id):

    global active_case_id, active_case

    if case_id not in CASES:
        return False

    active_case_id = case_id
    active_case = CASES[case_id]

    return True


def get_active_case():
    return active_case


def get_active_case_id():
    return active_case_id


def get_all_cases():
    return CASES


def register_case(case_id, case_module):
    CASES[case_id] = case_module
