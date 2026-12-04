
import pygame
import sys
import traceback

from cases import case_manager

from screens import investigation as investigation_screen
from screens import suspects as suspect_screen
from screens import fingerprint_analysis as fingerprint_screen
from screens import access_log_analysis as access_log_screen
from screens import cctv_analysis as cctv_screen
from screens import evidence_correlation as correlation_screen
from screens import algorithm_arena as algorithm_arena_screen
from screens import nova_chat as nova_screen


# =========================================================
# INITIALIZATION
# =========================================================

pygame.init()

WIDTH = 1100
HEIGHT = 700
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(
    "MIDNIGHT FILES | Mystery Investigation"
)

clock = pygame.time.Clock()


# =========================================================
# COLORS
# =========================================================

MIDNIGHT = (15, 20, 34)
NAVY = (23, 28, 46)
PANEL = (31, 38, 57)

BURGUNDY = (105, 48, 65)
BURGUNDY_HOVER = (139, 62, 78)

GOLD = (197, 164, 109)
GOLD_DARK = (125, 99, 65)

IVORY = (226, 217, 199)
MUTED = (151, 153, 165)
WHITE = (245, 241, 232)


# =========================================================
# FONTS
# =========================================================

title_font = pygame.font.SysFont(
    "georgia", 58, bold=True
)

heading_font = pygame.font.SysFont(
    "georgia", 34, bold=True
)

subtitle_font = pygame.font.SysFont(
    "georgia", 21
)

body_font = pygame.font.SysFont(
    "arial", 18
)

small_font = pygame.font.SysFont(
    "arial", 14
)

button_font = pygame.font.SysFont(
    "arial", 17, bold=True
)


# =========================================================
# GAME VARIABLES
# =========================================================

current_screen = "menu"
previous_screen = "menu"

selected_case = None

investigation_state = None
suspect_state = None
fingerprint_state = None
access_log_state = None
cctv_state = None
correlation_state = None
algorithm_arena_state = None

nova_state = None

sound_enabled = True
running = True

error_message = None


# =========================================================
# CASE MANAGEMENT
# =========================================================

def get_active_case():

    try:
        return case_manager.get_active_case()

    except Exception:
        print("ERROR: Could not retrieve active case.")
        traceback.print_exc()
        return None


def reset_active_case():

    case = get_active_case()

    if case is None:
        return False

    # Reset evidence collection flags.

    for evidence in case.EVIDENCE.values():

        if isinstance(evidence, dict):
            evidence["collected"] = False

    # Reset investigation progress.

    case.CASE_STATUS.update({

        "started": True,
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

    })

    print(
        "\nCASE RESET:",
        case.CASE_NAME
    )

    return True


def create_case_screens():

    global investigation_state
    global suspect_state
    global fingerprint_state
    global access_log_state
    global cctv_state
    global correlation_state

    investigation_state = (
        investigation_screen.create_investigation_state()
    )

    suspect_state = (
        suspect_screen.create_suspect_state()
    )

    fingerprint_state = (
        fingerprint_screen.create_fingerprint_state()
    )

    access_log_state = (
        access_log_screen.create_access_log_state()
    )

    cctv_state = (
        cctv_screen.create_cctv_state()
    )

    correlation_state = (
        correlation_screen.create_correlation_state()
    )


def select_case(case_id):

    global selected_case
    global current_screen

    try:

        case_manager.set_active_case(case_id)

        selected_case = case_id
        current_screen = "intro"

        case = get_active_case()

        if case:
            print("\nSELECTED CASE:", case.CASE_NAME)

    except Exception:

        print("\nERROR SELECTING CASE:")
        traceback.print_exc()


# =========================================================
# DRAWING HELPERS
# =========================================================

def draw_text(
    text,
    font,
    color,
    x,
    y,
    center=False
):

    rendered = font.render(
        str(text),
        True,
        color
    )

    if center:

        rect = rendered.get_rect(
            center=(x, y)
        )

        screen.blit(rendered, rect)

    else:

        screen.blit(
            rendered,
            (x, y)
        )


def draw_panel(rect, color=PANEL):

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=9
    )

    pygame.draw.rect(
        screen,
        GOLD_DARK,
        rect,
        1,
        border_radius=9
    )


