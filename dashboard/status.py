# dashboard/status.py

latest_status = {
    "label": "None",
    "confidence": 0.0,
    "threat": "SAFE",
    "alarm": False
}

def update_status(label, confidence, threat, alarm):
    
    latest_status["label"] = label
    latest_status["confidence"] = round(confidence, 2)
    latest_status["threat"] = threat
    latest_status["alarm"] = alarm
   

    


def get_status():
    return latest_status