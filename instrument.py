
#imports
import PySimpleGUI as gui
import math
import random

#variables
AWA = 38
AWS = 0
TWA = 0
TWS = 0
ABA = 28
ARA = 162
SPD = 0
TGS = 0
LEE = -12
prc_accept = 90
prc_nonacc = 70

#dashboard variables
CenX=400
CenY=270
#dashboard colors
db_circle_outr_col = '#3F3F3F'
db_circle_main_col = '#4F4F4F'
db_circle_innr_col = '#2F2F2F'
db_instrm_line_col = '#CFCFCF'
db_instrm_tckA_col = '#BFBFBF'
db_instrm_tckB_col = '#9F9F9F'
db_instrm_font_col = '#C8C8C8'
db_lcdisp_back_col = '#1F1F1F'
db_lcdisp_line_col = '#4F4F4F'
db_lcdisp_vals_col = '#E0E0FF'
db_needle_leew_col = '#55FF22'
db_needle_trwa_col = '#AAAAAA'
db_needle_apwa_col = '#FF0000'
db_needle_cpln_col = '#323232'
db_needle_cpfl_col = '#AAAABC'

#window layout
layout = [
    [gui.Graph(canvas_size = (800,480), graph_bottom_left = (0,0), graph_top_right = (800,480),
               enable_events = True, background_color = 'black', key = 'Graph')]
]
window = gui.Window('3dX Racer v0.01', layout, background_color = '#000000', size=(800,480),
                    margins = (0,0), element_padding = (0,0),
                    keep_on_top = True, no_titlebar = True, finalize = True)
dash = window ['Graph']
#dash.draw_image (filename = '/home/pi/Code/RP_BG_4.png', location = (0,455))


#Dashboard Setup

#Wind instrument
dash.draw_circle (center_location = (CenX,CenY), radius = 195, fill_color = db_circle_outr_col,
                  line_color = db_instrm_line_col, line_width = 2)
dash.draw_circle (center_location = (CenX,CenY), radius = 180, fill_color = db_circle_main_col,
                  line_color = db_instrm_line_col, line_width = 2)
dash.draw_circle (center_location = (CenX,CenY), radius = 90, fill_color = db_circle_innr_col,
                  line_color = db_instrm_line_col, line_width = 1)

#Scale & ticklines
Lgtl=180
Ofst=160
for i in range (0,12):
    a = math.radians(30*i)
    x1 = CenX+Ofst*math.sin(a)
    y1 = CenY+Ofst*math.cos(a)
    x2 = CenX+Lgtl*math.sin(a)
    y2 = CenY+Lgtl*math.cos(a)
    dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = db_instrm_tckA_col, width = 4)
Ofst=165
for i in range (2,35):
    a = math.radians(10*i)
    x1 = CenX+Ofst*math.sin(a)
    y1 = CenY+Ofst*math.cos(a)
    x2 = CenX+Lgtl*math.sin(a)
    y2 = CenY+Lgtl*math.cos(a)
    dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = db_instrm_tckA_col, width = 2)
Ofst=170
for i in range (10,170):
    a = math.radians(2*i)
    x1 = CenX+Ofst*math.sin(a)
    y1 = CenY+Ofst*math.cos(a)
    x2 = CenX+Lgtl*math.sin(a)
    y2 = CenY+Lgtl*math.cos(a)
    dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = db_instrm_tckB_col, width = 1)
Lgtl=90
Ofst=78
for i in range (-6,7):
    a = math.radians(10*i)
    x1 = CenX+Ofst*math.sin(a)
    y1 = CenY+Ofst*math.cos(a)
    x2 = CenX+Lgtl*math.sin(a)
    y2 = CenY+Lgtl*math.cos(a)
    dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = db_instrm_tckA_col, width = 1)
for i in range (1,6):
    a = math.radians(30*i)
    x1 = CenX+140*math.sin(a)
    y1 = CenY+140*math.cos(a)
    dash.draw_text (text = (30*(i)), location = (x1,y1), color = db_instrm_font_col,
                    font = ('piboto Regular', 14))
for i in range (7,12):
    a = math.radians(30*i)
    x1 = CenX+140*math.sin(a)
    y1 = CenY+140*math.cos(a)
    dash.draw_text (text = 360-(30*(i)), location = (x1,y1), color = db_instrm_font_col,
                    font = ('piboto Regular', 14))
dash.draw_text (text = "LEEWAY", location = (CenX,CenY-35), color = db_instrm_font_col,
                font = ('piboto Regular', 7))
dash.draw_text (text = "WIND", location = (CenX,CenY+140), color = db_instrm_font_col,
                font = ('piboto Regular', 7))
dash.draw_text (text = "APPARENT", location = (CenX,CenY+125), color = db_needle_apwa_col,
                font = ('piboto Regular', 7))
