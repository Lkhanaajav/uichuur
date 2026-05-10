import os
import textwrap
from pathlib import Path
from typing import List, Dict

# ================================
#  CONFIG
# ================================

# Output folder for generated images
OUTPUT_DIR = Path("uuchuur_animals")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Image Generation Backend Configuration
# Option 1: Pollinations.ai - COMPLETELY FREE, no API key needed! ⭐
# - No setup required, just works
# - Uses Stable Diffusion
USE_POLLINATIONS = True

# Option 2: Replicate (Stable Diffusion) - Has free tier, then very cheap
# - Get API key from: https://replicate.com/account/api-tokens
# - Set in environment: $env:REPLICATE_API_TOKEN="r8_..."
# - Install: pip install replicate
USE_REPLICATE = False

# Option 3: OpenAI (DALL-E) - More expensive
# - Set in environment: $env:OPENAI_API_KEY="sk-..."
# - Install: pip install openai
USE_OPENAI = False

if USE_REPLICATE:
    import replicate
elif USE_OPENAI:
    from openai import OpenAI
    client = OpenAI()

# Base art style for *every* image
BASE_STYLE = (
    "Traditional Mongolian folk painting, Tsagaan Zurag inspired, "
    "vibrant color, clean light background, decorative game card border, "
    "flat 2D illustration, no text."
)

# ================================
#  PROMPT DEFINITIONS
# ================================

