# 🎓 Live Project Demonstration Guide
**Project:** PPE-Compliance Detector Across Camera Viewpoints  
**Domain:** Real-Time Computer Vision & Industrial Workplace Safety

---

## ⚡ How to Open and Run the Demo on Your PC

1. Open File Explorer and navigate to:
   ```
   ./
   ```
2. **Double-click [`streamlit run demo/app.py`](streamlit run demo/app.py)**
   - It will launch the application and open your browser automatically at `http://localhost:8501`.

---

## 📹 How to Use Your Laptop Webcam or Phone Camera for Live Demo

The app now supports **3 live camera options** in the left sidebar:

### Option 1: Live Laptop Webcam (Continuous Real-Time Feed)
1. In the sidebar under **"Select Video / Camera Source"**, choose:
   👉 **`💻 Live Laptop / USB Webcam`**
2. Check the box **`▶️ Start Live Camera Stream`**.
3. Your laptop webcam turns on immediately!
4. Stand in front of the camera (wear a helmet, cap, or high-vis jacket/vest if available).
5. The model localizes you in real time and displays your compliance badge (**COMPLIANT** or **VIOLATION**).

---

### Option 2: Browser Camera / Phone Camera (Snap Photo)
1. In the sidebar, choose:
   👉 **`📸 Browser / Phone Camera (Snap)`**
2. Click **"Take photo from camera"**.
3. It snaps a live frame directly through Chrome/Edge and runs detection immediately.

---

### Option 3: Use Your Phone as a Wireless Surveillance Camera (Over WiFi)
If you want to hold your phone and point it from different angles (e.g. from above to show an overhead view):
1. Install any free IP camera app on your Android or iPhone:
   - **Android:** "IP Webcam" by Pavel Khlebovich (from Play Store).
   - **iPhone:** "EpocCam" or "IP Camera Lite" (from App Store).
2. Connect your phone and laptop to the **same WiFi network** (or your phone's Mobile Hotspot).
3. Tap "Start Server" in the app. It will show an IP address like:
   `http://192.168.1.15:8080/video`
4. In the demo dashboard sidebar, choose **`📱 Wireless Phone IP Camera (WiFi Stream)`**, enter that URL, and check **`▶️ Connect to Phone Camera`**!
5. Now you can move your phone high up to simulate an overhead CCTV camera live in front of the professors!

---

## 🗣️ Demonstration Script for Professors

1. **Start with Frontal View (Eye-Level):**
   > *"Professors, here is our live detector running on the camera feed. Under frontal, eye-level viewing, the model localizes the worker and verifies PPE compliance."*
2. **Demonstrate the Angle / Viewpoint Drop:**
   - In the sidebar under **"Apply Camera Vantage Point"**, change from **Frontal** to **"Overhead / Ceiling-Mounted (Pitch 75°)"** (or physically angle your phone camera from high above pointing down).
   > *"Now, when the vantage point shifts to overhead—which is how cameras are mounted on construction cranes and warehouse ceilings—the detector degrades:*  
   > *1. **Aspect ratio collapses** from a tall rectangle to a circular top-down shape, causing IoU misses.*  
   > *2. **Occlusion:** The helmet brim hides the safety vest from above, triggering false missing-vest safety violations.*  
   > *This proves the real-world viewpoint generalisation gap."*
3. **Show the mAP-Drop Report:**
   - Double-click **`python reports/cross_viewpoint_map_drop.py`** to show the generated bar charts and tables.
