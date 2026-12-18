import random
import math
from PIL import Image, ImageDraw
import pandas as pd

# script for creating dot stimuli with two sets deteremined based on a ratio
# script by Michelle Hurst, April 2022

# setting up canvas size
stimW = 400
stimH = 600

# setting global properties of the stim (for now, we could vary them though, e.g., vary dot size so that area is varied)
radius = 12
gap = 10
colorOptions = ["darkorange", "blue"]
hueNames = ["orange", "blue"]

# this is the list of stim we want to make
# includes: set1 size, set2 size, habtype as an indicator of stim category
stimList = pd.read_csv("stim_to_create_practice.csv")

# creating the functions needed to create the specs for circles, to draw the circles, and to export the image
# create specs
def generateDots(radius, gap, set1Color, set2Color, set1, set2):
    # creating a dot class to then load into 
    class dot: 
        def __init__(self, x, y, set1, set2, color): 
            self.x = x 
            self.y = y
            self.set1 = set1
            self.set2 = set2
            self.color = color
    n = 0
    while len(circleList) < (set1 + set2):
        # randomly generating x, y coordinates of the dot - using the if statement to add different colors to the dot
        # the first dots will be set1, up until set1 is maxed, then it'll be set2
        if n < set1:
            curDot = dot(random.randrange(radius + gap, stimW - radius - gap, 1), random.randrange(radius + gap, stimH - radius - gap, 1), set1, set2, set1Color)
        else:
            curDot = dot(random.randrange(radius + gap, stimW - radius - gap, 1), random.randrange(radius + gap, stimH - radius - gap, 1), set1, set2, set2Color)
        # now checking that the new dot doesn't overlap with the previously made dots
        overlap = False

        for i in range(0, len(circleList)):
            checkDot = circleList[i]
                # this distance needs to be larger than the radii of each dot + the required minimum gap
            distance = math.sqrt(pow(curDot.x - checkDot.x, 2) + pow(curDot.y - checkDot.y, 2))
            if distance < radius + radius + gap: 
                overlap = True

        if overlap == False:
            circleList.append(curDot)
            n = n + 1

# draw the circles
def create_circle(x, y, r, dotColor): #center coordinates, radius, dotColor which will be used for the outline and fill
    x0 = x - r
    y0 = y - r
    x1 = x + r
    y1 = y + r
    return draw.ellipse((x0, y0, x1, y1), fill = dotColor, outline = dotColor) 

# now to actually create the stim
# looping through the stimList and creating the dots needed for each

for v in range(1, 3): #to make two sets

    for m in range(0, len(colorOptions)): # to make a set for each color to be dominant, to be counterbalanced

        majorColor = colorOptions[m]
        minorColor = colorOptions[(m+1)%2]

        for j in range(0, len(stimList)): #to actually make each stimulus

            # setting up new image from PIL
            stim = Image.new('RGBA', (stimW, stimH), color = 'grey')
            draw = ImageDraw.Draw(stim)
            draw.rectangle([(0,0), (stimW - 1,stimH - 1)], outline = 'grey')

            # getting the number of dots in set1 and set2 from stimList
            set1 = stimList.iat[j, 0]
            set2 = stimList.iat[j, 1]

            # create specs for circles and add them to new circleList
            circleList = []
            generateDots(radius, gap, majorColor, minorColor, set1, set2)

            # draw each circle in the circleList
            for c in range(0, len(circleList)):
                create_circle(circleList[c].x, circleList[c].y, radius, circleList[c].color)
                
            # save image with name of the form disc_habtype_set1_set2
            fileName = "dots_int_" + str(hueNames[m]) + "_"  +  str(set1) + "_" + str(set2) +  ".png"
           
            stim.save("PracticeStim/" + fileName)