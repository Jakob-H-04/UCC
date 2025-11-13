# import libraries
import pyvisa
import time
import math
import numpy as np
import matplotlib.pyplot as plt

'''
rm = pyvisa.ResourceManager() # create a list of all visa resources attached to the PC
print(rm.list_resources()) # print the list

OSAAddr = rm.list_resources()[0]

# PMA = "USB0::0x1313::0x8078::P0030380::INST"

#print(OSAAddr)

# Open a visa cpnnectioon with the OSA
OSA = rm.open_resource(OSAAddr) # open the resource

print(OSA.query("*IDN?"))

#OSA.write(':MMEMORY:REMove')
#OSA.write('SENSe:WAVelength:STARt 1305NM;STOP 1315NM')
#OSA.write('SENSe:SENSe 4')
#OSA.write('SENSe:BANDwidth:RESolution 0.1NM')
#OSA.write('SENSe:AVERage:COUNt 1')
OSA.write('SENSe:SWEep:POINts 1001')

print(OSA.query('SENSe:WAVelength:CENTer?'))

OSA.write(':CALCulate:MARKer:AOFF')

OSA.write(':INITiate:SMODe SINGle;:INITiate')
time.sleep(20)

OSA.write('CALCulate:AMARker1:MAXimum')

#print(OSA.query('CALCulate:MARKer:MAXimum?'))
#OSA.write(':MMEMory:CDRive EXTernal')
#OSA.write(':MMEMory:STORe:DATA:MODE over')
#OSA.write(':MMEMory:ANAMe DATE')
#OSA.write(':MMEMory:STORe:TRACe:TRA,CSV."OSA_data"')
#time.sleep(20)

#print(OSA.query(':TRACE:X? TRA'))

wldata = OSA.query(':TRACE:X? TRA') # this is a long string with the WL contained within it
powdata = OSA.query(':TRACE:Y? TRA') # this is a long string with the power contained within it

print(len(wldata))
print(len(powdata))

#print(OSA.query('CALCulate:CATegory SMSR;:CALC:IMM;:CALC:DATA?'))
print(OSA.query(':CALC:AMARker1:X?;Y?'))

OSA.close() # close the resource when it is no longer needed

wl_str_data = wldata.split(',')
wl_x_data = [float(x) for x in wl_str_data]
#print(wl_x_data)

pow_str_data = powdata.split(',')
pow_y_data = [float(y) for y in pow_str_data]

plt.plot(wl_x_data, pow_y_data, marker = ' ', linestyle = '-', color = 'b')

plt.xlabel('wavelength in micro m')
plt.ylabel('power in dBm')
plt.title('OSA sweep')
plt.grid()

#plt.show()
'''