def draw_button(
    rect,
    text,
    mouse_pos,
    enabled=True
):

    hovered = rect.collidepoint(mouse_pos)

    if not enabled:

        color = (48, 48, 57)
        text_color = MUTED

    elif hovered:

        color = BURGUNDY_HOVER
        text_color = WHITE

    else:

        color = BURGUNDY
        text_color = IVORY

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=6
    )

    pygame.draw.rect(
        screen,
        GOLD,
        rect,
        1,
        border_radius=6
    )

    draw_text(
        text,
        button_font,
        text_color,
        rect.centerx,
        rect.centery,
        center=True
    )


def draw_background():

    screen.fill(MIDNIGHT)

    pygame.draw.rect(
        screen,
        GOLD_DARK,
        (15, 15, WIDTH - 30, HEIGHT - 30),
        1,
        border_radius=8
    )

    pygame.draw.line(
        screen,
        GOLD_DARK,
        (60, 120),
        (1040, 120),
        1
    )

    pygame.draw.line(
        screen,
        GOLD_DARK,
        (60, 625),
        (1040, 625),
        1
    )


def draw_footer():

    draw_text(
        "AN INVESTIGATION GAME",
        small_font,
        MUTED,
        WIDTH // 2,
        650,
        center=True
    )


def draw_back_button(mouse_pos):

    draw_button(
        pygame.Rect(60, 35, 120, 38),
        "BACK",
        mouse_pos
    )


# =========================================================
# MAIN MENU
# =========================================================

def draw_menu(mouse_pos):

    draw_background()

    draw_text(
        "MIDNIGHT FILES",
        title_font,
        GOLD,
        WIDTH // 2,
        175,
        center=True
    )

    draw_text(
        "EVERY CLUE HAS A STORY.",
        subtitle_font,
        IVORY,
        WIDTH // 2,
        235,
        center=True
    )

    draw_text(
        "EVERY SUSPECT HAS A SECRET.",
        subtitle_font,
        MUTED,
        WIDTH // 2,
        270,
        center=True
    )

    draw_panel(
        (105, 165, 145, 145),
        NAVY
    )

    draw_text(
        "CASE FILE",
        small_font,
        GOLD,
        177,
        200,
        center=True
    )

    draw_text(
        "NO. 001",
        heading_font,
        IVORY,
        177,
        245,
        center=True
    )

    draw_panel(
        (850, 165, 145, 145),
        NAVY
    )

    draw_text(
        "STATUS",
        small_font,
        GOLD,
        922,
        200,
        center=True
    )

    draw_text(
        "CLASSIFIED",
        body_font,
        IVORY,
        922,
        245,
        center=True
    )

    draw_button(
        pygame.Rect(390, 355, 320, 52),
        "NEW CASE",
        mouse_pos
    )

    draw_button(
        pygame.Rect(390, 420, 320, 52),
        "CONTINUE",
        mouse_pos,
        enabled=False
    )

    draw_button(
        pygame.Rect(390, 485, 320, 52),
        "SETTINGS",
        mouse_pos
    )

    draw_button(
        pygame.Rect(390, 550, 320, 52),
        "EXIT",
        mouse_pos
    )

    draw_footer()


# =========================================================
# CASE SELECTION
# =========================================================

def draw_cases(mouse_pos):

    draw_background()

    draw_text(
        "SELECT YOUR CASE",
        heading_font,
        GOLD,
        WIDTH // 2,
        105,
        center=True
    )

    draw_text(
        "Choose an investigation to begin.",
        body_font,
        MUTED,
        WIDTH // 2,
        150,
        center=True
    )

    cases = [

        (
            pygame.Rect(175, 220, 750, 95),
            "CASE 01 | THE STOLEN LAPTOP",
            "DIFFICULTY: EASY"
        ),

        (
            pygame.Rect(175, 345, 750, 95),
            "CASE 02 | THE PHISHING TRAP",
            "DIFFICULTY: MEDIUM"
        ),

        (
            pygame.Rect(175, 470, 750, 95),
            "CASE 03 | BLACKWOOD MANSION",
            "DIFFICULTY: HARD"
        )

    ]

    for rect, name, difficulty in cases:

        draw_panel(
            rect,
            NAVY
        )

        if rect.collidepoint(mouse_pos):

            pygame.draw.rect(
                screen,
                GOLD,
                rect,
                2,
                border_radius=9
            )

        draw_text(
            name,
            body_font,
            IVORY,
            rect.x + 25,
            rect.y + 23
        )

        draw_text(
            difficulty,
            small_font,
            GOLD,
            rect.x + 25,
            rect.y + 58
        )

    draw_button(
        pygame.Rect(60, 615, 160, 42),
        "BACK",
        mouse_pos
    )

    draw_button(
        pygame.Rect(450, 615, 190, 42),
        "NOVA ASSISTANT",
        mouse_pos
    )

    draw_button(
        pygame.Rect(880, 615, 160, 42),
        "AI ARENA",
        mouse_pos
    )


