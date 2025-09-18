import imageio.v3 as iio

filenames = [
    './misaImg/misamOne.png', './misaImg/misamTwo.png', './misaImg/misamThree.png',
    './misaImg/misamFour.png', './misaImg/misamFive.png', './misaImg/misamSix.png',
    './misaImg/misamSeven.png', './misaImg/misamEight.png', './misaImg/misamNine.png',
    './misaImg/misamTen.png', './misaImg/misamEleven.png', './misaImg/misamTwelve.png',
]

images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('misam.gif', images, duration = 200, loop = 0)