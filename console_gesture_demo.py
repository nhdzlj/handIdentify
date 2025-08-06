import cv2
import mediapipe as mp
import numpy as np
import time

class HandGestureDemo:
    def __init__(self):
        # 初始化Mediapipe手部检测模块
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        
    def detect_hands_in_image(self, image_path):
        """在图片中检测手部"""
        print(f"正在检测图片: {image_path}")
        
        # 读取图片
        image = cv2.imread(image_path)
        if image is None:
            print("无法读取图片，请检查路径是否正确")
            return None
            
        # 转换颜色空间
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # 处理图片
        results = self.hands.process(image_rgb)
        
        # 绘制手部关键点
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_drawing.draw_landmarks(
                    image, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    
            print(f"检测到 {len(results.multi_hand_landmarks)} 只手")
        else:
            print("未检测到手部")
            
        return image
        
    def start_camera_demo(self, duration=10):
        """启动摄像头演示"""
        print("启动摄像头手势识别演示...")
        print(f"演示将持续 {duration} 秒，按 'q' 键可提前退出")
        
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("无法打开摄像头")
            return
            
        start_time = time.time()
        
        while True:
            ret, frame = cap.read()
            if not ret:
                print("无法读取摄像头帧")
                break
                
            # 检查是否超时
            if time.time() - start_time > duration:
                print("演示时间结束")
                break
                
            # 转换颜色空间
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # 处理帧
            results = self.hands.process(frame_rgb)
            
            # 绘制手部关键点
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    self.mp_drawing.draw_landmarks(
                        frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                        
                print(f"检测到 {len(results.multi_hand_landmarks)} 只手")
            
            # 显示帧
            cv2.imshow('Hand Gesture Recognition Demo', frame)
            
            # 按 'q' 键退出
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("用户退出演示")
                break
                
        cap.release()
        cv2.destroyAllWindows()
        
    def demonstrate_hand_landmarks(self):
        """演示手部21个关键点的含义"""
        print("\n手部21个关键点说明:")
        landmarks = {
            0: "手腕",
            1: "拇指第一关节",
            2: "拇指第二关节",
            3: "拇指指尖",
            4: "食指第一关节",
            5: "食指第二关节",
            6: "食指第三关节",
            7: "食指指尖",
            8: "中指第一关节",
            9: "中指第二关节",
            10: "中指第三关节",
            11: "中指指尖",
            12: "无名指第一关节",
            13: "无名指第二关节",
            14: "无名指第三关节",
            15: "无名指指尖",
            16: "小指第一关节",
            17: "小指第二关节",
            18: "小指第三关节",
            19: "小指指尖",
            20: "手掌中心"
        }
        
        for i in range(21):
            print(f"  关键点 {i}: {landmarks[i]}")

def main():
    demo = HandGestureDemo()
    
    print("=== Mediapipe手势识别演示程序 ===")
    print("1. 演示手部关键点说明")
    print("2. 摄像头实时手势识别演示")
    
    # 演示手部关键点
    demo.demonstrate_hand_landmarks()
    
    # 摄像头演示
    print("\n开始摄像头演示...")
    demo.start_camera_demo(15)  # 演示15秒
    
    print("\n演示结束，感谢使用！")

if __name__ == "__main__":
    main()