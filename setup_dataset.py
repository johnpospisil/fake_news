"""
FakeNewsNet Dataset Setup Script
Downloads and prepares the FakeNewsNet dataset for fake news detection
"""

import os
import subprocess
import sys

def clone_fakenewsnet():
    """Clone the FakeNewsNet repository"""
    print("📥 Cloning FakeNewsNet repository...")
    
    repo_url = "https://github.com/KaiDMML/FakeNewsNet.git"
    dataset_dir = "FakeNewsNet"
    
    if os.path.exists(dataset_dir):
        print(f"✅ {dataset_dir} already exists")
        return True
    
    try:
        subprocess.run(["git", "clone", repo_url, dataset_dir], check=True)
        print(f"✅ Successfully cloned FakeNewsNet")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error cloning repository: {e}")
        return False

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing required dependencies...")
    
    packages = [
        "pandas",
        "numpy",
        "requests",
        "tqdm",
        "python-dotenv"
    ]
    
    for package in packages:
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", package], 
                         check=True, capture_output=True)
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"⚠️  {package} may already be installed or failed")

def create_data_directories():
    """Create directory structure for organizing data"""
    print("\n📁 Creating data directories...")
    
    directories = [
        "data/raw",
        "data/processed",
        "data/features",
        "models",
        "notebooks",
        "src"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created {directory}/")

def create_download_script():
    """Create a script to download the actual dataset files"""
    print("\n📝 Creating data download script...")
    
    script_content = '''"""
Download FakeNewsNet Dataset Files
This script uses the FakeNewsNet code to download the actual dataset
"""

import os
import sys

# Add FakeNewsNet to path
sys.path.insert(0, 'FakeNewsNet/code')

try:
    from FakeNewsNet import download_dataset
except ImportError:
    print("❌ Could not import FakeNewsNet modules")
    print("Make sure FakeNewsNet repository is cloned")
    sys.exit(1)

def download_data():
    """Download both PolitiFact and GossipCop datasets"""
    print("📥 Downloading FakeNewsNet datasets...")
    print("⏳ This may take a while depending on your internet connection")
    
    # Download PolitiFact dataset
    print("\\n1️⃣ Downloading PolitiFact dataset...")
    download_dataset.download_news_articles('politifact', 'data/raw/politifact')
    
    # Download GossipCop dataset
    print("\\n2️⃣ Downloading GossipCop dataset...")
    download_dataset.download_news_articles('gossipcop', 'data/raw/gossipcop')
    
    print("\\n✅ Download complete!")
    print("📊 Data saved to:")
    print("   - data/raw/politifact/")
    print("   - data/raw/gossipcop/")

if __name__ == "__main__":
    download_data()
'''
    
    with open("download_data.py", "w") as f:
        f.write(script_content)
    
    print("✅ Created download_data.py")

def create_readme():
    """Create a README with instructions"""
    print("\n📝 Creating README...")
    
    readme_content = """# FakeNewsNet Dataset Setup

## 🎯 What You Have Now

The FakeNewsNet repository has been cloned and your project structure is ready.

## 📊 Dataset Overview

**FakeNewsNet** includes:
- **PolitiFact**: ~21,000 news articles with political fact-checks
- **GossipCop**: ~2,000 entertainment news articles
- **Features**: News content, social context (tweets), user engagement, temporal data

## 🚀 Next Steps

### 1. Download the Dataset

The repository code is cloned, but you need to download the actual data:

```bash
python download_data.py
```

**Note**: This will:
- Download news articles from both PolitiFact and GossipCop
- May take 30-60 minutes depending on your connection
- Requires internet access
- Total size: ~2-5 GB

### 2. Alternative: Manual Download

If the automated download doesn't work, you can:

1. Visit: https://github.com/KaiDMML/FakeNewsNet/tree/master/dataset
2. Download the JSON files directly:
   - `politifact_fake.json`
   - `politifact_real.json`
   - `gossipcop_fake.json`
   - `gossipcop_real.json`
3. Place them in `data/raw/`

### 3. Explore the Data

```bash
cd FakeNewsNet
# View the code and documentation
ls code/
cat README.md
```

## 📁 Project Structure

```
fake_news/
├── FakeNewsNet/          # Cloned repository with code
├── data/
│   ├── raw/             # Downloaded dataset files
│   ├── processed/       # Cleaned and preprocessed data
│   └── features/        # Extracted features
├── models/              # Trained models
├── notebooks/           # Jupyter notebooks for analysis
├── src/                 # Your source code
├── download_data.py     # Script to download dataset
└── setup_dataset.py     # This setup script
```

## 🔑 Getting Twitter Data (Optional)

FakeNewsNet includes tweet IDs, but you need Twitter API access to hydrate them:

1. Apply for Twitter Developer Account: https://developer.twitter.com/
2. Get API credentials (Bearer Token)
3. Use the FakeNewsNet code to collect tweets

## 📚 Documentation

- **FakeNewsNet Paper**: https://arxiv.org/abs/1809.01286
- **GitHub Repo**: https://github.com/KaiDMML/FakeNewsNet
- **Data Format**: JSON with news articles, social context, labels

## ⚠️ Important Notes

- **Academic Use Only**: Respect the dataset license
- **Twitter API**: Required for social network features (rate limits apply)
- **Privacy**: Handle data responsibly, don't republish personal information
- **Citations**: Cite the FakeNewsNet paper if you use this data

## 🔗 Useful Resources

- FakeNewsNet Documentation: `FakeNewsNet/README.md`
- Code Examples: `FakeNewsNet/code/`
- Dataset Description: `FakeNewsNet/dataset/README.md`

## 🐛 Troubleshooting

**Q: Download script fails?**
- Check internet connection
- Try manual download from GitHub
- Check if you have write permissions

**Q: Import errors?**
- Make sure dependencies are installed: `pip install -r FakeNewsNet/code/requirements.txt`

**Q: Need help?**
- Check FakeNewsNet issues: https://github.com/KaiDMML/FakeNewsNet/issues
"""
    
    with open("README.md", "w") as f:
        f.write(readme_content)
    
    print("✅ Created README.md")

def main():
    print("=" * 60)
    print("🚀 FakeNewsNet Dataset Setup")
    print("=" * 60)
    
    # Step 1: Clone repository
    if not clone_fakenewsnet():
        print("\n❌ Setup failed: Could not clone FakeNewsNet")
        return
    
    # Step 2: Install dependencies
    install_dependencies()
    
    # Step 3: Create directories
    create_data_directories()
    
    # Step 4: Create download script
    create_download_script()
    
    # Step 5: Create README
    create_readme()
    
    print("\n" + "=" * 60)
    print("✅ Setup Complete!")
    print("=" * 60)
    print("\n📖 Next steps:")
    print("1. Read README.md for detailed instructions")
    print("2. Run: python download_data.py (to download the dataset)")
    print("3. Check data/raw/ for downloaded files")
    print("\n⏳ Note: Downloading the dataset may take 30-60 minutes")
    print("=" * 60)

if __name__ == "__main__":
    main()
