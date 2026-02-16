from tkinter import Tk, Canvas
import random
import math

def show_mouse_position(event):
    """check pixel"""
    print(f":x={event.x}, y={event.y}")

def toggle_eyes():
    """กระพิบตา"""
    current_color = c.itemcget(eye_left,'fill')
    new_color = c.body_color if current_color == 'white' else 'white'
    current_state = c.itemcget(pupil_M_left,'state')
    new_state = "normal" if current_state == "hidden" else "hidden"
    c.itemconfigure(pupil_M_left, state = new_state)
    c.itemconfigure(pupil_M_right, state = new_state)
    c.itemconfigure(eye_left,fill=new_color)
    c.itemconfigure(eye_right,fill=new_color)

def blink():
    blinks = random.choice([1, 2, 3])  # จะกระพริบกี่ครั้ง
    blink_once(0, blinks)

def blink_once(count, total_blinks):
    if count < total_blinks:
        toggle_eyes()  # ปิดตา
        root.after(150, toggle_eyes)  # เปิดตาอย่างรวดเร็ว
        root.after(300, lambda: blink_once(count + 1, total_blinks))  # ทำอีกครั้ง (หลังเปิด)
    else:
        next_blink_time = random.randint(2000, 4500)  # รอสุ่ม 2-4.5 วินาที
        root.after(next_blink_time, blink)

def toggle_pupils_upR(): #ตาเหล่
    if not c.eyes_R_crossed:
        c.move(pupil_M_left, 5, -15)
        c.move(pupil_M_right, 5, -15)
        c.eyes_R_crossed = True
    else:
        c.move(pupil_M_left, -5, 15)
        c.move(pupil_M_right, -5, 15)
        c.eyes_R_crossed = False

def toggle_pupils_upL(): #ตาเหล่
    if not c.eyes_L_crossed:
        c.move(pupil_M_left, -5, -15)
        c.move(pupil_M_right, -5, -15)
        c.eyes_L_crossed = True
    else:
        c.move(pupil_M_left, 5, 15)
        c.move(pupil_M_right, 5, 15)
        c.eyes_L_crossed = False

toggle = 0
def toggle_pupils_Random():
    global toggle 
    if not c.pupil_random_enabled:
        return
    toggle +=1 
    if(toggle == 1):    
        root.after(5000, toggle_pupils_upR)
    elif(toggle == 2):
        root.after(3000, toggle_pupils_upR)
    elif(toggle == 3):
        root.after(7000, toggle_pupils_upL)
    elif(toggle == 4):
        toggle = 0
        root.after(3000, toggle_pupils_upL)

    next_time = random.choice([3000,5000,7000,8500,10000])
    root.after(next_time, toggle_pupils_Random)

def look_at_mouse(event):
    """ทำให้ตาดำมองตามเมาส์"""
    c.pupil_random_enabled = False
    max_distance = 10  # ระยะสูงสุดที่ตาดำจะขยับออกจากศูนย์กลางลูกตา

    def move_pupil(eye_center, pupil_id):
        dx = event.x - eye_center[0]
        dy = event.y - eye_center[1]
        angle = math.atan2(dy, dx)
        distance = min(max_distance, math.hypot(dx, dy))
        x_offset = math.cos(angle) * distance
        y_offset = math.sin(angle) * distance

        new_x = eye_center[0] + x_offset
        new_y = eye_center[1] + y_offset

        # คำนวณตำแหน่งบน canvas จากจุดศูนย์กลาง
        pupil_coords = c.coords(pupil_id)
        pupil_width = (pupil_coords[2] - pupil_coords[0]) / 2
        pupil_height = (pupil_coords[3] - pupil_coords[1]) / 2

        c.coords(pupil_id,
                 new_x - pupil_width, new_y - pupil_height,
                 new_x + pupil_width, new_y + pupil_height)

    # จุดศูนย์กลางตาซ้ายและขวา
    left_eye_center = (240, 195)
    right_eye_center = (360, 195)
    move_pupil(left_eye_center, pupil_M_left)
    move_pupil(right_eye_center, pupil_M_right)
    #เรียกผีเสื้อ
    if(c.check_butterfly):
        c.itemconfigure(butterfly, state = "normal")
        c.coords(butterfly, event.x, event.y)
        c.itemconfigure(tongue, state = "normal")
        c.itemconfigure(delete_tongue, state = "normal")

    c.itemconfigure(mouthL_happy, state = "normal")
    c.itemconfigure(mouthR_happy, state = "normal")
    c.itemconfigure(mouthL_normal, state = "hidden")
    c.itemconfigure(mouthR_normal, state = "hidden")

