import pygame

pygame.mixer.init()

pygame.mixer.music.load(r"C:\PublicSafetyAI\assests\alarm.mp3")

alarm_playing = False


def start_alarm():
    global alarm_playing

    if not alarm_playing:
        pygame.mixer.music.play(-1)  # loop forever
        alarm_playing = True


def stop_alarm():
    global alarm_playing

    if alarm_playing:
        pygame.mixer.music.stop()
        alarm_playing = False