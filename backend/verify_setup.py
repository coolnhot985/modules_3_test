"""
Setup Verification Script
Run this to verify the backend setup is correct.
"""
import sys
import os

def check_files():
    """Check if all required files exist."""
    print("Checking required files...")
    files = [
        "requirements.txt",
        ".env",
        ".env.example",
        "README.md",
        "app/__init__.py",
        "app/main.py",
        "app/core/__init__.py",
        "app/core/config.py",
        "app/core/database.py",
        "app/api/__init__.py",
        "app/models/__init__.py",
        "app/schemas/__init__.py",
    ]

    missing = []
    for file in files:
        if not os.path.exists(file):
            missing.append(file)
            print(f"  ❌ Missing: {file}")
        else:
            print(f"  ✅ Found: {file}")

    if missing:
        print(f"\n❌ Missing {len(missing)} file(s)")
        return False
    print("\n✅ All files present")
    return True


def check_env():
    """Check if .env file has required variables."""
    print("\nChecking environment variables...")
    required_vars = [
        "APP_NAME",
        "APP_VERSION",
        "HOST",
        "PORT",
        "DATABASE_URL",
        "SECRET_KEY",
        "ALGORITHM",
        "ALLOWED_ORIGINS"
    ]

    if not os.path.exists(".env"):
        print("  ❌ .env file not found")
        return False

    with open(".env", "r") as f:
        content = f.read()

    missing = []
    for var in required_vars:
        if var not in content:
            missing.append(var)
            print(f"  ❌ Missing: {var}")
        else:
            print(f"  ✅ Found: {var}")

    # Check if SECRET_KEY is changed from example
    if "your-secret-key-here" in content:
        print("  ⚠️  WARNING: SECRET_KEY still has placeholder value")

    if missing:
        print(f"\n❌ Missing {len(missing)} variable(s)")
        return False
    print("\n✅ All environment variables present")
    return True


def check_imports():
    """Try to import key modules."""
    print("\nChecking Python imports...")

    try:
        from app.core import get_settings, Settings, get_db, init_db, Base
        print("  ✅ Core imports successful")
    except Exception as e:
        print(f"  ❌ Core imports failed: {e}")
        return False

    try:
        from app.main import app
        print("  ✅ Main app import successful")
    except Exception as e:
        print(f"  ❌ Main app import failed: {e}")
        return False

    print("\n✅ All imports successful")
    return True


def check_settings():
    """Try to load settings."""
    print("\nChecking settings configuration...")

    try:
        from app.core import get_settings
        settings = get_settings()
        print(f"  ✅ App Name: {settings.app_name}")
        print(f"  ✅ Version: {settings.app_version}")
        print(f"  ✅ Host: {settings.host}")
        print(f"  ✅ Port: {settings.port}")
        print(f"  ✅ Database URL: {settings.database_url}")
        print(f"  ✅ CORS Origins: {settings.allowed_origins_list}")
        print("\n✅ Settings loaded successfully")
        return True
    except Exception as e:
        print(f"  ❌ Settings loading failed: {e}")
        return False


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Backend Setup Verification")
    print("=" * 60)

    checks = [
        ("File Structure", check_files),
        ("Environment Variables", check_env),
        ("Python Imports", check_imports),
        ("Settings Configuration", check_settings),
    ]

    results = []
    for name, check_func in checks:
        try:
            results.append(check_func())
        except Exception as e:
            print(f"\n❌ {name} check failed with error: {e}")
            results.append(False)

    print("\n" + "=" * 60)
    print("Verification Summary")
    print("=" * 60)

    for (name, _), result in zip(checks, results):
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {name}")

    if all(results):
        print("\n🎉 All checks passed! Your backend is ready to run.")
        print("\nNext steps:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Start server: uvicorn app.main:app --reload")
        print("  3. Open API docs: http://localhost:8000/docs")
        return 0
    else:
        print("\n❌ Some checks failed. Please review the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
