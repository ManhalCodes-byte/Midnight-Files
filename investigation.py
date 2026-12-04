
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


# ==================================================
# FONTS
# ==================================================

heading_font = pygame.font.SysFont("georgia", 29, bold=True)
title_font = pygame.font.SysFont("georgia", 23, bold=True)
body_font = pygame.font.SysFont("arial", 16)
small_font = pygame.font.SysFont("arial", 13)
button_font = pygame.font.SysFont("arial", 13, bold=True)


# ==================================================
# BUTTON POSITIONS
# ==================================================

CCTV_BUTTON = pygame.Rect(250, 645, 95, 38)
ACCESS_BUTTON = pygame.Rect(353, 645, 125, 38)
FORENSIC_BUTTON = pygame.Rect(486, 645, 115, 38)
CORRELATION_BUTTON = pygame.Rect(609, 645, 165, 38)
SUSPECTS_BUTTON = pygame.Rect(782, 645, 105, 38)
MENU_BUTTON = pygame.Rect(895, 645, 175, 38)

COLLECT_BUTTON = pygame.Rect(590, 570, 145, 38)


# ==================================================
# ACTIVE CASE
# ==================================================

def get_case():
    return case_manager.get_active_case()


# ==================================================
# INVESTIGATION STATE
# ==================================================

def create_investigation_state():

    case = get_case()

    for evidence in case.EVIDENCE.values():
        evidence["collected"] = False

    status = case.CASE_STATUS

    status["started"] = True
    status["completed"] = False

    status["collected_evidence"] = []
    status["questioned_suspects"] = []
    status["investigation_score"] = 0

    status["fingerprint_analyzed"] = False
    status["fingerprint_results"] = {}

    status["access_logs_analyzed"] = False
    status["access_log_results"] = {}

    status["cctv_analyzed"] = False
    status["cctv_results"] = {}

    status["evidence_correlation_complete"] = False
    status["correlation_results"] = {}

    first_location = next(iter(case.LOCATIONS))

    return {
        "location": first_location,
        "collected": [],
        "selected_evidence": None,
        "message": "INVESTIGATION STARTED. EXAMINE THE SCENE.",
        "case_id": case.CASE_ID
    }


# ==================================================
# TEXT HELPERS
# ==================================================

def draw_text(surface, text, font, color, x, y):

    rendered = font.render(str(text), True, color)
    surface.blit(rendered, (x, y))


def draw_wrapped_text(surface, text, font, color, x, y, width):

    words = str(text).split()
    line = ""
    line_height = font.get_height() + 5

    for word in words:

        test = line + word + " "

        if font.size(test)[0] <= width:
            line = test

        else:
            draw_text(surface, line, font, color, x, y)
            y += line_height
            line = word + " "

    if line:
        draw_text(surface, line, font, color, x, y)


# ==================================================
# PANEL HELPER
# ==================================================

def draw_panel(surface, rect, color=PANEL):

    pygame.draw.rect(
        surface, color, rect, border_radius=7
    )

    pygame.draw.rect(
        surface, GOLD_DARK, rect, 1, border_radius=7
    )


# ==================================================
# BUTTON HELPER
# ==================================================

def draw_button(surface, rect, text, mouse_pos, enabled=True):

    hovered = rect.collidepoint(mouse_pos)

    if not enabled:
        color = (48, 48, 57)
        text_color = MUTED

    elif hovered:
        color = BURGUNDY_HOVER
        text_color = IVORY

    else:
        color = BURGUNDY
        text_color = IVORY

    pygame.draw.rect(
        surface, color, rect, border_radius=5
    )

    pygame.draw.rect(
        surface, GOLD, rect, 1, border_radius=5
    )

    rendered = button_font.render(text, True, text_color)
    text_rect = rendered.get_rect(center=rect.center)

    surface.blit(rendered, text_rect)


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
        f"{case.CASE_ID} | {case.CASE_NAME}",
        body_font,
        IVORY,
        35,
        62
    )

    pygame.draw.line(
        surface,
        GOLD_DARK,
        (35, 92),
        (1065, 92),
        1
    )


# ==================================================
# LOCATION PANEL
# ==================================================

def get_location_rects():

    case = get_case()
    locations = list(case.LOCATIONS.items())

    rects = []

    for i, (location_id, location) in enumerate(locations):

        rect = pygame.Rect(
            48,
            185 + i * 60,
            208,
            43
        )

        rects.append((location_id, rect))

    return rects


def draw_locations(surface, mouse_pos, state):

    case = get_case()

    draw_panel(surface, (30, 115, 245, 285))

    draw_text(
        surface,
        "LOCATIONS",
        title_font,
        GOLD,
        50,
        132
    )

    for location_id, rect in get_location_rects():

        location = case.LOCATIONS[location_id]

        if state["location"] == location_id:
            color = BURGUNDY_HOVER

        elif rect.collidepoint(mouse_pos):
            color = (48, 47, 62)

        else:
            color = NAVY

        pygame.draw.rect(
            surface, color, rect, border_radius=5
        )

        pygame.draw.rect(
            surface, GOLD_DARK, rect, 1, border_radius=5
        )

        draw_text(
            surface,
            location["name"],
            small_font,
            IVORY,
            rect.x + 12,
            rect.y + 14
        )