# =========================================================
# CASE BRIEFING
# =========================================================

def draw_intro(mouse_pos):

    draw_background()

    case = get_active_case()

    if case is None:
        return

    draw_text(
        "CASE BRIEFING",
        heading_font,
        GOLD,
        WIDTH // 2,
        100,
        center=True
    )

    draw_panel(
        (150, 165, 800, 365),
        NAVY
    )

    draw_text(
        case.CASE_NAME,
        heading_font,
        IVORY,
        WIDTH // 2,
        210,
        center=True
    )

    draw_text(
        "LOCATION: " + str(case.LOCATION),
        small_font,
        GOLD,
        195,
        275
    )

    draw_text(
        "DIFFICULTY: " + str(case.DIFFICULTY),
        small_font,
        GOLD,
        195,
        305
    )

    draw_text(
        "CASE DESCRIPTION",
        body_font,
        IVORY,
        195,
        350
    )

    words = str(case.INTRODUCTION).split()

    line = ""
    y = 390

    for word in words:

        test = line + word + " "

        if body_font.size(test)[0] < 710:

            line = test

        else:

            if y <= 450:

                draw_text(
                    line,
                    small_font,
                    MUTED,
                    195,
                    y
                )

            y += 23
            line = word + " "

    if line and y <= 450:

        draw_text(
            line,
            small_font,
            MUTED,
            195,
            y
        )

    draw_text(
        "OBJECTIVE: " + str(case.OBJECTIVE),
        small_font,
        GOLD,
        195,
        485
    )

    draw_button(
        pygame.Rect(340, 565, 200, 48),
        "BEGIN INVESTIGATION",
        mouse_pos
    )

    draw_button(
        pygame.Rect(560, 565, 200, 48),
        "BACK",
        mouse_pos
    )


# =========================================================
# SETTINGS
# =========================================================

def draw_settings(mouse_pos):

    draw_background()

    draw_text(
        "SETTINGS",
        heading_font,
        GOLD,
        WIDTH // 2,
        160,
        center=True
    )

    draw_panel(
        (300, 230, 500, 230),
        NAVY
    )

    sound_status = (
        "ON" if sound_enabled else "OFF"
    )

    draw_text(
        "SOUND: " + sound_status,
        body_font,
        IVORY,
        WIDTH // 2,
        305,
        center=True
    )

    draw_button(
        pygame.Rect(390, 370, 320, 48),
        "TOGGLE SOUND",
        mouse_pos
    )

    draw_back_button(mouse_pos)


# =========================================================
# NOVA ASSISTANT
# =========================================================

def open_nova():

    global current_screen
    global previous_screen
    global nova_state

    previous_screen = current_screen

    try:

        nova_state = nova_screen.create_nova_state()

        current_screen = "nova"

        pygame.key.start_text_input()

        print("NOVA CHAT OPENED.")

    except Exception:

        print("\nERROR OPENING NOVA:")
        traceback.print_exc()


def close_nova():

    global current_screen

    pygame.key.stop_text_input()

    current_screen = previous_screen

    print("NOVA CHAT CLOSED.")


def draw_nova(mouse_pos):

    draw_background()

    if nova_state is None:
        return

    try:

        nova_screen.draw_nova_chat(
            screen,
            nova_state,
            WIDTH,
            HEIGHT
        )

        draw_back_button(mouse_pos)

    except Exception:

        print("\nERROR DRAWING NOVA:")
        traceback.print_exc()

        draw_text(
            "NOVA SCREEN ERROR",
            heading_font,
            GOLD,
            WIDTH // 2,
            300,
            center=True
        )

        draw_text(
            "Check the VS Code terminal.",
            body_font,
            IVORY,
            WIDTH // 2,
            350,
            center=True
        )


def send_nova_message():

    if nova_state is None:
        return

    case = get_active_case()

    if case is None:
        return

    try:

        with nova_state["lock"]:

            message = nova_state["input"].strip()

            if not message:
                return

            if nova_state["waiting"]:
                return

            nova_state["input"] = ""

        nova_screen.submit_message(
            nova_state,
            case,
            message
        )

    except Exception:

        print("\nERROR SENDING NOVA MESSAGE:")
        traceback.print_exc()