def get_prompts() -> Dict[str, List[str]]:
    """Return all prompts grouped by animal type."""
    birds = [
        "A small brown steppe bird perched on a dry grass stem, facing right.",
        "A blue songbird flying over Mongolian grassland, wings spread.",
        "A red-breasted bird standing on a rock beside a small stream.",
        "A white bird gliding with wings open against a pale sky.",
        "A yellow bird perched on a fence post near a distant ger.",
        "A speckled bird pecking at seeds on the ground.",
        "A black bird with glossy feathers flying low over the steppe.",
        "A bird with green and brown plumage resting on a branch.",
        "Two small birds sitting side by side on a twig.",
        "A bird mid-flight, viewed from below, wings forming a V-shape.",
        "A bird drinking water from a shallow puddle.",
        "A pale gray bird perched on a small bush, looking left.",
        "A bird with a long tail perched on a rock outcrop.",
        "A round, fluffy bird standing in short grass.",
        "A bird with striped wings flying diagonally upward.",
        "A colorful bird flying with mountains in the far background.",
        "A bird perched on a wooden stake near a horse tether.",
        "A small bird hopping on stones near a tiny pond.",
        "A bird with orange chest feathers perched on a twig.",
        "A bird flying low over tall golden grass.",
        "A white and gray bird perched on a lone tree branch.",
        "A bird with a short tail standing on bare earth.",
        "A bird mid-flight, wings fully stretched, beak slightly open.",
        "A bird perched on a rock with clouds behind.",
        "A bird under a small shrub, partially hidden by leaves.",
        "A slim bird standing on one leg in shallow water.",
        "A bird with bold black and white markings perched on a branch.",
        "A bird flying with a curved path, tail feathers trailing.",
        "A crimson-accented bird sitting near wildflowers.",
        "A bird perched on a stone cairn in the steppe.",
        "A bird gliding over a rolling hill, wings horizontal.",
        "A bird perched near a blooming desert flower.",
        "A bird standing on a small mound of earth, looking upwards.",
        "A bird with bright blue wings sitting on a twig.",
        "A brown bird flying past a distant river.",
        "A small bird perched on the roof edge of a ger.",
        "A bird mid-flight, wings angled backward as if diving.",
        "A bird resting on a piece of driftwood.",
        "A bird with spotted chest feathers standing on a rock.",
        "A bird hopping between two stones, one foot lifted.",
        "A bird perched on a thin reed bending slightly.",
        "A bird flying with tail spread wide, head turned slightly.",
        "A pale bird standing in short grass under a clear sky.",
        "A bird perched on a branch with a single leaf.",
        "A bird soaring high, shown small against a wide sky.",
        "A bird perched on a low fence with distant mountains.",
        "A bird pecking at the ground with tail angled up.",
        "A bird standing on a stone near a tiny sprout of grass.",
        "A bird perched on a dry twig, feathers slightly ruffled.",
        "A bird flying straight toward the viewer, wings open.",
        "A bird standing on a rock beside scattered pebbles.",
        "A bird perched low in a bush, framed by simple leaves.",
        "A bird gliding with one wing slightly higher than the other.",
        "A bird perched on a lone stake with a rope tied to it.",
        "A bird flying diagonally downward over grassland.",
        "A small bird resting on a patch of snow on the steppe.",
        "A bird perched on a rock with a distant ger settlement.",
        "A bird standing near a hoof print in the dirt.",
        "A bird flying past a simple crescent moon in the sky.",
        "A bird perched on a low rock with tiny flowers.",
        "A bird mid-flight, wings curved into a gentle arc.",
        "A bird standing on the edge of a small hill, looking back.",
        "A bird perched beside a simple wooden post with rope.",
        "A bird flying above the steppe with faint clouds and sun.",
    ]

    rabbits = [
        "A small brown rabbit sitting in short grass, ears upright.",
        "A white rabbit crouching near a rock, looking left.",
        "A gray rabbit standing on hind legs sniffing the air.",
        "A rabbit mid-hop with front legs lifted, back legs extended.",
        "A rabbit resting beside a small bush, ears relaxed.",
        "A rabbit sitting on a gentle hill with sky behind.",
        "A rabbit nibbling on a blade of grass, head lowered.",
        "A rabbit running across the steppe, ears streaming back.",
        "A rabbit curled into a tight ball, eyes half closed.",
        "Two rabbits sitting close together, one facing forward, one sideways.",
        "A rabbit peeking out from behind a rock.",
        "A rabbit sitting beside a desert flower, nose pointed at it.",
        "A rabbit mid-turn, body twisted slightly, one ear tilted.",
        "A rabbit resting near a simple stone cairn.",
        "A rabbit with a darker patch over one eye, sitting calmly.",
        "A rabbit hopping down a small slope.",
        "A rabbit sitting under a tiny shrub, partially shaded.",
        "A rabbit stretching forward with back arched.",
        "A rabbit standing on hind legs, looking toward distant mountains.",
        "A rabbit curled near a small puddle of water.",
        "A rabbit sitting on bare earth with a few tufts of grass.",
        "A rabbit mid-hop, both front paws off the ground.",
        "A rabbit resting beside a simple wooden fence post.",
        "A rabbit sitting with one ear up and one ear down.",
        "A rabbit facing away, tail visible, head turned slightly back.",
        "A rabbit crouching low as if hiding in the grass.",
        "A rabbit sitting near a ger drawn small in the background.",
        "A rabbit leaping over a small rock.",
        "A rabbit resting with legs tucked under its body.",
        "A rabbit running along the base of a small hill.",
        "A rabbit sniffing a sprout of new grass.",
        "A rabbit sitting on a patch of mixed soil and pebbles.",
    ]

    musk_deer = [
        "A musk deer standing gracefully on a rocky patch of steppe, side view.",
        "A musk deer walking slowly, head lowered, small tusks visible.",
        "A musk deer standing near a single shrub, mountains behind.",
        "A musk deer looking toward the viewer, legs straight, calm pose.",
        "A musk deer standing on a small hill, tail slightly raised.",
        "A musk deer grazing on low grass, head bent down.",
        "A musk deer stepping carefully over stones.",
        "A musk deer standing beside a small tree trunk.",
        "A musk deer turning its head back as if looking behind.",
        "A musk deer resting with legs folded under its body.",
        "A musk deer standing near a stream with simple ripples.",
        "A musk deer mid-step, one front leg lifted.",
        "A musk deer standing close to a rocky outcrop, sky behind.",
        "A musk deer in profile, with detailed fur and antler stubs.",
        "A musk deer standing on sparse grass under a pale sun.",
        "A musk deer standing between two simple boulders.",
    ]

    deer = [
        "A proud deer with branching antlers standing on a ridge, side view.",
        "A deer standing near a sparse tree, looking toward distant mountains.",
        "A deer grazing on short grass, antlers tilted forward.",
        "A deer stepping down from a rock, one leg extended.",
        "A deer standing tall, head high, antlers spread like a crown.",
        "A deer resting on the ground, legs folded, antlers visible.",
        "A deer walking along a riverbank, reflection hinted in water.",
        "A deer silhouetted against a pale sun on the horizon.",
    ]

    snow_leopard = [
        "A snow leopard standing on a rocky ledge, spotted fur, tail curled.",
        "A snow leopard crouching low as if stalking, eyes focused.",
        "A snow leopard lying on a rock, tail hanging down, relaxed pose.",
        "A snow leopard mid-step on snowy ground, mountains faint behind.",
    ]

    tiger = [
        "A tiger standing powerfully on flat ground, stripes bold, facing right.",
        "A tiger mid-stride, one paw forward, tail curved upward, intense gaze.",
    ]

    lion = [
        "A majestic lion standing on a central rock, full mane flowing, facing slightly toward the viewer, strong and calm, clearly the highest-rank animal.",
    ]

    return {
        "bird": birds,
        "rabbit": rabbits,
        "musk_deer": musk_deer,
        "deer": deer,
        "snow_leopard": snow_leopard,
        "tiger": tiger,
        "lion": lion,
    }

# ================================
#  IMAGE GENERATION BACKEND
# ================================

