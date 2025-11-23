"""
Download FakeNewsNet Dataset Files
This script prepares the FakeNewsNet dataset for analysis
"""

import os
import shutil
import pandas as pd
import json
from pathlib import Path

def copy_csv_files():
    """Copy CSV files from FakeNewsNet dataset folder"""
    print("📥 Copying FakeNewsNet CSV files...")
    
    source_dir = Path("FakeNewsNet/dataset")
    dest_dir = Path("data/raw")
    
    csv_files = [
        "politifact_fake.csv",
        "politifact_real.csv",
        "gossipcop_fake.csv",
        "gossipcop_real.csv"
    ]
    
    for csv_file in csv_files:
        source = source_dir / csv_file
        dest = dest_dir / csv_file
        
        if source.exists():
            shutil.copy2(source, dest)
            print(f"✅ Copied {csv_file}")
        else:
            print(f"⚠️  {csv_file} not found")
    
    return True

def analyze_dataset():
    """Analyze the basic dataset structure"""
    print("\n📊 Analyzing dataset...")
    
    data_dir = Path("data/raw")
    
    datasets_info = {}
    
    for csv_file in data_dir.glob("*.csv"):
        df = pd.read_csv(csv_file)
        dataset_name = csv_file.stem
        
        datasets_info[dataset_name] = {
            "samples": int(len(df)),
            "columns": list(df.columns),
            "has_tweets": int(df['tweet_ids'].notna().sum()) if 'tweet_ids' in df.columns else 0
        }
        
        print(f"\n📄 {dataset_name}:")
        print(f"   Samples: {len(df)}")
        print(f"   Columns: {', '.join(df.columns)}")
        if 'tweet_ids' in df.columns:
            print(f"   With tweet IDs: {df['tweet_ids'].notna().sum()}")
    
    # Save summary
    summary_file = Path("data/raw/dataset_summary.json")
    with open(summary_file, 'w') as f:
        json.dump(datasets_info, f, indent=2)
    
    print(f"\n✅ Summary saved to {summary_file}")
    
    return datasets_info

def create_combined_dataset():
    """Combine datasets into single files for easier processing"""
    print("\n🔄 Creating combined datasets...")
    
    data_dir = Path("data/raw")
    
    # Combine PolitiFact
    politifact_fake = pd.read_csv(data_dir / "politifact_fake.csv")
    politifact_fake['label'] = 'fake'
    politifact_fake['source'] = 'politifact'
    
    politifact_real = pd.read_csv(data_dir / "politifact_real.csv")
    politifact_real['label'] = 'real'
    politifact_real['source'] = 'politifact'
    
    politifact_combined = pd.concat([politifact_fake, politifact_real], ignore_index=True)
    politifact_combined.to_csv(data_dir / "politifact_combined.csv", index=False)
    print(f"✅ Created politifact_combined.csv ({len(politifact_combined)} samples)")
    
    # Combine GossipCop
    gossipcop_fake = pd.read_csv(data_dir / "gossipcop_fake.csv")
    gossipcop_fake['label'] = 'fake'
    gossipcop_fake['source'] = 'gossipcop'
    
    gossipcop_real = pd.read_csv(data_dir / "gossipcop_real.csv")
    gossipcop_real['label'] = 'real'
    gossipcop_real['source'] = 'gossipcop'
    
    gossipcop_combined = pd.concat([gossipcop_fake, gossipcop_real], ignore_index=True)
    gossipcop_combined.to_csv(data_dir / "gossipcop_combined.csv", index=False)
    print(f"✅ Created gossipcop_combined.csv ({len(gossipcop_combined)} samples)")
    
    # Combine all
    all_combined = pd.concat([politifact_combined, gossipcop_combined], ignore_index=True)
    all_combined.to_csv(data_dir / "all_combined.csv", index=False)
    print(f"✅ Created all_combined.csv ({len(all_combined)} samples)")
    
    return all_combined

