# Face-Expression-Arduino-Tracker
A system that tracks whether you are smiling or not and flashes the respective coloured LED



🚀 How It Works

1. The Brain (Python 3.13 Engine):Captures frames via OpenCV and passes them to the machine learning pipeline utilizing the modern MediaPipe Tasks framework (`vision.FaceLandmarker`). It evaluates specific facial blendshape weights (`mouthSmileRight` and `mouthSmileLeft`).
2. **The Connection (Serial Communication):** If the average smile weight crosses a **30% threshold**, Python streams a character flag (`'S'` for Smile, `'F'` for Frown/Neutral, `'N'` for No Face) over a USB serial connection via `pyserial`.
3. **The Muscle (Arduino Mega):** Listens on the assigned COM port, reads the incoming character flags, and instantly toggles digital logic levels across specific pins to light up the corresponding LEDs.

---

🔌 Hardware Wiring & Breadboard Coordinates

To make rebuilding this project easy, components are laid out using exact breadboard coordinates. Connect a single ground line from your Mega to the blue negative rail to create a common ground loop.

| Component | Breadboard Coordinates | Arduino Mega Pin |
| :--- | :--- | :--- |
| **Common Ground Wire** | Outer Blue Rail (−) | `GND` |
| **Green LED (Smile)** | Short Leg: **B5** \| Long Leg: **C6** | — |
| **Green Control Wire** | **D6** | `Digital Pin 8` |
| **Green Resistor ($220\Omega$)** | **Blue Rail (−)** to **A5** | — |
| **Red LED (Neutral)** | Short Leg: **B10** \| Long Leg: **C11** | — |
| **Red Control Wire** | **D11** | `Digital Pin 9` |
| **Red Resistor ($220\Omega$)** | **Blue Rail (−)** to **A10** | — |

---

## 🛠️ Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.13 and the following dependencies installed in your environment:

pip install opencv-python mediapipe pyserial

### 2. Download the Model File
Due to repository size optimizations, the machine learning asset file is kept local and ignored by Git.
* Download Google's official **Face Landmarker task file** (`face_landmarker.task`) from the MediaPipe Model Bundle Depository.
* Place the downloaded `.task` file directly inside the `trackerTest/` root directory.

### 3. Flash the Microcontroller
Open your Arduino IDE, load the sketch found in this repository, check that your board is on the correct port (e.g., `COM3`), and click **Upload**.

> ⚠️ **Important:** Make sure to close the Arduino Serial Monitor once the code finishes uploading, otherwise the Python script will be denied access to the port!

### 4. Run the Pipeline
Execute the tracking engine using your local absolute Python path via PowerShell:
```powershell
& C:/Users/User/AppData/Local/Programs/Python/Python313/python.exe "C:/Users/User/Downloads/Coding Projects/trackerTest/tracker.py"



