#!/usr/bin/env python3
"""
Test script for Visual QC Inspector
Verifies that all components can be imported and basic functionality works.
"""

import sys
import os

def test_imports():
    """Test that all required modules can be imported."""
    print("Testing imports...")
    
    try:
        import cv2
        print("✓ OpenCV imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import OpenCV: {e}")
        return False
        
    try:
        import numpy as np
        print("✓ NumPy imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import NumPy: {e}")
        return False
        
    try:
        from PySide6.QtWidgets import QApplication
        print("✓ PySide6 imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import PySide6: {e}")
        return False
        
    try:
        from ultralytics import YOLO
        print("✓ Ultralytics imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Ultralytics: {e}")
        return False
        
    try:
        from PIL import Image
        print("✓ PIL/Pillow imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import PIL: {e}")
        return False
        
    try:
        import matplotlib.pyplot as plt
        print("✓ Matplotlib imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Matplotlib: {e}")
        return False
        
    try:
        import pandas as pd
        print("✓ Pandas imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Pandas: {e}")
        return False
        
    try:
        from reportlab.lib.pagesizes import A4
        print("✓ ReportLab imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ReportLab: {e}")
        return False
        
    return True

def test_application_components():
    """Test that application components can be imported."""
    print("\nTesting application components...")
    
    try:
        from src.main_window import MainWindow
        print("✓ MainWindow imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import MainWindow: {e}")
        return False
        
    try:
        from src.camera_widget import CameraWidget
        print("✓ CameraWidget imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import CameraWidget: {e}")
        return False
        
    try:
        from src.defect_detector import DefectDetector
        print("✓ DefectDetector imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import DefectDetector: {e}")
        return False
        
    try:
        from src.image_processor import ImageProcessor
        print("✓ ImageProcessor imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ImageProcessor: {e}")
        return False
        
    try:
        from src.report_generator import ReportGenerator
        print("✓ ReportGenerator imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import ReportGenerator: {e}")
        return False
        
    try:
        from src.settings_dialog import SettingsDialog
        print("✓ SettingsDialog imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import SettingsDialog: {e}")
        return False
        
    return True

def test_basic_functionality():
    """Test basic functionality of components."""
    print("\nTesting basic functionality...")
    
    try:
        # Test image processor
        from src.image_processor import ImageProcessor
        processor = ImageProcessor()
        print("✓ ImageProcessor instantiated successfully")
        
        # Test defect detector
        from src.defect_detector import DefectDetector
        detector = DefectDetector()
        print("✓ DefectDetector instantiated successfully")
        
        # Test report generator
        from src.report_generator import ReportGenerator
        report_gen = ReportGenerator()
        print("✓ ReportGenerator instantiated successfully")
        
    except Exception as e:
        print(f"✗ Failed to test basic functionality: {e}")
        return False
        
    return True

def test_yolo_model():
    """Test YOLO model loading."""
    print("\nTesting YOLO model...")
    
    try:
        from ultralytics import YOLO
        
        # Try to load a small model
        model = YOLO('yolov8n.pt')
        print("✓ YOLO model loaded successfully")
        
        # Test basic inference
        import numpy as np
        test_image = np.random.randint(0, 255, (640, 640, 3), dtype=np.uint8)
        results = model(test_image, verbose=False)
        print("✓ YOLO inference test passed")
        
    except Exception as e:
        print(f"✗ Failed to test YOLO model: {e}")
        return False
        
    return True

def main():
    """Run all tests."""
    print("Visual QC Inspector - Component Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import test failed. Please install missing dependencies.")
        return False
        
    # Test application components
    if not test_application_components():
        print("\n❌ Component test failed. Check source files.")
        return False
        
    # Test basic functionality
    if not test_basic_functionality():
        print("\n❌ Functionality test failed.")
        return False
        
    # Test YOLO model
    if not test_yolo_model():
        print("\n❌ YOLO model test failed.")
        return False
        
    print("\n✅ All tests passed! The application should work correctly.")
    print("\nTo run the application, use: python main.py")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 