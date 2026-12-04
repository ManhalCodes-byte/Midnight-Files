
CASE_ID = "CASE_01"
CASE_NAME = "THE STOLEN LAPTOP"
DIFFICULTY = "EASY"
LOCATION = "NUTECH UNIVERSITY - COMPUTER LAB"


# ==================================================
# CASE INTRODUCTION
# ==================================================

INTRODUCTION = """
A laptop has mysteriously disappeared from the university
computer laboratory. Three people were connected to the
laboratory around the time of the incident.

Investigate the locations, collect evidence, question the
suspects, and identify the person responsible.
"""

OBJECTIVE = "Identify who stole the missing laptop."


# ==================================================
# SUSPECT DATABASE
# ==================================================

SUSPECTS = {

    "suspect_1": {
        "name": "SHEHLA",
        "role": "SECURITY GUARD",
        "description": "Responsible for monitoring the university entrance and security cameras.",
        "alibi": "I was monitoring the main entrance during the incident.",
        "motive": "She had access to security footage and restricted areas.",
        "statement": "I did not enter the computer laboratory. I was doing my security rounds.",
        "status": "UNDER INVESTIGATION",
        "access_card": None
    },

    "suspect_2": {
        "name": "MANHAL",
        "role": "SOFTWARE ENGINEERING STUDENT",
        "description": "A student who was working in the computer laboratory before the incident.",
        "alibi": "I left the laboratory at approximately 2:15 PM.",
        "motive": "He had recently expressed interest in obtaining a personal laptop.",
        "statement": "I left before the laptop disappeared. I know nothing about it.",
        "status": "UNDER INVESTIGATION",
        "access_card": "M-1042"
    },

    "suspect_3": {
        "name": "NAZIA",
        "role": "LAB ASSISTANT",
        "description": "Responsible for managing laboratory equipment and maintaining inventory records.",
        "alibi": "I was organizing equipment in the storage area.",
        "motive": "She had authorized access to laboratory equipment.",
        "statement": "I was checking the equipment inventory. I did not take anything.",
        "status": "UNDER INVESTIGATION",
        "access_card": None
    }
}


# ==================================================
# EVIDENCE DATABASE
# ==================================================

EVIDENCE = {

    "evidence_1": {
        "name": "CCTV FOOTAGE",
        "location": "MAIN CORRIDOR",
        "description": (
            "Security footage shows a person carrying a laptop "
            "bag leaving the laboratory at approximately 2:35 PM. "
            "The person's face is unclear."
        ),
        "importance": "HIGH",
        "collected": False
    },

    "evidence_2": {
        "name": "ACCESS LOGS",
        "location": "LABORATORY ENTRANCE",
        "description": (
            "The access system records the use of student "
            "access card M-1042 at 2:28 PM."
        ),
        "importance": "HIGH",
        "collected": False
    },

    "evidence_3": {
        "name": "FINGERPRINT REPORT",
        "location": "COMPUTER DESK",
        "description": (
            "A partial fingerprint was recovered from the desk "
            "where the missing laptop was last seen. "
            "Further comparison is required."
        ),
        "importance": "HIGH",
        "collected": False
    }
}


# ==================================================
# CCTV ANALYSIS DATABASE
# ==================================================

CCTV_RECORD = {

    "camera_id": "CAM-02",
    "location": "MAIN CORRIDOR",

    "events": [

        {
            "time": "2:15 PM",
            "observation": "A student leaves the laboratory.",
            "person_identified": False
        },

        {
            "time": "2:28 PM",
            "observation": "A person enters the laboratory area.",
            "person_identified": False
        },

        {
            "time": "2:35 PM",
            "observation": "A person carrying a laptop bag leaves the laboratory.",
            "person_identified": False
        }
    ],

    "face_recognition": False,

    "analysis_conclusion": (
        "The footage establishes a suspicious departure "
        "at 2:35 PM, but the person's identity cannot "
        "be confirmed because the face is unclear."
    )
}


# ==================================================
# ACCESS LOG ANALYSIS DATABASE
# ==================================================

ACCESS_LOG_RECORD = {

    "time": "2:28 PM",
    "card_id": "M-1042",
    "access_point": "LABORATORY ENTRANCE",
    "event": "ENTRY"
}


# ==================================================
# FINGERPRINT ANALYSIS DATABASE
# ==================================================

RECOVERED_FINGERPRINT = {

    "print_id": "FP-REC-001",

    "features": [
        "RIDGE_ENDING_A",
        "BIFURCATION_B",
        "RIDGE_DOT_C",
        "ISLAND_D",
        "BIFURCATION_E",
        "RIDGE_ENDING_F"
    ]
}


SUSPECT_FINGERPRINTS = {

    "suspect_1": {

        "print_id": "FP-SH-001",

        "features": [
            "RIDGE_ENDING_A",
            "WHORL_PATTERN_G",
            "RIDGE_DOT_H",
            "ARCH_PATTERN_I",
            "ISLAND_J",
            "RIDGE_ENDING_K"
        ]
    },

    "suspect_2": {

        "print_id": "FP-MH-002",

        "features": [
            "RIDGE_ENDING_A",
            "BIFURCATION_B",
            "RIDGE_DOT_C",
            "ISLAND_D",
            "BIFURCATION_E",
            "RIDGE_ENDING_F"
        ]
    },

    "suspect_3": {

        "print_id": "FP-NZ-003",

        "features": [
            "WHORL_PATTERN_L",
            "BIFURCATION_B",
            "RIDGE_DOT_M",
            "ISLAND_N",
            "ARCH_PATTERN_O",
            "RIDGE_ENDING_P"
        ]
    }
}


FINGERPRINT_MATCH_THRESHOLD = 4


# ==================================================
# INVESTIGATION LOCATIONS
# ==================================================

LOCATIONS = {

    "computer_lab": {
        "name": "COMPUTER LAB",
        "description": "The room where the laptop disappeared.",
        "available_evidence": ["evidence_3"]
    },

    "main_corridor": {
        "name": "MAIN CORRIDOR",
        "description": "A corridor monitored by security cameras.",
        "available_evidence": ["evidence_1"]
    },

    "security_room": {
        "name": "SECURITY ROOM",
        "description": "The room containing access records and surveillance equipment.",
        "available_evidence": ["evidence_2"]
    }
}


# ==================================================
# CASE SOLUTION
# ==================================================

TRUE_CULPRIT = "suspect_2"

SOLUTION_EXPLANATION = """
Manhal is responsible for stealing the laptop.

The investigation can establish his involvement through
the access card record, CCTV timeline, and fingerprint
comparison. The player must gather and analyze the
evidence before making an accusation.
"""


# ==================================================
# CASE SETTINGS
# ==================================================

CASE_DURATION = 15 * 60

TOTAL_SUSPECTS = len(SUSPECTS)
TOTAL_EVIDENCE = len(EVIDENCE)
TOTAL_LOCATIONS = len(LOCATIONS)


# ==================================================
# CASE PROGRESS
# ==================================================

CASE_STATUS = {

    "started": False,
    "completed": False,

    "collected_evidence": [],
    "questioned_suspects": [],

    "investigation_score": 0,

    "fingerprint_analyzed": False,
    "fingerprint_results": {},

    "access_logs_analyzed": False,
    "access_log_results": {},

    "cctv_analyzed": False,
    "cctv_results": {},

    "evidence_correlation_complete": False,
    "correlation_results": {}
}
