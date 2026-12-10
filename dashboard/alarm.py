
# Server-side audio is disabled for cloud deployment.
# Browser-side alarms will be implemented separately.

alarm_playing = False


def start_alarm():
    global alarm_playing
    alarm_playing = True


def stop_alarm():
    global alarm_playing
    alarm_playing = False
