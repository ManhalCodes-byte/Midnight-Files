
import pygame
import time

from ai import search_algorithms


# ==================================================
# OPTIONAL MATPLOTLIB SUPPORT
# ==================================================

MATPLOTLIB_AVAILABLE = False

try:
    import matplotlib
    matplotlib.use("Agg")

    from matplotlib.figure import Figure
    from matplotlib.backends.backend_agg import FigureCanvasAgg

    MATPLOTLIB_AVAILABLE = True

except ImportError:
    MATPLOTLIB_AVAILABLE = False


# ==================================================
# COLORS — CINEMATIC DETECTIVE THEME
# ==================================================

MIDNIGHT = (15, 20, 34)
NAVY = (23, 28, 46)
PANEL = (31, 38, 57)

BURGUNDY = (105, 48, 65)
BURGUNDY_HOVER = (139, 62, 78)

GOLD = (197, 164, 109)
IVORY = (238, 232, 218)
MUTED = (155, 160, 174)
GREEN = (105, 170, 130)
RED = (190, 100, 100)

pygame.font.init()

TITLE_FONT = pygame.font.SysFont("georgia", 30, bold=True)
SUBTITLE_FONT = pygame.font.SysFont("arial", 17)
BODY_FONT = pygame.font.SysFont("consolas", 16)
SMALL_FONT = pygame.font.SysFont("arial", 13)


# ==================================================
# BENCHMARK SETTINGS
# ==================================================

START_NODE = "computer_lab"
GOAL_NODE = "case_solved"

BENCHMARK_RUNS = 500

ALGORITHM_ORDER = ["BFS", "DFS", "GBFS", "A*"]


# ==================================================
# ALGORITHM EXPLANATIONS
# ==================================================

ALGORITHM_EXPLANATIONS = {
    "BFS": (
        "Explores nodes level by level. Finds the fewest edges, "
        "but not necessarily the cheapest weighted path."
    ),

    "DFS": (
        "Explores one branch deeply before backtracking. "
        "Does not guarantee the shortest or cheapest path."
    ),

    "GBFS": (
        "Selects the node with the lowest heuristic h(n). "
        "Can be fast, but does not guarantee an optimal path."
    ),

    "A*": (
        "Combines actual cost g(n) and estimated cost h(n). "
        "Optimal when its heuristic is admissible."
    )
}


# ==================================================
# STATE
# ==================================================

def create_algorithm_arena_state():

    return {
        "results": {},
        "benchmarked": False,
        "chart_surface": None,
        "chart_error": None,
        "message": "RUN THE ALGORITHM BENCHMARK TO COMPARE RESULTS."
    }


# ==================================================
# ALGORITHM DEFINITIONS
# ==================================================

def get_algorithms():

    graph = search_algorithms.INVESTIGATION_GRAPH
    heuristic = search_algorithms.HEURISTIC

    return {
        "BFS": lambda: search_algorithms.bfs(
            graph,
            START_NODE,
            GOAL_NODE
        ),

        "DFS": lambda: search_algorithms.dfs(
            graph,
            START_NODE,
            GOAL_NODE
        ),

        "GBFS": lambda: search_algorithms.gbfs(
            graph,
            START_NODE,
            GOAL_NODE,
            heuristic
        ),

        "A*": lambda: search_algorithms.astar(
            graph,
            START_NODE,
            GOAL_NODE,
            heuristic
        )
    }


# ==================================================
# OPTIMALITY EVALUATION
# ==================================================

def evaluate_optimality(results):

    astar_result = results["A*"]

    optimal_cost = (
        astar_result["path_cost"]
        if astar_result["found"]
        else None
    )

    for name, result in results.items():

        if not result["found"]:

            result["optimality_note"] = "No solution"

        elif name == "A*":

            result["optimality_note"] = "Optimal"

        else:

            result["optimality_note"] = "Not guaranteed"

        result["matches_optimal_cost"] = (
            result["found"]
            and optimal_cost is not None
            and result["path_cost"] == optimal_cost
        )

    return results


