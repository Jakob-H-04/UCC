import tkinter as tk
import PM100D_Lib


class PM100D_GUI:
    def __init__(self, root):
        self.root = root
        root.title("Hello, welcome at my PM100D GUI :)")
        root.rowconfigure([0, 1], minsize=50)
        root.columnconfigure([0, 1], minsize=50)

        # --- Create the PM100D device once ---
        self.PM100D = PM100D_Lib.VISA_Iface()
        if not self.PM100D.conection[0]:
            print("No connection to PM100D")
            return

        # -------------------------------------------------------
        #  WAVELENGTH FRAME
        # -------------------------------------------------------
        self.frm_wavelength = tk.Frame(master=root, relief="sunken", borderwidth=3)
        self.frm_wavelength.grid(row=0, column=0, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_wavelength, text="Wavelength").grid(sticky="nw")
        tk.Label(self.frm_wavelength, text="Enter Read Wavelength in nm:").grid()

        self.ent_wavelength = tk.Entry(self.frm_wavelength, width=5)
        self.ent_wavelength.grid()
        self.ent_wavelength.insert(0, "1550")
        self.ent_wavelength.bind("<Return>", self.Handle_Wavelength)

        self.lbl_wavelength_ent = tk.Label(self.frm_wavelength, text="", fg="red", width=50)
        self.lbl_wavelength_ent.grid()

        # -------------------------------------------------------
        #  UNIT FRAME
        # -------------------------------------------------------
        self.frm_unit = tk.Frame(master=root, relief="sunken", borderwidth=3)
        self.frm_unit.grid(row=0, column=1, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_unit, text="Unit").grid(sticky="nw")
        tk.Label(self.frm_unit, text="Choose Unit of Power:", width=30).grid()

        self.read_unit = tk.StringVar(value="dBm")

        tk.Radiobutton(self.frm_unit, variable=self.read_unit, text="dBm", value="dBm").grid()
        tk.Radiobutton(self.frm_unit, variable=self.read_unit, value="mW", text="mW").grid()
        tk.Radiobutton(self.frm_unit, variable=self.read_unit, value="W", text="W").grid()

        # -------------------------------------------------------
        #  RESULTS FRAME
        # -------------------------------------------------------
        self.frm_results = tk.Frame(master=root, relief="sunken", borderwidth=3)
        self.frm_results.grid(row=1, column=0, sticky="nsew", ipadx=5, ipady=5)

        tk.Label(self.frm_results, text="Results").grid(sticky="nw")

        self.frm_result = tk.Frame(master=self.frm_results)
        self.frm_result.grid(sticky="ew")

        tk.Label(self.frm_result, text="Last Result -->").grid(row=2, column=0, sticky="e")

        self.lbl_last_result = tk.Label(self.frm_result, text="")
        self.lbl_last_result.grid(row=2, column=1, sticky='w')

        self.lbl_second_last_result = tk.Label(self.frm_result, text="")
        self.lbl_second_last_result.grid(row=1, column=1, sticky='w')

        self.lbl_third_last_result = tk.Label(self.frm_result, text="")
        self.lbl_third_last_result.grid(row=0, column=1, sticky='w')

        # -------------------------------------------------------
        #  BUTTONS
        # -------------------------------------------------------
        self.btn_start_measurement = tk.Button(root, text="Start\nMeasurement", command=self.Handle_Measure, bg='green', fg='white')
        self.btn_start_measurement.grid(row=1, column=1, ipadx=2, ipady=1)

    # -------------------------------------------------------
    #  METHODS
    # -------------------------------------------------------

    def Handle_Wavelength(self, event=None):
        try:
            wavelength = int(self.ent_wavelength.get())
            if self.PM100D.Read_Wavelength_min <= wavelength <= self.PM100D.Read_Wavelength_max:
                self.lbl_wavelength_ent["text"] = ""

                # Ask for current wavelength
                current_wl = float(self.PM100D.res_manag.query("CORRection:WAVelength?"))
                if current_wl != wavelength:
                    self.PM100D.res_manag.write(f"CORRection:WAVelength {wavelength}")
            else:
                self.lbl_wavelength_ent["text"] = "The wavelength has to be between 800 and 1700"
                self.ent_wavelength.delete(0, tk.END)

        except ValueError:
            self.lbl_wavelength_ent["text"] = "The wavelength has to be an integer between 800 and 1700"
            self.ent_wavelength.delete(0, tk.END)

    def Handle_Measure(self):
        """Reads a measurement and shifts results down."""
        try:
            result = str(self.PM100D.Read_Power(self.read_unit.get()))+self.read_unit.get()

            # Shift results downwards
            self.lbl_third_last_result.config(text=self.lbl_second_last_result.cget("text"))
            self.lbl_second_last_result.config(text=self.lbl_last_result.cget("text"))
            self.lbl_last_result.config(text=result)

        except Exception as e:
            print("Error while measuring:", e)


# -------------------------------------------------------
# MAIN
# -------------------------------------------------------
root = tk.Tk()
app = PM100D_GUI(root)
root.mainloop()