dash.draw_text (text = "TRUE", location = (CenX,CenY+110), color = db_needle_trwa_col,
                font = ('piboto Regular', 7))
#TWA
dTWA = TWA
a = math.radians(dTWA)
x1 = CenX + 120*math.sin(a)
y1 = CenY + 120*math.cos(a)
NDL_TWA = dash.draw_line (point_from = (CenX,CenY), point_to = (x1,y1), color = db_needle_trwa_col, width = 2)

#LEE
dash.draw_rectangle (top_left = (CenX-25,CenY-45), bottom_right = (CenX+25,CenY-77),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 2)
dLEE = LEE
a = math.radians(dLEE)
x0 = CenX+70*math.sin(a)
y0 = CenY+70*math.cos(a)
x1 = CenX+2*math.sin(a-90)
y1 = CenY+2*math.cos(a-90)
x2 = CenX+2*math.sin(a+90)
y2 = CenY+2*math.cos(a+90)
NDL_LEE = dash.draw_polygon ([(x1,y1),(x2,y2),(x0,y0)],
                             fill_color = db_needle_leew_col, line_color = db_needle_leew_col, line_width = 1)
LCD_LEE = dash.draw_text (text = abs(dLEE), location = (CenX,CenY - 61), color = db_lcdisp_vals_col,
                          font = ('DSEG7Classic', 14))

#AWA
dAWA = AWA
a = math.radians(dAWA)
x0 = CenX+150*math.sin(a)
y0 = CenY+150*math.cos(a)
x1 = CenX+3*math.sin(a-90)
y1 = CenY+3*math.cos(a-90)
x2 = CenX+3*math.sin(a+90)
y2 = CenY+3*math.cos(a+90)
NDL_AWA = dash.draw_polygon ([(x1,y1),(x2,y2),(x0,y0)],
                             fill_color = db_needle_apwa_col, line_color = db_needle_apwa_col, line_width = 1)

#Needle cup
NDL_CUP = dash.draw_circle (center_location = (CenX,CenY), radius = 7,
                            fill_color = db_needle_cpfl_col, line_color = db_needle_cpln_col, line_width = 1)

#AWS/TWS
dash.draw_rectangle (top_left = (CenX-25,CenY-99), bottom_right = (CenX+25,CenY-160),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 2)
LCD_AWS = dash.draw_text (text = AWS, location = (CenX,CenY-115), color = db_lcdisp_vals_col, 
                          font = ('DSEG7Classic', 14))
LCD_TWS = dash.draw_text (text = '--', location = (CenX,CenY-145), color = db_lcdisp_vals_col,
                          font = ('DSEG7Classic', 14))



#---------------------


#ABA
dash.draw_rectangle (top_left = (CenX+155,CenY+190), bottom_right = (CenX+205,CenY+140),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 2)
dash.draw_text (text = 'ABA', location = (CenX+180,CenY+176), color = db_lcdisp_vals_col,
                font = ('DSEG14Classic', 14))
a = math.radians(ABA)
x1 = CenX+181*math.sin(a)
y1 = CenY+181*math.cos(a)
x2 = CenX+195*math.sin(a)
y2 = CenY+195*math.cos(a)
NDL_ABA = dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = 'yellow', width = 6)
LCD_ABA = dash.draw_text (text = ABA, location = (CenX+188,CenY+154), color = db_lcdisp_vals_col,
                          font = ('DSEG14Classic', 14))

#ARA
dash.draw_rectangle (top_left = (CenX+155,CenY-140), bottom_right = (CenX+205,CenY-190),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 2)
dash.draw_text (text = 'ARA', location = (CenX+180,CenY-153), color = db_lcdisp_vals_col,
                font = ('DSEG14Classic', 14))
a = math.radians(ARA)
x1 = CenX+181*math.sin(a)
y1 = CenY+181*math.cos(a)
x2 = CenX+195*math.sin(a)
y2 = CenY+195*math.cos(a)
NDL_ARA = dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = '#55FF22', width = 6)
LCD_ARA = dash.draw_text (text = ARA, location = (CenX+180,CenY-176), color = db_lcdisp_vals_col,
                    font = ('DSEG14Classic', 14))





#Speed instrument
dash.draw_rectangle (top_left = (CenX-280,10), bottom_right = (CenX-230,460),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 3)
dash.draw_line (point_from = (CenX-254,20), point_to = (CenX-254,420), color = db_instrm_line_col, width = 2)
for i in range (0,101):
    x1 = CenX-265
    x2 = CenX-244
    y = 20+4*i
    dash.draw_line (point_from = (x1,y), point_to = (x2,y), color = db_instrm_tckB_col, width = 1)
for i in range (0,21):
    x1 = CenX-265
    x2 = CenX-244
    y = 20+20*i
    dash.draw_line (point_from = (x1,y), point_to = (x2,y), color = db_instrm_tckA_col, width = 2)
