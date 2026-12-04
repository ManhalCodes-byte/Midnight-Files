
from collections import deque
from heapq import heappush, heappop
from itertools import count


# ==================================================
# WEIGHTED INVESTIGATION GRAPH
# ==================================================
# Each connection has a movement cost.
# Lower cost = easier/faster investigation route.
#
# Format:
# "location": {"connected_location": cost}
# ==================================================

INVESTIGATION_GRAPH = {

    "computer_lab": {
        "main_corridor": 2,
        "security_room": 4,
        "evidence_lab": 7
    },

    "main_corridor": {
        "computer_lab": 2,
        "security_room": 2,
        "faculty_office": 3,
        "records_office": 5
    },

    "security_room": {
        "computer_lab": 4,
        "main_corridor": 2,
        "camera_archive": 2,
        "server_room": 4
    },

    "faculty_office": {
        "main_corridor": 3,
        "suspects_room": 2,
        "records_office": 2
    },

    "records_office": {
        "main_corridor": 5,
        "faculty_office": 2,
        "server_room": 2,
        "suspects_room": 4
    },

    "server_room": {
        "security_room": 4,
        "records_office": 2,
        "camera_archive": 3,
        "evidence_correlation": 5
    },

    "camera_archive": {
        "security_room": 2,
        "server_room": 3,
        "evidence_correlation": 3
    },

    "suspects_room": {
        "faculty_office": 2,
        "records_office": 4,
        "evidence_correlation": 3
    },

    "evidence_lab": {
        "computer_lab": 7,
        "fingerprint_lab": 2,
        "evidence_correlation": 4
    },

    "fingerprint_lab": {
        "evidence_lab": 2,
        "evidence_correlation": 2
    },

    "evidence_correlation": {
        "server_room": 5,
        "camera_archive": 3,
        "suspects_room": 3,
        "evidence_lab": 4,
        "fingerprint_lab": 2,
        "case_solved": 2
    },

    "case_solved": {
        "evidence_correlation": 2
    }
}


# ==================================================
# ADMISSIBLE HEURISTIC VALUES
# ==================================================
# These values are lower bounds on the remaining
# cost to reach case_solved.
#
# They are exact shortest remaining costs for
# this graph, so A* retains its optimality guarantee.
# ==================================================

HEURISTIC = {

    "computer_lab": 11,
    "main_corridor": 9,
    "security_room": 7,
    "faculty_office": 7,
    "records_office": 9,
    "server_room": 7,
    "camera_archive": 5,
    "suspects_room": 5,
    "evidence_lab": 6,
    "fingerprint_lab": 4,
    "evidence_correlation": 2,
    "case_solved": 0
}


# ==================================================
# COMMON HELPER FUNCTIONS
# ==================================================

def empty_result():

    return {
        "found": False,
        "path": [],
        "path_cost": None,
        "nodes_expanded": 0,
        "nodes_generated": 0,
        "max_frontier_size": 0
    }


def reconstruct_path(parent, goal):

    path = []
    node = goal

    while node is not None:
        path.append(node)
        node = parent[node]

    path.reverse()

    return path


def calculate_path_cost(graph, path):

    total_cost = 0

    for index in range(len(path) - 1):

        current = path[index]
        next_node = path[index + 1]

        total_cost += graph[current][next_node]

    return total_cost


def successful_result(
    graph,
    parent,
    goal,
    nodes_expanded,
    nodes_generated,
    max_frontier_size
):

    path = reconstruct_path(parent, goal)

    return {
        "found": True,
        "path": path,
        "path_cost": calculate_path_cost(graph, path),
        "nodes_expanded": nodes_expanded,
        "nodes_generated": nodes_generated,
        "max_frontier_size": max_frontier_size
    }


# ==================================================
# BREADTH-FIRST SEARCH (BFS)
# ==================================================
# Explores the graph level by level.
#
# BFS minimizes the number of edges.
# It does NOT guarantee minimum weighted cost.
# ==================================================

def bfs(graph, start, goal):

    if start not in graph or goal not in graph:
        return empty_result()

    frontier = deque([start])

    visited = {start}
    parent = {start: None}

    nodes_expanded = 0
    nodes_generated = 1
    max_frontier_size = 1

    while frontier:

        current = frontier.popleft()

        nodes_expanded += 1

        if current == goal:

            return successful_result(
                graph,
                parent,
                goal,
                nodes_expanded,
                nodes_generated,
                max_frontier_size
            )

        for neighbor in graph[current]:

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current

                frontier.append(neighbor)

                nodes_generated += 1

        max_frontier_size = max(
            max_frontier_size,
            len(frontier)
        )

    result = empty_result()

    result["nodes_expanded"] = nodes_expanded
    result["nodes_generated"] = nodes_generated
    result["max_frontier_size"] = max_frontier_size

    return result


# ==================================================
# DEPTH-FIRST SEARCH (DFS)
# ==================================================
# Explores one branch deeply before backtracking.
#
# DFS does not guarantee an optimal solution.
# ==================================================

def dfs(graph, start, goal):

    if start not in graph or goal not in graph:
        return empty_result()

    frontier = [start]

    visited = {start}
    parent = {start: None}

    nodes_expanded = 0
    nodes_generated = 1
    max_frontier_size = 1

    while frontier:

        current = frontier.pop()

        nodes_expanded += 1

        if current == goal:

            return successful_result(
                graph,
                parent,
                goal,
                nodes_expanded,
                nodes_generated,
                max_frontier_size
            )

        for neighbor in reversed(list(graph[current])):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current

                frontier.append(neighbor)

                nodes_generated += 1

        max_frontier_size = max(
            max_frontier_size,
            len(frontier)
        )

    result = empty_result()

    result["nodes_expanded"] = nodes_expanded
    result["nodes_generated"] = nodes_generated
    result["max_frontier_size"] = max_frontier_size

    return result


