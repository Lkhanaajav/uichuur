# Mongolian Animal Card Generator

Generate 127 traditional Mongolian-style animal illustrations for a game using AI image generation.

## 🆓 Quick Start (FREE - No API Key Needed!)

The script is already configured to use **Pollinations.ai** which is completely free!

### 1. Install Dependencies

```powershell
pip install -r requirements.txt
```

That's it! Just one simple dependency (`requests`).

### 2. Run the Script

```powershell
python uichuur.py
```

The script will generate all 127 images and save them to the `uuchuur_animals/` folder.

**Cost: $0.00** ✨

### 3. If Any Images Fail (Optional)

Sometimes the free service has temporary issues. The script has automatic retry logic, but if some still fail:

```powershell
python retry_failed.py
```

This will retry only the failed images. You can run it multiple times until all succeed.

## What Gets Generated

- **64 Birds** - Various steppe birds in traditional Mongolian art style
- **32 Rabbits** - Rabbits in different poses
- **16 Musk Deer** - Traditional musk deer illustrations
- **8 Deer** - Majestic deer with antlers
- **4 Snow Leopards** - Spotted snow leopards
- **2 Tigers** - Powerful striped tigers
- **1 Lion** - The highest-rank animal

All images use a "Traditional Mongolian folk painting, Tsagaan Zurag inspired" art style.

## Features ✨

- **Automatic Retry Logic**: If the free service has issues, the script automatically retries up to 5 times with increasing delays
- **Progress Tracking**: See real-time progress with success/fail counters
- **Failed Image Tracking**: Any failed images are saved to `failed_images.json` for easy retry
- **Retry Script**: Use `retry_failed.py` to retry only the failed images
- **Rate Limiting**: Automatic 1-second delay between requests to be nice to the free service
- **Time Tracking**: See how long the generation took

## Alternative Backends (Optional)

The script supports multiple image generation backends:

### Option 1: Pollinations.ai (Current - FREE!) ⭐
- **Cost**: $0.00
- **Setup**: None needed!
- **Quality**: Good (Stable Diffusion-based)

### Option 2: Replicate (Stable Diffusion XL)
- **Cost**: ~$0.13-0.38 for 127 images
- **Setup**: 
  1. Get API token from https://replicate.com/account/api-tokens
  2. `pip install replicate`
  3. `$env:REPLICATE_API_TOKEN="r8_..."`
  4. Edit `uichuur.py`: Set `USE_POLLINATIONS = False`, `USE_REPLICATE = True`

### Option 3: OpenAI DALL-E
- **Cost**: ~$5-10 for 127 images
- **Setup**:
  1. Get API key from https://platform.openai.com/api-keys
  2. `pip install openai`
  3. `$env:OPENAI_API_KEY="sk-..."`
  4. Edit `uichuur.py`: Set `USE_POLLINATIONS = False`, `USE_OPENAI = True`