def reset_pupils(event):
    """คืนตาดำกลับศูนย์กลางลูกตา"""
   
    c.pupil_random_enabled = True
     
    # จุดศูนย์กลางของตาซ้ายและขวา
    left_eye_center = (240, 200)
    right_eye_center = (360, 200)

    def move_pupil_to_center(center, pupil_id):
        coords = c.coords(pupil_id)
        width = (coords[2] - coords[0]) / 2
        height = (coords[3] - coords[1]) / 2
        c.coords(pupil_id,
                 center[0] - width, center[1] - height,
                 center[0] + width, center[1] + height)

    move_pupil_to_center(left_eye_center, pupil_M_left)
    move_pupil_to_center(right_eye_center, pupil_M_right)

    c.itemconfigure(butterfly, state = "hidden")
    c.check_butterfly = False

    c.itemconfigure(mouthL_happy, state = "hidden")
    c.itemconfigure(mouthR_happy, state = "hidden")
    c.itemconfigure(mouthL_normal, state = "normal")
    c.itemconfigure(mouthR_normal, state = "normal")
    c.itemconfigure(tongue, state = "hidden")
    c.itemconfigure(delete_tongue, state = "hidden")

'''def on_drag_start(event):
    c.drag_data = {"x": event.x, "y": event.y}

def on_drag_motion(event):
    dx = event.x - c.drag_data["x"]
    dy = event.y - c.drag_data["y"]
    c.move(butterfly, dx, dy)
    c.drag_data = {"x": event.x, "y": event.y}'''

def show_butterfly(event):
    #if not (125 <= event.x <= 465) and (100 <= event.y <= 395):
        #c.itemconfigure(butterfly, state = "normal")
        c.check_butterfly = True
        #root.after(5000,reset_buterfly)

#def reset_buterfly():
    #c.itemconfigure(butterfly_id, state = "hidden")

'''def show_happy(event):
    if(125 <= event.x <= 465) and (100 <= event.y <= 395):
        c.itemconfigure(mouthL_happy, state = "normal")
        c.itemconfigure(mouthR_happy, state = "normal")
        c.itemconfigure(mouthL_normal, state = "hidden")
        c.itemconfigure(mouthR_normal, state = "hidden")
        c.itemconfigure(tongue, state = "normal")
        c.itemconfigure(delete_tongue, state = "normal")
        root.after(5000,reset_mouth)
#
def reset_mouth():
    c.itemconfigure(mouthL_happy, state = "hidden")
    c.itemconfigure(mouthR_happy, state = "hidden")
    c.itemconfigure(mouthL_normal, state = "normal")
    c.itemconfigure(mouthR_normal, state = "normal")
    c.itemconfigure(tongue, state = "hidden")
    c.itemconfigure(delete_tongue, state = "hidden")'''

