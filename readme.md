# Hand Gesture Recognition System

A real-time hand gesture recognition application built with Python, OpenCV, MediaPipe, and PyQt5.

## Overview

This project implements a hand gesture recognition system that can detect and classify various hand gestures in real-time using computer vision techniques. The application provides a user-friendly interface for interacting with the gesture recognition system.

## Features

- Real-time hand detection and tracking
- Finger counting and gesture recognition
- Support for image, video, and webcam input
- User-friendly GUI built with PyQt5
- Displays both original and processed images
- Shows detection information (number of hands, fingers, recognized gestures)

## Requirements

- Python 3.7+
- OpenCV
- PyQt5
- MediaPipe
- NumPy

## Installation

1. Clone this repository:
   ```
   git clone https://github.com/yourusername/hand-gesture-recognition.git
   cd hand-gesture-recognition
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the main application:
```
python main.py
```

### Interface Options

- **Open Image**: Load an image file for gesture recognition
- **Open Video**: Load a video file for continuous gesture recognition
- **Open Camera**: Use your webcam for real-time gesture recognition

## Project Structure

- `main.py`: Entry point of the application
- `ui/main_window.py`: PyQt5 GUI implementation
- `utils/hand_detector.py`: Hand detection and gesture recognition implementation
- `resources/`: Contains resource files used by the application

## Supported Gestures

The system can recognize various hand gestures including:
- Fist (0 fingers)
- Pointing (1 finger - index)
- Peace sign / Victory (2 fingers - index and middle)
- Three fingers
- Open palm (5 fingers)
- And more based on finger count

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- MediaPipe for the hand tracking solution
- OpenCV community for computer vision tools
- PyQt5 for the GUI framework