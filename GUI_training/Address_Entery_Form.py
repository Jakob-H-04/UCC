import tkinter as tk

window = tk.Tk()
window.title('Address Entery Form')

frm_address = tk.Frame(master=window, relief=tk.SUNKEN, borderwidth=3)

frm_buttons = tk.Frame(master=window)

lbl_firstname = tk.Label(text='First Name:', master=frm_address)
lbl_lastname = tk.Label(text='Last Name:', master=frm_address)
lbl_address_1 = tk.Label(text='Address Line 1:', master=frm_address)
lbl_address_2 = tk.Label(text='Address Line 2:', master=frm_address)
lbl_city = tk.Label(text='City:', master=frm_address)
lbl_state_province = tk.Label(text='State/Province:', master=frm_address)
lbl_postcode = tk.Label(text='Postal Code:', master=frm_address)
lbl_country = tk.Label(text='Country:', master=frm_address)

ent_firstname = tk.Entry(width=40, master=frm_address)
ent_lastname = tk.Entry(width=40, master=frm_address)
ent_address_1 = tk.Entry(width=40, master=frm_address)
ent_address_2 = tk.Entry(width=40, master=frm_address)
ent_city = tk.Entry(width=40, master=frm_address)
ent_state_province = tk.Entry(width=40, master=frm_address)
ent_postcode = tk.Entry(width=40, master=frm_address)
ent_country = tk.Entry(width=40, master=frm_address)

btn_submit = tk.Button(text='Submit', master=frm_buttons)
btn_clear = tk.Button(text='Clear', master=frm_buttons)


ent_firstname.grid(row=0, column=1)
lbl_firstname.grid(row=0, column=0, sticky='e')

ent_lastname.grid(row=1, column=1)
lbl_lastname.grid(row=1, column=0, sticky='e')

ent_address_1.grid(row=2, column=1)
lbl_address_1.grid(row=2, column=0, sticky='e')

ent_address_2.grid(row=3, column=1)
lbl_address_2.grid(row=3, column=0, sticky='e')

ent_city.grid(row=4, column=1)
lbl_city.grid(row=4, column=0, sticky='e')

ent_state_province.grid(row=5, column=1)
lbl_state_province.grid(row=5, column=0, sticky='e')

ent_postcode.grid(row=6, column=1)
lbl_postcode.grid(row=6, column=0, sticky='e')

ent_country.grid(row=7, column=1)
lbl_country.grid(row=7, column=0, sticky='e')

btn_submit.pack(side=tk.RIGHT, padx=5, pady=5, ipadx=5)
btn_clear.pack(side=tk.RIGHT,padx=5, pady=5, ipadx=5)

frm_address.grid(row=0)
frm_buttons.grid(row=1, sticky='e')


tk.mainloop()