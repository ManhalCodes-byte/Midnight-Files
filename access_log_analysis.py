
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
button_font = pygame.font.SysFont("arial", 16, bold=True)


# ==================================================
# HELPERS
# ==================================================

def get_case():
    return case_manager.get_active_case()


def draw_text(surface, text, font, color, x, y):
    rendered = font.render(str(text), True, color)
    surface.blit(rendered, (x, y))


def draw_panel(surface, rect, color=PANEL):
    pygame.draw.rect(surface, color, rect, border_radius=8)
    pygame.draw.rect(surface, GOLD_DARK, rect, 1, border_radius=8)


def draw_button(surface, rect, text, mouse_pos):
    color = BURGUNDY_HOVER if rect.collidepoint(mouse_pos) else BURGUNDY

    pygame.draw.rect(surface, color, rect, border_radius=6)
    pygame.draw.rect(surface, GOLD, rect, 1, border_radius=6)

    rendered = button_font.render(text, True, IVORY)
    surface.blit(rendered, rendered.get_rect(center=rect.center))


# ==================================================
# ANALYSIS STATE
# ==================================================

def create_access_log_state():
    case = get_case()

    return {
        "analyzed": False,
        "results": None,
        "case_id": case.CASE_ID,
        "message": "REVIEW THE ACCESS RECORD BEFORE ANALYZING."
    }


# ==================================================
# ACCESS LOG ANALYSIS
# ==================================================

def analyze_access_logs():
    case = get_case()

    record = getattr(case, "ACCESS_LOG_RECORD", {})

    card_id = record.get("card_id")
    access_time = record.get("time", "UNKNOWN")
    access_point = record.get("access_point", "UNKNOWN")
    event = record.get("event", "UNKNOWN")

    matched_suspects = []

    if card_id:
        for suspect_id, suspect in case.SUSPECTS.items():

            if suspect.get("access_card") == card_id:
                matched_suspects.append({
                    "suspect_id": suspect_id,
                    "name": suspect.get("name", "UNKNOWN"),
                    "role": suspect.get("role", "UNKNOWN")
                })

    results = {
        "card_id": card_id or "NOT AVAILABLE",
        "access_time": access_time,
        "access_point": access_point,
        "event": event,
        "matched_suspects": matched_suspects,
        "record_found": bool(card_id)
    }

    case.CASE_STATUS["access_logs_analyzed"] = True
    case.CASE_STATUS["access_log_results"] = results

    return results


# ==================================================
# MAIN SCREEN
# ==================================================

def draw_access_log_analysis(surface, mouse_pos, state):

    case = get_case()
    record = getattr(case, "ACCESS_LOG_RECORD", {})

    surface.fill(MIDNIGHT)

    # HEADER

    draw_text(
        surface, "MIDNIGHT FILES",
        title_font, GOLD, 35, 25
    )

    draw_text(
        surface,
        case.CASE_NAME + " | ACCESS LOG FORENSICS",
        body_font, IVORY, 35, 65
    )

    pygame.draw.line(
        surface, GOLD_DARK,
        (35, 100), (1065, 100), 1
    )

    # LOG PANEL

    draw_panel(surface, (65, 130, 970, 245))

    draw_text(
        surface, "SECURITY ACCESS RECORD",
        heading_font, GOLD, 95, 155
    )

    draw_text(
        surface,
        getattr(case, "LOCATION", "INVESTIGATION LOCATION"),
        small_font, MUTED, 95, 195
    )

    # TABLE HEADERS

    draw_text(surface, "TIME", small_font, GOLD, 120, 240)
    draw_text(surface, "CARD ID", small_font, GOLD, 350, 240)
    draw_text(surface, "ACCESS POINT", small_font, GOLD, 600, 240)
    draw_text(surface, "EVENT", small_font, GOLD, 850, 240)

    pygame.draw.line(
        surface, GOLD_DARK,
        (95, 265), (1000, 265), 1
    )

    # TABLE DATA

    draw_text(
        surface, record.get("time", "UNKNOWN"),
        body_font, IVORY, 120, 295
    )

    draw_text(
        surface, record.get("card_id", "UNKNOWN"),
        body_font, IVORY, 350, 295
    )

    draw_text(
        surface, record.get("access_point", "UNKNOWN"),
        small_font, IVORY, 600, 295
    )

    draw_text(
        surface, record.get("event", "UNKNOWN"),
        body_font, IVORY, 850, 295
    )

    # ANALYSIS BUTTON

    draw_button(
        surface,
        pygame.Rect(390, 405, 320, 50),
        "ANALYZE ACCESS LOGS",
        mouse_pos
    )

    # RESULTS PANEL

    draw_panel(surface, (65, 485, 970, 145))

    draw_text(
        surface, "ANALYSIS REPORT",
        title_font, GOLD, 95, 505
    )

    if not state["analyzed"]:

        draw_text(
            surface,
            "No analysis performed yet.",
            body_font, MUTED, 95, 555
        )

    else:

        results = state["results"]

        draw_text(
            surface,
            "CARD IDENTIFIED: " + results["card_id"],
            body_font, IVORY, 95, 550
        )

        if results["matched_suspects"]:

            for i, suspect in enumerate(results["matched_suspects"]):

                draw_text(
                    surface,
                    "REGISTERED TO: " + suspect["name"],
                    body_font, GREEN, 510, 545 + i * 30
                )

                draw_text(
                    surface,
                    "ROLE: " + suspect["role"],
                    small_font, MUTED, 510, 568 + i * 30
                )

        else:

            draw_text(
                surface,
                "NO SUSPECT MATCHED THIS CARD.",
                body_font, RED, 510, 555
            )

    # FOOTER

    draw_text(
        surface, state["message"],
        small_font, GOLD, 70, 655
    )

    draw_button(
        surface,
        pygame.Rect(875, 645, 160, 40),
        "BACK",
        mouse_pos
    )


# ==================================================
# CLICK HANDLER
# ==================================================

def handle_access_log_click(position, state):

    x, y = position

    # ANALYZE

    if pygame.Rect(390, 405, 320, 50).collidepoint(x, y):

        state["results"] = analyze_access_logs()
        state["analyzed"] = True

        matches = state["results"]["matched_suspects"]

        if matches:
            name = matches[0]["name"]

            state["message"] = (
                "ACCESS CARD REGISTERED TO " + name.upper()
            )

        else:
            state["message"] = (
                "NO MATCH FOUND IN SUSPECT RECORDS."
            )

        return None

    # BACK

    if pygame.Rect(875, 645, 160, 40).collidepoint(x, y):
        return "BACK"

    return None