# =========================================================
# SCREEN NAVIGATION
# =========================================================

def go_to_screen(screen_name):

    global previous_screen
    global current_screen

    previous_screen = current_screen
    current_screen = screen_name


def return_to_previous_screen():

    global current_screen

    current_screen = previous_screen


# =========================================================
# INVESTIGATION NAVIGATION
# =========================================================

def handle_investigation_navigation(position):

    global current_screen
    global previous_screen

    try:

        result = investigation_screen.handle_investigation_click(
            position,
            investigation_state
        )

        print(
            "INVESTIGATION CLICK RESULT:",
            result
        )

        if result == "BACK":

            current_screen = "menu"

        elif result == "SUSPECTS":

            go_to_screen("suspects")

        elif result == "FORENSIC":

            go_to_screen("fingerprint")

        elif result == "ACCESS_LOGS":

            go_to_screen("access_logs")

        elif result == "CCTV":

            go_to_screen("cctv")

        elif result == "CORRELATION":

            go_to_screen("correlation")

        return result

    except Exception:

        print(
            "\nERROR IN INVESTIGATION CLICK HANDLER:"
        )

        traceback.print_exc()

        return None


# =========================================================
# CLICK HANDLING
# =========================================================

def handle_click(position):

    global current_screen
    global previous_screen
    global selected_case

    global investigation_state
    global suspect_state
    global fingerprint_state
    global access_log_state
    global cctv_state
    global correlation_state
    global algorithm_arena_state

    global running
    global sound_enabled

    x, y = position

    # -----------------------------------------------------
    # MAIN MENU
    # -----------------------------------------------------

    if current_screen == "menu":

        if pygame.Rect(
            390, 355, 320, 52
        ).collidepoint(x, y):

            current_screen = "cases"

        elif pygame.Rect(
            390, 485, 320, 52
        ).collidepoint(x, y):

            current_screen = "settings"

        elif pygame.Rect(
            390, 550, 320, 52
        ).collidepoint(x, y):

            running = False

    # -----------------------------------------------------
    # CASE SELECTION
    # -----------------------------------------------------

    elif current_screen == "cases":

        if pygame.Rect(
            60, 615, 160, 42
        ).collidepoint(x, y):

            current_screen = "menu"

        elif pygame.Rect(
            450, 615, 190, 42
        ).collidepoint(x, y):

            open_nova()

        elif pygame.Rect(
            175, 220, 750, 95
        ).collidepoint(x, y):

            select_case("case1")

        elif pygame.Rect(
            175, 345, 750, 95
        ).collidepoint(x, y):

            select_case("case2")

        elif pygame.Rect(
            175, 470, 750, 95
        ).collidepoint(x, y):

            select_case("case3")

        elif pygame.Rect(
            880, 615, 160, 42
        ).collidepoint(x, y):

            print("OPENING AI ALGORITHM ARENA...")

            previous_screen = "cases"

            algorithm_arena_state = (
                algorithm_arena_screen.create_algorithm_arena_state()
            )

            current_screen = "algorithm_arena"

    # -----------------------------------------------------
    # CASE BRIEFING
    # -----------------------------------------------------

    elif current_screen == "intro":

        if pygame.Rect(
            340, 565, 200, 48
        ).collidepoint(x, y):

            if selected_case is not None:

                case_manager.set_active_case(
                    selected_case
                )

                if reset_active_case():

                    create_case_screens()

                    current_screen = "investigation"

                    print(
                        "STARTING CASE:",
                        get_active_case().CASE_NAME
                    )

        elif pygame.Rect(
            560, 565, 200, 48
        ).collidepoint(x, y):

            current_screen = "cases"

    # -----------------------------------------------------
    # SETTINGS
    # -----------------------------------------------------

    elif current_screen == "settings":

        if pygame.Rect(
            60, 35, 120, 38
        ).collidepoint(x, y):

            current_screen = "menu"

        elif pygame.Rect(
            390, 370, 320, 48
        ).collidepoint(x, y):

            sound_enabled = not sound_enabled

    # -----------------------------------------------------
    # NOVA CHAT
    # -----------------------------------------------------

    elif current_screen == "nova":

        if pygame.Rect(
            60, 35, 120, 38
        ).collidepoint(x, y):

            close_nova()

        else:

            result = nova_screen.handle_nova_click(
                position,
                nova_state,
                WIDTH,
                HEIGHT
            )

            if result == "SEND":

                send_nova_message()

    # -----------------------------------------------------
    # INVESTIGATION
    # -----------------------------------------------------

    elif current_screen == "investigation":

        handle_investigation_navigation(position)

    # -----------------------------------------------------
    # SUSPECTS
    # -----------------------------------------------------

    elif current_screen == "suspects":

        try:

            result = suspect_screen.handle_suspect_click(
                position,
                suspect_state
            )

            if result == "BACK":

                return_to_previous_screen()

        except Exception:

            print("\nERROR IN SUSPECT SCREEN:")
            traceback.print_exc()

    # -----------------------------------------------------
    # FINGERPRINT ANALYSIS
    # -----------------------------------------------------

    elif current_screen == "fingerprint":

        try:

            result = fingerprint_screen.handle_fingerprint_click(
                position,
                fingerprint_state
            )

            if result == "BACK":

                return_to_previous_screen()

        except Exception:

            print("\nERROR IN FINGERPRINT SCREEN:")
            traceback.print_exc()

    # -----------------------------------------------------
    # ACCESS LOG ANALYSIS
    # -----------------------------------------------------

    elif current_screen == "access_logs":

        try:

            result = access_log_screen.handle_access_log_click(
                position,
                access_log_state
            )

            if result == "BACK":

                return_to_previous_screen()

        except Exception:

            print("\nERROR IN ACCESS LOG SCREEN:")
            traceback.print_exc()

    # -----------------------------------------------------
    # CCTV ANALYSIS
    # -----------------------------------------------------

    elif current_screen == "cctv":

        try:

            result = cctv_screen.handle_cctv_click(
                position,
                cctv_state
            )

            if result == "BACK":

                return_to_previous_screen()

        except Exception:

            print("\nERROR IN CCTV SCREEN:")
            traceback.print_exc()

    # -----------------------------------------------------
    # EVIDENCE CORRELATION
    # -----------------------------------------------------

    elif current_screen == "correlation":

        try:

            result = correlation_screen.handle_correlation_click(
                position,
                correlation_state
            )

            if result == "BACK":

                return_to_previous_screen()

        except Exception:

            print("\nERROR IN CORRELATION SCREEN:")
            traceback.print_exc()

    # -----------------------------------------------------
    # AI ALGORITHM ARENA
    # -----------------------------------------------------

    elif current_screen == "algorithm_arena":

        try:

            result = algorithm_arena_screen.handle_algorithm_arena_click(
                position,
                algorithm_arena_state
            )

            if result == "BACK":

                return_to_previous_screen()

        except Exception:

            print("\nERROR IN ALGORITHM ARENA:")
            traceback.print_exc()


