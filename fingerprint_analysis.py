
import pygame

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

GREEN = (104, 151, 116)
RED = (170, 85, 85)


# ==================================================
# FONTS
# ==================================================

heading_font = pygame.font.SysFont("georgia", 30, bold=True)
title_font = pygame.font.SysFont("georgia", 23, bold=True)
body_font = pygame.font.SysFont("arial", 17)
small_font = pygame.font.SysFont("arial", 14)
button_font = pygame.font.SysFont("arial", 15, bold=True)


# ==================================================
# ACTIVE CASE
# ==================================================

def get_case():
    return case_manager.get_active_case()


# ==================================================
# FINGERPRINT ANALYSIS
# ==================================================

def compare_fingerprints():

    case = get_case()

    recovered = set(
        case.RECOVERED_FINGERPRINT["features"]
    )

    threshold = getattr(
        case,
        "FINGERPRINT_MATCH_THRESHOLD",
        4
    )

    results = {}

    for suspect_id, fingerprint in case.SUSPECT_FINGERPRINTS.items():

        reference = set(fingerprint["features"])

        matching_features = recovered.intersection(reference)

        match_count = len(matching_features)

        is_match = match_count >= threshold

        results[suspect_id] = {
            "matching_features": sorted(matching_features),
            "match_count": match_count,
            "total_features": len(recovered),
            "is_match": is_match
        }

    return results


# ==================================================
# STATE
# ==================================================

def create_fingerprint_state():

    return {
        "results": None,
        "analyzed": False,
        "message": "RUN FINGERPRINT COMPARISON TO BEGIN ANALYSIS.",
        "case_id": case_manager.get_active_case_id()
    }


# ==================================================
# DRAW HELPERS
# ==================================================

def draw_text(surface, text, font, color, x, y):

    rendered = font.render(str(text), True, color)

    surface.blit(rendered, (x, y))


def draw_panel(surface, rect, color=PANEL):

    pygame.draw.rect(
        surface,
        color,
        rect,
        border_radius=8
    )

    pygame.draw.rect(
        surface,
        GOLD_DARK,
        rect,
        1,
        border_radius=8
    )


def draw_button(surface, rect, text, mouse_pos):

    hovered = rect.collidepoint(mouse_pos)

    color = BURGUNDY_HOVER if hovered else BURGUNDY

    pygame.draw.rect(
        surface,
        color,
        rect,
        border_radius=5
    )

    pygame.draw.rect(
        surface,
        GOLD,
        rect,
        1,
        border_radius=5
    )

    rendered = button_font.render(text, True, IVORY)

    text_rect = rendered.get_rect(center=rect.center)

    surface.blit(rendered, text_rect)


# ==================================================
# FINGERPRINT VISUAL
# ==================================================

def draw_fingerprint_visual(surface, center_x, center_y):

    for radius in range(18, 85, 9):

        pygame.draw.arc(
            surface,
            GOLD,
            (
                center_x - radius,
                center_y - radius,
                radius * 2,
                radius * 2
            ),
            0.25,
            2.85,
            2
        )

    pygame.draw.circle(
        surface,
        IVORY,
        (center_x, center_y),
        4
    )


# ==================================================
# HEADER
# ==================================================

def draw_header(surface):

    case = get_case()

    draw_text(
        surface,
        "MIDNIGHT FILES",
        title_font,
        GOLD,
        35,
        25
    )

    draw_text(
        surface,
        f"{case.CASE_ID} | FORENSIC LABORATORY",
        small_font,
        IVORY,
        35,
        65
    )

    pygame.draw.line(
        surface,
        GOLD_DARK,
        (35, 95),
        (1065, 95),
        1
    )


# ==================================================
# RECOVERED FINGERPRINT PANEL
# ==================================================

def draw_recovered_fingerprint(surface):

    case = get_case()

    draw_panel(
        surface,
        (35, 120, 300, 245)
    )

    draw_text(
        surface,
        "RECOVERED PRINT",
        title_font,
        GOLD,
        55,
        140
    )

    draw_fingerprint_visual(
        surface,
        185,
        255
    )

    print_id = case.RECOVERED_FINGERPRINT["print_id"]

    draw_text(
        surface,
        print_id,
        small_font,
        IVORY,
        55,
        325
    )

    source = "FORENSIC EVIDENCE"

    for evidence in case.EVIDENCE.values():

        if "fingerprint" in evidence["name"].lower():
            source = evidence.get("location", source)
            break

    draw_text(
        surface,
        "SOURCE: " + str(source),
        small_font,
        MUTED,
        55,
        345
    )


# ==================================================
# COMPARISON INTRODUCTION
# ==================================================

def draw_comparison_intro(surface):

    case = get_case()

    draw_panel(
        surface,
        (360, 120, 705, 245)
    )

    draw_text(
        surface,
        "FINGERPRINT COMPARISON",
        heading_font,
        GOLD,
        385,
        145
    )

    total_features = len(
        case.RECOVERED_FINGERPRINT["features"]
    )

    threshold = getattr(
        case,
        "FINGERPRINT_MATCH_THRESHOLD",
        4
    )

    draw_text(
        surface,
        "Recovered fingerprint features:",
        body_font,
        IVORY,
        385,
        195
    )

    draw_text(
        surface,
        f"{total_features} IDENTIFIABLE FEATURES",
        title_font,
        GOLD,
        385,
        225
    )

    draw_text(
        surface,
        f"MATCH THRESHOLD: {threshold} FEATURES",
        small_font,
        MUTED,
        385,
        270
    )

    draw_text(
        surface,
        f"REFERENCE DATABASE: {len(case.SUSPECTS)} SUSPECTS",
        small_font,
        MUTED,
        385,
        295
    )


