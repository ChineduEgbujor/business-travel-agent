"""Setup script for the Business Travel Agent project."""

import subprocess
import sys
import os


def run_command(command, description):
    """Run a command and print the result."""
    print(f"\n📋 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False


def setup_project():
    """Setup the project environment."""
    print("🚀 Setting up Business Travel Agent")
    print("=" * 50)
    
    # Check Python version
    print(f"Python version: {sys.version}")
    
    # Create virtual environment
    if not os.path.exists("venv"):
        if not run_command("python -m venv venv", "Creating virtual environment"):
            return False
    else:
        print("✅ Virtual environment already exists")
    
    # Activate virtual environment and install requirements
    activate_script = "venv\\Scripts\\activate.bat" if os.name == 'nt' else "source venv/bin/activate"
    pip_command = "venv\\Scripts\\pip" if os.name == 'nt' else "venv/bin/pip"
    
    if not run_command(f"{pip_command} install --upgrade pip", "Upgrading pip"):
        return False
    
    if not run_command(f"{pip_command} install -r requirements.txt", "Installing requirements"):
        return False
    
    # Create .env file if it doesn't exist
    if not os.path.exists(".env"):
        print("\n📝 Creating .env file from template...")
        try:
            with open(".env.example", "r") as src, open(".env", "w") as dst:
                dst.write(src.read())
            print("✅ .env file created from .env.example")
            print("⚠️  Please edit .env file and add your API keys!")
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False
    else:
        print("✅ .env file already exists")
    
    # Run tests
    test_command = f"{pip_command.replace('pip', 'python')} -m pytest tests/ -v"
    run_command(test_command, "Running tests")
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed!")
    print("\nNext steps:")
    print("1. Edit the .env file and add your API keys")
    print("2. Run the application: python main.py")
    print("3. Or try the example: python example.py")
    print("\nAPI keys needed:")
    print("- OpenAI API Key")
    print("- Amadeus API (Client ID & Secret)")
    print("- RapidAPI Key")
    print("- OpenWeatherMap API Key")
    print("- Google Maps API Key (optional)")
    
    return True


if __name__ == "__main__":
    setup_project()
