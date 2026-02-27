import time

def countdown(minutes):
    total_seconds = minutes * 60
    while total_seconds>0:
        mins, secs = divmod(total_seconds, 60)
        timer = f"{int(mins):02d}:{int(secs):02d}"
        print("Time", timer, end = "\r")
    print("Time's up! Take a break!\n")

if __name__=="__main__":
    print("Pomodoro Timer Started!")
    countdown(0.1)
    print("5 Minute Break Starting...")
    countdown(0.1)
    print("Pomodoro Complete!")