for i in range (0,11):
    x1 = CenX-270
    x2 = CenX-239
    y = 20+40*i
    dash.draw_line (point_from = (x1,y), point_to = (x2,y), color = db_instrm_tckA_col, width = 4)
    dash.draw_point ((CenX-255,y), color = db_lcdisp_back_col, size = 20)
    dash.draw_text (text = i, location = (CenX-255,y), color = '#F0F0F0', font = ('piboto Regular', 10))

#TGS
dash.draw_rectangle (top_left = (CenX-155,CenY+190), bottom_right = (CenX-205,CenY+140),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 2)
dash.draw_text (text = 'TGS', location = (CenX-181,CenY+176), color = db_lcdisp_vals_col,
                font = ('DSEG14Classic', 14))
LCD_TGS = dash.draw_text (text = '---', location = (CenX-181,CenY+154), color = 'light green',
                          font = ('DSEG14Classic', 14))

#PRC
dash.draw_rectangle (top_left = (CenX-155,CenY-140), bottom_right = (CenX-205,CenY-190),
                     fill_color = db_lcdisp_back_col, line_color = db_lcdisp_line_col, line_width = 2)
dash.draw_text (text = 'TG%', location = (CenX-181,CenY-153), color = db_lcdisp_vals_col,
                font = ('DSEG14Classic', 14))
LCD_PRC = dash.draw_text (text = '---', location = (CenX-181,CenY-175), color = db_lcdisp_vals_col,
                font = ('DSEG14Classic', 14))

#Needles & diff LCD
dSPD = SPD
dTGS = TGS
NDL_TGS = dash.draw_polygon ([(CenX-231,20+40*dTGS+4),(CenX-231,20+40*dTGS-4),(CenX-248,20+40*dTGS)],
                             fill_color='light green', line_color='light green', line_width = 1)
NDL_SPD = dash.draw_polygon ([(CenX-279,20+40*dSPD+4),(CenX-279,20+40*dSPD-4),(CenX-260,20+40*dSPD)],
                             fill_color='red', line_color='red', line_width = 1)
LCD_SDF = dash.draw_text (text = '---', location = (CenX-255,CenY+174), color = db_lcdisp_vals_col,
                          font = ('DSEG14Classic', 12))





#heel instrument (1/2?)
dash.draw_arc ((CenX-800,CenY+1600-240),(CenX+800,CenY-240), extent = 30, start_angle = -105,
               arc_color = '#FFFFFF', line_width = 2, style = 'arc')


#heel instrument
for i in range (33,40):
    a = math.radians(i*5)
    x1 = CenX+785*math.sin(a)
    y1 = (CenY+800-240)+785*math.cos(a)
    x2 = CenX+799*math.sin(a)
    y2 = (CenY+800-240)+799*math.cos(a)
    dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = '#FFFFFF', width = 2)

for i in range (165,195):
    a = math.radians(i)
    x1 = CenX+790*math.sin(a)
    y1 = (CenY+800-240)+790*math.cos(a)
    x2 = CenX+799*math.sin(a)
    y2 = (CenY+800-240)+799*math.cos(a)
    dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = '#FFFFFF', width = 1)

for i in range (33,40):
    a = math.radians(i*5)
    x1 = CenX+820*math.sin(a)
    y1 = (CenY+800-240)+820*math.cos(a)
    dash.draw_text (text = abs(360-i*10), location = (x1,y1), color = '#F0F0F0',
                    font = ('piboto Regular', 10), angle = 0, text_location = 'center')

dash.draw_rectangle (top_left = (CenX-15,CenY-230), bottom_right = (CenX+15,CenY-250),
                     fill_color = '#2F2F2F', line_color = '#6F6F6F', line_width = 1)






#ASA needle
ASA = 72
a = math.radians(ASA)
x1 = CenX+181*math.sin(a)
y1 = CenY+181*math.cos(a)
x2 = CenX+195*math.sin(a)
y2 = CenY+195*math.cos(a)
NDLASA = dash.draw_line (point_from = (x1,y1), point_to = (x2,y2), color = 'cyan', width = 6)




#HLC needle (1/2)
HLC = 18.2 
a = math.radians(HLC/2+180)
x1 = CenX+801*math.sin(a)
y1 = (CenY+800-240)+801*math.cos(a)
x2 = CenX+815*math.sin(a)
y2 = (CenY+800-240)+815*math.cos(a)
NDLHLC = dash.draw_line (point_from = (x1,y1), point_to = (x2,y2),
                         color = 'green', width = 10)

