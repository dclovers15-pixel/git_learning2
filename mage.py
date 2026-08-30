from PIL import Image
from PIL import ImageFilter




def main ():
    with Image.open("image copy.jpg") as image:
        image =image.rotate(180)
        image = image.filter(ImageFilter.FIND_EDGES)
        image.save("image_180.jpg")




main()