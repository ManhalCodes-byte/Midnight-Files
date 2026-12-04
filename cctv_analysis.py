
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
RED = (160, 75, 75)

# ==================================================
# FONTS
# ==================================================

heading_font = pygame.font.SysFont("georgia", 29, bold=True)
title_font = pygame.font.SysFont("georgia", 22, bold=True)
body_font = pygame.font.SysFont("arial", 16)
small_font = pygame.font.SysFont("arial", 13)
button_font = pygame.font.SysFont("arial", 15, bold=True)


# ==================================================
# HELPERS
# ==================================================

def get_case():
    return case_manager.get_active_case()


def get_cctv_record():
    case = get_case()
    return getattr(case, "CCTV_RECORD", {})


def draw_text(surface, text, font, color, x, y):
    rendered = font.render(str(text), True, color)
    surface.blit(rendered, (x, y))


def draw_panel(surface, rect, color=PANEL):
    pygame.draw.rect(surface, color, rect, border_radius=7)
    pygame.draw.rect(surface, GOLD_DARK, rect, 1, border_radius=7)


def draw_button(surface, rect, text, mouse_pos):
    color = BURGUNDY_HOVER if rect.collidepoint(mouse_pos) else BURGUNDY

    pygame.draw.rect(surface, color, rect, border_radius=5)
    pygame.draw.rect(surface, GOLD, rect, 1, border_radius=5)

    rendered = button_font.render(text, True, IVORY)
    surface.blit(rendered, rendered.get_rect(center=rect.center))


# ==================================================
# CCTV ANALYSIS LOGIC
# ==================================================

def analyze_cctv():

    case = get_case()
    record = get_cctv_record()

    events = record.get("events", [])

    suspicious_events = []

    for event in events:

        # Each case should mark suspicious events with True/False.
        if event.get("suspicious", False):
            suspicious_events.append(event)

    identity_confirmed = record.get("face_recognition", False)

    conclusion = record.get(
        "analysis_conclusion",
        "Surveillance review completed. Review the suspicious events."
    )

    results = {
        "camera_id": record.get("camera_id", "UNKNOWN"),
        "camera_location": record.get("location", "UNKNOWN"),
        "total_events": len(events),
        "suspicious_events": suspicious_events,
        "departure_detected": len(suspicious_events) > 0,
        "suspicious_departure": len(suspicious_events) > 0,
        "identity_confirmed": identity_confirmed,
        "conclusion": conclusion
    }

    case.CASE_STATUS["cctv_analyzed"] = True
    case.CASE_STATUS["cctv_results"] = results

    return results


# ==================================================
# SCREEN STATE
# ==================================================

def create_cctv_state():

    case = get_case()

    return {
        "analyzed": False,
        "results": None,
        "case_id": case.CASE_ID,
        "message": "REVIEW THE SURVEILLANCE RECORD."
    }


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
        case.CASE_NAME + " | CCTV FORENSIC ANALYSIS",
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
# CAMERA PANEL
# ==================================================

def draw_camera_panel(surface):

    record = get_cctv_record()

    camera_id = record.get("camera_id", "UNKNOWN")
    location = record.get("location", "UNKNOWN")

    draw_panel(surface, (35, 115, 475, 280))

    draw_text(
        surface,
        "SURVEILLANCE CAMERA",
        title_font,
        GOLD,
        60,
        135
    )

    # Camera screen

    pygame.draw.rect(
        surface,
        (9, 13, 22),
        (60, 180, 425, 170),
        border_radius=5
    )

    pygame.draw.rect(
        surface,
        GOLD_DARK,
        (60, 180, 425, 170),
        1,
        border_radius=5
    )

    draw_text(
        surface,
        camera_id,
        small_font,
        GREEN,
        75,
        195
    )

    draw_text(
        surface,
        "REC",
        small_font,
        RED,
        420,
        195
    )

    # Surveillance camera visual

    pygame.draw.line(
        surface,
        (70, 76, 91),
        (100, 320),
        (445, 320),
        2
    )

    pygame.draw.line(
        surface,
        (70, 76, 91),
        (145, 230),
        (145, 320),
        2
    )

    pygame.draw.line(
        surface,
        (70, 76, 91),
        (400, 230),
        (400, 320),
        2
    )

    pygame.draw.polygon(
        surface,
        (45, 52, 69),
        [
            (145, 230),
            (400, 230),
            (445, 320),
            (100, 320)
        ]
    )

    pygame.draw.line(
        surface,
        GOLD_DARK,
        (145, 230),
        (100, 320),
        2
    )

    pygame.draw.line(
        surface,
        GOLD_DARK,
        (400, 230),
        (445, 320),
        2
    )

    # Dynamic camera location

    location_text = location.upper()

    if len(location_text) > 35:
        location_text = location_text[:32] + "..."

    rendered = small_font.render(location_text, True, IVORY)
    surface.blit(
        rendered,
        rendered.get_rect(center=(272, 290))
    )


