#!/usr/bin/env python3
"""
Retry failed image generations.
Reads from failed_images.json and attempts to regenerate those images.
"""

import json
import os
from pathlib import Path

# Import from main script
from uichuur import generate_image, save_image, OUTPUT_DIR

def main():
    failed_file = Path("failed_images.json")
    
    if not failed_file.exists():
        print("✅ No failed_images.json found. All images generated successfully!")
        return
    
    with open(failed_file, "r") as f:
        failed_images = json.load(f)
    
    if not failed_images:
        print("✅ No failed images to retry!")
        failed_file.unlink()  # Delete empty file
        return
    
    print(f"Found {len(failed_images)} failed images. Retrying...")
    print("=" * 70)
    
    still_failed = []
    successful = 0
    
    for item in failed_images:
        animal = item["animal"]
        index = item["index"] - 1  # Convert back to 0-based
        prompt = item["prompt"]
        
        print(f"\n[{animal} {index+1:03d}] Retrying...")
        try:
            img_bytes = generate_image(prompt)
            save_image(img_bytes, animal, index)
            successful += 1
            print(f"  ✅ Success!")
        except Exception as e:
            print(f"  ❌ Still failed: {str(e)[:80]}")
            still_failed.append(item)
    
    # Summary
    print("\n" + "=" * 70)
    print(f"🎉 RETRY COMPLETE!")
    print(f"✅ Successful: {successful}/{len(failed_images)}")
    print(f"❌ Still failed: {len(still_failed)}/{len(failed_images)}")
    
    if still_failed:
        print(f"\n⚠️  {len(still_failed)} images still failed. Updating failed_images.json")
        with open(failed_file, "w") as f:
            json.dump(still_failed, f, indent=2)
    else:
        print("\n🎊 All images now generated successfully!")
        failed_file.unlink()  # Delete the file
        print("   Deleted failed_images.json")

if __name__ == "__main__":
    main()