# ==================================================
# SCENE PANEL
# ==================================================

def draw_scene(surface, state):

    case = get_case()

    draw_panel(surface, (295, 115, 470, 285))

    location = case.LOCATIONS[state["location"]]

    draw_text(
        surface,
        location["name"],
        title_font,
        GOLD,
        320,
        135
    )

    draw_text(
        surface,
        "INVESTIGATION AREA",
        small_font,
        MUTED,
        320,
        170
    )

    scene_rect = pygame.Rect(320, 205, 420, 165)

    pygame.draw.rect(
        surface, NAVY, scene_rect, border_radius=5
    )

    pygame.draw.rect(
        surface, GOLD_DARK, scene_rect, 1
    )

    # Generic cinematic investigation scene

    pygame.draw.rect(
        surface,
        (70, 75, 91),
        (425, 245, 210, 75),
        border_radius=5
    )

    pygame.draw.rect(
        surface,
        GOLD,
        (455, 225, 150, 75),
        2
    )

    pygame.draw.circle(
        surface,
        GOLD_DARK,
        (530, 260),
        17,
        2
    )

    draw_wrapped_text(
        surface,
        location.get("description", "Investigate this area."),
        small_font,
        IVORY,
        340,
        330,
        380
    )


# ==================================================
# EVIDENCE PANEL
# ==================================================

def draw_evidence(surface, mouse_pos, state):

    case = get_case()

    draw_panel(surface, (795, 115, 275, 285))

    draw_text(
        surface,
        "AVAILABLE EVIDENCE",
        title_font,
        GOLD,
        815,
        135
    )

    location = case.LOCATIONS[state["location"]]
    evidence_ids = location["available_evidence"]

    if not evidence_ids:

        draw_text(
            surface,
            "NO EVIDENCE FOUND.",
            body_font,
            MUTED,
            815,
            200
        )

        return

    for i, evidence_id in enumerate(evidence_ids):

        evidence = case.EVIDENCE[evidence_id]

        rect = pygame.Rect(
            812,
            190 + i * 70,
            240,
            55
        )

        collected = evidence_id in state["collected"]

        if collected:
            color = (35, 65, 52)

        elif rect.collidepoint(mouse_pos):
            color = (48, 47, 62)

        else:
            color = NAVY

        pygame.draw.rect(
            surface, color, rect, border_radius=5
        )

        pygame.draw.rect(
            surface, GOLD_DARK, rect, 1, border_radius=5
        )

        label = evidence["name"]

        if collected:
            label += " [COLLECTED]"

        draw_text(
            surface,
            label,
            small_font,
            IVORY,
            rect.x + 10,
            rect.y + 18
        )


# ==================================================
# EVIDENCE DETAILS
# ==================================================

def draw_evidence_details(surface, mouse_pos, state):

    case = get_case()

    draw_panel(surface, (295, 420, 470, 210))

    draw_text(
        surface,
        "EVIDENCE ANALYSIS",
        title_font,
        GOLD,
        320,
        440
    )

    evidence_id = state["selected_evidence"]

    if evidence_id is None:

        draw_text(
            surface,
            "Select an evidence item to examine it.",
            body_font,
            MUTED,
            320,
            490
        )

        return

    evidence = case.EVIDENCE[evidence_id]

    draw_text(
        surface,
        evidence["name"],
        body_font,
        IVORY,
        320,
        485
    )

    draw_wrapped_text(
        surface,
        evidence["description"],
        small_font,
        MUTED,
        320,
        515,
        420
    )

    if evidence_id not in state["collected"]:

        draw_button(
            surface,
            COLLECT_BUTTON,
            "COLLECT CLUE",
            mouse_pos
        )

    else:

        draw_text(
            surface,
            "CLUE ADDED TO INVENTORY",
            small_font,
            GREEN,
            540,
            585
        )


# ==================================================
# INVENTORY PANEL
# ==================================================

def draw_inventory(surface, state):

    case = get_case()

    draw_panel(surface, (795, 420, 275, 210))

    draw_text(
        surface,
        "EVIDENCE INVENTORY",
        title_font,
        GOLD,
        815,
        440
    )

    total = len(case.EVIDENCE)

    draw_text(
        surface,
        f"CLUES COLLECTED: {len(state['collected'])}/{total}",
        body_font,
        IVORY,
        815,
        485
    )

    y = 520

    for evidence_id in state["collected"]:

        name = case.EVIDENCE[evidence_id]["name"]

        draw_text(
            surface,
            "- " + name,
            small_font,
            GREEN,
            815,
            y
        )

        y += 23


# ==================================================
# FORENSIC READINESS
# ==================================================

def is_correlation_ready():

    case = get_case()
    status = case.CASE_STATUS

    return (
        status["fingerprint_analyzed"]
        and status["access_logs_analyzed"]
        and status["cctv_analyzed"]
    )


