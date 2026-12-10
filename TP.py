import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

SIZE = 4

# Question 1.1


def show_image(pixel: list, gray=False):
    if gray:
        plt.imshow(pixel, cmap='gray', vmin=0, vmax=255)
    else:
        plt.imshow(pixel)


# Question 2

test1 = np.array([[0.5] * SIZE] * SIZE)
img = Image.fromarray(test1)
img.show()
# img.save("Test1.png")
show_image(pixel=test1, gray=True)
