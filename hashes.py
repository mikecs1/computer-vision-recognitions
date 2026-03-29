# %%
import pandas as pd
import matplotlib.pyplot as plt
from glob import glob
import numpy as np
import test
import imagehash
from PIL import Image

# Read the image using OpenCV
img_cv2 = test.imread('image2.png')
img_cv2_resized = test.resize(img_cv2, (50, 100))

# Convert the image from BGR to RGB format
img_cv2_resized = test.cvtColor(img_cv2_resized, test.COLOR_BGR2RGB)
img_cv2 = test.cvtColor(img_cv2, test.COLOR_BGR2RGB)

# open the image using PIL
image2 = Image.open('image1.png')
img_phash = imagehash.phash(image2)
img_dhash = imagehash.dhash(image2)
img_ahash = imagehash.average_hash(image2)
img_whash = imagehash.whash(image2)

print(img_phash)
print(img_dhash)
print(img_ahash)
print(img_whash)

distanceAW = img_ahash - img_whash
similarityAW = 1 - distanceAW / (len(img_ahash.hash) ** 2)
print("Similarity (ahash - whash):", similarityAW * 100)

distancePD = img_phash - img_dhash
similarityPD = 1 - distancePD / (len(img_phash.hash) ** 2)
print("Similarity (phash - dhash):", similarityPD * 100)



fig, ax = plt.subplots(5, 1,figsize=(10, 10))
#ax.imshow(img_cv2)
ax[0].imshow(img_phash.hash, cmap='gray')
ax[0].set_title('phash')
ax[1].imshow(img_dhash.hash, cmap='gray')
ax[1].set_title('dhash')
ax[2].imshow(img_ahash.hash, cmap='gray')
ax[2].set_title('ahash')
ax[3].imshow(img_whash.hash, cmap='gray')
ax[3].set_title('whash')

# overlaping the 2 hashes

ax[4].imshow(img_phash.hash.astype(float), cmap='Reds', alpha=0.5)
ax[4].imshow(img_dhash.hash.astype(float), cmap='Blues', alpha=0.5)
ax[4].set_title('Overlap (red=pHash, blue=dHash)')


ax[0].axis('off')
ax[1].axis('off')
ax[2].axis('off')
ax[3].axis('off')
plt.show()