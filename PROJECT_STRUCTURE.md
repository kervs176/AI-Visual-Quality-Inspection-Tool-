# Visual QC Inspector - Project Structure

This document provides an overview of the project structure and organization.

## 📁 Directory Structure

```
Visual QC Inspector/
├── main.py                     # Main application entry point
├── requirements.txt            # Python dependencies
├── setup.py                   # Installation script
├── test_app.py                # Component testing script
├── run.bat                    # Windows launcher script
├── run.sh                     # Linux/macOS launcher script
├── README.md                  # Project documentation
├── PROJECT_STRUCTURE.md       # This file
├── src/                       # Source code directory
│   ├── __init__.py           # Package initialization
│   ├── main_window.py        # Main application window
│   ├── camera_widget.py      # Camera capture and display
│   ├── defect_detector.py    # YOLO-based defect detection
│   ├── image_processor.py    # Image preprocessing utilities
│   ├── report_generator.py   # PDF report generation
│   └── settings_dialog.py    # Advanced settings dialog
├── reports/                   # Generated reports (created at runtime)
├── models/                    # YOLO model cache (created at runtime)
└── venv/                     # Virtual environment (created at runtime)
```

## 🔧 Core Components

### Main Application (`main.py`)
- Application entry point
- Initializes Qt application
- Creates and displays main window

### Main Window (`src/main_window.py`)
- Primary user interface
- Manages all UI components
- Handles user interactions
- Coordinates between components

### Camera Widget (`src/camera_widget.py`)
- Webcam capture and display
- Real-time frame processing
- Camera controls and settings
- Frame capture functionality

### Defect Detector (`src/defect_detector.py`)
- YOLO model management
- Object detection implementation
- Confidence threshold handling
- Model switching capabilities

### Image Processor (`src/image_processor.py`)
- Image preprocessing utilities
- Quality analysis
- Enhancement algorithms
- Feature extraction

### Report Generator (`src/report_generator.py`)
- PDF report creation
- Statistical analysis
- Annotated image generation
- Export functionality

### Settings Dialog (`src/settings_dialog.py`)
- Advanced configuration options
- Settings persistence
- Model management
- Performance tuning

## 🚀 Quick Start

### Windows Users
1. Double-click `run.bat`
2. Wait for dependencies to install
3. Application will start automatically

### Linux/macOS Users
1. Make script executable: `chmod +x run.sh`
2. Run: `./run.sh`
3. Wait for dependencies to install
4. Application will start automatically

### Manual Installation
1. Create virtual environment: `python -m venv venv`
2. Activate environment: `source venv/bin/activate` (Linux/macOS) or `venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Run application: `python main.py`

## 🧪 Testing

Run the test script to verify installation:
```bash
python test_app.py
```

This will test:
- All required imports
- Component instantiation
- YOLO model loading
- Basic functionality

## 📦 Dependencies

### Core Dependencies
- **PySide6**: Qt-based GUI framework
- **OpenCV**: Computer vision library
- **Ultralytics**: YOLO model implementation
- **NumPy**: Numerical computing
- **Pillow**: Image processing
- **Matplotlib**: Plotting and visualization
- **Pandas**: Data manipulation
- **ReportLab**: PDF generation

### Optional Dependencies
- **PyTorch with CUDA**: GPU acceleration
- **Development tools**: pytest, black, flake8

## 🔄 Runtime Directories

The application creates several directories at runtime:

- **reports/**: Generated PDF reports and exported data
- **models/**: Downloaded YOLO model files
- **logs/**: Application logs (if logging is enabled)

## 🎯 Key Features by Component

### Main Window
- Split-panel layout
- Tabbed interface
- Menu system
- Status bar

### Camera Widget
- Real-time video display
- Frame capture
- Camera controls
- Snapshot functionality

### Defect Detector
- Multiple YOLO model support
- Configurable confidence thresholds
- Real-time detection
- Batch processing

### Image Processor
- Noise reduction
- Contrast enhancement
- Quality analysis
- Feature extraction

### Report Generator
- Comprehensive PDF reports
- Statistical summaries
- Annotated images
- Multiple export formats

### Settings Dialog
- Detection parameters
- Camera configuration
- Processing options
- Report settings

## 🔧 Configuration

Settings are stored in:
- **Windows**: `%APPDATA%/QC Inspector/Visual QC Inspector/`
- **Linux/macOS**: `~/.config/QC Inspector/Visual QC Inspector/`

## 📊 Performance Considerations

### Model Selection
- **YOLOv8n**: Fastest, suitable for real-time
- **YOLOv8s**: Balanced speed and accuracy
- **YOLOv8m**: Higher accuracy, moderate speed
- **YOLOv8l**: High accuracy, slower
- **YOLOv8x**: Highest accuracy, slowest

### Optimization Tips
- Use GPU acceleration when available
- Adjust image sizes for performance
- Enable frame skipping for real-time processing
- Use appropriate confidence thresholds

## 🐛 Troubleshooting

### Common Issues
1. **Camera not working**: Check permissions and camera index
2. **Slow performance**: Use smaller models and reduce image size
3. **Memory issues**: Close other applications and reduce batch size
4. **Model download failures**: Check internet connection and permissions

### Debug Mode
Enable debug mode in settings to:
- Show detection times
- Save intermediate results
- Enable detailed logging

## 🤝 Contributing

When contributing:
1. Follow the existing code structure
2. Add tests for new features
3. Update documentation
4. Use consistent naming conventions
5. Follow PEP 8 style guidelines

## 📄 License

This project is licensed under the MIT License. 