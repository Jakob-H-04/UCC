import tkinter as tk
import OSA_AQ6370D_time_Lib
import time
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import threading

class OSA_GUI():

    def __init__(self, window):
        self.window = window
        window.title("Hello, welcome at my OSA GUI :)")
        window.rowconfigure(0, weight=1)
        window.columnconfigure(0, weight=3)
        window.columnconfigure(1, weight=1)

        self.smsr = None
        self.osnr = None
        self.max_min = None

        # --- Create the OSA device once ---
        self.OSA = OSA_AQ6370D_time_Lib.VISA_Iface()
        if not self.OSA.conection[0]:
            print("No connection to OSA AQ6370D")
            return
        
        # -------------------------------------------------------
        #  WINDOW MANEGMENT FRAMES
        # -------------------------------------------------------
        self.frm_results = tk.Frame(master=window, relief='sunken', borderwidth=3)
        self.frm_results.rowconfigure(0, weight=10)   # graphic frame
        self.frm_results.rowconfigure(1, weight=1)    # result text label
        self.frm_results.rowconfigure(2, weight=1)    # analysis buttons
        self.frm_results.columnconfigure(0, weight=1)
        self.frm_results.grid(row=0, column=0, sticky='ns')

        self.frm_settings = tk.Frame(master=window, relief='raised', borderwidth=3)
        self.frm_settings.grid(row=0, column=1)
        
        # -------------------------------------------------------
        #  CENTER WAVELENGTH FRAME
        # -------------------------------------------------------
        self.frm_center_wavelength = tk.Frame(master=self.frm_settings, relief="sunken", borderwidth=3)
        self.frm_center_wavelength.grid(row=0,column=0, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_center_wavelength, text="Center Wavelength").grid(sticky="nw")
        tk.Label(self.frm_center_wavelength, text="Enter Center Wavelength in nm:", width=50).grid()

        self.ent_wavelength_center = tk.Entry(self.frm_center_wavelength, width=5)
        self.ent_wavelength_center.grid()
        self.ent_wavelength_center.bind("<Return>", self.Handle_Center_Wavelength)

        self.lbl_center_ent = tk.Label(self.frm_center_wavelength, text="", fg="red")
        self.lbl_center_ent.grid()

        # -------------------------------------------------------
        # WAVELENGTH SPAN FRAME
        # -------------------------------------------------------
        self.frm_wavelength_span = tk.Frame(master=self.frm_settings, relief="sunken", borderwidth=3)
        self.frm_wavelength_span.grid(row=1, column=0, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_wavelength_span, text="Wavelength Span").grid(sticky="nw")
        tk.Label(self.frm_wavelength_span, text="Choose the Measurering Span:", width=50).grid(sticky='we')

        self.read_wavelength_span = tk.StringVar(value='10NM')

        self.rbn_span_1 = tk.Radiobutton(self.frm_wavelength_span, variable=self.read_wavelength_span, value="1NM", text="1 nm", command=self.Handle_Radiobuttons)
        self.rbn_span_5 = tk.Radiobutton(self.frm_wavelength_span, variable=self.read_wavelength_span, value="5NM", text="5 nm", command=self.Handle_Radiobuttons)
        self.rbn_span_10 = tk.Radiobutton(self.frm_wavelength_span, variable=self.read_wavelength_span, value="10NM", text="10 nm", command=self.Handle_Radiobuttons)
        self.rbn_span_20 = tk.Radiobutton(self.frm_wavelength_span, variable=self.read_wavelength_span, value="20NM", text="20 nm", command=self.Handle_Radiobuttons)

        self.rbn_span_1.grid(sticky='we')
        self.rbn_span_5.grid(sticky='we')
        self.rbn_span_10.grid(sticky='we')
        self.rbn_span_20.grid(sticky='we')

        self.lbl_span = tk.Label(self.frm_wavelength_span, text="", fg="red")
        self.lbl_span.grid()

        # -------------------------------------------------------
        # RESOLUTION FRAME
        # -------------------------------------------------------
        self.frm_resolution = tk.Frame(master=self.frm_settings, relief="sunken", borderwidth=3)
        self.frm_resolution.grid(row=0,column=1, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_resolution, text="Resolution").grid(sticky="nw")
        tk.Label(self.frm_resolution, text="Choose the Resolution:", width=50).grid(sticky='we')

        self.read_resolution = tk.StringVar(value='0.1NM')

        self.rbn_res_0_1 = tk.Radiobutton(self.frm_resolution, variable=self.read_resolution, value="0.1NM", text="0.1 nm", command=self.Handle_Radiobuttons)
        self.rbn_res_0_05 = tk.Radiobutton(self.frm_resolution, variable=self.read_resolution, value="0.05NM", text="0.05 nm", command=self.Handle_Radiobuttons)

        self.rbn_res_0_1.grid(sticky='we')
        self.rbn_res_0_05.grid(sticky='we')

        self.lbl_resolution = tk.Label(self.frm_resolution, text="", fg="red")
        self.lbl_resolution.grid()

        # -------------------------------------------------------
        # SENSITIVITY FRAME
        # -------------------------------------------------------
        self.frm_sensitivity = tk.Frame(master=self.frm_settings, relief="sunken", borderwidth=3)
        self.frm_sensitivity.grid(row=2, column=0, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_sensitivity, text="Sensitivity").grid(sticky="nw")
        tk.Label(self.frm_sensitivity, text="Choose the Sensitivity:", width=50).grid(sticky='we')

        self.read_sensitivity = tk.StringVar(value='3')

        self.rbn_sense_high1 = tk.Radiobutton(self.frm_sensitivity, variable=self.read_sensitivity, value="3", text="HIGH1", command=self.Handle_Radiobuttons)
        self.rbn_sense_high2 = tk.Radiobutton(self.frm_sensitivity, variable=self.read_sensitivity, value="4", text="HIGH2", command=self.Handle_Radiobuttons)
        self.rbn_sense_high3 = tk.Radiobutton(self.frm_sensitivity, variable=self.read_sensitivity, value="5", text="HIGH3", command=self.Handle_Radiobuttons)

        self.rbn_sense_high1.grid(sticky='we')
        self.rbn_sense_high2.grid(sticky='we')
        self.rbn_sense_high3.grid(sticky='we')

        # -------------------------------------------------------
        # NUMBER OF POINTS FRAME
        # -------------------------------------------------------
        self.frm_sampling_points = tk.Frame(master=self.frm_settings, relief="sunken", borderwidth=3)
        self.frm_sampling_points.grid(row=1, column=1, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_sampling_points, text="Sampling Points").grid(sticky="nw")
        tk.Label(self.frm_sampling_points, text="Choose the Sampling Points:", width=50).grid(sticky='we')

        self.read_sampling_points = tk.StringVar(value='1001')

        self.rbn_points_1001 = tk.Radiobutton(self.frm_sampling_points, variable=self.read_sampling_points, value="1001", text="1001", command=self.Handle_Radiobuttons)
        self.rbn_points_3001 = tk.Radiobutton(self.frm_sampling_points, variable=self.read_sampling_points, value="3001", text="3001", command=self.Handle_Radiobuttons)
        self.rbn_points_5001 = tk.Radiobutton(self.frm_sampling_points, variable=self.read_sampling_points, value="5001", text="5001", command=self.Handle_Radiobuttons)

        self.rbn_points_1001.grid(sticky='we')
        self.rbn_points_3001.grid(sticky='we')
        self.rbn_points_5001.grid(sticky='we')

        self.lbl_no_points = tk.Label(self.frm_sampling_points, text="", fg="red")
        self.lbl_no_points.grid()

        # -------------------------------------------------------
        # ADVANCED ANALYZES FRAME
        # -------------------------------------------------------
        self.frm_advanced_analyzes = tk.Frame(master=self.frm_results, relief='raised', borderwidth=3)
        self.frm_advanced_analyzes.grid(row=2, sticky='ew')
        
        self.btn_max_min = tk.Button(master=self.frm_advanced_analyzes, text='Max & Min', state='disabled', command=self.Handle_Max_Min)
        self.btn_smsr = tk.Button(master=self.frm_advanced_analyzes, text='SMSR', state='disabled', command=self.Handle_SMSR)
        self.btn_osnr = tk.Button(master=self.frm_advanced_analyzes, text='OSNR', state='disabled', command=self.Handle_OSNR)

        self.btn_max_min.grid(row=0, column=0, ipadx=3, ipady=1, padx=5, pady=5)
        self.btn_smsr.grid(row=0, column=1, ipadx=4, ipady=1, padx=5, pady=5)
        self.btn_osnr.grid(row=0, column=2, ipadx=4, ipady=1, padx=5, pady=5)

        # -------------------------------------------------------
        # RETURN FRAME
        # -------------------------------------------------------
        self.frm_return = tk.Frame(master=self.frm_results, relief='sunken', borderwidth=3)
        self.frm_return.grid(row=0, sticky='nsew')
        self.frm_return.rowconfigure(0, weight=1)
        self.frm_return.columnconfigure(0, weight=1)
        
        self.frm_graphic_result = tk.Frame(master=self.frm_return)
        self.frm_graphic_result.grid(row=0, column=0, sticky='nsew')

        self.lbl_text_result = tk.Label(master=self.frm_results, text='')
        self.lbl_text_result.grid(row=1, sticky='ew')

        # -------------------------------------------------------
        # START FRAME
        # -------------------------------------------------------
        self.frm_start_sweep = tk.Frame(master=self.frm_settings, relief='sunken', borderwidth=3)
        self.frm_start_sweep.grid_rowconfigure(0, weight=1)
        self.frm_start_sweep.grid_columnconfigure(0, weight=1)
        self.frm_start_sweep.grid(row=2, column=1, sticky='nsew')

        self.btn_start_sweep = tk.Button(master=self.frm_start_sweep, text="Start\nSweep", bg='green', fg='white', state='disabled', command=self.Handle_Sweep)
        self.btn_start_sweep.grid(row=0, column=0, ipadx=20, ipady=1)

        self.lbl_start = tk.Label(master=self.frm_start_sweep, text='Enter Wavelength first')
        self.lbl_start.grid(row=1, column=0)


    # -------------------------------------------------------
    # FUNKTIONS
    # -------------------------------------------------------

    def Handle_Center_Wavelength(self, event=None):
        try:
            center = int(self.ent_wavelength_center.get())
            if self.OSA.stop_wavelength_min < center < self.OSA.start_wavelength_max:
                self.lbl_center_ent["text"] = ""
                self.btn_start_sweep.config(state='normal')
            else:
                self.lbl_center_ent["text"] = "The center has to be between 600 and 1700"
                self.ent_wavelength_center.delete(0, tk.END)
                self.btn_start_sweep.config(state='disabled')

        except ValueError:
            self.lbl_center_ent["text"] = "The wavelength has to be an integer between 600 and 1700"
            self.ent_wavelength_center.delete(0, tk.END)
            self.btn_start_sweep.config(state='disabled')

    def Handle_Max_Min(self):
        self.lbl_text_result.config(text=self.max_min)

    def Handle_SMSR(self):
        self.lbl_text_result.config(text=self.smsr)

    def Handle_OSNR(self):
        self.lbl_text_result.config(text=self.osnr)
            
    
    def Handle_Radiobuttons(self):
    
        self.rbn_span_1.config(state='normal')
        self.rbn_span_20.config(state='normal')
        self.rbn_res_0_05.config(state='normal')
        self.rbn_points_1001.config(state='normal')
        self.rbn_points_3001.config(state='normal')
        self.rbn_points_5001.config(state='normal')

        self.lbl_no_points.config(text='')
        self.lbl_span.config(text='')
        self.lbl_resolution.config(text='')
        
        c1 = True if self.read_wavelength_span.get() == '20NM' else False
        c2 = True if self.read_resolution.get() == '0.05NM' else False
        c3 = True if self.read_sampling_points.get() == '1001' else False
        
        if self.read_wavelength_span.get() == '1NM':
            self.rbn_points_3001.config(state='disabled')
            self.rbn_points_5001.config(state='disabled')
            self.lbl_no_points.config(text='not available with a span of 1 nm')
        elif self.read_sampling_points == ('3001'or'5001'):
            self.rbn_span_1.config(state='disabled')
            self.lbl_span.config(text='not available with 3001 or 5001 sampling points')
        else:
            pass
        
        if c1 and c2:
            self.rbn_points_1001.config(state='disabled')
            self.lbl_no_points.config(text='not available with span 20 nm and resolution 0.05 nm')
        elif c1 and c3:
            self.rbn_res_0_05.config(state='disabled')
            self.lbl_resolution.config(text='not available with span 20 nm and 1001 sampling points')
        elif c2 and c3:
            self.rbn_span_20.config(state='disabled')
            self.lbl_span.config(text='not available with resolution 0.05 nm and 1001 sampling points')
        else:
            pass

    
    def Handle_Sweep(self):
        # disable button immediately on main thread
        self.btn_start_sweep.config(state='disabled')
        # start the OSA sweep and do the waiting/reads in a background thread
        thread = threading.Thread(target=self._run_sweep_thread, daemon=True)
        thread.start()

    def _run_sweep_thread(self):
        # Run blocking device commands here (background thread)
        try:
            center_wavelength = self.ent_wavelength_center.get()
            sensitivity = self.read_sensitivity.get()
            resolution = self.read_resolution.get()
            no_points = self.read_sampling_points.get()
            span = self.read_wavelength_span.get()

            self.OSA.res_manag.write(f'SENSe:WAVelength:CENTer {center_wavelength};SPAN {span}')
            self.OSA.res_manag.write(f'SENSe:BANDwidth:RESolution {resolution}')
            self.OSA.res_manag.write(f'SENSe:SWEep:POINts {no_points}')
            self.OSA.res_manag.write(f'SENSe:SENSe {sensitivity}')

            Time = self.OSA.Get_Sweep_Time_Given()

            # Inform UI about the start and approximate time
            if Time > 60:
                display = f'started sweep — will last about {Time/60:.1f} min'
            else:
                display = f'started sweep — will last about {Time:.1f} s'

            # schedule a UI update (main thread) to set initial text and start animation
            self.window.after(0, lambda d=display: self._start_sweep_ui(d, Time))

            # blocking wait for sweep completion (the actual device does this)
            self.OSA.res_manag.write(':INITiate')
            t0 = time.time()
            # Option A: if your device has a completion status/query, use it.
            # Option B: just sleep until Time elapsed:
            while time.time() - t0 < Time:
                time.sleep(0.2)  # short sleep so thread isn't busy-waiting
            # now sweep finished on device

            # read data (can be blocking)
            x_nm, y_dBm = self.OSA.Get_Trace_Data()
            self.osnr = self.OSA.res_manag.query('CALCulate:CATegory WDM;:CALC:IMM;:CALC:DATA?')
            self.smsr = self.OSA.res_manag.query('CALCulate:CATegory SMSR;:CALC:IMM;:CALC:DATA?')
            max_wl, max_pow = self.OSA.Get_Max_Coordinates()
            min_wl, min_pow = self.OSA.Get_Min_Coordinates()
            self.max_min = f'Max power is {max_pow} dBm at {max_wl} nm\nMin power is {min_pow} dBm at {min_wl} nm'

            # now schedule the GUI update (embedding the plot MUST be done on main thread)
            self.window.after(0, lambda: self._finish_sweep_ui(x_nm, y_dBm))

        except Exception as e:
            # report error on the GUI thread
            self.window.after(0, lambda: self._report_sweep_error(e))

    def _start_sweep_ui(self, display_text, total_time):
        # prepare label animation state
        self._sweep_base = display_text
        self._sweep_time_left = total_time
        self._sweep_start_time = time.time()
        # show first text
        self.lbl_start.config(text=self._sweep_base)
        # start dot animation using after() on the main thread
        self._sweep_animate()

    def _sweep_animate(self):
        # called every 500-1000 ms to animate dots
        elapsed = time.time() - self._sweep_start_time
        if elapsed < self._sweep_time_left:
            # update text with progressive dots
            dots = int(elapsed) % 4
            text = self._sweep_base + ('.' * dots)
            self.lbl_start.config(text=text)
            self.window.after(500, self._sweep_animate)
        else:
            # animation finished; clear label (actual results will be posted by _finish_sweep_ui)
            self.lbl_start.config(text='')

    def _finish_sweep_ui(self, x_nm, y_dBm):
        # embed the matplotlib figure (main thread)
        fig = Figure(figsize=(5, 3), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(x_nm, y_dBm, marker='', linestyle='-')
        ax.set_title("Sweep result")
        ax.set_xlabel('Wavelength (nm)')
        ax.set_ylabel('Power (dBm)')
        ax.grid()

        # remove old canvas/widgets
        for widget in self.frm_graphic_result.winfo_children():
            widget.destroy()

        canvas = FigureCanvasTkAgg(fig, master=self.frm_graphic_result)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)

        # enable analyze buttons
        self.btn_max_min.config(state='normal')
        self.btn_smsr.config(state='normal')
        self.btn_osnr.config(state='normal')
        self.btn_start_sweep.config(state='normal')

    def _report_sweep_error(self, exc):
        self.lbl_start.config(text=f'Error: {exc}')
        self.btn_start_sweep.config(state='normal')


    

        



root = tk.Tk()
app = OSA_GUI(root)
root.mainloop()