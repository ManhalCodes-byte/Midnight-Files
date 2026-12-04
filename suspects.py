
import pygame

from cases import case_manager


# ==================================================
# ACTIVE CASE
# ==================================================

def get_case():
    return case_manager.get_active_case()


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

pygame.font.init()

heading_font = pygame.font.SysFont("georgia", 30, bold=True)
title_font = pygame.font.SysFont("georgia", 23, bold=True)
body_font = pygame.font.SysFont("arial", 17)
small_font = pygame.font.SysFont("arial", 14)
button_font = pygame.font.SysFont("arial", 15, bold=True)


# ==================================================
# BUTTON POSITIONS
# ==================================================

BACK_BUTTON = pygame.Rect(45, 640, 190, 40)
QUESTION_BUTTON = pygame.Rect(820, 590, 210, 42)


# ==================================================
# SUSPECT LIST LAYOUT
# ==================================================

LIST_START_Y = 195
LIST_X = 55
LIST_WIDTH = 270
LIST_HEIGHT = 68
LIST_GAP = 7


def get_suspect_rect(index):

    return pygame.Rect(
        LIST_X,
        LIST_START_Y + index * (LIST_HEIGHT + LIST_GAP),
        LIST_WIDTH,
        LIST_HEIGHT
    )


# ==================================================
# SUSPECT SCREEN STATE
# ==================================================

def create_suspect_state():

    case = get_case()

    return {
        "selected_suspect": None,
        "dialogue_open": False,
        "case_id": case.CASE_ID,
        "message": "SELECT A SUSPECT TO EXAMINE THEIR PROFILE."
    }


# ==================================================
# TEXT HELPERS
# ==================================================

def draw_text(surface, text, font, color, x, y):

    rendered = font.render(str(text), True, color)
    surface.blit(rendered, (x, y))


def draw_wrapped_text(
    surface, text, font, color, x, y, width, max_lines=None
):

    words = str(text).split()
    line = ""
    lines_drawn = 0

    for word in words:

        test = line + word + " "

        if font.size(test)[0] <= width:
            line = test

        else:

            if line:

                draw_text(
                    surface, line.strip(), font, color, x, y
                )

                y += font.get_height() + 5
                lines_drawn += 1

                if max_lines is not None and lines_drawn >= max_lines:
                    return

            line = word + " "

    if line and (max_lines is None or lines_drawn < max_lines):

        draw_text(
            surface, line.strip(), font, color, x, y
        )


# ==================================================
# PANELS
# ==================================================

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


# ==================================================
# BUTTONS
# ==================================================

def draw_button(surface, rect, text, mouse_pos):

    color = (
        BURGUNDY_HOVER
        if rect.collidepoint(mouse_pos)
        else BURGUNDY
    )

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

    surface.blit(
        rendered,
        rendered.get_rect(center=rect.center)
    )


# ==================================================
# HEADER
# ==================================================

def draw_header(surface):

    case = get_case()

    draw_text(
        surface,
        "SUSPECT INVESTIGATION",
        heading_font,
        GOLD,
        35,
        30
    )

    draw_text(
        surface,
        case.CASE_ID + " | " + case.CASE_NAME,
        small_font,
        IVORY,
        38,
        75
    )

    pygame.draw.line(
        surface,
        GOLD_DARK,
        (35, 105),
        (1065, 105),
        1
    )


# ==================================================
# SUSPECT LIST
# ==================================================

def draw_suspect_list(surface, mouse_pos, state):

    case = get_case()
    suspects = case.SUSPECTS

    draw_panel(surface, (35, 125, 310, 435))

    draw_text(
        surface,
        "PERSONS OF INTEREST",
        title_font,
        GOLD,
        55,
        150
    )

    for i, (suspect_id, suspect) in enumerate(suspects.items()):

        rect = get_suspect_rect(i)

        if state["selected_suspect"] == suspect_id:
            color = BURGUNDY_HOVER

        elif rect.collidepoint(mouse_pos):
            color = (48, 47, 62)

        else:
            color = NAVY

        pygame.draw.rect(
            surface,
            color,
            rect,
            border_radius=6
        )

        pygame.draw.rect(
            surface,
            GOLD_DARK,
            rect,
            1,
            border_radius=6
        )

        draw_text(
            surface,
            suspect.get("name", "UNKNOWN"),
            body_font,
            IVORY,
            rect.x + 12,
            rect.y + 10
        )

        draw_text(
            surface,
            suspect.get("role", "UNKNOWN"),
            small_font,
            GOLD,
            rect.x + 12,
            rect.y + 38
        )