#HLT needle (1/2)
HLT = 22.3 
a = math.radians(HLT/2+180)
x1 = CenX+785*math.sin(a)
y1 = (CenY+800-240)+785*math.cos(a)
x2 = CenX+799*math.sin(a)
y2 = (CenY+800-240)+799*math.cos(a)
NDLHLT = dash.draw_line (point_from = (x1,y1), point_to = (x2,y2),
                         color = 'red', width = 4)







#Wind Data displays
h = dash.draw_text (text = '22', location = (CenX,CenY-240), color = '#F0F0F0',
                    font = ('DSEG7Classic', 9), angle = 0, text_location = 'center')

def updateDisaply():
    updateDisplaySpeed()
    updateDislpayWind()

def updateDisplaySpeed():
    global SPD
    global TGS
    global dSPD
    global dTGS
    global NDL_SPD
    global NDL_TGS
    global LCD_SDF
    global LCD_TGS
    global LCD_PRC
    global CenX
    global CenY
    global db_lcdisp_vals_col
    global prc_accept
    global prc_nonacc 

    #update speed comparison instrument
    if SPD - dSPD > 0.2 : dSPD = dSPD + 0.2
    elif (SPD - dSPD > 0) and (SPD - dSPD < 0.2) : dSPD = SPD 
    elif SPD - dSPD < -0.2 : dSPD = dSPD - 0.2
    elif (SPD - dSPD < 0) and (SPD - dSPD > -0.2) : dSPD = SPD

    if TGS - dTGS > 0.2 : dTGS = dTGS + 0.2
    elif (TGS - dTGS > 0) and (TGS - dTGS < 0.2) : dTGS = TGS 
    elif TGS - dTGS < -0.2 : dTGS = dTGS - 0.2
    elif (TGS - dTGS < 0) and (TGS - dTGS > -0.2) : dTGS = TGS
    
    if dSPD - dTGS > 0 : s = '+' + str(round (dSPD-dTGS,1))
    else : s = str(round (dSPD-dTGS,1))

    if dTGS > 0 :
        i = round((dSPD / dTGS) * 100 , 1)
        prc = str (i)
        if i > 99.9 : prc = str (i) [0:3]
        if i > 999 :  prc = '---'
        #set LCD colors
        if i <= prc_nonacc : prc_col = 'red'
        if i > prc_nonacc and i < prc_accept : prc_col = db_lcdisp_vals_col
        if i >= prc_accept : prc_col = 'light green'
    else : 
        prc = '---'
        prc_col = db_lcdisp_vals_col

    #Move needles
    dash.relocate_figure(NDL_SPD,CenX-279, 24+40*dSPD)
    dash.relocate_figure(NDL_TGS,CenX-230, 24+40*dTGS)

    #Erase LCDs
    dash.delete_figure (LCD_SDF)
    dash.delete_figure (LCD_TGS)
    dash.delete_figure (LCD_PRC)

    #Write LCDs
    LCD_TGS = dash.draw_text (text = TGS, location = (CenX-181,CenY+154), color = 'light green',
                          font = ('DSEG14Classic', 14))
    LCD_PRC = dash.draw_text (text = prc, location = (CenX-181,CenY-175), color = prc_col,
                font = ('DSEG14Classic', 14))
    LCD_SDF = dash.draw_text (text = s, location = (CenX-255,CenY+174), color = prc_col,
                          font = ('DSEG14Classic', 12))

def updateDislpayWind():
    global TWA
    global dTWA
    global NDL_LEE
    global NDL_TWA
    global NDL_AWA
    global NDL_CUP
    global CenX
    global CenY
    global db_needle_trwa_col
    
    if TWA - dTWA > 2 :
        dTWA = dTWA + 2
    elif (TWA - dTWA > 0) and (TWA - dTWA < 2.1) :
        dTWA = TWA
    elif TWA - dTWA < -2 :
        dTWA = dTWA - 2
    elif (TWA - dTWA < 0) and (TWA - dTWA > -2.1) :
        dTWA = TWA

    a = math.radians(dTWA)
    x1 = CenX + 120*math.sin(a)
    y1 = CenY + 120*math.cos(a)
    dash.delete_figure(NDL_TWA)
    NDL_TWA = dash.draw_line (point_from = (CenX,CenY), point_to = (x1,y1), color = db_needle_trwa_col, width = 2)

    dash.bring_figure_to_front(NDL_LEE)
    dash.bring_figure_to_front(NDL_TWA)
    dash.bring_figure_to_front(NDL_AWA)
    dash.bring_figure_to_front(NDL_CUP)


    
while True:
    
    event, values = window.read(timeout = 10)
    if event == 'Graph':
        print(event, values)

    SPD = random.randrange(0,1000) / 100
    TGS = random.randrange(0,740) / 100
    TWA = random.randrange(0,3600) / 10
    AWA = random.randrange(0,3600) / 10

    #UpdateDisplay
    updateDisaply()


    if event in (None, 'Exit'):
        break
window.close()


