
import pygame
import traceback

from cases import case_manager

pygame.font.init()

# ==================================================
# COLORS
# ==================================================

MIDNIGHT = (15, 20, 34)
NAVY = (23, 28, 46)
PANEL = (31, 38, 57)

BURGUNDY = (105, 48, 65)
BURGUNDY_HOVER = (139, 62, 78)

GOLD = (197, 164, 109)
GOLD_DARK = (125, 99, 65)

IVORY = (226, 217, 199)
MUTED = (151, 153, 165)
GREEN = (104, 171, 125)
RED = (190, 95, 95)


# ==================================================
# FONTS
# ==================================================

title_font = pygame.font.SysFont("georgia", 34, bold=True)
heading_font = pygame.font.SysFont("arial", 20, bold=True)
body_font = pygame.font.SysFont("arial", 16)
small_font = pygame.font.SysFont("arial", 13)
button_font = pygame.font.SysFont("arial", 16, bold=True)


# ==================================================
# ACTIVE CASE
# ==================================================

def get_case():
    return case_manager.get_active_case()


# ==================================================
# SUSPECT MATCH NORMALIZATION
# ==================================================

def normalize_suspect_matches(matches):

    case = get_case()
    suspects = case.SUSPECTS

    normalized = []

    def add_match(value):

        if value is None:
            return

        # Direct suspect ID or suspect name
        if isinstance(value, str):

            value = value.strip()

            if value in suspects:
                if value not in normalized:
                    normalized.append(value)
                return

            for suspect_id, suspect in suspects.items():

                if value.lower() == suspect["name"].lower():

                    if suspect_id not in normalized:
                        normalized.append(suspect_id)

                    return

            return

        # Dictionary returned by an analysis screen
        if isinstance(value, dict):

            possible_ids = [
                value.get("suspect_id"),
                value.get("id"),
                value.get("suspect"),
                value.get("matched_suspect")
            ]

            for possible_id in possible_ids:

                if isinstance(possible_id, str) and possible_id in suspects:

                    if possible_id not in normalized:
                        normalized.append(possible_id)

                    return

            possible_names = [
                value.get("name"),
                value.get("suspect_name"),
                value.get("matched_name")
            ]

            for possible_name in possible_names:

                if isinstance(possible_name, str):

                    for suspect_id, suspect in suspects.items():

                        if possible_name.lower() == suspect["name"].lower():

                            if suspect_id not in normalized:
                                normalized.append(suspect_id)

                            return

            # Match by access card
            possible_cards = [
                value.get("access_card"),
                value.get("card_id"),
                value.get("card"),
                value.get("matched_card")
            ]

            for card in possible_cards:

                if card is None:
                    continue

                for suspect_id, suspect in suspects.items():

                    if suspect.get("access_card") == card:

                        if suspect_id not in normalized:
                            normalized.append(suspect_id)

                        return

    if isinstance(matches, dict):

        if any(
            key in matches
            for key in (
                "suspect_id",
                "id",
                "suspect",
                "name",
                "suspect_name"
            )
        ):
            add_match(matches)

        else:

            for key, value in matches.items():

                if isinstance(key, str) and key in suspects:
                    add_match(key)
                else:
                    add_match(value)

    elif isinstance(matches, (list, tuple, set)):

        for item in matches:
            add_match(item)

    return normalized


# ==================================================
# EVIDENCE CORRELATION ENGINE
# ==================================================

