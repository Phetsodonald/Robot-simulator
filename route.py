class Route:
    def __init__(self, route_id, name, waypoints):
        self.route_id = route_id
        self.name = name
        self.waypoints = waypoints

    def get_waypoint(self, index):
        """Return a waypoint by its index."""

        if index >= len(self.waypoints):
            return None

        return self.waypoints[index]

    def __str__(self):
        return (
            f"{self.route_id} | "
            f"{self.name} | "
            f"Waypoints: {len(self.waypoints)}"
        )
