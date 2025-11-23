# FakeNewsNet Dataset Setup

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
