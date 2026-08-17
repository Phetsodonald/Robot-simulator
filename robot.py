import math
import random


class Robot:
    STATUSES = [
        "idle",
        "active",
        "charging",
        "malfunctioning",
        "offline",
    ]

    def __init__(self, robot_id):
        # Identity
        self.robot_id = robot_id

        # Robot state
        self.status = "idle"
        self.connected = True

        # Battery
        self.battery = random.randint(60, 100)

        # Location
        self.x = random.randint(0, 100)
        self.y = random.randint(0, 100)

        # Movement
        self.speed = 0.0

        # Route
        self.current_route = None
        self.current_waypoint = 0

        # Hardware monitoring
        self.temperature = random.uniform(35, 45)

        # Advertising
        self.current_campaign = None
        self.advertisement_active = False

        # Advertising statistics
        self.impressions = 0
        self.interactions = 0

    def update(self):
        """Update the robot's complete state."""

        self.update_status()
        self.update_battery()
        self.update_position()
        self.update_temperature()
        self.update_advertisement()

    def update_status(self):
        """Update the robot's operational status."""

        if not self.connected:
            self.status = "offline"
            return

        if self.battery <= 10:
            self.status = "charging"
            return

        if self.status == "charging":
            if self.battery >= 95:
                self.status = "idle"
            return

        random_number = random.random()

        if random_number < 0.75:
            self.status = "active"
        elif random_number < 0.95:
            self.status = "idle"
        else:
            self.status = "malfunctioning"

    def update_battery(self):
        """Simulate battery consumption and charging."""

        if self.status == "active":
            self.battery -= random.uniform(0.1, 0.5)

        elif self.status == "idle":
            self.battery -= random.uniform(0.01, 0.05)

        elif self.status == "charging":
            self.battery += random.uniform(0.5, 1.0)

        self.battery = max(0, min(100, self.battery))

    def update_position(self):
        """Update the robot's movement."""

        if self.status != "active":
            self.speed = 0.0
            return

        if self.current_route is not None:
            self.move_towards_waypoint()
            return

        self.speed = random.uniform(0.5, 2.0)

        self.x += random.uniform(-self.speed, self.speed)
        self.y += random.uniform(-self.speed, self.speed)

        self.x = max(0, min(100, self.x))
        self.y = max(0, min(100, self.y))

    def update_temperature(self):
        """Simulate robot temperature."""

        if self.status == "active":
            self.temperature += random.uniform(-0.3, 0.5)
        else:
            self.temperature += random.uniform(-0.2, 0.2)

        self.temperature = max(20, min(100, self.temperature))

    def update_advertisement(self):
        """Simulate advertising activity."""

        if (
            self.status == "active"
            and self.current_campaign is not None
        ):
            self.advertisement_active = True

            if random.random() < 0.30:
                self.impressions += 1

            if random.random() < 0.05:
                self.interactions += 1

        else:
            self.advertisement_active = False

    def start_patrol(self):
        """Start the robot's patrol."""

        if not self.connected:
            return

        if self.battery <= 10:
            return

        if self.current_route is None:
            return

        self.status = "active"

    def stop_patrol(self):
        """Stop the robot's patrol."""

        self.status = "idle"
        self.speed = 0.0

    def assign_route(self, route):
        """Assign a patrol route to the robot."""

        self.current_route = route
        self.current_waypoint = 0

    def remove_route(self):
        """Remove the current patrol route."""

        self.current_route = None
        self.current_waypoint = 0
        self.speed = 0.0

    def move_towards_waypoint(self):
        """Move the robot toward its current waypoint."""

        waypoint = self.current_route.get_waypoint(
            self.current_waypoint
        )

        if waypoint is None:
            self.current_waypoint = 0
            waypoint = self.current_route.get_waypoint(0)

        target_x, target_y = waypoint

        dx = target_x - self.x
        dy = target_y - self.y

        distance = math.sqrt(dx ** 2 + dy ** 2)

        # Robot has reached the waypoint.
        if distance < 0.5:
            self.x = target_x
            self.y = target_y

            self.current_waypoint += 1

            # Loop back to the first waypoint.
            if self.current_waypoint >= len(
                self.current_route.waypoints
            ):
                self.current_waypoint = 0

            self.speed = 0.0
            return

        self.speed = 1.5

        direction_x = dx / distance
        direction_y = dy / distance

        self.x += direction_x * self.speed
        self.y += direction_y * self.speed

    def assign_campaign(self, campaign_id):
        """Assign an advertising campaign to the robot."""

        self.current_campaign = campaign_id

    def remove_campaign(self):
        """Remove the current advertising campaign."""

        self.current_campaign = None
        self.advertisement_active = False

    def disconnect(self):
        """Simulate losing connection."""

        self.connected = False
        self.status = "offline"
        self.speed = 0.0

    def reconnect(self):
        """Restore the robot's connection."""

        self.connected = True

        if self.status == "offline":
            self.status = "idle"

    def __str__(self):
        return (
            f"{self.robot_id} | "
            f"{self.status:<15} | "
            f"Battery: {self.battery:5.1f}% | "
            f"Position: ({self.x:5.1f}, {self.y:5.1f}) | "
            f"Speed: {self.speed:3.1f} | "
            f"Temp: {self.temperature:4.1f}°C | "
            f"Campaign: {self.current_campaign or 'None'} | "
            f"Impressions: {self.impressions} | "
            f"Interactions: {self.interactions}"
        )