# ==================================================
# MAIN INVESTIGATION SCREEN
# ==================================================

def draw_investigation(surface, mouse_pos, state):

    surface.fill(MIDNIGHT)

    draw_header(surface)

    draw_locations(surface, mouse_pos, state)
    draw_scene(surface, state)
    draw_evidence(surface, mouse_pos, state)
    draw_evidence_details(surface, mouse_pos, state)
    draw_inventory(surface, state)

    draw_text(
        surface,
        state["message"],
        small_font,
        GOLD,
        35,
        655
    )

    case = get_case()

    collected = state["collected"]

    evidence_ids = list(case.EVIDENCE.keys())

    cctv_id = evidence_ids[0] if len(evidence_ids) > 0 else None
    access_id = evidence_ids[1] if len(evidence_ids) > 1 else None
    forensic_id = evidence_ids[2] if len(evidence_ids) > 2 else None

    draw_button(
        surface,
        CCTV_BUTTON,
        "CCTV",
        mouse_pos,
        enabled=cctv_id in collected
    )

    draw_button(
        surface,
        ACCESS_BUTTON,
        "ACCESS LOGS",
        mouse_pos,
        enabled=access_id in collected
    )

    draw_button(
        surface,
        FORENSIC_BUTTON,
        "FORENSIC",
        mouse_pos,
        enabled=forensic_id in collected
    )

    draw_button(
        surface,
        CORRELATION_BUTTON,
        "CORRELATE",
        mouse_pos,
        enabled=is_correlation_ready()
    )

    draw_button(
        surface,
        SUSPECTS_BUTTON,
        "SUSPECTS",
        mouse_pos
    )

    draw_button(
        surface,
        MENU_BUTTON,
        "RETURN TO MENU",
        mouse_pos
    )


# ==================================================
# CLICK HANDLING
# ==================================================

def handle_investigation_click(position, state):

    case = get_case()

    x, y = position

    # RETURN TO MENU

    if MENU_BUTTON.collidepoint(x, y):
        return "BACK"

    evidence_ids = list(case.EVIDENCE.keys())

    cctv_id = evidence_ids[0] if len(evidence_ids) > 0 else None
    access_id = evidence_ids[1] if len(evidence_ids) > 1 else None
    forensic_id = evidence_ids[2] if len(evidence_ids) > 2 else None

    # CCTV ANALYSIS

    if CCTV_BUTTON.collidepoint(x, y):

        if cctv_id in state["collected"]:
            return "CCTV"

        state["message"] = "COLLECT CCTV EVIDENCE FIRST."
        return None

    # ACCESS LOG ANALYSIS

    if ACCESS_BUTTON.collidepoint(x, y):

        if access_id in state["collected"]:
            return "ACCESS_LOGS"

        state["message"] = "COLLECT ACCESS LOG EVIDENCE FIRST."
        return None

    # FINGERPRINT ANALYSIS

    if FORENSIC_BUTTON.collidepoint(x, y):

        if forensic_id in state["collected"]:
            return "FORENSIC"

        state["message"] = "COLLECT THE FORENSIC EVIDENCE FIRST."
        return None

    # EVIDENCE CORRELATION

    if CORRELATION_BUTTON.collidepoint(x, y):

        if is_correlation_ready():
            return "CORRELATION"

        state["message"] = (
            "COMPLETE ALL THREE FORENSIC ANALYSES FIRST."
        )

        return None

    # SUSPECT SCREEN

    if SUSPECTS_BUTTON.collidepoint(x, y):
        return "SUSPECTS"

    # LOCATION SELECTION

    for location_id, rect in get_location_rects():

        if rect.collidepoint(x, y):

            state["location"] = location_id
            state["selected_evidence"] = None

            state["message"] = (
                "LOCATION CHANGED: "
                + case.LOCATIONS[location_id]["name"]
            )

            return None

    # EVIDENCE SELECTION

    evidence_ids = case.LOCATIONS[
        state["location"]
    ]["available_evidence"]

    for i, evidence_id in enumerate(evidence_ids):

        rect = pygame.Rect(
            812,
            190 + i * 70,
            240,
            55
        )

        if rect.collidepoint(x, y):

            state["selected_evidence"] = evidence_id

            state["message"] = (
                "EXAMINING: "
                + case.EVIDENCE[evidence_id]["name"]
            )

            return None

    # COLLECT EVIDENCE

    if COLLECT_BUTTON.collidepoint(x, y):

        evidence_id = state["selected_evidence"]

        if evidence_id is None:
            return None

        if evidence_id not in state["collected"]:

            state["collected"].append(evidence_id)

            case.EVIDENCE[evidence_id]["collected"] = True

            case.CASE_STATUS["collected_evidence"] = (
                state["collected"].copy()
            )

            case.CASE_STATUS["investigation_score"] += 10

            state["message"] = (
                "EVIDENCE COLLECTED: "
                + case.EVIDENCE[evidence_id]["name"]
            )

        else:

            state["message"] = (
                "THIS EVIDENCE IS ALREADY COLLECTED."
            )

    return None