# ==================================================
# COMPARISON TABLE
# ==================================================

def draw_comparison_table(surface, state):

    case = get_case()

    draw_panel(
        surface,
        (35, 390, 1030, 220)
    )

    draw_text(
        surface,
        "SUSPECT COMPARISON RESULTS",
        title_font,
        GOLD,
        55,
        405
    )

    draw_text(
        surface,
        "SUSPECT",
        small_font,
        MUTED,
        65,
        455
    )

    draw_text(
        surface,
        "MATCHES",
        small_font,
        MUTED,
        370,
        455
    )

    draw_text(
        surface,
        "COMPARISON",
        small_font,
        MUTED,
        545,
        455
    )

    draw_text(
        surface,
        "RESULT",
        small_font,
        MUTED,
        845,
        455
    )

    suspect_ids = list(case.SUSPECTS.keys())

    row_height = min(
        34,
        135 // max(len(suspect_ids), 1)
    )

    for i, suspect_id in enumerate(suspect_ids):

        y = 480 + i * row_height

        name = case.SUSPECTS[suspect_id]["name"]

        if len(name) > 23:
            name = name[:21] + "..."

        draw_text(
            surface,
            name,
            small_font,
            IVORY,
            65,
            y
        )

        if not state["analyzed"]:

            draw_text(
                surface,
                "--",
                small_font,
                MUTED,
                370,
                y
            )

            draw_text(
                surface,
                "NOT ANALYZED",
                small_font,
                MUTED,
                545,
                y
            )

            draw_text(
                surface,
                "PENDING",
                small_font,
                MUTED,
                845,
                y
            )

        else:

            result = state["results"].get(suspect_id)

            if result is None:
                continue

            count = result["match_count"]
            total = result["total_features"]

            draw_text(
                surface,
                f"{count}/{total}",
                small_font,
                GOLD,
                370,
                y
            )

            draw_text(
                surface,
                f"{count} FEATURES MATCHED",
                small_font,
                IVORY,
                545,
                y
            )

            if result["is_match"]:

                draw_text(
                    surface,
                    "STRONG MATCH",
                    small_font,
                    GREEN,
                    845,
                    y
                )

            else:

                draw_text(
                    surface,
                    "NO STRONG MATCH",
                    small_font,
                    RED,
                    845,
                    y
                )


# ==================================================
# ANALYSIS REPORT
# ==================================================

def draw_analysis_report(surface, state):

    case = get_case()

    draw_panel(
        surface,
        (35, 625, 1030, 55)
    )

    if not state["analyzed"]:

        message = "AWAITING FINGERPRINT ANALYSIS."
        color = MUTED

    else:

        matches = [
            suspect_id
            for suspect_id, result in state["results"].items()
            if result["is_match"]
        ]

        if len(matches) == 1:

            suspect_name = case.SUSPECTS[
                matches[0]
            ]["name"]

            message = (
                "STRONG FINGERPRINT MATCH: "
                + suspect_name
                + ". FURTHER EVIDENCE IS REQUIRED."
            )

            color = GREEN

        elif len(matches) > 1:

            message = (
                "MULTIPLE MATCHES FOUND. "
                "MORE INVESTIGATION IS REQUIRED."
            )

            color = GOLD

        else:

            message = (
                "NO STRONG MATCH FOUND. "
                "FURTHER INVESTIGATION IS REQUIRED."
            )

            color = RED

    draw_text(
        surface,
        message,
        small_font,
        color,
        55,
        645
    )


# ==================================================
# MAIN SCREEN
# ==================================================

def draw_fingerprint_analysis(surface, mouse_pos, state):

    surface.fill(MIDNIGHT)

    draw_header(surface)

    draw_recovered_fingerprint(surface)

    draw_comparison_intro(surface)

    draw_comparison_table(surface, state)

    draw_analysis_report(surface, state)

    draw_button(
        surface,
        pygame.Rect(650, 310, 185, 38),
        "RUN COMPARISON",
        mouse_pos
    )

    draw_button(
        surface,
        pygame.Rect(855, 310, 185, 38),
        "BACK",
        mouse_pos
    )


# ==================================================
# CLICK HANDLING
# ==================================================

def handle_fingerprint_click(position, state):

    case = get_case()

    x, y = position

    # RUN COMPARISON

    if pygame.Rect(650, 310, 185, 38).collidepoint(x, y):

        state["results"] = compare_fingerprints()

        state["analyzed"] = True

        state["message"] = (
            "FINGERPRINT COMPARISON COMPLETED."
        )

        case.CASE_STATUS["fingerprint_analyzed"] = True

        case.CASE_STATUS["fingerprint_results"] = (
            state["results"]
        )

        return None

    # BACK BUTTON

    if pygame.Rect(855, 310, 185, 38).collidepoint(x, y):

        return "BACK"

    return None
