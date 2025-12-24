# Import all the nessary libraies
# PIL (python Imaging Library) Provides image editing capabilities to the python interpreter
from tkinter import *
from PIL import Image, ImageTk


#Creat a window with atitle bar and set its geometry as well
root= Tk()
root.title('image')
root.geometry('400x400')

# Now use Image.open to open and identify the given image file.
upload = Image.open("img.jpg")

#Convert this Image to Tkinter compitable image
image = ImageTk.photoimage(upload)

#Add image to tkinter Label
label = Label(root, image=image, height=350, width=300)
label.place(x=50, y=0)
label2 = Label(root, text="THis is how you add image in tkinter Window")
label2.place(x=40, y=360)

#Run the application
root.mainloop()