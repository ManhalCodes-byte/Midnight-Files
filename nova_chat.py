
import pygame
import requests
import threading


API_URL = "http://127.0.0.1:8000/nova/chat"

MIDNIGHT = (15, 20, 34)
NAVY = (23, 28, 46)
PANEL = (31, 38, 57)
BURGUNDY = (105, 48, 65)
BURGUNDY_HOVER = (139, 62, 78)
GOLD = (197, 164, 109)
IVORY = (226, 217, 201)
WHITE = (245, 245, 245)
GREY = (155, 160, 175)
RED = (210, 100, 100)


# ==================================================
# NOVA STATE
# ==================================================

def create_nova_state():

    return {
        "messages": [
            {
                "role": "assistant",
                "content": (
                    "Hello, Detective. I'm NOVA, your investigation "
                    "assistant. Ask me about your case, evidence, "
                    "suspects or search algorithms."
                )
            }
        ],
        "input": "",
        "waiting": False,
        "error": "",
        "scroll": 0,
        "lock": threading.Lock()
    }


# ==================================================
# CASE INFORMATION
# ==================================================

def get_case_context(case):

    case_id = getattr(case, "CASE_ID", "CASE_01")

    evidence = []
    analyses = []

    case_status = getattr(case, "CASE_STATUS", {})

    if isinstance(case_status, dict):

        evidence = case_status.get("collected_evidence", [])

        if case_status.get("fingerprint_analyzed"):
            analyses.append("Fingerprint analysis")

        if case_status.get("access_logs_analyzed"):
            analyses.append("Access log analysis")

        if case_status.get("cctv_analyzed"):
            analyses.append("CCTV analysis")

    return {
        "case_id": case_id,
        "evidence_collected": evidence,
        "analysis_completed": analyses
    }


# ==================================================
# API REQUEST
# ==================================================