def generate_image(prompt: str, max_retries: int = 5) -> bytes:
    """
    Generate a single image from a prompt.
    Supports Pollinations.ai (free), Replicate (Stable Diffusion), or OpenAI (DALL-E).
    Return raw image bytes (PNG).
    Includes retry logic for handling temporary errors.
    """
    import requests
    import base64
    import time
    from urllib.parse import quote
    
    full_prompt = f"{BASE_STYLE} {prompt}"
    
    if USE_POLLINATIONS:
        # ---- Pollinations.ai - FREE! ----
        # Simple API, no key needed
        encoded_prompt = quote(full_prompt)
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&nologo=true"
        
        # Retry logic for handling 502 errors and other temporary issues
        for attempt in range(max_retries):
            try:
                response = requests.get(image_url, timeout=90)
                response.raise_for_status()
                return response.content
            except (requests.exceptions.HTTPError, requests.exceptions.Timeout) as e:
                if attempt < max_retries - 1:
                    wait_time = (attempt + 1) * 3  # 3, 6, 9, 12, 15 seconds
                    print(f"    ⚠️  Error (attempt {attempt + 1}/{max_retries}): {e}. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    raise  # Re-raise on final attempt
    
    elif USE_REPLICATE:
        # ---- Replicate Stable Diffusion ----
        # Using SDXL (Stable Diffusion XL) for high quality
        output = replicate.run(
            "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
            input={
                "prompt": full_prompt,
                "width": 1024,
                "height": 1024,
                "num_outputs": 1,
                "guidance_scale": 7.5,
                "num_inference_steps": 50,
            }
        )
        
        # output is a list of URLs
        image_url = output[0]
        response = requests.get(image_url)
        return response.content
    
    elif USE_OPENAI:
        # ---- OpenAI DALL-E ----
        response = client.images.generate(
            model="dall-e-3",
            prompt=full_prompt,
            size="1024x1024",
            response_format="b64_json",
            n=1
        )
        image_b64 = response.data[0].b64_json
        image_bytes = base64.b64decode(image_b64)
        return image_bytes
    
    else:
        raise RuntimeError(
            "No image backend configured. Set USE_POLLINATIONS=True, USE_REPLICATE=True, or USE_OPENAI=True"
        )

# ================================
#  MAIN LOOP
# ================================

def save_image(image_bytes: bytes, animal: str, index: int):
    """Save image bytes to output directory with a structured filename."""
    # index is 0-based; convert to 1-based with leading zeros
    filename = f"uuchuur_{animal}_{index+1:03d}.png"
    filepath = OUTPUT_DIR / filename
    with open(filepath, "wb") as f:
        f.write(image_bytes)
    print(f"Saved: {filepath}")

def main():
    import json
    import time
    
    prompts_by_animal = get_prompts()

    total = sum(len(v) for v in prompts_by_animal.values())
    print(f"Total prompts: {total} (should be 127)")
    print("=" * 70)
    
    failed_images = []
    successful_count = 0
    start_time = time.time()
    
    for animal, prompts in prompts_by_animal.items():
        print(f"\n=== Generating for {animal} ({len(prompts)} images) ===")
        for idx, desc in enumerate(prompts):
            full_desc = desc.strip()
            print(f"  [{animal} {idx+1:03d}] Prompt: {textwrap.shorten(full_desc, width=80)}")
            try:
                img_bytes = generate_image(full_desc)
                save_image(img_bytes, animal, idx)
                successful_count += 1
                print(f"    ✅ Success! ({successful_count}/{total} completed)")
                
                # Small delay to be nice to the free service
                if USE_POLLINATIONS:
                    time.sleep(1)
                    
            except Exception as e:
                error_msg = str(e)
                print(f"    ❌ FAILED after all retries: {error_msg[:100]}")
                failed_images.append({
                    "animal": animal,
                    "index": idx + 1,
                    "prompt": full_desc
                })
    
    # Summary
    elapsed_time = time.time() - start_time
    minutes, seconds = divmod(int(elapsed_time), 60)
    
    print("\n" + "=" * 70)
    print(f"🎉 GENERATION COMPLETE!")
    print(f"✅ Successful: {successful_count}/{total}")
    print(f"❌ Failed: {len(failed_images)}/{total}")
    print(f"⏱️  Time elapsed: {minutes}m {seconds}s")
    
    if failed_images:
        print(f"\n⚠️  Some images failed to generate. Saving failed list to 'failed_images.json'")
        with open("failed_images.json", "w") as f:
            json.dump(failed_images, f, indent=2)
        print("   You can retry these later by re-running the script.")
        print("\n   Failed images:")
        for fail in failed_images:
            print(f"   - {fail['animal']} #{fail['index']:03d}")
    else:
        print("\n🎊 All images generated successfully!")

if __name__ == "__main__":
    main()

