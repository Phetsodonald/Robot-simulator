import time

from robot import Robot
from route import Route


def main():
    route = Route(
        "ROUTE-001",
        "Shopping Centre Patrol",
        [
            (10, 10),
            (30, 10),
            (50, 25),
            (70, 40),
            (80, 70),
            (50, 80),
            (20, 60),
        ],
    )

    robot = Robot("RBT-001")

    robot.assign_route(route)
    robot.start_patrol()

    while True:
        robot.update()

        print(
            f"{robot.robot_id} | "
            f"Position: "
            f"({robot.x:.1f}, {robot.y:.1f}) | "
            f"Waypoint: {robot.current_waypoint} | "
            f"Speed: {robot.speed:.1f} | "
            f"Status: {robot.status}"
        )

        time.sleep(1)


if __name__ == "__main__":
    main()