def send_request(state, case, message):

    context = get_case_context(case)

    payload = {
        "player_message": message,
        "case_id": context["case_id"],
        "evidence_collected": context["evidence_collected"],
        "analysis_completed": context["analysis_completed"]
    }

    try:

        response = requests.post(
            API_URL,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        reply = data.get(
            "response",
            data.get(
                "assistant_message",
                "I could not generate a response. Please try again."
            )
        )

        with state["lock"]:

            state["messages"].append({
                "role": "assistant",
                "content": str(reply)
            })

            state["waiting"] = False
            state["error"] = ""

            state["scroll"] = 0

    except requests.exceptions.RequestException as error:

        with state["lock"]:

            state["messages"].append({
                "role": "assistant",
                "content": (
                    "I cannot reach the investigation server. "
                    "Please check that the NOVA backend is running."
                )
            })

            state["waiting"] = False
            state["error"] = str(error)
            state["scroll"] = 0

    except Exception as error:

        with state["lock"]:

            state["messages"].append({
                "role": "assistant",
                "content": (
                    "An unexpected error occurred. Please try again."
                )
            })

            state["waiting"] = False
            state["error"] = str(error)
            state["scroll"] = 0


# ==================================================
# SUBMIT MESSAGE
# ==================================================

def submit_message(state, case, message):

    message = message.strip()

    if not message:
        return

    with state["lock"]:

        if state["waiting"]:
            return

        state["messages"].append({
            "role": "user",
            "content": message
        })

        state["waiting"] = True
        state["error"] = ""
        state["scroll"] = 0

    thread = threading.Thread(
        target=send_request,
        args=(state, case, message),
        daemon=True
    )

    thread.start()


# ==================================================
# TEXT WRAPPING
# ==================================================

def wrap_text(text, font, max_width):

    words = str(text).split()

    lines = []
    current_line = ""

    for word in words:

        test_line = (
            current_line + " " + word
            if current_line
            else word
        )

        if font.size(test_line)[0] <= max_width:

            current_line = test_line

        else:

            if current_line:
                lines.append(current_line)

            current_line = word

    if current_line:
        lines.append(current_line)

    return lines or [""]


# ==================================================
# CHAT LAYOUT
# ==================================================

def get_chat_viewport(width, height):

    return pygame.Rect(
        45,
        85,
        width - 90,
        height - 180
    )


def build_message_layout(messages, font, width):

    layout = []

    y = 0

    for message in messages:

        role = message.get("role", "assistant")

        content = message.get("content", "")

        lines = wrap_text(
            content,
            font,
            width - 55
        )

        line_height = font.get_linesize()

        bubble_height = max(
            55,
            len(lines) * line_height + 28
        )

        layout.append({
            "role": role,
            "lines": lines,
            "y": y,
            "height": bubble_height
        })

        y += bubble_height + 15

    return layout, y


def get_scroll_limit(content_height, viewport_height):

    return max(
        0,
        content_height - viewport_height
    )


# ==================================================
# SCROLLING
# ==================================================

def handle_nova_scroll(state, direction, width, height):

    viewport = get_chat_viewport(width, height)

    font = pygame.font.SysFont("georgia", 19)

    with state["lock"]:
        messages = list(state["messages"])

    layout, content_height = build_message_layout(
        messages,
        font,
        viewport.width - 30
    )

    limit = get_scroll_limit(
        content_height,
        viewport.height - 20
    )

    with state["lock"]:

        state["scroll"] -= direction * 45

        state["scroll"] = max(
            0,
            min(state["scroll"], limit)
        )


# ==================================================
# DRAW NOVA CHAT
# ==================================================

def draw_nova_chat(screen, state, width, height):

    title_font = pygame.font.SysFont(
        "georgia",
        34,
        bold=True
    )

    font = pygame.font.SysFont(
        "georgia",
        19
    )

    small_font = pygame.font.SysFont(
        "arial",
        15
    )

    # TITLE

    title = title_font.render(
        "NOVA  |  INVESTIGATION ASSISTANT",
        True,
        GOLD
    )

    screen.blit(title, (45, 25))

    # CHAT VIEWPORT

    viewport = get_chat_viewport(width, height)

    pygame.draw.rect(
        screen,
        PANEL,
        viewport,
        border_radius=12
    )

    with state["lock"]:

        messages = list(state["messages"])

        waiting = state["waiting"]

        current_input = state["input"]

        scroll = state["scroll"]

    layout, content_height = build_message_layout(
        messages,
        font,
        viewport.width - 30
    )

    scroll_limit = get_scroll_limit(
        content_height,
        viewport.height - 20
    )

    scroll = max(
        0,
        min(scroll, scroll_limit)
    )

    with state["lock"]:
        state["scroll"] = scroll

    # CLIP MESSAGES INSIDE CHAT PANEL

    old_clip = screen.get_clip()

    screen.set_clip(viewport)

    for item in layout:

        bubble_y = (
            viewport.y
            + 10
            + item["y"]
            - scroll
        )

        if bubble_y + item["height"] < viewport.y:
            continue

        if bubble_y > viewport.bottom:
            continue

        is_user = item["role"] == "user"

        bubble_width = viewport.width - 55

        bubble_x = viewport.x + 15

        if is_user:

            bubble_color = BURGUNDY
            text_color = WHITE

        else:

            bubble_color = NAVY
            text_color = IVORY

        bubble_rect = pygame.Rect(
            bubble_x,
            bubble_y,
            bubble_width,
            item["height"]
        )

        pygame.draw.rect(
            screen,
            bubble_color,
            bubble_rect,
            border_radius=10
        )

        text_y = bubble_y + 13

        for line in item["lines"]:

            rendered = font.render(
                line,
                True,
                text_color
            )

            screen.blit(
                rendered,
                (bubble_x + 15, text_y)
            )

            text_y += font.get_linesize()

    screen.set_clip(old_clip)

    # SCROLLBAR

    if content_height > viewport.height - 20:

        track = pygame.Rect(
            viewport.right - 10,
            viewport.y + 10,
            4,
            viewport.height - 20
        )

        pygame.draw.rect(
            screen,
            NAVY,
            track,
            border_radius=3
        )

        thumb_height = max(
            35,
            int(
                track.height
                * track.height
                / content_height
            )
        )

        thumb_y = track.y + int(
            (track.height - thumb_height)
            * scroll
            / max(1, scroll_limit)
        )

        pygame.draw.rect(
            screen,
            GOLD,
            pygame.Rect(
                track.x,
                thumb_y,
                track.width,
                thumb_height
            ),
            border_radius=3
        )

    # INPUT AREA

    input_rect = pygame.Rect(
        45,
        height - 75,
        width - 220,
        48
    )

    pygame.draw.rect(
        screen,
        NAVY,
        input_rect,
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        GOLD,
        input_rect,
        1,
        border_radius=8
    )

    shown_input = current_input

    while (
        font.size(shown_input)[0]
        > input_rect.width - 25
    ):

        shown_input = shown_input[1:]

    if shown_input:

        input_surface = font.render(
            shown_input,
            True,
            WHITE
        )

    else:

        input_surface = font.render(
            "Type your message to NOVA...",
            True,
            GREY
        )

    screen.blit(
        input_surface,
        (
            input_rect.x + 12,
            input_rect.y + 13
        )
    )

    # SEND BUTTON

    send_rect = pygame.Rect(
        width - 155,
        height - 75,
        110,
        48
    )

    pygame.draw.rect(
        screen,
        BURGUNDY,
        send_rect,
        border_radius=8
    )

    send_text = font.render(
        "SEND",
        True,
        WHITE
    )

    screen.blit(
        send_text,
        (
            send_rect.centerx - send_text.get_width() // 2,
            send_rect.centery - send_text.get_height() // 2
        )
    )

    # WAITING STATUS

    if waiting:

        status = small_font.render(
            "NOVA is analysing your message...",
            True,
            GOLD
        )

        screen.blit(
            status,
            (width - 360, 25)
        )


# ==================================================
# SEND BUTTON CLICK HANDLER
# ==================================================

def handle_nova_click(position, state, width=1100, height=700):

    send_rect = pygame.Rect(
        width - 155,
        height - 75,
        110,
        48
    )

    if send_rect.collidepoint(position):

        with state["lock"]:

            if not state["input"].strip():
                return False

            if state["waiting"]:
                return False

        # IMPORTANT:
        # Do not clear the input here.
        # main.py will call send_nova_message(),
        # which reads and clears the message safely.

        return "SEND"

    return False


# ==================================================
# TEXT INPUT HANDLER
# ==================================================

def handle_nova_text_input(text, state):

    with state["lock"]:

        if state["waiting"]:
            return

        if len(state["input"]) < 300:

            state["input"] += text


# ==================================================
# KEYBOARD HANDLER
# ==================================================

def handle_nova_key(event, state):

    with state["lock"]:

        if state["waiting"]:
            return None

        if event.key == pygame.K_BACKSPACE:

            state["input"] = state["input"][:-1]

            return None

        if event.key in (
            pygame.K_RETURN,
            pygame.K_KP_ENTER
        ):

            if state["input"].strip():

                return "SEND"

    return None