class VISA_Iface(object):

    def __init__(self, address=None):

        try:
            self.MOD_NAME_STR = "OSA_AQ6370D_Lib"
            self.FUNC_NAME = ".VISA_Iface()" # use this in exception handling messages
            self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

            self.rm = None
            self.res_manag = None
            self.address = address
            self.conection = [False, None]

            self.start_wavelength_max = 1700
            self.stop_wavelength_min = 600

            self.sweep_spans = [1, 5, 10, 20]

            self.time_dict_given = {'SPAN01HIGH1POINTS1001': 4,  'SPAN01HIGH1POINTS3001': 4,   'SPAN01HIGH1POINTS5001': 4, 
                                    'SPAN01HIGH2POINTS1001': 24, 'SPAN01HIGH2POINTS3001': 23,  'SPAN01HIGH2POINTS5001': 23, 
                                    'SPAN01HIGH3POINTS1001': 73, 'SPAN01HIGH3POINTS3001': 73,  'SPAN01HIGH3POINTS5001': 73, 
                                    'SPAN05HIGH1POINTS1001': 4,  'SPAN05HIGH1POINTS3001': 13,  'SPAN05HIGH1POINTS5001': 23, 
                                    'SPAN05HIGH2POINTS1001': 24, 'SPAN05HIGH2POINTS3001': 54,  'SPAN05HIGH2POINTS5001': 81, 
                                    'SPAN05HIGH3POINTS1001': 69, 'SPAN05HIGH3POINTS3001': 191, 'SPAN05HIGH3POINTS5001': 327, 
                                    'SPAN10HIGH1POINTS1001': 4,  'SPAN10HIGH1POINTS3001': 13,  'SPAN10HIGH1POINTS5001': 23, 
                                    'SPAN10HIGH2POINTS1001': 24, 'SPAN10HIGH2POINTS3001': 54,  'SPAN10HIGH2POINTS5001': 84, 
                                    'SPAN10HIGH3POINTS1001': 70, 'SPAN10HIGH3POINTS3001': 190, 'SPAN10HIGH3POINTS5001': 309, 
                                    'SPAN20HIGH1POINTS1001': 4,  'SPAN20HIGH1POINTS3001': 13,  'SPAN20HIGH1POINTS5001': 23, 
                                    'SPAN20HIGH2POINTS1001': 24, 'SPAN20HIGH2POINTS3001': 54,  'SPAN20HIGH2POINTS5001': 86,  
                                    'SPAN20HIGH3POINTS1001': 70, 'SPAN20HIGH3POINTS3001': 194, 'SPAN20HIGH3POINTS5001': 317}

            self.time_dict_self = {}

            self.traces = {'A':'TRA', 'B':'TRB', 'C':'TRC', 'D':'TRD', 'E':'TRE', 'F':'TRF', 'G':'TRG'}

            self.sensetivities = {'HIGH1':3, 'HIGH2':4, 'HIGH3':5}

            self.resolutions = [0.05, 0.1]

            self.max_averages = 999
            self.min_averages = 1
            self.start_average = 1

            self.sampling_points = [1001, 3001, 5001]

            if self.address == None:
                self.Find_OSA_AQ6370D()

            self.Open_Comm()
        except TypeError as e:
            print(self.ERR_STATEMENT)
            print(e)
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Find_OSA_AQ6370D(self):

        self.FUNC_NAME = ".Find_OSA_AQ6370D()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME
        
        try: 
            rm = pyvisa.ResourceManager()
            addresses = rm.list_resources()
            if len(addresses) > 0:
                self.address = addresses[0]
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no visa device found'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Open_Comm(self):

        self.FUNC_NAME = ".Open_Comm()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME
        
        try: 
            if self.address is not None:
                self.rm = pyvisa.ResourceManager()
                self.res_manag = self.rm.open_resource(self.address)
                self.conection = [True, self.address]
                print('OSA_AQ6370D connected successfully')
                self.Stop_Sweep()
                self.IdentyOSA_AQ6370D()
                self.res_manag.write(':SENSe:AVERage:COUNt 1')
                self.res_manag.write(':INITiate:SMODe SINGle')
                self.Set_Active_Trace()
                self.Set_Resolution(0.1)
                self.Set_Sensitivity_by_string('HIGH1')
                self.Set_Wavelength_Span(10)
                self.Set_Sampling_Point(1001)


            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n self.address must be defined'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def IdentyOSA_AQ6370D(self):
        
        self.FUNC_NAME = ".IdentyOSA_AQ6370D()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if self.conection[0]:
                identity = self.res_manag.query('*IDN?')
                print('Identity of OSA_AQ6370D is: '+identity)
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Close(self):

        self.FUNC_NAME = ".Close()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if self.conection[0]:
                self.rm.close()
                self.conection = [False, None]
                print('Conection to OSA_AQ6370D closed')
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no OSA_AQ6370D conected'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)

    
    def Get_Sweep_Time_Given(self):

        self.FUNC_NAME = ".Get_Sweep_Time_Given()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            sensitivity_factors = { "3": 'HIGH1', "4": 'HIGH2', "5": 'HIGH3'}
            # Default to NORMAL if input is unrecognized
            sens = sensitivity_factors[self.res_manag.query('SENSe:SENSe?')[0]]
            span_nm = round(float(self.res_manag.query('SENSE:WAVELENGTH:SPAN?'))*10**9)
            if len(str(span_nm)) == 1:
                span = '0'+str(span_nm)
            else:
                span = str(span_nm)
            n_points = int(self.res_manag.query('SENSE:SWEEP:POINTS?'))
            timekey = 'SPAN'+span+sens+'POINTS'+str(n_points)
            t_sweep = self.time_dict_given[timekey]
            return t_sweep
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)

    
    def Get_Sweep_Time_Self(self):

        self.FUNC_NAME = ".Get_Sweep_Time_Self()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            sensitivity = { "3": 'HIGH1', "4": 'HIGH2', "5": 'HIGH3'}
            sens = sensitivity[self.res_manag.query('SENSe:SENSe?')[0]]
            resolution = float(self.res_manag.query('SENSe:BANDwidth:RESolution?'))*10**9
            span_nm = float(self.res_manag.query('SENSE:WAVELENGTH:SPAN?'))*10**9
            n_points = float(self.res_manag.query('SENSE:SWEEP:POINTS?')) 
            timekey = 'SPAN'+str(span_nm)+sens+'RES'+str(resolution)+'POINTS'+str(n_points)
            t_sweep = self.time_dict_self[timekey]
            return t_sweep
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)
    

    def Set_Wavelength_Center_Span(self, center_wl_nm, wl_span_nm):

        self.FUNC_NAME = ".Set_Wavelength_Center_Span()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if self.stop_wavelength_min < center_wl_nm and center_wl_nm < self.start_wavelength_max else False
            c3 = True if  wl_span_nm in self.sweep_spans else False
            c10 = c1 and c2 and c3

            c11 = True if float(self.res_manag.query('SENSe:WAVelength:CENTer?')) == center_wl_nm*10**-9 else False
            c12 = True if float(self.res_manag.query('SENSe:WAVelength:SPAN?')) == wl_span_nm*10**-9 else False
            c20 = c11 and c12

            if c10:
                if c20:
                    print(f'centerwavelength is {center_wl_nm}nm and the wavelength span is {wl_span_nm}nm')
                elif c11:
                    self.res_manag.write(f'SENSe:WAVelength:SPAN {wl_span_nm}NM')
                    print(f'centerwavelength is {center_wl_nm}nm and the wavelength span set to {wl_span_nm}nm')
                elif c12:
                    self.res_manag.write(f'SENSe:WAVelength:CENTer {center_wl_nm}NM')
                    print(f'set centerwavelength to {center_wl_nm}nm and the wavelength span is {wl_span_nm}nm')
                else:
                    self.res_manag.write(f'SENSe:WAVelength:CENTer {center_wl_nm}NM;SPAN {wl_span_nm}NM')
                    print(f'set centerwavelength to {center_wl_nm}nm and the wavelength span to {wl_span_nm}nm')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n center_wl_nm must be a number between 600 to 1700'
                if not c3: 
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n wl_span_nm must be in {self.sweep_spans}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Wavelength_Center(self, center):

        self.FUNC_NAME = ".Set_Wavelength_Center()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if self.stop_wavelength_min < center < self.start_wavelength_max else False
            c10 = c1 and c2

            if c10:
                if float(self.res_manag.query('SENSe:WAVelength:CENTer?')) == center*10**-9:
                    print(f'center wavelength is {center}nm')
                else:
                    self.res_manag.write(f'SENSe:WAVelength:CENTer {center}NM')
                    print(f'set center wavelength to {center}nm')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n center_wl_nm must be a number between 600 to 1700'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Wavelength_Span(self, span):

        self.FUNC_NAME = ".Set_Wavelength_Span()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if span in self.sweep_spans else False
            c10 = c1 and c2

            if c10:
                if float(self.res_manag.query('SENSe:WAVelength:SPAN?')) == span*10**-9:
                    print(f'wavelength span is {span}nm')
                else:
                    self.res_manag.write(f'SENSe:WAVelength:SPAN {span}NM')
                    print(f'set wavelength span to {span}nm')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n wl_span_nm must be in {self.sweep_spans}'
                    raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Resolution(self, resolution_nm):

        self.FUNC_NAME = ".Set_Resolution()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if resolution_nm in self.resolutions else False
            c10 = c1 and c2

            if c10:
                if float(self.res_manag.query('SENSe:BANDwidth:RESolution?')) == resolution_nm*10**-9:
                    print(f'resoltion is {resolution_nm}nm')
                else:
                    self.res_manag.write(f'SENSe:BANDwidth:RESolution {resolution_nm}NM')
                    print(f'resolution set to {resolution_nm}nm')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n resolution_nm must be in {self.resolutions}'
                    raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Sampling_Point(self, no_points):

        self.FUNC_NAME = ".Set_Sampling_Point()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if no_points in self.sampling_points else False
            c10 = c1 and c2 

            if c10:
                if self.res_manag.query('SENSe:SWEep:POINts?') == no_points:
                    print(f'sampling point is {no_points}')
                else:
                    self.res_manag.write(f'SENSe:SWEep:POINts {no_points}')
                    print(f'set sampling point to {no_points}')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n no_points must be in {self.sampling_points}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Sweep(self):

        self.FUNC_NAME = ".Sweep()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if self.conection[0]:
                Time = self.Get_Sweep_Time_Given()
                self.res_manag.write(':INITiate')
                if Time > 60:
                    print(f'started sweep this will last about {Time/60}min')
                else:
                    print(f'started sweep this will last about {Time}s')
                time.sleep(Time)
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Stop_Sweep(self):

        self.FUNC_NAME = ".Stop_Sweep()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]

            if c1:
                self.res_manag.write(':ABORt')
                print('sweep stoped')
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Active_Trace(self, trace_letter='A'):

        self.FUNC_NAME = ".Set_Active_Trace()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if trace_letter in self.traces.keys() else False
            c10 = c1 and c2

            if c10:
                if self.res_manag.query('TRACe:ACTive?') == self.traces[trace_letter]:
                    print(f'trace {trace_letter} is active')
                else:
                    self.res_manag.write(f'TRACe:ACTive {self.traces[trace_letter]}')
                    print(f'set trace {trace_letter} to aktive trace')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n trace_letter must be in {self.traces.keys()}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Sensitivity_by_string(self, mode):

        self.FUNC_NAME = ".Set_Sensitivity_by_string()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if isinstance(mode, str):
                mode = mode.strip("'")
            c1 = self.conection[0]
            c2 = True if mode in self.sensetivities.keys() else False
            c10 = c1 and c2

            if c10:
                
                if float(self.res_manag.query('SENSe:SENSe?')) == self.sensetivities[mode]:
                    print(f'sensitivity is {mode}')
                else:
                    self.res_manag.write(f'SENSe:SENSe {self.sensetivities[mode]}')
                    print('set sensitivity to '+mode)
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n mode must be in {self.sensetivities.keys()}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Set_Sensitivity_by_number(self, mode):

        self.FUNC_NAME = ".Set_Sensitivity_by_number()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if mode in self.sensetivities.values() else False
            c10 = c1 and c2

            if c10:
                
                if float(self.res_manag.query('SENSe:SENSe?')) == mode:
                    print(f'sensitivity is {next(key for key, value in self.sensetivities.items() if value == mode)}')
                else:
                    self.res_manag.write(f'SENSe:SENSe {mode}')
                    print(f'set sensitivity to {next(key for key, value in self.sensetivities.items() if value == mode)}')
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n mode must be in {self.sensetivities.values()}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Get_Trace_Data(self, trace_letter='A'):

        self.FUNC_NAME = ".Get_Trace_Data()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]
            c2 = True if trace_letter in self.traces.keys() else False
            c10 = c1 and c2

            if c10:
                wl_x_string = self.res_manag.query(f'TRACE:X? {self.traces[trace_letter]}')
                power_y_string= self.res_manag.query(f'TRACE:Y? {self.traces[trace_letter]}')
                wl_x_list = [float(x) for x in wl_x_string.split(',')]
                power_y_list = [float(y) for y in power_y_string.split(',')]
                wl_X = np.array(wl_x_list)
                wl_X_nm = wl_X*10**9
                power_Y_dBm = np.array(power_y_list)
                print(f'trace {trace_letter} exported')
                return wl_X_nm, power_Y_dBm
            else:
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n trace_letter must be in {self.traces.keys()}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Plot_Trace(self, trace_letter='A'):

        self.FUNC_NAME = ".Plot_Trace()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if isinstance(trace_letter, str):
                trace_letter.split("'")
            c1 = self.conection[0]
            c2 = True if trace_letter in self.traces.keys() else False
            c10 = c1 and c2

            if c10:
                X_data, Y_data = self.Get_Trace_Data(trace_letter)
                plt.plot(X_data, Y_data, marker = ' ', linestyle = '-', color = 'b', label = f'Trace {trace_letter}')
                X_max, Y_max = self.Get_Max_Coordinates()
                plt.scatter(X_max, Y_max, marker = 'x', color = 'r', label = 'Max')
                X_min, Y_min = self.Get_Min_Coordinates()
                plt.scatter(X_min, Y_min, marker = 'x', color = 'g', label = 'Min')

                plt.xlabel('wavelength in nm')
                plt.ylabel('power in dBm')
                plt.title(f'OSA trace {trace_letter}')
                plt.legend()
                plt.grid()

                plt.show()
            else: 
                if not c1:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                if not c2:
                    self.ERR_STATEMENT = self.ERR_STATEMENT + f'\n trace_letter must be in {self.traces.keys()}'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)

    def Export_Trace_File(self, letter='A'):

        self.FUNC_NAME = ".Export_Trace_File()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if self.res_manag.query('TRACe:ACTive?') != self.traces[letter]:
                self.res_manag.write(f'TRACe:ACTive {self.traces[letter]}')
            data_string = 'Trace_'+letter+'.txt'
            sensitivity = { "3": 'HIGH1', "4": 'HIGH2', "5": 'HIGH3'}
            sens = sensitivity[self.res_manag.query('SENSe:SENSe?')[0]]
            resolution = float(self.res_manag.query('SENSe:BANDwidth:RESolution?'))*10**9
            span_nm = float(self.res_manag.query('SENSE:WAVELENGTH:SPAN?'))*10**9
            n_points = float(self.res_manag.query('SENSE:SWEEP:POINTS?')) 
            averiges = self.res_manag.query('SENSe:AVERage:COUNt?').strip()
            conditions = '#SPAN'+str(span_nm)+sens+'RES'+str(resolution)+'POINTS'+str(n_points)+'AVERIGE'+averiges+'\n'
            #print(conditions)
            x_dBm, y_nm = self.Get_Trace_Data(letter)
            value_list = []
            for i in range(0,len(x_dBm)):
                x_y = (f'{x_dBm[i]},{y_nm[i]}\n')
                value_list.append(x_y)
            with open(data_string, 'a') as f:
                f.write(conditions)
                f.writelines(value_list)
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)

    def Get_Max_Coordinates(self):

        self.FUNC_NAME = ".Get_Max_Coordinates()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]

            if c1:
                self.res_manag.write('CALCulate:AMARker:MAXimum')
                wl_max_nm = float(self.res_manag.query('CALCulate:AMARker:X?'))*10**9
                power_max_dBm = float(self.res_manag.query('CALCulate:AMARker:Y?'))
                print('coordinates of the max point exported')
                return wl_max_nm, power_max_dBm
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Get_Min_Coordinates(self):

        self.FUNC_NAME = ".Get_Min_Coordinates()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]

            if c1:
                self.res_manag.write('CALCulate:AMARker:MINimum')
                wl_min_nm = float(self.res_manag.query('CALCulate:AMARker:X?'))*10**9
                power_min_dBm = float(self.res_manag.query('CALCulate:AMARker:Y?'))
                print('coordinates of the min point exported')
                return wl_min_nm, power_min_dBm
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Get_SMSR(self):

        self.FUNC_NAME = ".Get_SMSR()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]

            if c1:
                print(self.res_manag.query('CALCulate:CATegory SMSR;:CALC:IMM;:CALC:DATA?'))
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Get_OSNR(self):

        self.FUNC_NAME = ".Get_OSNR()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            c1 = self.conection[0]

            if c1:
                print(self.res_manag.query('CALCulate:CATegory WDM;:CALC:IMM;:CALC:DATA?'))
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def Sweep_Time(self):

        self.FUNC_NAME = ".Sweep_Time()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        t0 = time.time()
        while True:
            try:
                done = int(self.res_manag.query('*OPC?'))
                if done == 1:
                    t_sweep = time.time()-t0
                    return t_sweep
            except pyvisa.errors.VisaIOError:
                pass
            time.sleep(0.1)


    def Get_Sweeptime_Dict(self):

        self.FUNC_NAME = ".Get_Sweeptime_Dict()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        spans = {'SPAN01': 1, 'SPAN05': 5, 'SPAN10': 10, 'SPAN20': 20}
        resolutions = {'RES0.10': 0.1, 'RES0.05': 0.05}
        sensitivities = {'HIGH1': 3, 'HIGH2': 4, 'HIGH3': 5}
        no_points = {'POINTS1001': 1001, 'POINTS3001': 3001, 'POINTS5001': 5001}

        timetable = {}

        try:
            if self.conection[0]:
                self.res_manag.write(':INITiate:SMODe SINGLE')
                for span in spans.values():
                    self.Set_Wavelength_Center_Span(1310, span)
                    timekey = next(key for key, value in spans.items() if value == span)
                    for sense in sensitivities.values():
                        self.Set_Sensitivity_by_number(sense)
                        timekey = timekey[0:6]+next(key for key, value in sensitivities.items() if value == sense)
                        for res in resolutions.values():
                            self.Set_Resolution(res)
                            timekey = timekey[0:11]+next(key for key, value in resolutions.items() if value == res)
                            for no_point in no_points.values():
                                self.Set_Sampling_Point(no_point)
                                timekey = timekey[0:18]+next(key for key, value in no_points.items() if value == no_point)
                                self.res_manag.write(':INITiate')
                                timetable[timekey] = self.Sweep_Time()

                print(timetable)
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to OSA_AQ6370D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def OSA_Mode(self):

        self.FUNC_NAME = ".OSA_Mode()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:
            if self.conection[0]:
                do = True
                while do:
                    action = int(input(self.OSA_Promt()))
                    if action == -1:
                        print('\nEnd Program\n')
                        do = False
                    elif action == 1:
                        self.IdentyOSA_AQ6370D()
                        continue
                    elif action == 2:
                        self.Set_Centerwavelength_Promt()
                        continue
                    elif action == 3:
                        self.Set_Span_Promt()
                        continue
                    elif action == 4:
                        self.Set_Resolution_Promt()
                        continue
                    elif action == 5:
                        self.Set_Sensitivity_Promt()
                        continue
                    elif action == 6:
                        self.Set_Sampling_Point_Promt()
                        continue
                    elif action == 7:
                        self.Sweep()
                        continue
                    elif action == 8:
                        self.Plot_Trace_Promt()
                        continue
                    elif action == 9:
                        self.Get_Max_Min_Promt()
                        continue
                    elif action == 10:
                        self.Get_SMSR()
                        continue
                    elif action == 11:
                        self.Get_OSNR()
                        continue
                    else:
                        print('Input Value not recognised')
                        continue
            else:
                self.ERR_STATEMENT = self.ERR_STATEMENT + '\n no conection to PM100D'
                raise Exception
        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)


    def OSA_Promt(self):

        start = '\nOptions for AQ6370D OSA Mode:\n'
        message = '\nInput Value to Indicate Option You Require: '
        newline = '\n'

        option1 = 'Identify Device'
        option2 = 'Set Centerwavelength'
        option3 = 'Set Span'
        option4 = 'Set Resolution'
        option5 = 'Set Sensitivity'
        option6 = 'Set Sampling Points'
        option7 = 'Start Sweep'
        option8 = 'Plot Trace A'
        option9 = 'Get Max & Min'
        option10= 'Get SMSR'
        option11= 'Get OSNR'
        optionx = 'End OSA Mode'

        theOptions = [option1, option2, option3, option4, option5, option6, option7, option8, option9, option10, option11, optionx]
    
        theValues = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '-1']
    
        width = max(len(item) for item in theOptions) + 5

        prompt = start
        for i in range(0, len(theOptions), 1):
            prompt = prompt + theOptions[i].ljust(width) + theValues[i] + newline
        prompt = prompt + message
        
        return prompt
    

    def Set_Centerwavelength_Promt(self):

        center = float(input('Enter center wavelength in nm: '))
        self.Set_Wavelength_Center(center)


    def Set_Span_Promt(self):

        span = float(input('Enter wavelength span in nm: '))
        self.Set_Wavelength_Span(span)


    def Set_Resolution_Promt(self):

        resolution = float(input('Enter resolution in nm: '))
        self.Set_Resolution(resolution)


    def Set_Sensitivity_Promt(self):

        sensitivity = input('Enter sensitivity mode: ')
        self.Set_Sensitivity_by_string(sensitivity)


    def Set_Sampling_Point_Promt(self):

        no_points = int(input('Enter number of sampling points: '))
        self.Set_Sampling_Point(no_points)


    def Plot_Trace_Promt(self):
        
        #trace = str(input('Enter the capital letter: '))
        print('close plot to continue')
        self.Plot_Trace()
        

    def Get_Max_Min_Promt(self):

        max_wl, max_pow = self.Get_Max_Coordinates()
        min_wl, min_pow = self.Get_Min_Coordinates()
        print(f'Max power is {max_pow}dBm at a wavelength of {max_wl}nm')
        print(f'Min power is {min_pow}dBm at a wavelength of {min_wl}nm')



'''
        self.FUNC_NAME = ".()" # use this in exception handling messages
        self.ERR_STATEMENT = "Error: " + self.MOD_NAME_STR + self.FUNC_NAME

        try:

        except Exception as e:
            print(self.ERR_STATEMENT)
            print(e)
'''

OSA = VISA_Iface()

OSA.Export_Trace_File()

OSA.Close()