# PiProfiler: Raspberry Pi-based Laser Beam Profiler

An open-source, portable laser beam profiling and analysis system. By combining the high-resolution **Raspberry Pi High Quality (HQ) Camera**, 3D-printed custom mounting hardware, and Python-based image processing, PiProfiler captures real-time spatial intensity profiles of light beams.

---

## 📁 Repository Structure and 3D Printable STL Files

This repository contains:
1. **`BeamProfiler1_1.py`**: The core Python script that controls the Pi Camera, processes video frames, calculates profiles, and displays the interface.
2. **`HQCameraHolder.stl`**: Standard 3D printable mount designed to hold the Raspberry Pi HQ Camera board securely.
3. **`HQCameraHolder4MetricHoles.stl`**: A variant of the camera mount featuring 4 metric holes, optimized for attaching the system to optical tables, lab jacks, or breadboards.
4. **`ScreenHolder3.stl`**: A custom 3D-printable holder for a compact screen/display, allowing you to use the beam profiler as a standalone, screen-mounted unit.

---

## 🛠️ Hardware Requirements

- **Raspberry Pi** (supports Raspberry Pi 4B, 5, or Zero 2W running Bookworm OS).
- **Raspberry Pi High Quality (HQ) Camera** (paired with an appropriate C/CS-mount lens or neutral-density filters to prevent sensor saturation).
- **3D Printed Enclosures**: Print the STL files provided in this repository using PLA, PETG, or ABS.
- **Display Screen** (Optional, for mobile/standalone usage using the `ScreenHolder3.stl`).

---

## 🧠 Software Logic & Functionality

`BeamProfiler1_1.py` operates as follows:

1. **Camera Setup**: Initializes the camera system using the modern `picamera2` framework in still-capture configuration.
2. **Image Processing**:
   - Captures frames continuously into numpy arrays (`picam2.capture_array()`).
   - Converts frames from BGR to Grayscale using OpenCV.
3. **Intensity Calculations**:
   - Calculates the **Horizontal Intensity Profile** by averaging pixel intensities along columns: `np.mean(gray, axis=0)`.
   - Calculates the **Vertical Intensity Profile** by averaging pixel intensities along rows: `np.mean(gray, axis=1)`.
   - Normalizes these profiles relative to the image canvas dimensions for optimal display scale.
4. **Visualization**:
   - Plots the live camera feed under the high-contrast `inferno` colormap.
   - Overlays the **Horizontal Profile** as a blue line and the **Vertical Profile** as a red line.
   - Refreshes the plotted frame dynamically.

---

## 🚀 Setup & Installation

### 1. Enable Libcamera / Camera Interface
Make sure your Raspberry Pi has the camera enabled. Open your terminal and run:
```bash
sudo raspi-config
```
Navigate to **Interface Options** -> **Camera**, enable it, and restart.

### 2. Install Package Dependencies
Install the required packages using your package manager and `pip`:
```bash
pip install -r requirements.txt
```

> [!NOTE]
> On newer versions of Raspberry Pi OS (Bookworm), the `python3-picamera2` package is pre-installed or can be installed via `apt`:
> ```bash
> sudo apt update
> sudo apt install python3-picamera2
> ```

---

## 🎮 How to Run

Navigate to the directory and launch the profiler script:
```bash
python BeamProfiler1_1.py
```

### ⌨️ Interactive Controls (Press inside the plot window)
- **`s`**: Saves the current frame with its intensity profile overlay as a timestamped file (e.g., `beam_profile_20260623_120000.png`) in the root folder.
- **`q`**: Safely stops the camera and exits the program.
