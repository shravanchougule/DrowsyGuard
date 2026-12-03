"""Audio alert controller for DrowsyGuard Phase 4."""
from pathlib import Path
import time

try:
    import pygame
except ImportError:
    pygame = None


class AlarmController:
    def __init__(self, sound_path=None, cooldown_seconds=2.5, volume=0.85):
        root = Path(__file__).resolve().parent
        self.sound_path = Path(sound_path) if sound_path else root / "assets" / "alarm.wav"
        self.cooldown_seconds = float(cooldown_seconds)
        self.last_triggered = float("-inf")
        self.sound = None
        self.enabled = False

        if pygame is None:
            print("WARNING: pygame is not installed; audio alerts are disabled.")
            print("Install it with: python -m pip install pygame")
            return

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            if self.sound_path.is_file():
                self.sound = pygame.mixer.Sound(str(self.sound_path))
                self.sound.set_volume(max(0.0, min(1.0, float(volume))))
                self.enabled = True
            else:
                print(f"WARNING: Alarm sound not found: {self.sound_path}")
        except Exception as exc:
            print(f"WARNING: Audio could not be initialized: {exc}")

    def trigger(self):
        """Play the alarm if enabled and the cooldown has elapsed."""
        if not self.enabled:
            return False
        now = time.monotonic()
        if now - self.last_triggered < self.cooldown_seconds:
            return False
        try:
            self.sound.play()
            self.last_triggered = now
            return True
        except Exception as exc:
            print(f"WARNING: Could not play alarm: {exc}")
            return False

    def close(self):
        if self.sound is not None:
            try:
                self.sound.stop()
            except Exception:
                pass
