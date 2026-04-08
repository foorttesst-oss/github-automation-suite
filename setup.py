#!/usr/bin/env python3
"""
GitHub Automation Suite Setup Script
Quick configuration for first-time users
"""

import os
import sys
from pathlib import Path
from typing import Dict

def create_env_file():
    """Create .env file with GitHub configuration"""
    print("🔧 Setting up GitHub Automation Suite...")
    
    # Get GitHub token
    token = input("Enter your GitHub Personal Access Token: ").strip()
    if not token:
        print("❌ Token is required. Get one from: https://github.com/settings/tokens")
        return False
    
    # Get default repository
    repo = input("Enter your default repository (owner/repo): ").strip()
    if not repo or '/' not in repo:
        print("❌ Repository format should be: owner/repo")
        return False
    
    # Create .env file
    env_content = f"""# GitHub Automation Suite Configuration
GITHUB_TOKEN={token}
GITHUB_REPO={repo}

# Optional: Notification settings
SLACK_WEBHOOK_URL=
DISCORD_WEBHOOK_URL=
EMAIL_NOTIFICATIONS=false
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Configuration saved to .env file")
    return True

def create_config_examples():
    """Create example configuration files"""
    
    # PR templates directory
    templates_dir = Path('templates')
    templates_dir.mkdir(exist_ok=True)
    
    # Feature template
    feature_template = """## 🚀 Feature: {{ title }}

### 📋 Summary
{{ description }}

### 🔧 Changes
- {{ changes }}

### 🧪 Testing
- [ ] Unit tests added
- [ ] Integration tests passing
- [ ] Manual testing completed

### 📱 Demo
<!-- Add screenshots or demo links -->

### 🔍 Review Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
"""
    
    with open(templates_dir / 'feature.md', 'w') as f:
        f.write(feature_template)
    
    print(f"✅ Created PR templates in {templates_dir}/")

def verify_installation():
    """Verify all dependencies are installed"""
    try:
        import requests
        import github
        import dotenv
        print("✅ All dependencies installed successfully")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def main():
    """Main setup process"""
    print("🚀 GitHub Automation Suite Setup")
    print("=" * 40)
    
    # Verify dependencies
    if not verify_installation():
        return False
    
    # Create configuration
    if not create_env_file():
        return False
    
    # Create examples
    create_config_examples()
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Test with: python auto-pr.py --help")
    print("2. Create your first PR: python auto-pr.py --branch feature/test --template feature")
    print("3. Check the documentation for advanced features")
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)