def correlate_evidence():

    case = get_case()
    status = case.CASE_STATUS

    # Check all required analyses

    required_analyses = {
        "fingerprints": status.get("fingerprint_analyzed", False),
        "access_logs": status.get("access_logs_analyzed", False),
        "cctv": status.get("cctv_analyzed", False)
    }

    missing_analyses = [
        name
        for name, completed in required_analyses.items()
        if not completed
    ]

    if missing_analyses:

        return {
            "complete": False,
            "missing_analyses": missing_analyses,
            "message": "ALL THREE FORENSIC ANALYSES MUST BE COMPLETED."
        }

    # Retrieve reports

    fingerprint_results = status.get("fingerprint_results", {})
    access_results = status.get("access_log_results", {})
    cctv_results = status.get("cctv_results", {})

    if not isinstance(fingerprint_results, dict):
        raise ValueError("Fingerprint results are invalid.")

    if not isinstance(access_results, dict):
        raise ValueError("Access log results are invalid.")

    if not isinstance(cctv_results, dict):
        raise ValueError("CCTV results are invalid.")

    # --------------------------------------------------
    # FINGERPRINT MATCHES
    # --------------------------------------------------

    fingerprint_matches = []

    for suspect_id, result in fingerprint_results.items():

        if (
            suspect_id in case.SUSPECTS
            and isinstance(result, dict)
            and result.get("is_match", False)
        ):
            fingerprint_matches.append(suspect_id)

    # --------------------------------------------------
    # ACCESS LOG MATCHES
    # --------------------------------------------------

    raw_access_matches = access_results.get(
        "matched_suspects", []
    )

    access_matches = normalize_suspect_matches(
        raw_access_matches
    )

    # --------------------------------------------------
    # CCTV ANALYSIS
    # --------------------------------------------------

    suspicious_departure = cctv_results.get(
        "suspicious_departure",
        cctv_results.get("departure_detected", False)
    )

    identity_confirmed = cctv_results.get(
        "identity_confirmed", False
    )

    # --------------------------------------------------
    # CROSS-REFERENCE EVIDENCE
    # --------------------------------------------------

    common_suspects = sorted(
        set(fingerprint_matches).intersection(access_matches)
    )

    # --------------------------------------------------
    # INDIVIDUAL SUSPECT FINDINGS
    # --------------------------------------------------

    suspect_findings = {}

    for suspect_id, suspect in case.SUSPECTS.items():

        fingerprint_match = suspect_id in fingerprint_matches
        access_match = suspect_id in access_matches

        suspect_findings[suspect_id] = {

            "name": suspect.get("name", "UNKNOWN"),

            "role": suspect.get("role", "UNKNOWN"),

            "fingerprint_match": fingerprint_match,

            "access_card_match": access_match,

            "evidence_count": (
                int(fingerprint_match)
                + int(access_match)
            )
        }

    # --------------------------------------------------
    # FINAL CONCLUSION
    # --------------------------------------------------

    identified_suspect = None

    if len(common_suspects) == 1 and suspicious_departure:

        identified_suspect = common_suspects[0]

        suspect_name = case.SUSPECTS[
            identified_suspect
        ]["name"]

        conclusion = (
            f"{suspect_name} is linked to both the recovered "
            "fingerprint and the access-card record. CCTV "
            "confirms suspicious activity, although it does "
            "not independently establish the person's identity."
        )

    elif len(common_suspects) > 1:

        conclusion = (
            "Multiple suspects match the fingerprint and access "
            "records. Additional investigation is required."
        )

    elif len(common_suspects) == 1:

        conclusion = (
            "One suspect matches the fingerprint and access "
            "records, but CCTV has not confirmed suspicious "
            "activity. Further investigation is required."
        )

    else:

        conclusion = (
            "The available evidence does not establish one common "
            "suspect. Further investigation is required."
        )

    # --------------------------------------------------
    # FINAL REPORT
    # --------------------------------------------------

    results = {

        "complete": True,

        "fingerprint_matches": fingerprint_matches,

        "access_matches": access_matches,

        "common_suspects": common_suspects,

        "suspicious_departure": suspicious_departure,

        "identity_confirmed_by_cctv": identity_confirmed,

        "suspect_findings": suspect_findings,

        "identified_suspect": identified_suspect,

        "conclusion": conclusion
    }

    status["evidence_correlation_complete"] = True
    status["correlation_results"] = results

    return results


# ==================================================
# SCREEN STATE
# ==================================================