# ==================================================
# SUSPECT PROFILE
# ==================================================

def draw_profile(surface, state):

    case = get_case()
    suspects = case.SUSPECTS

    draw_panel(surface, (380, 125, 685, 435))

    draw_text(
        surface,
        "SUSPECT PROFILE",
        title_font,
        GOLD,
        405,
        150
    )

    suspect_id = state["selected_suspect"]

    if suspect_id is None:

        draw_text(
            surface,
            "Select a suspect from the list.",
            body_font,
            MUTED,
            405,
            225
        )

        return

    suspect = suspects.get(suspect_id)

    if suspect is None:
        return

    draw_text(
        surface,
        suspect.get("name", "UNKNOWN"),
        heading_font,
        IVORY,
        405,
        210
    )

    draw_text(
        surface,
        suspect.get("role", "UNKNOWN"),
        small_font,
        GOLD,
        405,
        255
    )

    draw_text(
        surface,
        "BACKGROUND",
        body_font,
        GOLD,
        405,
        300
    )

    draw_wrapped_text(
        surface,
        suspect.get("description", "No background available."),
        small_font,
        IVORY,
        405,
        328,
        620,
        max_lines=2
    )

    draw_text(
        surface,
        "ALIBI",
        body_font,
        GOLD,
        405,
        390
    )

    draw_wrapped_text(
        surface,
        suspect.get("alibi", "No alibi recorded."),
        small_font,
        IVORY,
        405,
        417,
        620,
        max_lines=2
    )

    draw_text(
        surface,
        "POSSIBLE MOTIVE",
        body_font,
        GOLD,
        405,
        475
    )

    draw_wrapped_text(
        surface,
        suspect.get("motive", "No motive recorded."),
        small_font,
        IVORY,
        405,
        502,
        620,
        max_lines=2
    )


# ==================================================
# INTERROGATION PANEL
# ==================================================

def draw_interrogation(surface, mouse_pos, state):

    draw_panel(surface, (35, 575, 1030, 75))

    if state["selected_suspect"] is None:

        draw_text(
            surface,
            "SELECT A SUSPECT BEFORE STARTING AN INTERROGATION.",
            small_font,
            MUTED,
            60,
            600
        )

        return

    # Keep the dialogue inside the left side of the panel.

    draw_wrapped_text(
        surface,
        state["message"],
        small_font,
        IVORY,
        60,
        592,
        735,
        max_lines=3
    )

    draw_button(
        surface,
        QUESTION_BUTTON,
        "QUESTION SUSPECT",
        mouse_pos
    )


# ==================================================
# DRAW SCREEN
# ==================================================

def draw_suspects(surface, mouse_pos, state):

    surface.fill(MIDNIGHT)

    pygame.draw.rect(
        surface,
        GOLD_DARK,
        (15, 15, 1070, 670),
        1,
        border_radius=8
    )

    draw_header(surface)

    draw_suspect_list(surface, mouse_pos, state)

    draw_profile(surface, state)

    draw_interrogation(surface, mouse_pos, state)

    draw_button(
        surface,
        BACK_BUTTON,
        "BACK TO INVESTIGATION",
        mouse_pos
    )


# ==================================================
# CLICK HANDLING
# ==================================================

def handle_suspect_click(position, state):

    x, y = position

    case = get_case()
    suspects = case.SUSPECTS

    # BACK TO INVESTIGATION

    if BACK_BUTTON.collidepoint(x, y):
        return "BACK"

    # SELECT SUSPECT

    for i, (suspect_id, suspect) in enumerate(suspects.items()):

        rect = get_suspect_rect(i)

        if rect.collidepoint(x, y):

            state["selected_suspect"] = suspect_id
            state["dialogue_open"] = False

            state["message"] = (
                "READY TO QUESTION: "
                + suspect.get("name", "UNKNOWN")
            )

            return None

    # QUESTION SUSPECT

    if QUESTION_BUTTON.collidepoint(x, y):

        suspect_id = state["selected_suspect"]

        if suspect_id is not None and suspect_id in suspects:

            suspect = suspects[suspect_id]

            statement = suspect.get(
                "statement",
                "The suspect has no recorded statement."
            )

            state["message"] = (
                suspect.get("name", "UNKNOWN") + ": " + statement
            )

            state["dialogue_open"] = True

            questioned = case.CASE_STATUS.setdefault(
                "questioned_suspects", []
            )

            if suspect_id not in questioned:
                questioned.append(suspect_id)

    return None
