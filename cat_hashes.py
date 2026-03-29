import imagehash
from PIL import Image
from glob import glob
import matplotlib.pyplot as plt
import test

photos = glob('cats/*.jpg')

target = Image.open(photos[0])
target_hash = imagehash.phash(target)

# fig, ax = plt.subplots(2, 1, figsize=(10,10))
# ax[0].imshow(target_hash.hash, cmap ='gray')
# ax[1].imshow(target)
# plt.show()

results = []
for path in photos[1:100]:
    
    img = Image.open(path)
    h = imagehash.phash(img)
    
    distance = target_hash - h
    similarity = (1-distance / (len(target_hash)) ** 2) * 100

    results.append((path, similarity))

results.sort(key=lambda x: x[1], reverse=True)

# Print the top 5 results
for path, sim in results[:5]:
    print(f"{path} — {sim:.2f}%")

# Visualize the target and the top 5 similar images

fig2, ax2 = plt.subplots(1, 6, figsize=(10,10))
ax2[0].imshow(target)
ax2[0].set_title('Target')
ax2[0].axis('off')

for i, (path, sim) in enumerate(results[:5]):
    img = Image.open(path)
    ax2[i+1].imshow(img)
    ax2[i+1].set_title(f'Similarity: {sim:.2f}%')
    ax2[i+1].axis('off')

plt.tight_layout()
plt.show()