# ==================================================
# BENCHMARK
# ==================================================

def run_benchmark():

    algorithms = get_algorithms()

    results = {}

    for name, algorithm in algorithms.items():

        final_result = None

        start_time = time.perf_counter()

        for _ in range(BENCHMARK_RUNS):

            final_result = algorithm()

        end_time = time.perf_counter()

        average_time = (
            (end_time - start_time) / BENCHMARK_RUNS
        ) * 1000

        results[name] = {
            **final_result,
            "execution_time_ms": average_time
        }

    results = evaluate_optimality(results)

    return results


# ==================================================
# MATPLOTLIB PERFORMANCE CHART
# ==================================================

def create_performance_chart(results):

    if not MATPLOTLIB_AVAILABLE:
        return None

    figure = Figure(
        figsize=(9.2, 0.95),
        dpi=100,
        facecolor="#171c2e"
    )

    canvas = FigureCanvasAgg(figure)

    algorithms = ALGORITHM_ORDER

    path_costs = [
        results[name]["path_cost"] or 0
        for name in algorithms
    ]

    expanded = [
        results[name]["nodes_expanded"]
        for name in algorithms
    ]

    execution_times = [
        results[name]["execution_time_ms"]
        for name in algorithms
    ]

    axes = figure.subplots(1, 3)

    chart_data = [
        (
            axes[0],
            path_costs,
            "WEIGHTED PATH COST",
            "#c5a46d"
        ),

        (
            axes[1],
            expanded,
            "NODES EXPANDED",
            "#8b6275"
        ),

        (
            axes[2],
            execution_times,
            "AVERAGE TIME (MS)",
            "#69aa82"
        )
    ]

    for axis, values, heading, color in chart_data:

        axis.set_facecolor("#1f2639")

        axis.bar(
            algorithms,
            values,
            color=color,
            width=0.55
        )

        axis.set_title(
            heading,
            color="#eee8da",
            fontsize=8,
            pad=4
        )

        axis.tick_params(
            axis="x",
            colors="#eee8da",
            labelsize=8
        )

        axis.tick_params(
            axis="y",
            colors="#9ba0ae",
            labelsize=7
        )

        axis.grid(
            axis="y",
            alpha=0.15
        )

        for spine in axis.spines.values():
            spine.set_color("#3f4658")

    figure.tight_layout(pad=0.8)

    canvas.draw()

    image_string = bytes(canvas.buffer_rgba())

    image_surface = pygame.image.fromstring(
        image_string,
        canvas.get_width_height(),
        "RGBA"
    )

    return image_surface.convert_alpha()


# ==================================================
# DRAW HELPERS
# ==================================================

def draw_text(surface, text, font, color, x, y):

    image = font.render(
        str(text),
        True,
        color
    )

    surface.blit(image, (x, y))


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
        border_radius=7
    )

    pygame.draw.rect(
        surface,
        GOLD,
        rect,
        1,
        border_radius=7
    )

    image = SUBTITLE_FONT.render(
        text,
        True,
        IVORY
    )

    surface.blit(
        image,
        image.get_rect(center=rect.center)
    )


# ==================================================
# DRAW RESULTS TABLE
# ==================================================