def create_correlation_state():

    case = get_case()

    return {
        "analyzed": False,
        "results": None,
        "case_id": case.CASE_ID,
        "message": "READY TO CORRELATE ALL THREE FORENSIC REPORTS."
    }


# ==================================================
# DRAWING HELPERS
# ==================================================

def draw_text(surface, text, font, color, x, y):

    rendered = font.render(str(text), True, color)
    surface.blit(rendered, (x, y))


def draw_panel(surface, rect, color=PANEL):

    pygame.draw.rect(
        surface, color, rect, border_radius=8
    )

    pygame.draw.rect(
        surface, GOLD_DARK, rect, 1, border_radius=8
    )


def draw_button(surface, rect, text, mouse_pos):

    color = (
        BURGUNDY_HOVER
        if rect.collidepoint(mouse_pos)
        else BURGUNDY
    )

    pygame.draw.rect(
        surface, color, rect, border_radius=6
    )

    pygame.draw.rect(
        surface, GOLD, rect, 1, border_radius=6
    )

    rendered = button_font.render(text, True, IVORY)

    surface.blit(
        rendered,
        rendered.get_rect(center=rect.center)
    )


def draw_wrapped_text(
    surface, text, font, color, x, y, max_width, line_gap=5
):

    words = str(text).split()
    line = ""

    for word in words:

        test_line = line + word + " "

        if font.size(test_line)[0] <= max_width:
            line = test_line

        else:

            if line:
                draw_text(
                    surface, line.strip(), font, color, x, y
                )

                y += font.get_linesize() + line_gap

            line = word + " "

    if line:
        draw_text(
            surface, line.strip(), font, color, x, y
        )


# ==================================================
# SCREEN HEADER
# ==================================================

def draw_header(surface):

    case = get_case()

    draw_text(
        surface,
        "EVIDENCE CORRELATION",
        title_font,
        GOLD,
        35,
        35
    )

    draw_text(
        surface,
        case.CASE_ID + " | " + case.CASE_NAME,
        small_font,
        MUTED,
        38,
        83
    )

    pygame.draw.line(
        surface,
        GOLD_DARK,
        (35, 115),
        (1065, 115),
        1
    )


# ==================================================
# ANALYSIS STATUS
# ==================================================

def draw_analysis_status(surface):

    case = get_case()
    status = case.CASE_STATUS

    analyses = [

        (
            "FINGERPRINT ANALYSIS",
            status.get("fingerprint_analyzed", False)
        ),

        (
            "ACCESS LOG ANALYSIS",
            status.get("access_logs_analyzed", False)
        ),

        (
            "CCTV ANALYSIS",
            status.get("cctv_analyzed", False)
        )
    ]

    y = 145

    for name, completed in analyses:

        draw_panel(
            surface,
            (45, y, 1010, 48),
            NAVY
        )

        status_text = "COMPLETED" if completed else "PENDING"
        status_color = GREEN if completed else RED

        draw_text(
            surface,
            name,
            body_font,
            IVORY,
            65,
            y + 14
        )

        draw_text(
            surface,
            status_text,
            body_font,
            status_color,
            850,
            y + 14
        )

        y += 57


# ==================================================
# CORRELATION RESULTS
# ==================================================

