
# ==================================================
# CASE 03 — BLACKWOOD MANSION
# ==================================================

CASE_ID = "CASE_03"
CASE_NAME = "BLACKWOOD MANSION"
DIFFICULTY = "HARD"
LOCATION = "BLACKWOOD MANSION"

INTRODUCTION = """
A woman has been found murdered inside Blackwood Mansion.
Five people were present in the mansion that night.
Their statements conflict, and someone is hiding the truth.

Investigate every room, collect evidence, question all
five suspects, and identify the murderer before time runs out.
"""

OBJECTIVE = "Identify the person responsible for the murder."


# ==================================================
# SUSPECT DATABASE
# ==================================================

SUSPECTS = {

    "suspect_1": {
        "name": "SHEHLA",
        "role": "HEAD OF SECURITY",
        "description": (
            "The mansion's head security guard. "
            "She manages surveillance cameras and electronic "
            "access cards throughout the property."
        ),
        "alibi": (
            "Claims she was monitoring the main security room "
            "during the estimated time of death."
        ),
        "motive": (
            "The victim had discovered that Shehla was secretly "
            "involved in stealing valuable items from the mansion."
        ),
        "statement": (
            "I was monitoring the security cameras. "
            "I never entered the library that night."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "SH-101"
    },

    "suspect_2": {
        "name": "ELENA BLACKWOOD",
        "role": "DAUGHTER",
        "description": (
            "The victim's daughter and potential heir "
            "to the family estate."
        ),
        "alibi": "Claims she was in her bedroom.",
        "motive": "A serious argument about the inheritance.",
        "statement": (
            "I heard an argument, but I did not enter the library."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "EB-202"
    },

    "suspect_3": {
        "name": "JAMES CARTER",
        "role": "BUTLER",
        "description": (
            "A long-serving employee with access to almost "
            "every room in the mansion."
        ),
        "alibi": "Claims he was preparing dinner in the kitchen.",
        "motive": (
            "The victim recently discovered missing household funds."
        ),
        "statement": (
            "I was working in the kitchen throughout the evening."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "JC-303"
    },

    "suspect_4": {
        "name": "DR. ADRIAN COLE",
        "role": "FAMILY DOCTOR",
        "description": (
            "The family's private physician, who had visited "
            "the victim several times before her death."
        ),
        "alibi": "Claims he left the mansion before the incident.",
        "motive": (
            "The victim possessed information that could "
            "damage his professional career."
        ),
        "statement": (
            "I completed my visit and left. "
            "I know nothing about the murder."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "AC-404"
    },

    "suspect_5": {
        "name": "SOPHIA REED",
        "role": "FAMILY FRIEND",
        "description": (
            "A close family friend who was visiting the victim "
            "on the night of the murder."
        ),
        "alibi": "Claims she was in the garden.",
        "motive": "A hidden financial dispute with the victim.",
        "statement": (
            "I was outside and did not see anything."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "SR-505"
    }
}


# ==================================================
# EVIDENCE DATABASE
# ==================================================

EVIDENCE = {

    "evidence_1": {
        "name": "LIBRARY CCTV FOOTAGE",
        "location": "LIBRARY ENTRANCE",
        "description": (
            "Footage shows an unidentified person entering "
            "the library shortly before the estimated time "
            "of death and leaving shortly afterward."
        ),
        "importance": "HIGH",
        "collected": False
    },

    "evidence_2": {
        "name": "ELECTRONIC ACCESS LOG",
        "location": "LIBRARY ENTRANCE",
        "description": (
            "The electronic access system records a security "
            "card being used near the estimated time of death."
        ),
        "importance": "HIGH",
        "collected": False
    },

    "evidence_3": {
        "name": "FINGERPRINT REPORT",
        "location": "LIBRARY DESK",
        "description": (
            "A partial fingerprint was recovered from a glass "
            "beside the victim."
        ),
        "importance": "HIGH",
        "collected": False
    }
}


# ==================================================
# CCTV RECORD
# ==================================================

CCTV_RECORD = {

    "camera_id": "CAM-03",
    "location": "LIBRARY ENTRANCE",

    "events": [

        {
            "time": "9:05 PM",
            "observation": "Victor walks past the library.",
            "person_identified": True,
            "suspicious": False
        },

        {
            "time": "9:18 PM",
            "observation": (
                "An unidentified person enters the library."
            ),
            "person_identified": False,
            "suspicious": True
        },

        {
            "time": "9:32 PM",
            "observation": (
                "An unidentified person leaves the library."
            ),
            "person_identified": False,
            "suspicious": True
        }
    ],

    "face_recognition": False,

    "analysis_conclusion": (
        "An unidentified person entered and left the library "
        "during the estimated murder window. Facial identification "
        "was unsuccessful."
    )
}


# ==================================================
# ACCESS LOG RECORD
# ==================================================

ACCESS_LOG_RECORD = {

    "time": "9:18 PM",
    "card_id": "SH-101",
    "access_point": "LIBRARY ENTRANCE",
    "event": "ENTRY"
}


# ==================================================
# FINGERPRINT DATABASE
# ==================================================

RECOVERED_FINGERPRINT = {

    "print_id": "FP-BW-001",

    "features": [
        "RIDGE_ENDING_A",
        "BIFURCATION_B",
        "RIDGE_DOT_C",
        "ISLAND_D",
        "WHORL_PATTERN_E",
        "RIDGE_ENDING_F"
    ]
}


SUSPECT_FINGERPRINTS = {

    # SHEHLA — EXACT MATCH

    "suspect_1": {
        "print_id": "FP-SH-001",

        "features": [
            "RIDGE_ENDING_A",
            "BIFURCATION_B",
            "RIDGE_DOT_C",
            "ISLAND_D",
            "WHORL_PATTERN_E",
            "RIDGE_ENDING_F"
        ]
    },

    # ELENA — NO MATCH

    "suspect_2": {
        "print_id": "FP-EB-002",

        "features": [
            "RIDGE_ENDING_A",
            "ARCH_PATTERN_G",
            "RIDGE_DOT_H",
            "ISLAND_I",
            "BIFURCATION_J",
            "RIDGE_ENDING_K"
        ]
    },

    # JAMES — NO MATCH

    "suspect_3": {
        "print_id": "FP-JC-003",

        "features": [
            "ARCH_PATTERN_L",
            "RIDGE_DOT_M",
            "ISLAND_N",
            "BIFURCATION_O",
            "RIDGE_ENDING_P",
            "WHORL_PATTERN_Q"
        ]
    },

    # ADRIAN — NO MATCH

    "suspect_4": {
        "print_id": "FP-AC-004",

        "features": [
            "RIDGE_ENDING_A",
            "WHORL_PATTERN_R",
            "RIDGE_DOT_S",
            "ARCH_PATTERN_T",
            "ISLAND_U",
            "RIDGE_ENDING_V"
        ]
    },

    # SOPHIA — NO MATCH

    "suspect_5": {
        "print_id": "FP-SR-005",

        "features": [
            "BIFURCATION_W",
            "RIDGE_DOT_X",
            "ISLAND_Y",
            "ARCH_PATTERN_Z",
            "WHORL_PATTERN_AA",
            "RIDGE_ENDING_AB"
        ]
    }
}


FINGERPRINT_MATCH_THRESHOLD = 4


# ==================================================
# INVESTIGATION LOCATIONS
# ==================================================

LOCATIONS = {

    "library": {
        "name": "LIBRARY",
        "description": (
            "The library where the victim was discovered."
        ),
        "available_evidence": ["evidence_3"]
    },

    "main_hall": {
        "name": "MAIN HALL",
        "description": (
            "The mansion's main hallway and camera area."
        ),
        "available_evidence": ["evidence_1"]
    },

    "security_room": {
        "name": "SECURITY ROOM",
        "description": (
            "The room containing electronic access records."
        ),
        "available_evidence": ["evidence_2"]
    }
}


# ==================================================
# CASE SOLUTION
# ==================================================

TRUE_CULPRIT = "suspect_1"

SOLUTION_EXPLANATION = """
SHEHLA, the head of security, is responsible for the murder.

The fingerprint recovered from the glass matches Shehla's
fingerprint profile.

The electronic access log confirms that her security card,
SH-101, was used at the library entrance at 9:18 PM.

CCTV footage confirms that an unidentified person entered
and left the library during the murder window.

Shehla claimed she was monitoring security cameras and never
entered the library. However, the fingerprint and access
records contradict her statement.

The victim had discovered Shehla's involvement in stealing
valuable items from the mansion, giving her a motive.

Together, the fingerprint, access log, CCTV footage, and
motive identify Shehla as the murderer.
"""


# ==================================================
# CASE SETTINGS
# ==================================================

CASE_DURATION = 15 * 60

TOTAL_SUSPECTS = len(SUSPECTS)
TOTAL_EVIDENCE = len(EVIDENCE)
TOTAL_LOCATIONS = len(LOCATIONS)


# ==================================================
# CASE STATUS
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
