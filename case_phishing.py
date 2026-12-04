
# ==================================================
# CASE 02 — THE PHISHING TRAP
# ==================================================

CASE_ID = "CASE_02"
CASE_NAME = "THE PHISHING TRAP"
DIFFICULTY = "MEDIUM"

LOCATION = "NUTECH UNIVERSITY - COMPUTER LAB"

INTRODUCTION = """
A suspicious email disguised as an official university
announcement has compromised a student's university account.

Confidential academic files have been accessed without
permission. Three people may have been involved.

Investigate the email trail, examine system access records,
collect forensic evidence, and identify the attacker.
"""

OBJECTIVE = "Identify who created and distributed the phishing email."


# ==================================================
# SUSPECT DATABASE
# ==================================================

SUSPECTS = {

    "suspect_1": {
        "name": "HAMZA",
        "role": "NETWORK ADMINISTRATOR",
        "description": (
            "Maintains university network systems and monitors "
            "suspicious network activity."
        ),
        "alibi": (
            "Claims he was monitoring network traffic "
            "in the server room."
        ),
        "motive": (
            "Had technical knowledge and access to university systems."
        ),
        "statement": (
            "I noticed unusual network traffic, but I did not "
            "send any phishing emails."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "HM-101"
    },

    "suspect_2": {
        "name": "MANHAL",
        "role": "SOFTWARE ENGINEERING STUDENT",
        "description": (
            "A technically skilled student familiar with email "
            "systems and basic cybersecurity."
        ),
        "alibi": (
            "Claims she was studying in the computer laboratory."
        ),
        "motive": (
            "Wanted unauthorized access to confidential academic files."
        ),
        "statement": (
            "I only received the email. I had nothing to do with sending it."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "MH-202"
    },

    "suspect_3": {
        "name": "NAZIA",
        "role": "IT SUPPORT ASSISTANT",
        "description": (
            "Helps students with university accounts, email issues, "
            "and technical support. She has access to account "
            "recovery procedures and internal systems."
        ),
        "alibi": (
            "Claims she was assisting students at the IT help desk."
        ),
        "motive": (
            "Wanted to obtain confidential academic records and "
            "use compromised accounts for unauthorized access."
        ),
        "statement": (
            "I never accessed the compromised account or sent "
            "any suspicious messages."
        ),
        "status": "UNDER INVESTIGATION",
        "access_card": "NZ-303"
    }
}


# ==================================================
# EVIDENCE DATABASE
# ==================================================

EVIDENCE = {

    "evidence_1": {
        "name": "SUSPICIOUS EMAIL TRAIL",
        "location": "MAIN CORRIDOR",
        "description": (
            "An email disguised as an official university notice "
            "contained a suspicious attachment. Its sender details "
            "appear inconsistent with the official university domain."
        ),
        "importance": "HIGH",
        "collected": False
    },

    "evidence_2": {
        "name": "SYSTEM ACCESS LOGS",
        "location": "SECURITY ROOM",
        "description": (
            "System records show that an IT support access card "
            "was used during the period when the compromised "
            "account was accessed."
        ),
        "importance": "HIGH",
        "collected": False
    },

    "evidence_3": {
        "name": "FINGERPRINT REPORT",
        "location": "COMPUTER LAB",
        "description": (
            "A partial fingerprint was recovered from the workstation "
            "used during the suspicious account activity."
        ),
        "importance": "HIGH",
        "collected": False
    }
}


# ==================================================
# PHISHING EMAIL RECORD
# ==================================================

PHISHING_EMAIL = {

    "sender_name": "NUTECH UNIVERSITY ADMINISTRATION",

    "sender_email": "nutech.notice@gmail.com",

    "official_domain": "nutech.edu.pk",

    "subject": "URGENT: Verify Your University Account",

    "attachment": "Account_Verification.exe",

    "email_time": "10:15 AM",

    "recipient": "student@nutech.edu.pk",

    "suspicious": True,

    "analysis_conclusion": (
        "The sender used an unofficial email address while "
        "impersonating university administration. The executable "
        "attachment is suspicious and indicates a phishing attempt."
    )
}


# ==================================================
# EMAIL SERVER RECORD
# ==================================================

EMAIL_SERVER_RECORD = {

    "time": "10:28 AM",

    "card_id": "NZ-303",

    "access_point": "UNIVERSITY EMAIL SERVER",

    "event": "SUSPICIOUS ACCOUNT ACCESS",

    "account": "student@nutech.edu.pk"
}


# ==================================================
# CCTV RECORD
# ==================================================

CCTV_RECORD = {

    "camera_id": "CAM-04",

    "location": "MAIN CORRIDOR",

    "events": [

        {
            "time": "10:05 AM",
            "observation": (
                "A student enters the computer laboratory."
            ),
            "person_identified": False,
            "suspicious": False
        },

        {
            "time": "10:20 AM",
            "observation": (
                "A person accesses a workstation near the laboratory entrance."
            ),
            "person_identified": False,
            "suspicious": True
        },

        {
            "time": "10:35 AM",
            "observation": (
                "A person carrying a laptop bag leaves the laboratory."
            ),
            "person_identified": False,
            "suspicious": True
        }

    ],

    "face_recognition": False,

    "analysis_conclusion": (
        "Suspicious workstation activity and a departure were "
        "recorded during the phishing incident. The camera "
        "does not independently confirm the person's identity."
    )
}


# ==================================================
# ACCESS LOG RECORD
# ==================================================

ACCESS_LOG_RECORD = {

    "time": "10:28 AM",

    "card_id": "NZ-303",

    "access_point": "UNIVERSITY EMAIL SERVER",

    "event": "SUSPICIOUS ACCOUNT ACCESS"
}


# ==================================================
# RECOVERED FINGERPRINT
# ==================================================

RECOVERED_FINGERPRINT = {

    "print_id": "FP-REC-002",

    "features": [
        "RIDGE_ENDING_A",
        "BIFURCATION_B",
        "RIDGE_DOT_C",
        "ISLAND_D",
        "BIFURCATION_E",
        "RIDGE_ENDING_F"
    ]
}


# ==================================================
# SUSPECT FINGERPRINT DATABASE
# ==================================================

SUSPECT_FINGERPRINTS = {

    # HAMZA — NO MATCH

    "suspect_1": {
        "print_id": "FP-HM-001",
        "features": [
            "RIDGE_ENDING_A",
            "WHORL_PATTERN_G",
            "RIDGE_DOT_H",
            "ARCH_PATTERN_I",
            "ISLAND_J",
            "RIDGE_ENDING_K"
        ]
    },

    # MANHAL — NO MATCH

    "suspect_2": {
        "print_id": "FP-MH-002",
        "features": [
            "RIDGE_ENDING_A",
            "ARCH_PATTERN_L",
            "RIDGE_DOT_M",
            "ISLAND_N",
            "BIFURCATION_O",
            "RIDGE_ENDING_P"
        ]
    },

    # NAZIA — EXACT MATCH

    "suspect_3": {
        "print_id": "FP-NZ-003",
        "features": [
            "RIDGE_ENDING_A",
            "BIFURCATION_B",
            "RIDGE_DOT_C",
            "ISLAND_D",
            "BIFURCATION_E",
            "RIDGE_ENDING_F"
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
        "description": (
            "The workstation where the suspicious activity began."
        ),
        "available_evidence": ["evidence_3"]
    },

    "main_corridor": {
        "name": "MAIN CORRIDOR",
        "description": (
            "The corridor monitored by university security cameras."
        ),
        "available_evidence": ["evidence_1"]
    },

    "security_room": {
        "name": "SECURITY ROOM",
        "description": (
            "The room containing university access and system records."
        ),
        "available_evidence": ["evidence_2"]
    }

}


# ==================================================
# CASE SOLUTION
# ==================================================

TRUE_CULPRIT = "suspect_3"

SOLUTION_EXPLANATION = """
NAZIA, the IT Support Assistant, is responsible for the phishing attack.

The suspicious email used an unofficial sender address while
impersonating university administration. Its executable attachment
was designed to compromise a student's account.

The system access record connects access card NZ-303 to the
suspicious account activity at 10:28 AM.

Fingerprint comparison also matches the recovered print to Nazia.

CCTV footage supports the suspicious activity timeline, although
it does not independently confirm the person's identity.

Nazia claimed she was assisting students at the help desk.
However, the access record and fingerprint evidence contradict
her statement.

Together, the evidence identifies Nazia as the attacker.
"""


# ==================================================
# CASE SETTINGS
# ==================================================

CASE_DURATION = 20 * 60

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
