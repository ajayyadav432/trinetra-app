# TRINETRA 👁️

**TRINETRA** (Sanskrit for "Third Eye") is an autonomous Dark Web Threat Intelligence and Deanonymization Platform. It is designed to track cybercriminals, leak brokers, and illegal market vendors operating on the Tor network by exploiting their technical OPSEC failures and analyzing their behavioral linguistics.

Instead of trying to break Tor's encryption, TRINETRA finds the human errors behind the infrastructure.

## ✨ Core Features

*   **Autonomous Dark Web Scanning ("The Eye")**: 
    Rides on top of a local Tor proxy to actively scan and probe `.onion` hidden services. It checks for exposed sensitive paths (like `/.git/config` or `/server-status`), misconfigured TLS certificates leaking clearnet IPs, and missing security headers.
*   **Intelligence Extraction & Correlation ("The Brain")**: 
    Automatically harvests indicators of compromise (IOCs) such as Bitcoin/Monero wallets, PGP public keys, email addresses, and Telegram handles from dark web pages. It correlates these identifiers across different marketplaces and forums to link multiple aliases to the same human operator.
*   **Stylometric Persona Linking ("The Third Eye")**: 
    When technical OPSEC is flawless, TRINETRA falls back to Natural Language Processing (NLP). The stylometry engine analyzes forum posts to extract subconscious linguistic fingerprints (function word frequencies, sentence lengths, punctuation habits) to mathematically prove that two different handles are operated by the same person.
*   **Continuous Monitoring**: 
    Uses a background scheduler (`apscheduler`) to continuously monitor targets, rotating mirrors, and tracking new leaks automatically.

## 🛠️ Technology Stack

*   **Backend**: Python 3.12+, Flask
*   **Database**: SQLite via Flask-SQLAlchemy
*   **Networking**: Tor (SOCKS5 proxy via `requests[socks]`)
*   **Scheduling**: APScheduler

## 🚀 Installation & Setup

### 1. Prerequisites
You must have the **Tor** background service installed and running on your machine. TRINETRA does *not* use the Tor Browser, but rather routes traffic through the Tor daemon's SOCKS5 proxy.

On Debian/Ubuntu:
```bash
sudo apt update
sudo apt install tor
sudo systemctl enable --now tor
```
*(Ensure Tor is running and listening on the default port `127.0.0.1:9050`)*

### 2. Setup the Application
Clone the repository and set up a Python virtual environment:

```bash
git clone https://github.com/ajayyadav432/trinetra-app.git
cd trinetra-app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Seed Demo Data (Optional but Recommended)
TRINETRA includes a comprehensive fictional dark web ecosystem (Obsidian Bay market, GrimFork forum, etc.) for testing and demonstration purposes without needing to scan live illegal targets.

```bash
python seed.py
```
*Note: If `trinetra.db` already exists, you will need to delete it before re-seeding.*

### 4. Run the Server
Start the Flask application:

```bash
python app.py
```

## 💻 Usage

1. Open your browser and navigate to: `http://127.0.0.1:8080`
2. **Default Login Credentials:**
   * **Username:** `admin`
   * **Password:** `admin`
3. Navigate to **Scans > New Scan**, enter a `.onion` address, and click "Deploy Scanner" to watch TRINETRA actively probe the target over the Tor network.
4. Explore the **Stylometry** tab to see behavioral NLP persona linking in action.

## ⚠️ Disclaimer
TRINETRA is built for educational, threat intelligence, and authorized security research purposes. Active scanning of infrastructure (even on the dark web) may be considered hostile by the target administrators. Ensure you have the proper authorization before deploying the scanner against real-world targets. The default data provided by `seed.py` is entirely fictional.