def draw_results_table(surface, state, width):

    panel = pygame.Rect(
        35,
        195,
        width - 70,
        175
    )

    pygame.draw.rect(
        surface,
        NAVY,
        panel,
        border_radius=10
    )

    pygame.draw.rect(
        surface,
        GOLD,
        panel,
        1,
        border_radius=10
    )

    headings = [
        ("ALGORITHM", 55),
        ("COST", 205),
        ("EXPANDED", 285),
        ("GENERATED", 390),
        ("FRONTIER", 505),
        ("TIME MS", 620),
        ("OPTIMALITY", 755),
        ("MATCH", 925)
    ]

    for heading, x in headings:

        draw_text(
            surface,
            heading,
            SMALL_FONT,
            GOLD,
            x,
            207
        )

    pygame.draw.line(
        surface,
        GOLD,
        (50, 232),
        (width - 50, 232),
        1
    )

    if not state["benchmarked"]:

        draw_text(
            surface,
            "No benchmark results yet.",
            SUBTITLE_FONT,
            MUTED,
            55,
            265
        )

        draw_text(
            surface,
            "Select RUN BENCHMARK to begin.",
            SUBTITLE_FONT,
            IVORY,
            55,
            295
        )

        return

    for index, name in enumerate(ALGORITHM_ORDER):

        result = state["results"][name]

        y = 242 + index * 30

        is_optimal = (
            name == "A*"
            and result["found"]
        )

        color = GREEN if is_optimal else IVORY

        values = [
            (name, 55),
            (result["path_cost"], 205),
            (result["nodes_expanded"], 285),
            (result["nodes_generated"], 390),
            (result["max_frontier_size"], 505),
            (f'{result["execution_time_ms"]:.5f}', 620),
            (result["optimality_note"], 755),
            (
                "YES" if result["matches_optimal_cost"] else "NO",
                925
            )
        ]

        for value, x in values:

            draw_text(
                surface,
                value,
                SMALL_FONT,
                color if x in (55, 755, 925) else IVORY,
                x,
                y
            )

        pygame.draw.line(
            surface,
            PANEL,
            (50, y + 24),
            (width - 50, y + 24),
            1
        )


# ==================================================
# DRAW ALGORITHM COMPARISON PANEL
# ==================================================

def draw_comparison_panel(surface, state, width):

    panel = pygame.Rect(
        35,
        380,
        width - 70,
        120
    )

    pygame.draw.rect(
        surface,
        NAVY,
        panel,
        border_radius=10
    )

    pygame.draw.rect(
        surface,
        GOLD,
        panel,
        1,
        border_radius=10
    )

    draw_text(
        surface,
        "HOW THE SEARCH ALGORITHMS WORK",
        SUBTITLE_FONT,
        GOLD,
        55,
        388
    )

    for index, name in enumerate(ALGORITHM_ORDER):

        y = 410 + index * 19

        draw_text(
            surface,
            name,
            SMALL_FONT,
            GOLD,
            55,
            y
        )

        draw_text(
            surface,
            ALGORITHM_EXPLANATIONS[name],
            SMALL_FONT,
            IVORY,
            115,
            y
        )

    if state["benchmarked"]:

        astar = state["results"]["A*"]

        if astar["found"]:

            insight = (
                f"RESULT: A* achieved weighted cost "
                f"{astar['path_cost']} using f(n) = g(n) + h(n)."
            )

        else:

            insight = "RESULT: A* did not find a solution."

        draw_text(
            surface,
            insight,
            SMALL_FONT,
            GREEN,
            55,
            485
        )

    else:

        draw_text(
            surface,
            "A* evaluates both the cost already travelled and the estimated remaining cost.",
            SMALL_FONT,
            MUTED,
            55,
            485
        )


# ==================================================
# DRAW CHART AREA
# ==================================================

