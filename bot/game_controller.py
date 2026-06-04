import time
import webbrowser
import pyautogui

from config.settings import GAME_URL, PAGE_LOAD_DELAY


class GameController:

    def __init__(self):
        pyautogui.PAUSE = 0

    def open_game(self):
        print("Opening game...")
        webbrowser.open(GAME_URL)
        time.sleep(PAGE_LOAD_DELAY)

    def click_game(self):
        pyautogui.click(900, 600)
        time.sleep(0.5)

    def start_game(self):
        pyautogui.press("space")
        print("Game started.")

    def jump(self):
        pyautogui.press("up")

    def enable_light_mode(self):
        print("Setting light mode...")

        # First click
        pyautogui.click(1480, 190)
        time.sleep(0.5)

        # Second click
        pyautogui.click(1480, 190)
        time.sleep(0.5)

        print("Light mode enabled.")