#!/usr/bin/env python3
"""
Regenerate only the missing images.
Checks the uuchuur_animals folder and regenerates any images that don't exist.
"""

import time
from pathlib import Path

# Import from main script
from uichuur import get_prompts, generate_image, save_image, OUTPUT_DIR

def main():
    prompts_by_animal = get_prompts()
    
    # Find all missing images
    missing_images = []
    
    print("🔍 Checking for missing images...")
    print("=" * 70)
    
    for animal, prompts in prompts_by_animal.items():
        for idx, desc in enumerate(prompts):
            filename = f"uuchuur_{animal}_{idx+1:03d}.png"
            filepath = OUTPUT_DIR / filename
            
            if not filepath.exists():
                missing_images.append({
                    "animal": animal,
                    "index": idx,
                    "prompt": desc.strip(),
                    "filename": filename
                })
                print(f"  ❌ Missing: {filename}")
    
    if not missing_images:
        print("\n✅ All 127 images exist! Nothing to regenerate.")
        return
    
    print(f"\n📊 Found {len(missing_images)} missing images")
    print("=" * 70)
    print(f"\n🚀 Starting regeneration...\n")
    
    successful = 0
    failed = []
    start_time = time.time()
    
    for i, item in enumerate(missing_images, 1):
        animal = item["animal"]
        idx = item["index"]
        prompt = item["prompt"]
        filename = item["filename"]
        
        print(f"[{i}/{len(missing_images)}] Regenerating: {filename}")
        print(f"  Prompt: {prompt[:70]}...")
        
        try:
            img_bytes = generate_image(prompt)
            save_image(img_bytes, animal, idx)
            successful += 1
            print(f"  ✅ Success! ({successful}/{len(missing_images)} completed)\n")
            
            # Small delay to be nice to the free service
            time.sleep(1)
            
        except Exception as e:
            error_msg = str(e)
            print(f"  ❌ FAILED: {error_msg[:80]}\n")
            failed.append(item)
    
    # Summary
    elapsed_time = time.time() - start_time
    minutes, seconds = divmod(int(elapsed_time), 60)
    
    print("=" * 70)
    print(f"🎉 REGENERATION COMPLETE!")
    print(f"✅ Successful: {successful}/{len(missing_images)}")
    print(f"❌ Failed: {len(failed)}/{len(missing_images)}")
    print(f"⏱️  Time elapsed: {minutes}m {seconds}s")
    
    if failed:
        print(f"\n⚠️  {len(failed)} images still failed:")
        for item in failed:
            print(f"   - {item['filename']}")
        print("\n   💡 Tip: Run this script again to retry the failed images.")
    else:
        print("\n🎊 All missing images now generated successfully!")

if __name__ == "__main__":
    main()


