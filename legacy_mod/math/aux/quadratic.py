'''
var1 = eval(input('请键入两数之和(平方公式第二项): '))
var2 = eval(input('请键入两数乘积(平方公式最后一项): '))
var3 = eval(input('首项次数(X²前面的数字, 没有填1): '))
ac = input('算出所有结果(y/n)?')
if ac == 'Y' or ac == 'y':
    bk=False
else:
    bk=True
    '''
'''
def resultca(v1, v2, sums):
    print('resultca function started--------')
    if var3>=v1:
        resultget = False
        for i in range(v1):
            num = i+1
            if v1%num == 0 and var3%num == 0:
                print('[DEBUG] Proceed to % part')
                equ1 = var3/num
                equ2 = v1/num
                g1 = str(num)+'X'
                resultget = True
        if resultget:
            print('[DEBUG] Proceed to resultget part')
            print('[DEBUG] '+str(v2)+'+'+str(sums))
            if v2>=sums:
                print('[DEBUG] Proceed to if2 part')
                for i in range(sums):
                    num = i+1
                    if v2%num == 0 and sums%num == 0:
                        print('[DEBUG] Proceed to %2 part')
                        equ3 == v2/num
                        equ4 == sums/num
                        g2 = num
                if equ1+'+'+equ2 == equ3+'+'+equ4:
                    print('('+g1+'+'+str(g)+')'+'('+equ1+'+'+equ2+')')
                
            else:
                if var3 >= v2:
                    print('[DEBUG] Proceed to var3>=v2 part')
                    for i in range(v2):
                        num = i+1
                        if v2%num == 0 and var3%num == 0:
                            equ1 = var3/num
                            equ2 = v2/num
                            g = num
                            resultget = True
                    if resultget:
                        print('[DEBUG] Proceed to resultget2 part')
                        if v1>=sums:
                            print('[DEBUG] Proceed to v1sum part')
                            for i in range(sums):
                                num = i+1
                                if v1%num == 0 and sums%num == 0:
                                    equ3 == v1/num
                                    equ4 == sums/num
                                    g2 = num
                            if equ1+'+'+equ2 == equ3+'+'+equ4:
                                print('('+g1+'+'+str(g)+')'+'('+equ1+'+'+equ2+')')
                        else:
                            for i in range(v1):
                                num = i+1
                                if v1%num == 0 and sums%num == 0:
                                    equ3 = v1/num
                                    equ4 = sums/num
                                    g2 = num
                            print(equ1)
                            print(equ2)
                            print(equ3)
                            print(equ4)
                            #if str(equ1)+'+'+str(equ2) == str(equ3)+'+'+str(equ4):
                            print('('+str(g1)+'+'+str(g)+')'+'('+str(int(equ1))+'X'+'+'+str(int(equ2))+')')

                    else:
                        print('This fomula can\'t be solved')
                        
    else:
        resultget = False
        for i in range(var3-1):
            num = i+1
            if v1%num == 0 and var3%num == 0:
                equ1 = var3/num
                equ2 = v1/num
                resultget = True
        if resultget:
            if v1>sums:
                for i in range(sums-1):
                    num = i+1
                    if v1%num == 0 and sums%num == 0:
                        equ3 == v1/num
                        equ4 == sums/num
                        g2 = num
                        if equ1+'+'+equ2 == equ3+'+'+equ4:
                            print('('+g1+'+'+str(g)+')'+'('+equ1+'+'+equ2+')')'''
'''
        else:
            if var3>v2:
                for i in range(v2-1):
                    num = i+1
                    if v2%num == 0 and var3%num == 0:
                        equ1 = var3/num
                        equ2 = v2/num
                        resultget = True
                        if v1>sums:
                                for i in range(sums-1):
                                    num = i+1
                                        if v1%num == 0 and sums%num == 0:
                                            equ3 == v1/num
                                            equ4 == sums/num
                                            g2 = num
                                            if equ1+'+'+equ2 == equ3+'+'+equ4:
                                                print('('+g1+'+'+str(g)+')'+'('+equ1+'+'+equ2+')')
                        
            else:
                for i in range(v2-1):
                    num = i+1
                    if v2%num == 0 and var3%num == 0:
                        equ1 = var3/num
                        equ2 = v2/num
                        resultget = True
                        if v1>sums:
                        for i in range(sums-1):
                            num = i+1
                                if v1%num == 0 and sums%num == 0:
                                    equ3 == v1/num
                                    equ4 == sums/num
                                    g2 = num
                                    if equ1+'+'+equ2 == equ3+'+'+equ4:
                                        print('('+g1+'+'+str(g)+')'+'('+equ1+'+'+equ2+')')
'''
import math

def cal(var1,var2,var3=1):
    if var1 >0:
        for i in range((var1-1)*9):
            times1 = i+1
            if var2 < 0:
                if (var1-times1)*-1<0:
                    times2 = (var1-times1)*-1
                else:
                    times2 = (var1-times1)
            else:
                times2 = var1-times1
            if times1*times2 == var2:
                #print('完成')
                return 'Solution: x = '+str(times1)+' or '+str(times2)
                #print('兩個值分別為： '+str(times1)+' 和 '+str(times2))
            else:
                pass
                #print('Processed '+str(times1)+' and '+str(times2)+' product is '+str(times1*times2)+'. Result not right')
    else:
        for i in range(((var1-1)*-1)*9):
            times1 = i*-1
            if var2 < 0:
                if (var1-times1)*-1<0 and var2>0:
                    times2 = (var1-times1)*-1
                else:
                    times2 = (var1-times1)
            else:
                times2 = var1-times1
            if times1*times2 == var2:
                if var2 <0:
                    #print('完成')
                    return 'Solution: x = '+str(times1)+' or '+str(times2)
                    #print('The sum is '+str(times1)+' and '+str(times2))
                else:
                    #print('完成')
                    return 'Solution: x = '+str(times1)+' or '+str(times2)
                    #print('The sum is '+str(times1)+' and '+str(times2))
            else:
                pass
                #print('Processed '+str(times1)+' and '+str(times2)+' product is '+str(times1*times2)+'. Result not right')

if __name__ == "__main__":
    c = int(input("F:"))
    c2 = int(input("S:"))
    c3 = int(input("T:"))
    print(cal(c2,c3,c))
    
def method2(a,b,c):
    if (-b+math.sqrt(b^2-4*a*c))/2*a != (-b-math.sqrt(b^2-4*a*c))/2*a:
        return list((-b+math.sqrt(b^2-4*a*c))/2*a, (-b-math.sqrt(b^2-4*a*c))/2*a)
    else:
        return (-b-math.sqrt(b^2-4*a*c))/2*a