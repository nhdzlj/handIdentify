import sys
import cv2
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, QLabel, 
                             QVBoxLayout, QWidget, QFileDialog, QHBoxLayout,
                             QGroupBox, QGridLayout, QMessageBox)
from PyQt5.QtGui import QImage, QPixmap, QIcon
from PyQt5.QtCore import QTimer, Qt
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.hand_detector import HandDetector

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("手势识别系统 - 基于Mediapipe深度学习算法")
        self.setGeometry(100, 100, 1200, 800)
        
        # 初始化手部检测器
        self.detector = HandDetector(detectionCon=0.75)
        
        # 初始化变量
        self.cap = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.is_camera_on = False
        
        # 创建UI
        self.init_ui()
    
    def init_ui(self):
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QVBoxLayout(central_widget)
        
        # 创建标题
        title_label = QLabel("手势识别系统")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50; margin: 10px;")
        main_layout.addWidget(title_label)
        
        # 创建功能按钮组
        button_group = QGroupBox("功能选择")
        button_layout = QHBoxLayout()
        
        self.btn_open_image = QPushButton("打开图片")
        self.btn_open_image.clicked.connect(self.open_image)
        self.btn_open_image.setStyleSheet("font-size: 16px; padding: 10px; background-color: #3498db; color: white;")
        
        self.btn_open_video = QPushButton("打开视频")
        self.btn_open_video.clicked.connect(self.open_video)
        self.btn_open_video.setStyleSheet("font-size: 16px; padding: 10px; background-color: #2ecc71; color: white;")
        
        self.btn_open_camera = QPushButton("打开摄像头")
        self.btn_open_camera.clicked.connect(self.toggle_camera)
        self.btn_open_camera.setStyleSheet("font-size: 16px; padding: 10px; background-color: #e74c3c; color: white;")
        
        button_layout.addWidget(self.btn_open_image)
        button_layout.addWidget(self.btn_open_video)
        button_layout.addWidget(self.btn_open_camera)
        
        button_group.setLayout(button_layout)
        main_layout.addWidget(button_group)
        
        # 创建显示区域
        display_layout = QHBoxLayout()
        
        # 原始图像显示
        self.original_label = QLabel("原始图像")
        self.original_label.setAlignment(Qt.AlignCenter)
        self.original_label.setStyleSheet("border: 2px solid #34495e; background-color: #ecf0f1;")
        self.original_label.setMinimumSize(500, 400)
        
        # 处理后图像显示
        self.processed_label = QLabel("手势识别结果")
        self.processed_label.setAlignment(Qt.AlignCenter)
        self.processed_label.setStyleSheet("border: 2px solid #34495e; background-color: #ecf0f1;")
        self.processed_label.setMinimumSize(500, 400)
        
        display_layout.addWidget(self.original_label)
        display_layout.addWidget(self.processed_label)
        
        main_layout.addLayout(display_layout)
        
        # 创建信息显示区域
        info_group = QGroupBox("识别信息")
        info_layout = QGridLayout()
        
        self.hands_count_label = QLabel("检测到的手势数量: 0")
        self.hands_count_label.setStyleSheet("font-size: 16px; color: #2c3e50;")
        
        self.fingers_count_label = QLabel("伸出的手指数: 0")
        self.fingers_count_label.setStyleSheet("font-size: 16px; color: #2c3e50;")
        
        self.gesture_label = QLabel("识别手势: 无")
        self.gesture_label.setStyleSheet("font-size: 16px; color: #2c3e50;")
        
        info_layout.addWidget(self.hands_count_label, 0, 0)
        info_layout.addWidget(self.fingers_count_label, 0, 1)
        info_layout.addWidget(self.gesture_label, 1, 0, 1, 2)
        
        info_group.setLayout(info_layout)
        main_layout.addWidget(info_group)
        
        # 状态栏
        self.statusBar().showMessage("就绪")
    
    def open_image(self):
        """打开图片进行手势识别"""
        if self.is_camera_on:
            self.toggle_camera()
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择图片", "", 
            "图片文件 (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        
        if file_path:
            # 读取图片
            img = cv2.imread(file_path)
            if img is not None:
                self.process_image(img)
            else:
                QMessageBox.warning(self, "Error", "Unable to read image file")
    
    def open_video(self):
        """打开视频进行手势识别"""
        if self.is_camera_on:
            self.toggle_camera()
        
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择视频", "", 
            "视频文件 (*.mp4 *.avi *.mov *.mkv)"
        )
        
        if file_path:
            self.cap = cv2.VideoCapture(file_path)
            if self.cap.isOpened():
                self.is_camera_on = True
                self.btn_open_camera.setText("关闭视频")
                self.timer.start(30)  # 30ms刷新率
                self.statusBar().showMessage("正在播放视频...")
            else:
                QMessageBox.warning(self, "错误", "无法打开视频文件")
    
    def toggle_camera(self):
        """切换摄像头开关"""
        if not self.is_camera_on:
            # 打开摄像头
            self.cap = cv2.VideoCapture(0)
            if self.cap.isOpened():
                self.is_camera_on = True
                self.btn_open_camera.setText("关闭摄像头")
                self.timer.start(30)  # 30ms刷新率
                self.statusBar().showMessage("摄像头已开启")
            else:
                QMessageBox.warning(self, "错误", "无法打开摄像头")
        else:
            # 关闭摄像头
            self.is_camera_on = False
            self.timer.stop()
            if self.cap:
                self.cap.release()
            self.btn_open_camera.setText("打开摄像头")
            self.original_label.clear()
            self.processed_label.clear()
            self.original_label.setText("原始图像")
            self.processed_label.setText("手势识别结果")
            self.hands_count_label.setText("检测到的手势数量: 0")
            self.fingers_count_label.setText("伸出的手指数: 0")
            self.gesture_label.setText("识别手势: 无")
            self.statusBar().showMessage("摄像头已关闭")
    
    def update_frame(self):
        """更新视频帧"""
        if self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                self.process_image(frame)
            else:
                # 视频播放完毕
                self.toggle_camera()
    
    def process_image(self, img):
        """处理图像并显示结果"""
        # 保存原始图像用于显示
        original_img = img.copy()
        
        # 手势检测
        img = self.detector.findHands(img)
        lmList, bbox = self.detector.findPosition(img, draw=False)
        
        # 更新信息显示
        hands_count = self.detector.findHandsCount()
        self.hands_count_label.setText(f"检测到的手势数量: {hands_count}")
        
        if hands_count > 0 and len(lmList) != 0:
            # 计算伸出的手指数
            fingers = self.detector.fingersUp()
            fingers_count = sum(fingers)
            self.fingers_count_label.setText(f"伸出的手指数: {fingers_count}")
            
            # 简单手势识别
            gesture = self.recognize_gesture(fingers, fingers_count)
            self.gesture_label.setText(f"识别手势: {gesture}")
        else:
            self.fingers_count_label.setText("伸出的手指数: 0")
            self.gesture_label.setText("识别手势: 无")
        
        # 显示图像
        self.display_image(original_img, self.original_label)
        self.display_image(img, self.processed_label)
    
    def recognize_gesture(self, fingers, fingers_count):
        """简单手势识别"""
        if fingers_count == 0:
            return "拳头"
        elif fingers_count == 5:
            return "手掌"
        elif fingers_count == 2 and fingers[1] == 1 and fingers[2] == 1:
            return "剪刀手"
        elif fingers_count == 1 and fingers[1] == 1:
            return "食指"
        elif fingers_count == 3 and fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 1:
            return "三指"
        else:
            return f"{fingers_count}根手指"
    
    def display_image(self, img, label):
        """在标签中显示图像"""
        # 转换颜色空间
        rgb_image = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w
        qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qt_image)
        
        # 缩放图像以适应标签
        pixmap = pixmap.scaled(
            label.width(), 
            label.height(), 
            Qt.KeepAspectRatio, 
            Qt.SmoothTransformation
        )
        
        label.setPixmap(pixmap)
    
    def closeEvent(self, event):
        """关闭事件处理"""
        if self.is_camera_on:
            self.toggle_camera()
        event.accept()