def create_next_steps_guide():
    """Create a guide for next steps"""
    guide = """
# FakeNewsNet Dataset - Next Steps

## ✅ What You Have Now

The basic FakeNewsNet dataset is ready! It includes:

- **politifact_fake.csv** - Fake news from PolitiFact
- **politifact_real.csv** - Real news from PolitiFact  
- **gossipcop_fake.csv** - Fake news from GossipCop
- **gossipcop_real.csv** - Real news from GossipCop
- **Combined files** - For easier analysis

## 📊 Dataset Contents

Each CSV file contains:
- `id` - Unique identifier
- `url` - Original article URL
- `title` - Article title
- `tweet_ids` - Tweet IDs that shared this article (tab-separated)

## 🚀 What You Can Do Now

### Option 1: Work with Article Metadata (No API needed)
You can start building models using:
- Article titles
- URL patterns
- Source information (PolitiFact vs GossipCop)
- Basic statistics

### Option 2: Scrape Article Content
Download the actual article text from the URLs:
```python
# See FakeNewsNet/code/news_content_collection.py
# You can scrape articles without API keys
```

### Option 3: Get Twitter Data (Requires API)
To get social network features, you need:
1. Twitter Developer Account (free tier available)
2. Update `FakeNewsNet/code/resources/tweet_keys_file.json`
3. Run `python FakeNewsNet/code/main.py`

## 📝 Quick Start Analysis

Create a Jupyter notebook and try:

```python
import pandas as pd

# Load combined dataset
df = pd.read_csv('data/raw/all_combined.csv')

# Basic statistics
print(f"Total samples: {len(df)}")
print(f"Fake: {(df['label']=='fake').sum()}")
print(f"Real: {(df['label']=='real').sum()}")
print(f"\\nBy source:")
print(df.groupby(['source', 'label']).size())
```

## 🔗 Useful Commands

**Scrape news articles (no API needed):**
```bash
cd FakeNewsNet/code
python news_content_collection.py
```

**Collect Twitter data (API needed):**
```bash
cd FakeNewsNet/code
# First, update resources/tweet_keys_file.json
nohup python -m resource_server.app &
python main.py
```

## 📚 Resources

- FakeNewsNet README: `FakeNewsNet/README.md`
- Paper: https://arxiv.org/abs/1809.01286
- Original Repo: https://github.com/KaiDMML/FakeNewsNet
"""
    
    with open("data/raw/NEXT_STEPS.md", "w") as f:
        f.write(guide)
    
    print("✅ Created data/raw/NEXT_STEPS.md")

def main():
    print("=" * 60)
    print("📥 FakeNewsNet Dataset Preparation")
    print("=" * 60)
    
    # Step 1: Copy CSV files
    copy_csv_files()
    
    # Step 2: Analyze dataset
    datasets_info = analyze_dataset()
    
    # Step 3: Create combined datasets
    all_data = create_combined_dataset()
    
    # Step 4: Create guide
    create_next_steps_guide()
    
    print("\n" + "=" * 60)
    print("✅ Dataset Ready!")
    print("=" * 60)
    print(f"\n📊 Total samples: {len(all_data)}")
    print(f"   Fake: {(all_data['label']=='fake').sum()}")
    print(f"   Real: {(all_data['label']=='real').sum()}")
    print(f"\n   PolitiFact: {(all_data['source']=='politifact').sum()}")
    print(f"   GossipCop: {(all_data['source']=='gossipcop').sum()}")
    
    print("\n📁 Files created in data/raw/:")
    print("   - politifact_combined.csv")
    print("   - gossipcop_combined.csv")
    print("   - all_combined.csv")
    print("   - dataset_summary.json")
    print("   - NEXT_STEPS.md")
    
    print("\n📖 Read data/raw/NEXT_STEPS.md for next steps!")
    print("=" * 60)

if __name__ == "__main__":
    main()
