"""
Script for running the Methods from Control_Examples.py
Uncomment the method you would like to test

R. Sheehan 19 - 9 - 2024
"""

import os
# Where are you? 
pwd = os.getcwd()

print(pwd)

import IBM4_Lib
import Sweep_Interval
import time
import numpy as np
import matplotlib.pyplot as plt

#sample_array = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20]])

MOD_NAME_STR = 'Test'

def get_sweepoutput_U(outputarray, Pin):

    FUNC_NAME = ".get_sweepoutput_U()"
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        c1 = True if type(outputarray) is np.ndarray else False
        c2 = True if Pin == 'A2' or 'A3' or 'A4' or 'A5' or 'D2' else False
        c10 = c1 and c2

        if c10:
            r = int(Pin[1]) if Pin[0] == 'A' else 6
            output = np.squeeze(outputarray[:,r-1:r])
            return output

        else:
            if not c1:
                ERR_STATEMENT = ERR_STATEMENT + '\n outputarray must be an array'
            if not c2:
                ERR_STATEMENT = ERR_STATEMENT + "\n Pin not found \n Pin must be one of this: 'A2', 'A3', 'A4', 'A5', 'D2'"
            raise Exception

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)


def get_sweepoutput_I(outputarray, firstpin, secondpin, R):

    FUNC_NAME = ".get_sweepoutput_I()"
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        c1 = True if type(outputarray) is np.ndarray else False
        c2 = True if firstpin == 'A2' or 'A3' or 'A4' or 'A5' or 'D2' else False
        c3 = True if secondpin == 'A2' or 'A3' or 'A4' or 'A5' or 'D2' else False
        c4 = True if firstpin != secondpin else False
        c5 = True if isinstance(R, (int, float)) else False
        c10 = c1 and c2 and c3 and c4 and c5

        if c10:
            f = int(firstpin[1]) if firstpin[0] == 'A' else 6
            s = int(secondpin[1]) if secondpin[0] == 'A' else 6
            output = (np.squeeze(outputarray[:,f-1:f])-np.squeeze(outputarray[:,s-1:s]))/ R
            return output

        else:
            if not c1:
                ERR_STATEMENT = ERR_STATEMENT + '\n outputarray must be an array'
            if not c2:
                ERR_STATEMENT = ERR_STATEMENT + "\n firstpin not found \n firstpin must be one of this: 'A2', 'A3', 'A4', 'A5', 'D2'"
            if not c3:
                ERR_STATEMENT = ERR_STATEMENT + "\n secondpin not found \n sekondpin must be one of this: 'A2', 'A3', 'A4', 'A5', 'D2'"
            if not c4: 
                ERR_STATEMENT = ERR_STATEMENT + "\n firstpin can't be secondpin"
            if not c5:
                ERR_STATEMENT = ERR_STATEMENT + '\n R must be an int or float'
            raise Exception

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)


def diod_measure(output_pin,  V_strt, V_end, no_steps, R):
    '''
    
    '''


    FUNC_NAME = ".diod_measure()"
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        the_dev = IBM4_Lib.Ser_Iface() # find the first connected IBM4, open in DC mode by default
        
        measure = the_dev.SingleChannelSweepA(output_pin, V_strt, V_end, no_steps)
        #x_V = np.squeeze(measure[:,2:3])
        #y_I = (np.squeeze(measure[:,1:2])-np.squeeze(measure[:,2:3]))/ R
        del the_dev
        return measure
        
        


    except Exception as e:
        print(ERR_STATEMENT)
        print(e)
#'''
#diod_measure('A1', 0.0, 3.2, 321, 100)
diod_result= diod_measure('A1', 0.0, 3.2, 32, 10)
x = get_sweepoutput_I(diod_result, 'A2', 'A3', 10)
y = get_sweepoutput_U(diod_result, 'A3')

#plot measure as diagramm
plt.plot(y, x, marker = 'x', linestyle = ' ', color = 'b')

plt.xlabel('U in V')
plt.ylabel('I in A')
plt.title('diod characterisation')
plt.grid()

plt.show()
#'''

def tran_measureA(primary_output_pin, pr_steps, pr_V_strt, pr_V_end, sec_steps, sec_V_strt, sec_V_end):

    FUNC_NAME = ".tran_measureA()"
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        the_dev = IBM4_Lib.Ser_Iface() # find the first connected IBM4, open in DC mode by default
        pr_interval = Sweep_Interval.SweepSpace(pr_steps, pr_V_strt, pr_V_end)
        sec_interval = Sweep_Interval.SweepSpace(sec_steps, sec_V_strt, sec_V_end)
        
        c1 = True if primary_output_pin == 'A0' or 'A1' else False
        c3 = pr_interval.defined
        c4 = sec_interval.defined
        c10 = c1 and c3 and c4

        if c10:
            tran_results = {}
            count = 1
            sec_V_set = sec_interval.start
            while sec_V_set < sec_interval.stop:
                measure = the_dev.SingleChannelSweepB(primary_output_pin, pr_interval,sec_V_set)
                tran_results[f'measure_{count}'] = measure
                sec_V_set = sec_V_set + sec_interval.delta
                count = count + 1
            del the_dev
            return tran_results
        
            
        else:
            if not c1:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n outputpin out of range{A0, A1}'
            if not c3:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n primary voltage sweep bounds not defined'
            if not c4:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n secondary voltage sweep bounds not defined'
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)