#เปลี่ยน สีตัว
def Double_button3(event):
    pet_colors = ['#FF0099', '#CC33FF', '#6666FF', '#8A2BE2','#D3D3D3','#E6E6FA','#000000']
    if(125 <= event.x <= 465) and (100 <= event.y <= 395):
        c.body_color = random.choice(pet_colors)
        c.itemconfigure(eye_left, outline=c.body_color, fill='white')
        c.itemconfigure(eye_right, outline=c.body_color, fill='white')
        c.itemconfigure(body1, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(body2, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(body3, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(body4, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(ear_left, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(ear_right, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(delete_tongue, outline=c.body_color, fill=c.body_color)
        c.itemconfigure(moustacheL1, fill=c.body_color)
        c.itemconfigure(moustacheL2, fill=c.body_color)
        c.itemconfigure(moustacheL3, fill=c.body_color)
        c.itemconfigure(moustacheR1, fill=c.body_color)
        c.itemconfigure(moustacheR2, fill=c.body_color)
        c.itemconfigure(moustacheR3, fill=c.body_color)

        #root.after(5000, Double_button3)
#เปลี่ยน background
def change_bg():
    c.ss = 'Meow'
    c.cc = "#FFE9F8"
    c.fs = 40
    for bg in background_elements:
        c.itemconfig(bg, text=f' {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} ', font=("Arial", c.fs, "bold"), fill=c.cc)
        x, y = c.coords(bg)
    if y == 370:
        movedown_bg()
    else :
        moveup_bg()

#ขยับ background ขึ้น
def moveup_bg():
    for bg in background_elements:
        c.move(bg, 0, -20)
    root.after(500, movedown_bg)

#ขยับ background ลง
def movedown_bg():
    for bg in background_elements:
        c.move(bg, 0, 20)
    root.after(500, change_bg)
   
#BODY
root = Tk()
root.title("Meow")
c = Canvas(root, width=600, height=400)
c.configure(bg='SkyBlue1', highlightthickness=0) # canvas
c.body_color = '#000000'
c.ss = 'Meow'
c.cc = "#FFE9F8"
c.fs = 40

#สร้าง background
background_elements = []
for i in range(5):
    bg = c.create_text(200, 30 + i * 90, text=f' {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} {c.ss} ', font=("Arial", c.fs, "bold"), fill=c.cc)
    background_elements.append(bg)
#หู
ear_left = c.create_polygon(235,141,170,180,173,99, outline=c.body_color,fill=c.body_color)
c.create_polygon(215,141,181,180,184,120, outline='#FF99CC',fill='#FF99CC')
ear_right = c.create_polygon(365,141,430,180,427,99, outline=c.body_color,fill=c.body_color) 
c.create_polygon(385,141,419,180,416,120, outline='#FF99CC',fill='#FF99CC')
#ตัว
body1 = c.create_oval(150,120,450,320, outline=c.body_color,fill=c.body_color)
body2 = c.create_oval(150,140,320,310, outline=c.body_color,fill=c.body_color)
body3 = c.create_oval(280,140,450,310, outline=c.body_color,fill=c.body_color)
body4 = c.create_oval(210,260,390,600, outline=c.body_color,fill=c.body_color)

#ตา
eye_left = c.create_oval(200,155,280,235, outline=c.body_color,fill='white')
#pupil_M_left = c.create_oval(220,160,270,210,outline='black',fill='black')
#pupil_I_left = c.create_oval(253,170,263,180,outline='white',fill='white')
pupil_M_left = c.create_oval(215,175,265,225,outline='black',fill='black')
#pupil_I_left = c.create_oval(235,190,245,200,outline='white',fill='white')

eye_right = c.create_oval(320,155,400,235, outline=c.body_color,fill='white')
#pupil_M_right = c.create_oval(340,160,390,210,outline='black',fill='black')
#pupil_I_right = c.create_oval(373,170,383,180,outline='white',fill='white')
pupil_M_right = c.create_oval(335,175,385,225,outline='black',fill='black')
#pupil_I_right = c.create_oval(355,190,365,200,outline='white',fill='white')



#ปาก
mouthL_normal = c.create_line(290,250,282,260,300,240,fill='#FF99CC',smooth=True, width=2,state="normal")
mouthR_normal = c.create_line(300,240,318,260,310,250,fill='#FF99CC',smooth=True, width=2,state="normal")
#mouthL_sad = c.create_line(290,250,282,260,300,240,fill='#FF99CC',smooth=True, width=2,state="hidden")
#mouthR_sad = c.create_line(300,240,318,260,310,250,fill='#FF99CC',smooth=True, width=2,state="hidden")
tongue = c.create_arc(280, 285, 320, 200, outline='red', fill='red', start=0, extent=-180,state="hidden")
delete_tongue = c.create_polygon(
    271, 241,
    273, 245,
    277, 249,
    280, 249,
    286, 251,
    291, 247,
    293, 246,
    294, 246,
    294, 247,
    295, 244,
    295, 246,
    296, 244,
    297, 242,
    298, 240,
    299, 239,
    300, 239,
    301, 239,
    304, 243,
    305, 247,
    308, 245,
    311, 250,
    320, 250,
    321, 251,
    326, 250,
    329, 246,
    331, 242,
    301, 241,
    271, 242,
    outline=c.body_color,
    fill=c.body_color,
    state="hidden",
    smooth=True,
    splinesteps=100
)
#ปาก
mouthL_happy = c.create_line(270,240,282,260,300,240,fill='#FF99CC',smooth=True, width=2,state="hidden")
mouthR_happy = c.create_line(300,240,318,260,330,240,fill='#FF99CC',smooth=True, width=2,state="hidden")
nose = c.create_oval(290,210,310,220,outline='#FF99CC',fill='#FF99CC')
c.create_rectangle(299.5,220,300.5,242,outline='#FF99CC',fill='#FF99CC')


#หนวด
moustacheL1 = c.create_line(180,235,145,228,123,222, fill=c.body_color,smooth=True, width=5)
moustacheL2 = c.create_line(180,245,145,248,120,250, fill=c.body_color,smooth=True, width=5)
moustacheL3 = c.create_line(180,255,145,268,125,275, fill=c.body_color,smooth=True, width=5)
moustacheR1 = c.create_line(420,235,445,228,477,222, fill=c.body_color,smooth=True, width=5)
moustacheR2 = c.create_line(420,245,445,248,480,250, fill=c.body_color,smooth=True, width=5)
moustacheR3 = c.create_line(420,255,445,268,475,275, fill=c.body_color,smooth=True, width=5)

#ผีเสื้อ
butterfly = c.create_text(100, 100, text="🦋", font=("Arial",50),state="hidden")
#END BODY

c.pack()
c.bind('<Button-1>',show_mouse_position)
c.bind('<Motion>', look_at_mouse)
c.bind('<Leave>', reset_pupils)
#c.bind('<Double-1>',show_happy)
c.bind('<Double-3>',Double_button3)
c.bind('<Double-1>',show_butterfly)
#c.tag_bind(butterfly_id, "<Button-1>", on_drag_start)
#c.tag_bind(butterfly_id, "<B1-Motion>", on_drag_motion)


c.eyes_L_crossed = False
c.eyes_R_crossed = False
c.pupil_random_enabled = True
c.check_butterfly = False

root.after(1000,blink)
root.after(10000,toggle_pupils_Random)
root.after(500, change_bg)
root.mainloop()