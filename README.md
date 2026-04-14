# 🛡️ AI-Powered Cybersecurity Threat Detection System

## 📌 Project Overview

This project is an **AI-based cybersecurity threat detection system** that analyzes network traffic data to identify malicious activities such as intrusions, anomalies, and cyber attacks.

The system uses **Machine Learning models** to:

* Detect known attacks using classification
* Identify unknown threats using anomaly detection
* Generate real-time alerts similar to Security Operations Center (SOC) systems

---

## ❗ Problem Statement

Traditional cybersecurity systems rely on **rule-based detection**, which:

* Fails to detect unknown attacks (zero-day threats)
* Generates high false positives
* Cannot scale with large volumes of data

This project solves these issues by using **AI/ML techniques** to:

* Learn patterns from network data
* Detect anomalies automatically
* Provide intelligent threat detection

---

## 🌍 Industry Relevance

This system simulates real-world applications used in:

* 🏦 **Banking Systems** → Fraud detection
* 💻 **IT Companies** → Intrusion detection
* ☁️ **Cloud Platforms** → Network monitoring
* 📡 **SOC Teams** → Real-time threat analysis

Companies use similar systems for:

* Intrusion Detection Systems (IDS)
* Network Security Monitoring
* Malware Detection
* Behavioral Analysis

---

## ⚙️ Tech Stack

* **Programming Language:** Python

* **Libraries:**

  * Pandas
  * NumPy
  * Scikit-learn
  * Matplotlib
  * Seaborn

* **Machine Learning Models:**

  * Random Forest (Classification)
  * Isolation Forest (Anomaly Detection)

---

## 🧠 System Architecture

![Architecture](images/architecture.png)

---

## 📊 Dataset Details

* **Dataset Used:** NSL-KDD (Network Intrusion Detection Dataset)
* **Type:** Network traffic data
* **Features Include:**

  * Protocol type (TCP/UDP)
  * Source & destination bytes
  * Login attempts
  * Connection duration
  * Traffic count

### 🧩 Attack Types Simulated

* DoS (Denial of Service)
* Brute Force Attacks
* Anomaly / Unknown Attacks

---

## 🛠️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/ShrutiBachal/AI-Cybersecurity-Threat-Detection.git
cd AI-Cybersecurity-Threat-Detection
```

### 2️⃣ Create Virtual Environment

#### Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run the Project

```bash
python main.py
```

---

## 🔍 What the System Does

* Loads and preprocesses dataset
* Trains ML models
* Detects suspicious behavior
* Generates alerts
* Visualizes results

---

## 📈 Results

* Accuracy: ~85% – 95%
* Effective detection of known attacks
* Successful identification of anomalies

### 🚨 Sample Output

```
Accuracy: 0.91

Final Result: 🚨 ALERT: Threat Detected
```

---

## 📊 Visualizations

The system generates:

* Attack vs Normal distribution
* Feature importance
* Anomaly detection insights

---

## 📸 Screenshots

```
![Graph](outputs/graphs/distribution.png)
```

---

## 🚀 Key Features

* 🔹 Hybrid Detection System (Classification + Anomaly Detection)
* 🔹 Realistic SOC Alert Simulation
* 🔹 Modular Code Structure
* 🔹 Visualization of Cyber Threats
* 🔹 Beginner-Friendly Implementation

---

## 🧠 Learning Outcomes

Through this project, I learned:

* Machine Learning for cybersecurity
* Anomaly detection techniques
* Data preprocessing & feature engineering
* Building end-to-end ML pipelines
* Simulating real-world SOC systems
* Writing clean, modular, and production-style code

---

## 🔮 Future Improvements

* Real-time data streaming
* Deployment using Streamlit
* Integration with SIEM tools
* Deep Learning-based detection
* API-based alert system

---

## 👨‍💻 Author

**Your Name**

* GitHub: https://github.com/ShrutiBachal

---

## ⭐ If you found this project useful, please star the repo!
