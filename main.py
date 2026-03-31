import tkinter
import PIL.Image, PIL.ImageTk
import cv2
from functools import partial
import imutils
import threading
import time

flag=True
complete=True
i=1
frame1=0

stream=cv2.VideoCapture("clip " + str(i) + ".mp4")
def play(speed):
    global frame1
    frame1 = stream.get(cv2.CAP_PROP_POS_FRAMES)
    stream.set(cv2.CAP_PROP_POS_FRAMES, frame1+speed)

    print("You clicked on Play! Speed is " + str(speed))

    grabbed, frame=stream.read()
    # print(grabbed)
    
    frame=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame=imutils.resize(frame, width=SET_WIDTH, height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0, 0, anchor=tkinter.NW, image=frame)

    global flag
    if flag:
        canvas.create_text(120, 25, text="Decision Pending", font="Times 20 bold", fill="white")
    flag=not flag


def pending(final_dec):
    # display pending image
    frame_cv2=cv2.cvtColor(cv2.imread("Decision Pending.jpg"), cv2.COLOR_BGR2RGB)
    frame_cv2=imutils.resize(frame_cv2, width=SET_WIDTH, height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame_cv2))
    canvas.image=frame
    canvas.create_image(0, 0, anchor=tkinter.NW, image=frame)

    # wait 1 sec
    time.sleep(1)

    # display sponsor image
    frame=cv2.cvtColor(cv2.imread("Sponsors.jpg"), cv2.COLOR_BGR2RGB)
    frame=imutils.resize(frame, width=SET_WIDTH, height=SET_HEIGHT)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0, 0, anchor=tkinter.NW, image=frame)

    # wait 1 sec
    time.sleep(1)

    # Give Out/Not Out
    # if final_dec=="Out":
    frame=cv2.cvtColor(cv2.imread(final_dec + ".jpg"), cv2.COLOR_BGR2RGB)
    frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image=frame
    canvas.create_image(0, 0, anchor=tkinter.NW, image=frame)
    global i, frame1, stream
    i+=1 
    if i==5:
        exit()
    stream=cv2.VideoCapture("clip " + str(i) + ".mp4")
    frame1 = stream.get(cv2.CAP_PROP_POS_FRAMES)
    
    

    # elif final_dec=="Not Out":
    #     frame=cv2.cvtColor(cv2.imread("Not Out.jpg"), cv2.COLOR_BGR2RGB)
    #     frame=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    #     canvas.image=frame
    #     canvas.create_image(0, 0, anchor=tkinter.NW, image=frame)

def decision(choice):
    thread=threading.Thread(target=pending, args=(choice,))
    thread.daemon=1
    thread.start()
    print("Player is " + choice)


SET_WIDTH=700
SET_HEIGHT=400
root=tkinter.Tk()


# Main Screen
root.title("DRS Decision Review System")
canvas=tkinter.Canvas(root, width=SET_WIDTH, height=SET_HEIGHT)

cv2_photo=cv2.cvtColor(cv2.imread("DRS Main Screen.jpg"), cv2.COLOR_BGR2RGB)
photo=PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(cv2_photo))
image_on_canvas=canvas.create_image(0, 0, anchor=tkinter.NW, image=photo)
canvas.pack()


# Buttons
btn=tkinter.Button(root, text="<< Previous (fast)", width=50, height=2, command=partial(play, -10))
btn.pack()

btn=tkinter.Button(root, text="< Previous (slow)", width=50, height=2, command=partial(play, -1.1))
btn.pack()

btn=tkinter.Button(root, text="Next (fast) >>", width=50, height=2, command=partial(play, 10))
btn.pack()

btn=tkinter.Button(root, text="Next (slow) >", width=50, height=2, command=partial(play, 1))
btn.pack()

btn=tkinter.Button(root, text="OUT", width=50, height=5, command=partial(decision, "Out"))
btn.pack()

btn=tkinter.Button(root, text="NOT OUT", width=50, height=5, command=partial(decision, "Not Out"))
btn.pack()


root.mainloop()