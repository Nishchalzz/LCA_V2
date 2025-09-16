"""
Setup Script for Enhanced AI-LCA Platform
Automates installation and initial configuration
"""

import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install required packages"""
    print("🔧 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def check_dataset():
    """Check if dataset files exist"""
    print("📊 Checking dataset availability...")
    dataset_path = Path("final_sih_datasets/processed_data/final_combined_lca_dataset.csv")

    if dataset_path.exists():
        print("✅ Dataset found!")
        return True
    else:
        print("⚠️ Dataset not found. Please ensure the dataset is in the correct location.")
        print(f"Expected path: {dataset_path}")
        return False

def create_config_file():
    """Create initial configuration file"""
    print("⚙️ Creating configuration file...")
    config_content = """
# Enhanced AI-LCA Platform Configuration
APP_NAME = "Enhanced AI-LCA Platform"
VERSION = "2.0"
DEBUG = False
DEFAULT_PORT = 8503
DATASET_PATH = "final_sih_datasets/processed_data/final_combined_lca_dataset.csv"
MODEL_PATH = "lca_models.joblib"

# Report Settings
DEFAULT_REPORT_FORMAT = "PDF"
INCLUDE_CHARTS = True
INCLUDE_RECOMMENDATIONS = True

# Model Settings
CONFIDENCE_THRESHOLD = 0.8
MODEL_TYPE = "XGBoost"
RETRAIN_FREQUENCY = "Monthly"
"""

    with open("config.py", "w") as f:
        f.write(config_content)

    print("✅ Configuration file created!")

def run_platform():
    """Launch the enhanced platform"""
    print("🚀 Launching Enhanced AI-LCA Platform...")
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run",
            "enhanced_ai_lca_platform.py",
            "--server.port", "8503",
            "--server.headless", "true"
        ])
    except KeyboardInterrupt:
        print("\n👋 Platform stopped by user")
    except Exception as e:
        print(f"❌ Error launching platform: {e}")

def main():
    """Main setup function"""
    print("🔄 Enhanced AI-LCA Platform Setup")
    print("=" * 50)

    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return

    print(f"✅ Python version: {sys.version}")

    # Install requirements
    if not install_requirements():
        print("❌ Setup failed during package installation")
        return

    # Check dataset
    dataset_available = check_dataset()

    # Create config
    create_config_file()

    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next Steps:")
    print("1. Access the platform at: http://localhost:8503")
    print("2. Navigate through the different pages:")
    print("   - 🏠 Home: System overview")
    print("   - 📝 Input Form: Enter process parameters")
    print("   - 🤖 AI Prediction: Get AI-powered predictions")
    print("   - 📊 Visualizations: View interactive charts")
    print("   - 🔄 Pathway Comparison: Compare scenarios")
    print("   - 📋 Reports: Generate professional reports")
    print("   - ⚙️ Settings: Configure system")

    if not dataset_available:
        print("\n⚠️ Warning: Dataset not found. Some features may not work properly.")
        print("Please ensure the dataset is available for full functionality.")

    print("\n🚀 Starting platform...")
    run_platform()

if __name__ == "__main__":
    main()