def draw_results(surface, results):

    case = get_case()

    draw_panel(
        surface,
        (45, 325, 1010, 270),
        NAVY
    )

    draw_text(
        surface,
        "CORRELATION REPORT",
        heading_font,
        GOLD,
        70,
        343
    )

    if not results.get("complete", False):

        draw_wrapped_text(
            surface,
            results.get("message", "Analysis incomplete."),
            body_font,
            RED,
            70,
            390,
            900
        )

        return

    findings = results.get("suspect_findings", {})

    # Compact rows allow up to five suspects.

    y = 378

    for suspect_id, finding in findings.items():

        fingerprint = (
            "MATCH" if finding["fingerprint_match"]
            else "NO MATCH"
        )

        access = (
            "MATCH" if finding["access_card_match"]
            else "NO MATCH"
        )

        line = (
            f'{finding["name"]}: '
            f'Fingerprint: {fingerprint} | '
            f'Access Card: {access}'
        )

        draw_text(
            surface,
            line,
            small_font,
            IVORY,
            70,
            y
        )

        y += 22

    identified = results.get("identified_suspect")

    if identified:

        suspect_name = case.SUSPECTS[
            identified
        ]["name"]

        draw_text(
            surface,
            "COMMON MATCH: " + suspect_name.upper(),
            body_font,
            GREEN,
            70,
            493
        )

    else:

        draw_text(
            surface,
            "NO UNIQUE COMMON MATCH",
            body_font,
            RED,
            70,
            493
        )

    draw_text(
        surface,
        "INVESTIGATOR'S CONCLUSION",
        small_font,
        GOLD,
        70,
        520
    )

    draw_wrapped_text(
        surface,
        results.get("conclusion", ""),
        small_font,
        IVORY,
        70,
        542,
        940,
        2
    )


# ==================================================
# MAIN DRAW FUNCTION
# ==================================================

def draw_evidence_correlation(surface, mouse_pos, state):

    surface.fill(MIDNIGHT)

    pygame.draw.rect(
        surface,
        GOLD_DARK,
        (15, 15, 1070, 670),
        1,
        border_radius=8
    )

    draw_header(surface)
    draw_analysis_status(surface)

    if state.get("analyzed") and state.get("results"):

        draw_results(surface, state["results"])

    else:

        draw_panel(
            surface,
            (45, 325, 1010, 230),
            NAVY
        )

        draw_text(
            surface,
            "READY TO CORRELATE EVIDENCE",
            heading_font,
            IVORY,
            70,
            370
        )

        draw_wrapped_text(
            surface,
            "The engine will compare fingerprint matches, "
            "access-card records and CCTV timeline evidence.",
            body_font,
            MUTED,
            70,
            420,
            900
        )

        draw_wrapped_text(
            surface,
            state.get("message", ""),
            small_font,
            GOLD,
            70,
            485,
            900
        )

    # BUTTONS

    draw_button(
        surface,
        pygame.Rect(340, 615, 200, 42),
        "CORRELATE EVIDENCE",
        mouse_pos
    )

    draw_button(
        surface,
        pygame.Rect(560, 615, 200, 42),
        "BACK",
        mouse_pos
    )


# ==================================================
# CLICK HANDLER
# ==================================================

def handle_correlation_click(position, state):

    x, y = position

    analyze_button = pygame.Rect(340, 615, 200, 42)
    back_button = pygame.Rect(560, 615, 200, 42)

    if analyze_button.collidepoint(x, y):

        print("\n===== EVIDENCE CORRELATION =====")

        try:

            results = correlate_evidence()

            state["results"] = results

            if results.get("complete", False):

                state["analyzed"] = True

                state["message"] = (
                    "EVIDENCE CORRELATION COMPLETED."
                )

                print("CORRELATION COMPLETED")

                print(
                    "IDENTIFIED SUSPECT:",
                    results.get("identified_suspect")
                )

                print(
                    "CONCLUSION:",
                    results.get("conclusion")
                )

                print(
                    "COMMON SUSPECTS:",
                    results.get("common_suspects")
                )

            else:

                state["analyzed"] = False

                missing = ", ".join(
                    results.get("missing_analyses", [])
                )

                state["message"] = (
                    "PENDING ANALYSES: " + missing
                )

                print("MISSING ANALYSES:", missing)

        except Exception as error:

            state["analyzed"] = False
            state["results"] = None

            state["message"] = "ERROR: " + str(error)

            print("CORRELATION ERROR:", error)
            traceback.print_exc()

        print("===============================\n")

        return None

    if back_button.collidepoint(x, y):
        return "BACK"

    return None
