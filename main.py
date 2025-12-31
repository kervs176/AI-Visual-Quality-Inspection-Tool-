#!/usr/bin/env python3
"""
Visual QC Inspector - Main Application
A desktop application for automated quality control using computer vision.
"""

import sys
import os
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from src.main_window import MainWindow

def main():
    """Main application entry point."""
    # Create the application
    app = QApplication(sys.argv)
    app.setApplicationName("Visual QC Inspector")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("QC Inspector")
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show the main window
    window = MainWindow()
    window.show()
    
    # Start the event loop
    sys.exit(app.exec())

if __name__ == "__main__":
    main() 