# =========================================================
# SCREEN DRAWING
# =========================================================

def draw_screen_error():

    draw_background()

    draw_text(
        "SCREEN ERROR",
        heading_font,
        GOLD,
        WIDTH // 2,
        300,
        center=True
    )

    draw_text(
        "Check the VS Code terminal for details.",
        body_font,
        IVORY,
        WIDTH // 2,
        350,
        center=True
    )


def draw_current_screen(mouse_pos):

    try:

        # -------------------------------------------------
        # MAIN SCREENS
        # -------------------------------------------------

        if current_screen == "menu":

            draw_menu(mouse_pos)

        elif current_screen == "cases":

            draw_cases(mouse_pos)

        elif current_screen == "intro":

            draw_intro(mouse_pos)

        elif current_screen == "settings":

            draw_settings(mouse_pos)

        elif current_screen == "nova":

            draw_nova(mouse_pos)

        # -------------------------------------------------
        # INVESTIGATION
        # -------------------------------------------------

        elif current_screen == "investigation":

            investigation_screen.draw_investigation(
                screen,
                mouse_pos,
                investigation_state
            )

        # -------------------------------------------------
        # SUSPECTS
        # -------------------------------------------------

        elif current_screen == "suspects":

            suspect_screen.draw_suspects(
                screen,
                mouse_pos,
                suspect_state
            )

        # -------------------------------------------------
        # FINGERPRINT ANALYSIS
        # -------------------------------------------------

        elif current_screen == "fingerprint":

            fingerprint_screen.draw_fingerprint_analysis(
                screen,
                mouse_pos,
                fingerprint_state
            )

        # -------------------------------------------------
        # ACCESS LOG ANALYSIS
        # -------------------------------------------------

        elif current_screen == "access_logs":

            access_log_screen.draw_access_log_analysis(
                screen,
                mouse_pos,
                access_log_state
            )

        # -------------------------------------------------
        # CCTV ANALYSIS
        # -------------------------------------------------

        elif current_screen == "cctv":

            cctv_screen.draw_cctv_analysis(
                screen,
                mouse_pos,
                cctv_state
            )

        # -------------------------------------------------
        # EVIDENCE CORRELATION
        # -------------------------------------------------

        elif current_screen == "correlation":

            correlation_screen.draw_evidence_correlation(
                screen,
                mouse_pos,
                correlation_state
            )

        # -------------------------------------------------
        # AI ALGORITHM ARENA
        # -------------------------------------------------

        elif current_screen == "algorithm_arena":

            algorithm_arena_screen.draw_algorithm_arena(
                screen,
                algorithm_arena_state
            )

    except Exception:

        print(
            "\nERROR DRAWING SCREEN:",
            current_screen
        )

        traceback.print_exc()

        draw_screen_error()


