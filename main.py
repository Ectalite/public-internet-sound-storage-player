import random
import requests
import pygame
import io

BASE_URL = "https://piss-api.towbinr.workers.dev/api"
ORIGIN = "https://publicinternetsoundstorage.net"

HEADERS = {
    "Origin": ORIGIN,
    "User-Agent": "Mozilla/5.0"
}

pygame.mixer.init()


def get_count():
    response = requests.get(
        f"{BASE_URL}/count",
        headers=HEADERS,
        timeout=15
    )
    response.raise_for_status()

    data = response.json()
    return data if isinstance(data, int) else data["count"]


def download_audio(number):
    response = requests.get(
        f"{BASE_URL}/audio/{number}",
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()
    return response.content


def main():
    count = get_count()
    print(f"Found {count} audio files.")

    while True:
        try:
            # Select a random audio file
            number = random.randint(1, count)
            print(f"\nDownloading audio #{number}...")

            audio_data = download_audio(number)

            # Load audio directly into pygame
            audio = pygame.mixer.Sound(io.BytesIO(audio_data))

            print(f"Playing audio #{number}...")
            audio.play()

            # Wait until playback finishes
            while pygame.mixer.get_busy():
                pygame.time.wait(100)

            print("Finished! Getting another random audio...")

        except KeyboardInterrupt:
            print("\nStopping playback.")
            break

        except Exception as e:
            print(f"Error: {e}")
            pygame.time.wait(2000)


if __name__ == "__main__":
    main()