def tran_measureB(primary_output_pin, pr_steps, pr_V_strt, pr_V_end, sec_step_size, sec_V_strt, sec_V_max):

    FUNC_NAME = ".tran_measureB()"
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        the_dev = IBM4_Lib.Ser_Iface() # find the first connected IBM4, open in DC mode by default
        pr_interval = Sweep_Interval.SweepSpace(pr_steps, pr_V_strt, pr_V_end)

        c1 = True if primary_output_pin == 'A0' or 'A1' else False
        c3 = pr_interval.defined
        c4 = True if sec_V_strt < sec_V_max else False
        c5 = True if sec_step_size < sec_V_max-sec_V_strt and sec_step_size >=0.01 else False
        c10 = c1 and c3 and c4 and c5

        if c10:
            tran_results = {}
            sec_V_set = sec_V_strt
            count = 1
            sweeps = []
            while sec_V_set < sec_V_max:
                measure = the_dev.SingleChannelSweepB(primary_output_pin, pr_interval, sec_V_set)
                tran_results[f'U_B = {sec_V_set}'] = measure
                sweeps.append(sec_V_set)
                sec_V_set = round(sec_V_set + sec_step_size, 3)
                count = count + 1
            print('SingleCannnelSweeps made for U_B = ', sweeps)
            del the_dev
            return tran_results
        
            
        else:
            if not c1:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n outputpin out of range{A0, A1}'
            if not c3:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n primary voltage sweep bounds not defined'
            if not c4:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n secondary voltage sweep bounds not defined'
            if not c5:
                ERR_STATEMENT = ERR_STATEMENT + '\n Could not write to instrument\n sec_step_size must be min 0.01 and smaler then sec_V_max-sec_V_strt'

    except Exception as e:
        print(ERR_STATEMENT)
        print(e)
'''
results = tran_measureB('A0', 32, 0, 3.2, 0.3, 0, 3.1)
I_c1 = get_sweepoutput_I(results['measure_for_0'], 'A2', 'A3', 10)
V_c1 = get_sweepoutput_U(results['measure_for_0'], 'A3')
I_c6 = get_sweepoutput_I(results['measure_for_1.5'], 'A2', 'A3', 10)
V_c6 = get_sweepoutput_U(results['measure_for_1.5'], 'A3')
I_c11 = get_sweepoutput_I(results['measure_for_2.9999999999999996'], 'A2', 'A3', 10)
V_c11 = get_sweepoutput_U(results['measure_for_2.9999999999999996'], 'A3')
#plot measure as diagramm
plt.plot(V_c1, I_c1, marker = 'x', linestyle = ' ', color = 'b', label = 'U_B = 0V')
plt.plot(V_c6, I_c6, marker = 'x', linestyle = ' ', color = 'g', label = 'U_B = 1.5V')
plt.plot(V_c11, I_c11, marker = 'x', linestyle = ' ', color = 'r', label = 'U_B = 3V')

plt.xlabel('U in V')
plt.ylabel('I in A')
plt.title('transistor characterisation')
plt.grid()
plt.legend()

plt.show()
'''

def plot_transB(trans_results, firstpin, secondpin, R, title = 'transistor characterisation'):
    FUNC_NAME = ".plot_transB()"
    ERR_STATEMENT = "Error: " + MOD_NAME_STR + FUNC_NAME

    try:
        c1 = isinstance(trans_results, dict)
        c2 = True if firstpin == 'A2' or 'A3' or 'A4' or 'A5' or 'D2' else False
        c3 = True if secondpin == 'A2' or 'A3' or 'A4' or 'A5' or 'D2' else False
        c4 = True if firstpin != secondpin else False
        c5 = True if isinstance(R, (int, float)) else False
        c10 = c1 and c2 and c3 and c4 and c5 

        if c10:
            fig, ax = plt.subplots()
            colors = ["#FF0000", "#FF6600", "#FFBB00", "#FFFF00", "#40FF00", "#0F9C0F", "#00FFFF", "#00AEFF", "#0000FF", "#7F1EA0", "#FF00DD"]
            count = -1

            for keys, values in trans_results.items():
                trans_results[keys] = (get_sweepoutput_U(values, secondpin), get_sweepoutput_I(values, firstpin, secondpin, R))
            
            for label, (x_values, y_values) in trans_results.items():
                ax.plot(x_values, y_values, marker = 'x', linestyle = ' ', color = colors[count], label = label)
                count = count - 1 if count >= -11 else -1
            
            ax.set_title(title)
            ax.set_xlabel("U_CE in V")
            ax.set_ylabel("I_C in A")
            ax.legend()
            ax.grid()
            return fig
            
        else:
            if not c1:
                ERR_STATEMENT = ERR_STATEMENT + '\n trans_results must be a dict'
            if not c2:
                ERR_STATEMENT = ERR_STATEMENT + "\n firstpin not found \n firstpin must be one of this: 'A2', 'A3', 'A4', 'A5', 'D2'"
            if not c3:
                ERR_STATEMENT = ERR_STATEMENT + "\n secondpin not found \n sekondpin must be one of this: 'A2', 'A3', 'A4', 'A5', 'D2'"
            if not c4: 
                ERR_STATEMENT = ERR_STATEMENT + "\n firstpin can't be secondpin"
            if not c5:
                ERR_STATEMENT = ERR_STATEMENT + '\n R must be an int or float'
            raise Exception
    except Exception as e:
        print(ERR_STATEMENT)
        print(e)

#results = tran_measureB('A0', 32, 0, 3.2, 0.3, 0, 3.1)
#plot = plot_transB(results, 'A2', 'A3', 10)
#plt.show()