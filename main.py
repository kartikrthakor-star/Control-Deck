
from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from pycaw.pycaw import AudioUtilities
import subprocess
import ctypes
import comtypes

# USE THE FOLLOWING 3 COMMANDS TO START THE BACKEND SERVER:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
# .\.venv\Scripts\Activate.ps1
# python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

app = FastAPI(title="Control Deck")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class ActionRequest(BaseModel):
    action: str


def press_media_key(key):
    ctypes.windll.user32.keybd_event(key, 0, 0, 0)
    ctypes.windll.user32.keybd_event(key, 0, 2, 0)


def get_volume_controller():
    comtypes.CoInitialize()
    device = AudioUtilities.GetSpeakers()
    return device.EndpointVolume


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/status")
def status():
    return {
        "connection": "connected",
        "pc": "online",
        "project": "Control Deck"
    }


@app.post("/action")
def run_action(request: ActionRequest):

    launch_actions = {
        "discord": ["cmd", "/c", "start", "", "discord:"],
        "spotify": ["cmd", "/c", "start", "", "spotify:"],
        "steam": ["cmd", "/c", "start", "", "steam:"],
        "brave": ["cmd", "/c", "start", "", "brave"],

        "cs2": ["cmd", "/c", "start", "", "steam://run/730"],
        "gta": ["cmd", "/c", "start", "", "steam://run/3240220"],
        "warzone": ["cmd", "/c", "start", "", "steam://run/1938090"]
    }

    # Website shortcuts: open directly in Brave on the PC
    website_actions = {
        "youtube": "https://www.youtube.com/",
        "reddit": "https://www.reddit.com/?feed=home",
        "faceit": "https://www.faceit.com/en/home",
        "gmail": "https://mail.google.com/mail/u/0/#inbox"
    }

    media_actions = {
        "previous": 0xB1,
        "playpause": 0xB3,
        "next": 0xB0
    }

    volume_actions = {
        "mute": "mute",
        "volumeUp": "up",
        "volumeDown": "down"
    }

    action = request.action

    try:
        if action in launch_actions:
            subprocess.Popen(launch_actions[action], shell=False)

        elif action in website_actions:
            subprocess.Popen(
                [
                    "cmd",
                    "/c",
                    "start",
                    "",
                    "brave",
                    website_actions[action]
                ],
                shell=False
            )

        elif action in media_actions:
            press_media_key(media_actions[action])

        elif action in volume_actions:
            volume = get_volume_controller()

            if action == "mute":
                volume.SetMute(not volume.GetMute(), None)

            elif action == "volumeUp":
                current = volume.GetMasterVolumeLevelScalar()
                volume.SetMasterVolumeLevelScalar(
                    min(1.0, current + 0.05),
                    None
                )

            elif action == "volumeDown":
                current = volume.GetMasterVolumeLevelScalar()
                volume.SetMasterVolumeLevelScalar(
                    max(0.0, current - 0.05),
                    None
                )

        else:
            raise HTTPException(
                status_code=400,
                detail="Unknown action"
            )

        return {
            "success": True,
            "action": action
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )