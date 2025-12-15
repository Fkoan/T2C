from tkinter import *
from tkinter import ttk, messagebox, filedialog
import qrcode

class QG:
	def __init__(self,root):
		self.root = root
		self.root.geometry("350x400")
		self.root.title("T2C")
		self.root.config(bg="purple")
		self.root.resizable(width="false",height="false")
		self.main_box()
		self.code_entry()
		
	def main_box(self):
		self.title_box = Label(self.root,text="Text 2 code", bg="blue", fg="black", font=("Arial",20,"bold"),relief="sunken")
		self.title_box.grid(row=0,column=0,padx=(70,0), pady=10)
		self.dum_dir = Label(self.root, text="Enter your text below!", relief="sunken")
		self.dum_dir.grid(row=1,column=0, padx=(70,0))
		self.about = Button(self.root, text="About App",bg="brown",command=self.about_app)
		self.about.grid(row=9, column=0, pady=(190,0), padx=(70,0), sticky=S)

	def about_app(self):
		if self.about:
			self.about.config(bg="red")
			messagebox.showinfo("About App","For converting text to Qrcode \nThis is a mini project by Fkoan aka TumbCeo")
			
	def code_entry(self):
		self.text_entry = Entry(self.root,width=40)
		self.text_entry.grid(row=2, column=0, sticky=EW, pady=(40,0), padx=(49,0))
		self.convert_btn = Button(self.root,text="Generate Qr code", bg="grey", command=self.con)
		self.convert_btn.grid(row=3, column=0, padx=(65,0), pady=9)
		self.root.bind("<Return>", self.con)

	def con(self,event=None):
		self.text_entry_get = self.text_entry.get()
		self.text_entry.delete(0,END)
		if len(self.text_entry_get) >= 1:
			img = qrcode.make(self.text_entry_get)
			self.convert_btn.config(fg="green",bg="white")
			self.root.filename = filedialog.asksaveasfilename(defaultextension=".png",filetypes=[("PNG files", "*.png"),("All files", "*.*")],title="Save Qrcode")			
			if self.root.filename:
				img.save(self.root.filename)
				messagebox.showinfo("Successful", "QRcode saved successfully!")
		else:
			self.convert_btn.config(bg="red")
			messagebox.showerror("Invalid","Code not generated")

if __name__=="__main__":
	root = Tk()
	App = QG(root)
	root.mainloop()