def draw_chart_area(surface, state, width):

    chart_panel = pygame.Rect(
        35,
        510,
        width - 70,
        130
    )

    pygame.draw.rect(
        surface,
        NAVY,
        chart_panel,
        border_radius=10
    )

    pygame.draw.rect(
        surface,
        GOLD,
        chart_panel,
        1,
        border_radius=10
    )

    draw_text(
        surface,
        "PERFORMANCE VISUALIZATION",
        SUBTITLE_FONT,
        GOLD,
        55,
        515
    )

    if not state["benchmarked"]:

        draw_text(
            surface,
            "Charts will appear after the benchmark.",
            SMALL_FONT,
            MUTED,
            55,
            565
        )

        return

    chart = state["chart_surface"]

    if chart is not None:

        chart_rect = chart.get_rect(
            center=(width // 2, 578)
        )

        surface.blit(
            chart,
            chart_rect
        )

    elif not MATPLOTLIB_AVAILABLE:

        draw_text(
            surface,
            "Matplotlib is not installed.",
            SUBTITLE_FONT,
            RED,
            55,
            560
        )

        draw_text(
            surface,
            "Install it using: pip install matplotlib",
            SMALL_FONT,
            IVORY,
            55,
            585
        )

    else:

        draw_text(
            surface,
            state["chart_error"] or "Chart could not be generated.",
            SMALL_FONT,
            RED,
            55,
            565
        )


# ==================================================
# DRAW ARENA
# ==================================================

def draw_algorithm_arena(surface, state):

    width, height = surface.get_size()

    mouse_pos = pygame.mouse.get_pos()

    surface.fill(MIDNIGHT)

    # Header

    draw_text(
        surface,
        "AI ALGORITHM ARENA",
        TITLE_FONT,
        GOLD,
        40,
        20
    )

    draw_text(
        surface,
        "WEIGHTED SEARCH PERFORMANCE COMPARISON",
        SUBTITLE_FONT,
        MUTED,
        42,
        58
    )

    pygame.draw.line(
        surface,
        GOLD,
        (40, 85),
        (width - 40, 85),
        1
    )

    # Controls

    run_button = pygame.Rect(
        40,
        100,
        230,
        40
    )

    back_button = pygame.Rect(
        width - 210,
        100,
        170,
        40
    )

    draw_button(
        surface,
        run_button,
        "RUN BENCHMARK",
        mouse_pos
    )

    draw_button(
        surface,
        back_button,
        "BACK",
        mouse_pos
    )

    draw_text(
        surface,
        state["message"],
        SMALL_FONT,
        MUTED,
        40,
        155
    )

    draw_results_table(
        surface,
        state,
        width
    )

    draw_comparison_panel(
        surface,
        state,
        width
    )

    draw_chart_area(
        surface,
        state,
        width
    )

    # Footer

    draw_text(
        surface,
        "500 runs per algorithm | Same weighted graph | Same start and goal",
        SMALL_FONT,
        MUTED,
        40,
        650
    )

    draw_text(
        surface,
        "Frontier size is a memory-use proxy, not measured RAM.",
        SMALL_FONT,
        MUTED,
        40,
        672
    )


# ==================================================
# CLICK HANDLER
# ==================================================

def handle_algorithm_arena_click(position, state):

    run_button = pygame.Rect(
        40,
        100,
        230,
        40
    )

    back_button = pygame.Rect(
        890,
        100,
        170,
        40
    )

    # RUN BENCHMARK

    if run_button.collidepoint(position):

        try:

            state["results"] = run_benchmark()

            state["chart_surface"] = create_performance_chart(
                state["results"]
            )

            state["chart_error"] = None
            state["benchmarked"] = True

            state["message"] = (
                "WEIGHTED SEARCH BENCHMARK COMPLETED."
            )

            print("\n===== AI ALGORITHM ARENA =====")

            for name in ALGORITHM_ORDER:

                result = state["results"][name]

                print(f"\n{name}")

                print(
                    "Path:",
                    " -> ".join(result["path"])
                )

                print(
                    "Weighted Path Cost:",
                    result["path_cost"]
                )

                print(
                    "Nodes Expanded:",
                    result["nodes_expanded"]
                )

                print(
                    "Nodes Generated:",
                    result["nodes_generated"]
                )

                print(
                    "Maximum Frontier:",
                    result["max_frontier_size"]
                )

                print(
                    "Average Time:",
                    f'{result["execution_time_ms"]:.5f} ms'
                )

                print(
                    "Optimality:",
                    result["optimality_note"]
                )

            print(
                "\nOPTIMAL WEIGHTED COST:",
                state["results"]["A*"]["path_cost"]
            )

            print("==============================\n")

        except Exception as error:

            state["message"] = f"BENCHMARK ERROR: {error}"

            import traceback
            traceback.print_exc()

        return None

    # BACK

    if back_button.collidepoint(position):

        return "BACK"

    return None
