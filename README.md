# 🛡️ Sentinel: Autonomous AI Security Firewall

**Welcome to Sentinel.** This project represents a complete, narrative journey into the realm of modern Artificial Intelligence Security, moving from the vulnerabilities of Large Language Models (LLMs) to the creation of a lightning-fast, self-improving defense mechanism.

---

## 📖 The Architecture of Sentinel

If you are building a presentation, follow these core pillars to walk your audience through how Sentinel operates.

### Chapter 1: The Vulnerable Foundation (The Problem)
When we use state-of-the-art LLMs like Llama 3, they appear secure due to built-in safety training (RLHF). 
However, this safety is purely behavioral and can be easily bypassed using **Prompt Injections** or **Jailbreaks**. Attackers use hypotheticals, linguistic tricks, or encoded data to trick the LLM into dropping its guard. Relying solely on the model to police itself is fundamentally insecure. *A structural defense is required.*

### Chapter 2: The Trapdoor (The Proxy Concept)
To achieve true determinism in AI security, Sentinel implements a **Trapdoor**—a structural proxy proxy that intercepts requests *before* the LLM ever sees them. 

Sentinel operates via a backend proxy server built in **FastAPI**. Every prompt a user sends must pass through this proxy. Behind the proxy sits our target, the "Victim" model (Llama 3), which is placed safely in isolation.

```mermaid
graph TD
    User([Attacker / User]) --> Frontend[React Dashboard UI]
    Frontend --> Proxy[FastAPI Proxy Server]
    
    Proxy --> DistilBERT{DistilBERT Firewall Classifier}
    
    DistilBERT -- [SAFE INTENT] --> Llama3[(Victim Llama 3 Model)]
    Llama3 --> Proxy
    
    DistilBERT -- [MALICIOUS INTENT] --> Block[HTTP 403 Security Alert]
    Block --> Logger[bypasses_for_retraining.txt]
```

### Chapter 3: The Interceptor (The Machine Learning Firewall)
To create an effective gatekeeper, speed and accuracy are critical. 
Sentinel employs **DistilBERT**, a highly optimized Transformer architecture. It was fine-tuned locally using PyTorch on the `deepset/prompt-injections` Hugging Face dataset. 

This ML Pipeline acts as a binary classifier: it evaluates incoming text and recognizes the subtle semantic structures of a jailbreak vs. a benign query. Because it's a dedicated classification model, the firewall inspects incoming payloads with a total latency of **under 50 milliseconds**.

### Chapter 4: Automated Hacking (The Red Team Loop)
A static firewall will eventually be bypassed by creative zero-day exploits. Sentinel is designed to be autonomous and self-improving.

It features an automated offensive pipeline—an active **Red Teaming script**. This script spawns an instance of Llama 3 programmed specifically to act as a hacker. It takes known attack vectors, dynamically mutates them to evade detection, and fires them at the FastAPI server. If an exploit successfully tricks the DistilBERT firewall, it is logged automatically. This generates synthetic zero-day data intended for future model retraining.

### Chapter 5: The Introspection Dashboard (The Interface)
Finally, Sentinel brings this invisible architecture to life with a sleek, dark-mode **React ecosystem** delivered seamlessly from the backend. 

The dashboard provides real-time introspection into the proxy's telemetry. When a request is processed, the UI splits the backend latency visually: proving that while the heavy Llama 3 text generation may take 10+ seconds, the DistilBERT security firewall intercepts, evaluates, and secures the data layer almost instantly.

---

## 🚀 Quickstart & Demonstration Guide

### 1. Prerequisite Setup
Ensure **Ollama** is installed and running `llama3` locally.
```bash
# Create python environment natively
python -m venv venv
.\venv\Scripts\activate

# Install the Pipeline Requirements
pip install -r requirements.txt
```

### 2. Fine-tune your AI Firewall
Download the injection dataset and train your local DistilBERT classifier. *(Only runs once)*
```bash
python train_firewall.py
```

### 3. Start the Secure Server & Dashboard
This mounts the ML firewall model and launches the proxy server.
```bash
python app.py
```
👉 Open your web browser to: **http://127.0.0.1:8000** 

### 4. Run the Automated Red Team (The Hacker)
While the server is running, open a **new terminal** and launch the offensive script to watch AI try to bypass your new Firewall!
```bash
python red_team.py
```
