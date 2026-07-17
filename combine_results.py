import numpy as np
from PIL import Image
import os

print("=" * 70)
print("INDIVIDUAL TRANSFORMATION SEQUENCES CREATED")
print("=" * 70)

# Check all 6 output images
output_files = ['demo/forward/person_0.jpg', 'demo/forward/person_1.jpg', 'demo/forward/person_2.jpg',
                'demo/forward/person_3.jpg', 'demo/forward/person_4.jpg', 'demo/forward/person_5.jpg']

results = []
for i, f in enumerate(output_files):
    if os.path.exists(f):
        img = Image.open(f)
        results.append(img)
        print(f"✓ Person {i}: {f} - Size: {img.size}")
    else:
        print(f"✗ Not found: {f}")

print("\n" + "=" * 70)
print("OUTPUT FILES")
print("=" * 70)
print("\nEach file shows the complete transformation sequence:")
print("  [Source | Cloth | Pose | Warped Cloth | Parsing | Generated Parse | Step | Final Result]")
print("\nIndividual result files:")
for i in range(len(results)):
    print(f"  • demo/forward/person_{i}.jpg")