# =========================================================
# KEYBOARD HANDLING
# =========================================================

def handle_keydown(event):

    global running
    global current_screen
    global previous_screen
    global correlation_state

    # -----------------------------------------------------
    # NOVA KEYBOARD CONTROLS
    # -----------------------------------------------------

    if current_screen == "nova":

        if event.key == pygame.K_ESCAPE:

            close_nova()

        elif nova_state is not None:

            result = nova_screen.handle_nova_key(
                event,
                nova_state
            )

            if result == "SEND":

                send_nova_message()

        return

    # -----------------------------------------------------
    # GENERAL ESCAPE
    # -----------------------------------------------------

    if event.key == pygame.K_ESCAPE:

        if current_screen == "menu":

            running = False

        elif current_screen in (
            "suspects",
            "fingerprint",
            "access_logs",
            "cctv",
            "correlation",
            "algorithm_arena"
        ):

            return_to_previous_screen()

        elif current_screen == "cases":

            current_screen = "menu"

        elif current_screen == "intro":

            current_screen = "cases"

        elif current_screen == "settings":

            current_screen = "menu"

        else:

            current_screen = "menu"

        return

    # -----------------------------------------------------
    # EVIDENCE CORRELATION SHORTCUT
    # -----------------------------------------------------

    if (
        event.key == pygame.K_c
        and current_screen == "investigation"
    ):

        print(
            "OPENING EVIDENCE CORRELATION..."
        )

        previous_screen = "investigation"

        correlation_state = (
            correlation_screen.create_correlation_state()
        )

        current_screen = "correlation"


# =========================================================
# MAIN GAME LOOP
# =========================================================

def main():

    global running

    try:

        while running:

            mouse_pos = pygame.mouse.get_pos()

            for event in pygame.event.get():

                # -----------------------------------------
                # EXIT
                # -----------------------------------------

                if event.type == pygame.QUIT:

                    running = False

                # -----------------------------------------
                # MOUSE CLICK
                # -----------------------------------------

                elif event.type == pygame.MOUSEBUTTONDOWN:

                    if event.button == 1:

                        handle_click(event.pos)

                # -----------------------------------------
                # NOVA SCROLLING
                # -----------------------------------------

                elif event.type == pygame.MOUSEWHEEL:

                    if (
                        current_screen == "nova"
                        and nova_state is not None
                    ):

                        viewport = pygame.Rect(
                            45,
                            85,
                            WIDTH - 90,
                            HEIGHT - 180
                        )

                        if viewport.collidepoint(mouse_pos):

                            nova_screen.handle_nova_scroll(
                                nova_state,
                                event.y,
                                WIDTH,
                                HEIGHT
                            )

                # -----------------------------------------
                # NOVA TEXT INPUT
                # -----------------------------------------

                elif event.type == pygame.TEXTINPUT:

                    if (
                        current_screen == "nova"
                        and nova_state is not None
                    ):

                        nova_screen.handle_nova_text_input(
                            event.text,
                            nova_state
                        )

                # -----------------------------------------
                # KEYBOARD
                # -----------------------------------------

                elif event.type == pygame.KEYDOWN:

                    handle_keydown(event)

            # ---------------------------------------------
            # DRAW
            # ---------------------------------------------

            draw_current_screen(mouse_pos)

            pygame.display.flip()

            clock.tick(FPS)

    except Exception:

        print("\nFATAL GAME ERROR:")
        traceback.print_exc()

    finally:

        pygame.key.stop_text_input()

        pygame.quit()


# =========================================================
# START GAME
# =========================================================

if __name__ == "__main__":

    main()
