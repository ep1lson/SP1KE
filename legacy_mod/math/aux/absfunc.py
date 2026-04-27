'''
Absolute Function Calulator
Alpha 0.0.3a
Author: Signor Vittorio Laccarino Di Castellucio/A1batr0z
abbr. Vittorio [di] Castellucio
Created on 10 Sept. Sat.
Updtaed on 10 Sept. Sat.

INFO: This is a command line version, built in for DISCORD.bot or other text input uses

Log:
version 0.0.1a Support two points(one is vertex) formula calculation
version 0.0.2a Support three points(two on same line) formula calculation
version 0.0.3a Optimize negative number display(+(-number) to -number)
'''

def two_points(vertex, point, un=0):
    #Split coordinates into two numbers
    temp = []
    temp = vertex.split(',')
    vx = int(temp[0])
    vy = int(temp[1])
    temp = point.split(',')
    px = int(temp[0])
    py = int(temp[1])
    #Print out primitive function
    print('Premitive Function: ',end='')
    if vx > 0 and vy > 0:
        print('f(x)=a|'+str(px)+'-'+str(vx)+'|+'+str(vy))
    elif vx < 0 and vy > 0:
        print('f(x)=a|'+str(px)+'+'+str(abs(vx))+'|+'+str(vy))
    elif vx > 0 and vy < 0:
        print('f(x)=a|'+str(px)+'-'+str(vx)+'|-'+str(abs(vy)))
    else:
        print('f(x)=a|'+str(px)+'-'+str(abs(vx))+'|+'+str(abs(vy)))
    #Calculate A(slope) value
    py += vy*-1 #Value of Y after adding vertex's y
    left = abs(px-vx)
    a = round(py/left,3)
    #Print out final function
    print('Final Function: ',end ='')
    if vx > 0 and vy > 0:
        return ('f(x)='+str(a)+'|x-'+str(vx)+'|+'+str(vy))
    elif vx < 0 and vy > 0:
        return ('f(x)='+str(a)+'|x+'+str(abs(vx))+'|+'+str(vy))
    elif vx > 0 and vy < 0:
        return ('f(x)='+str(a)+'|x-'+str(vx)+'|-'+str(abs(vy)))
    else:
        return ('f(x)='+str(a)+'|x+'+str(abs(vx))+'|-'+str(abs(vy)))

def three_points(p1,p2,p3):
    #Split coordinates into two numbers
    temp = []
    temp = p1.split(',')
    p1x = int(temp[0])
    p1y = int(temp[1])
    temp = p2.split(',')
    p2x = int(temp[0])
    p2y = int(temp[1])
    temp = p3.split(',')
    p3x = int(temp[0])
    p3y = int(temp[1])
    #Caluclate same line point function's slope
    a = (p2y-p1y)/(p2x-p1x)
    print('Primitive Function: f(x)='+str(a)+'x+b')
    #Calculate Function 1
    b = (p1x*a)+(p1y*-1)
    if b<0:
        print('Function 1: f(x)='+str(a)+'x-'+str(abs(b)))
    else:
        print('Function 1: f(x)='+str(a)+''+str(b))
    #Calculate Function 2
    b2 = (p3x*(a*-1))+(p3y*-1)
    if b2<0:
        print('Function 2: f(x)='+str(a*-1)+'x-'+str(abs(b2)))
    else:
        print('Function 2: f(x)='+str(a*-1)+'x+'+str(b2))
    #Calculate vertex x
    right = a*-1+a*-1
    left = b2+b*-1
    vx = round(right/left,3)
    #Calculate vertex y
    vy = vx*a+b
    #Print out final function
    print('Final Function: ',end ='')
    if vx > 0 and vy > 0:
        return ('f(x)='+str(a)+'|x-'+str(vx)+'|+'+str(vy))
    elif vx < 0 and vy > 0:
        return ('f(x)='+str(a)+'|x+'+str(abs(vx))+'|+'+str(vy))
    elif vx > 0 and vy < 0:
        return ('f(x)='+str(a)+'|x-'+str(vx)+'|-'+str(abs(vy)))
    else:
        return ('f(x)='+str(a)+'|x+'+str(abs(vx))+'|-'+str(abs(vy)))

def mainp(mode, p1, p2, p3):
    if mode == '1':
        return two_points(p1, p2)
    else:
        return three_points(p1,p2,p3)