# ==================================================
# SURVEILLANCE RECORD PANEL
# ==================================================

def draw_event_panel(surface):

    record = get_cctv_record()
    events = record.get("events", [])

    draw_panel(surface, (535, 115, 530, 280))

    draw_text(
        surface,
        "RECORDED EVENTS",
        title_font,
        GOLD,
        560,
        135
    )

    if not events:

        draw_text(
            surface,
            "No surveillance events available.",
            body_font,
            MUTED,
            560,
            200
        )

        return

    # Display up to three events in the panel.

    visible_events = events[:3]

    for i, event in enumerate(visible_events):

        y = 185 + i * 62

        draw_panel(
            surface,
            (555, y, 490, 48),
            NAVY
        )

        draw_text(
            surface,
            event.get("time", "UNKNOWN"),
            body_font,
            GOLD,
            570,
            y + 14
        )

        observation = event.get("observation", "No description available.")

        # Prevent long descriptions from overflowing the panel.

        if len(observation) > 52:
            observation = observation[:49] + "..."

        draw_text(
            surface,
            observation,
            small_font,
            IVORY,
            680,
            y + 16
        )


# ==================================================
# ANALYSIS REPORT
# ==================================================

def draw_analysis_report(surface, state):

    draw_panel(surface, (35, 415, 1030, 205))

    draw_text(
        surface,
        "CCTV ANALYSIS REPORT",
        title_font,
        GOLD,
        60,
        435
    )

    if not state["analyzed"]:

        draw_text(
            surface,
            "Run the analysis to examine the recorded events.",
            body_font,
            MUTED,
            60,
            490
        )

        return

    results = state["results"]

    if results["suspicious_events"]:

        draw_text(
            surface,
            "SUSPICIOUS ACTIVITY DETECTED",
            body_font,
            RED,
            60,
            480
        )

        event = results["suspicious_events"][0]

        draw_text(
            surface,
            "TIME: " + str(event.get("time", "UNKNOWN")),
            body_font,
            IVORY,
            60,
            515
        )

        observation = event.get("observation", "No description available.")

        if len(observation) > 90:
            observation = observation[:87] + "..."

        draw_text(
            surface,
            "OBSERVATION: " + observation,
            small_font,
            IVORY,
            60,
            545
        )

    else:

        draw_text(
            surface,
            "NO SUSPICIOUS ACTIVITY DETECTED.",
            body_font,
            MUTED,
            60,
            490
        )

    if results["identity_confirmed"]:

        identity_text = "IDENTITY: CONFIRMED"

        identity_color = GREEN

    else:

        identity_text = "IDENTITY: NOT CONFIRMED"

        identity_color = GOLD

    draw_text(
        surface,
        identity_text,
        body_font,
        identity_color,
        60,
        585
    )

    draw_text(
        surface,
        "EVENTS REVIEWED: " + str(results["total_events"]),
        small_font,
        MUTED,
        600,
        585
    )


# ==================================================
# MAIN CCTV SCREEN
# ==================================================

def draw_cctv_analysis(surface, mouse_pos, state):

    surface.fill(MIDNIGHT)

    draw_header(surface)

    draw_camera_panel(surface)

    draw_event_panel(surface)

    draw_analysis_report(surface, state)

    draw_button(
        surface,
        pygame.Rect(390, 645, 280, 40),
        "ANALYZE CCTV FOOTAGE",
        mouse_pos
    )

    draw_button(
        surface,
        pygame.Rect(855, 645, 180, 40),
        "BACK",
        mouse_pos
    )


# ==================================================
# CLICK HANDLER
# ==================================================

def handle_cctv_click(position, state):

    x, y = position

    analyze_button = pygame.Rect(390, 645, 280, 40)
    back_button = pygame.Rect(855, 645, 180, 40)

    if analyze_button.collidepoint(x, y):

        state["results"] = analyze_cctv()
        state["analyzed"] = True

        state["message"] = "CCTV ANALYSIS COMPLETED."

        return None

    if back_button.collidepoint(x, y):

        return "BACK"

    return None
