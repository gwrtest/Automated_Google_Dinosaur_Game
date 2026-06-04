import time

from bot.game_controller import GameController
from bot.obstacle_detector import ObstacleDetector

from config.settings import JUMP_DELAY, LOOP_DELAY


class TRexBot:

    def __init__(self):
        self.running = True
        self.controller = GameController()
        self.detector = ObstacleDetector()

        self.last_jump_time = 0
        self.jump_cooldown = 0.22

    def run(self):
        self.controller.open_game()
        self.controller.click_game()

        self.controller.enable_light_mode()

        print("Starting game...")
        self.controller.start_game()

        print("Waiting for game to begin...")
        time.sleep(2)

        print("Calibrating...")
        self.detector.calibrate_ground()

        print("Bot running. Press CTRL + C to stop.")

        while self.running:
            try:
                current_time = time.time()

                if self.detector.detect_obstacle():
                    if current_time - self.last_jump_time > self.jump_cooldown:
                        print("Obstacle detected!")
                        self.controller.jump()
                        self.last_jump_time = current_time
                        time.sleep(JUMP_DELAY)

                time.sleep(LOOP_DELAY)

            except KeyboardInterrupt:
                print("\nBot stopped.")
                self.running = False

            except Exception as error:
                print(f"Error: {error}")
                time.sleep(0.2)