# ==================================================
# GREEDY BEST-FIRST SEARCH (GBFS)
# ==================================================
# Chooses the next node using:
#
# f(n) = h(n)
#
# It prioritizes estimated distance to the goal.
# It does not consider the cost already travelled.
# ==================================================

def gbfs(graph, start, goal, heuristic):

    if start not in graph or goal not in graph:
        return empty_result()

    frontier = []

    tie_breaker = count()

    heappush(
        frontier,
        (
            heuristic.get(start, float("inf")),
            next(tie_breaker),
            start
        )
    )

    visited = {start}
    parent = {start: None}

    nodes_expanded = 0
    nodes_generated = 1
    max_frontier_size = 1

    while frontier:

        _, _, current = heappop(frontier)

        nodes_expanded += 1

        if current == goal:

            return successful_result(
                graph,
                parent,
                goal,
                nodes_expanded,
                nodes_generated,
                max_frontier_size
            )

        for neighbor in graph[current]:

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current

                heappush(
                    frontier,
                    (
                        heuristic.get(
                            neighbor,
                            float("inf")
                        ),
                        next(tie_breaker),
                        neighbor
                    )
                )

                nodes_generated += 1

        max_frontier_size = max(
            max_frontier_size,
            len(frontier)
        )

    result = empty_result()

    result["nodes_expanded"] = nodes_expanded
    result["nodes_generated"] = nodes_generated
    result["max_frontier_size"] = max_frontier_size

    return result


# ==================================================
# A-STAR SEARCH (A*)
# ==================================================
# Uses:
#
# f(n) = g(n) + h(n)
#
# g(n) = actual cost from the starting node.
# h(n) = estimated remaining cost to the goal.
#
# With an admissible heuristic, A* finds an
# optimal path for this graph.
# ==================================================

def astar(graph, start, goal, heuristic):

    if start not in graph or goal not in graph:
        return empty_result()

    frontier = []

    tie_breaker = count()

    g_score = {
        start: 0
    }

    parent = {
        start: None
    }

    heappush(
        frontier,
        (
            heuristic.get(start, float("inf")),
            next(tie_breaker),
            start,
            0
        )
    )

    nodes_expanded = 0
    nodes_generated = 1
    max_frontier_size = 1

    while frontier:

        f_score, _, current, current_g = heappop(frontier)

        # Ignore outdated queue entries.
        if current_g != g_score.get(current):
            continue

        nodes_expanded += 1

        if current == goal:

            return successful_result(
                graph,
                parent,
                goal,
                nodes_expanded,
                nodes_generated,
                max_frontier_size
            )

        for neighbor, edge_cost in graph[current].items():

            tentative_g = g_score[current] + edge_cost

            if tentative_g < g_score.get(
                neighbor,
                float("inf")
            ):

                g_score[neighbor] = tentative_g
                parent[neighbor] = current

                h_score = heuristic.get(
                    neighbor,
                    float("inf")
                )

                new_f_score = tentative_g + h_score

                heappush(
                    frontier,
                    (
                        new_f_score,
                        next(tie_breaker),
                        neighbor,
                        tentative_g
                    )
                )

                nodes_generated += 1

        max_frontier_size = max(
            max_frontier_size,
            len(frontier)
        )

    result = empty_result()

    result["nodes_expanded"] = nodes_expanded
    result["nodes_generated"] = nodes_generated
    result["max_frontier_size"] = max_frontier_size

    return result


# ==================================================
# DISPLAY RESULTS
# ==================================================

def display_results(algorithm_name, result):

    print(
        f"\n========== {algorithm_name} RESULTS =========="
    )

    print("Solution Found:", result["found"])

    if result["found"]:
        print("Path:", " -> ".join(result["path"]))
    else:
        print("Path: No solution")

    print("Total Weighted Path Cost:", result["path_cost"])

    print("Nodes Expanded:", result["nodes_expanded"])

    print("Nodes Generated:", result["nodes_generated"])

    print(
        "Maximum Frontier Size:",
        result["max_frontier_size"]
    )

    print("=" * 48)


# ==================================================
# TEST ALL FOUR ALGORITHMS
# ==================================================

if __name__ == "__main__":

    start = "computer_lab"
    goal = "case_solved"

    print("\nMIDNIGHT FILES")
    print("WEIGHTED AI SEARCH COMPARISON")

    print("\nStarting Location:", start)
    print("Goal Location:", goal)
    print("Total Graph Locations:", len(INVESTIGATION_GRAPH))

    print("\nAll algorithms use the same investigation graph.")

    bfs_result = bfs(
        INVESTIGATION_GRAPH,
        start,
        goal
    )

    dfs_result = dfs(
        INVESTIGATION_GRAPH,
        start,
        goal
    )

    gbfs_result = gbfs(
        INVESTIGATION_GRAPH,
        start,
        goal,
        HEURISTIC
    )

    astar_result = astar(
        INVESTIGATION_GRAPH,
        start,
        goal,
        HEURISTIC
    )

    display_results("BFS", bfs_result)
    display_results("DFS", dfs_result)
    display_results("GBFS", gbfs_result)
    display_results("A*", astar_result)

    print("\nOPTIMAL PATH COST:", astar_result["path_cost"])
    print("A* provides the minimum weighted path cost.")
