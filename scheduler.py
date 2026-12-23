"""Task scheduler: orders tasks by dependencies, then priority."""
import heapq


def schedule(tasks):
    """tasks: {name: (priority, [dependencies])}; lower number = more urgent.

    Returns a list of names. Raises ValueError on unknown or circular dependencies.
    Time: O((V + E) + V log V).
    """
    waiting = {name: 0 for name in tasks}       # unfinished dependencies
    unlocks = {name: [] for name in tasks}      # graph: dependency -> tasks
    for name, (_, deps) in tasks.items():
        for dep in deps:
            if dep not in tasks:
                raise ValueError(f"Unknown dependency: {dep}")
            unlocks[dep].append(name)
            waiting[name] += 1

    ready = [(tasks[n][0], n) for n in tasks if waiting[n] == 0]
    heapq.heapify(ready)                        # min-heap on priority
    order = []
    while ready:
        _, name = heapq.heappop(ready)
        order.append(name)
        for nxt in unlocks[name]:
            waiting[nxt] -= 1
            if waiting[nxt] == 0:
                heapq.heappush(ready, (tasks[nxt][0], nxt))

    if len(order) != len(tasks):
        raise ValueError("Circular dependency")
    return order


if __name__ == "__main__":
    demo = {
        "design": (1, []),
        "database": (2, ["design"]),
        "api": (1, ["database"]),
        "docs": (3, ["design"]),
        "deploy": (1, ["api"]),
    }
    print(" -> ".join(schedule(demo)))
