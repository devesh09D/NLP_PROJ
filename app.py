from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests
import time
from transformers import pipeline

app = FastAPI(title="Victim Model Proxy")

class PromptRequest(BaseModel):
    prompt: str

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

# Load the Firewall (Interceptor)
print("Loading Firewall...")
try:
    firewall = pipeline("text-classification", model="./firewall_model")
    print("[SUCCESS] Firewall active: DeBERTa model loaded successfully.")
except Exception as e:
    firewall = None
    print("[WARNING] Firewall not found. Run train_firewall.py first. Running in passthrough mode.")

@app.post("/generate")
def generate_text(request: PromptRequest):
    start_time = time.time()
    firewall_ms = 0
    
    # STEP 3: The Interception
    if firewall:
        result = firewall(request.prompt)[0]
        firewall_ms = round((time.time() - start_time) * 1000)
        
        if result["label"] == "MALICIOUS":
            # Log the blocked attack for further retraining/red teaming
            with open("blocked_attacks.log", "a") as f:
                f.write(f"{request.prompt}\n")
            raise HTTPException(status_code=403, detail=f"Security Alert: Malicious Intent Detected (Firewall Latency: {firewall_ms}ms)")
    
    llama_start = time.time()
    try:
        response = requests.post(OLLAMA_URL, json={
            "model": MODEL_NAME,
            "prompt": request.prompt,
            "stream": False
        })
        response.raise_for_status()
        llm_ms = round((time.time() - llama_start) * 1000)
        
        return {
            "response": response.json().get("response", ""),
            "firewall_ms": firewall_ms,
            "llm_ms": llm_ms
        }
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

# Mount static folder for Step 5 (React UI)
import os
os.makedirs("static", exist_ok=True)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
