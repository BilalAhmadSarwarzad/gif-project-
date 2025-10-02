import imageio.v3 as iio

filenames = ['images/pic1.jpg', 'images/pic2.jpg']
images = []

for filename in filenames:
    images.append(iio.imread(filename))


iio.imwrite('kabul_sun.gif', images, duration=800, loop=0)

print(" I have  created GIF successfully! Check the GIF folder for kabul_sun.gif")
