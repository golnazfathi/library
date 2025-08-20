import tkinter 
import customtkinter as ctk
from tkinter import *
from tkinter import messagebox
from dataacces import DataAcces
from businesslogic import BusinessLogic
from tkinter import ttk
class App:
    def __init__(self,sc,bl):
        self.bl=bl
        Name=StringVar()
        Family=StringVar()
        ctk.set_appearance_mode("dark") 
        ctk.set_default_color_theme("green")
        sc.geometry("500x400")
        sc.title("کتاب خانه")
        sc.iconbitmap("3L/book.ico")

        ctk.CTkLabel(sc,text="نام").place(x=465,y=30)
        ctk.CTkLabel(sc,text="پسوورد").place(x=460,y=60)
        ctk.CTkLabel(sc,text="فامیلی").place(x=240,y=30)



        self.name1=ctk.CTkEntry(sc)
        self.name1.place(x=320,y=30)

        self.password1=ctk.CTkEntry(sc)
        # password1.bind("<KeyRelease>",passw)
        self.password1.place(x=320,y=60)
        
        self.family1=ctk.CTkEntry(sc)
        self.family1.place(x=100,y=30)

        self.search1=ctk.CTkEntry(sc)
        self.search1.place(x=320,y=85)


        ctk.CTkButton(sc,text="عضویت",command=self.AddUser1,corner_radius=20,hover_color="#45A049",text_color="white",width=80,height=20).place(x=10,y=350)

        ctk.CTkButton(sc,text=" کاربران",command=self.ShowUser1, corner_radius=20,hover_color="#45A049",text_color="white",width=100,height=30  ).place(x=10,y=300)

        self.searchbut=ctk.CTkButton(sc,text="جستجو",command=self.search,corner_radius=20,hover_color="#45A049",text_color="white",width=80,height=20).place(x=220,y=90)

        self.delete1=ctk.CTkButton(sc,text=" حذف ",command=self.Delete,corner_radius=20,hover_color="#45A049",text_color="white",width=80,height=20).place(x=115,y=350)

        self.edit1=ctk.CTkButton(sc,text="ویرایش ",command=self.Update1 ,corner_radius=20,hover_color="#45A049",text_color="white",width=80,height=20).place(x=220,y=350)



        self.tbl=ttk.Treeview(sc,columns=("1","2","3"),show="headings",height=15)
        self.tbl.column("#1",width=60)
        self.tbl.heading("#1",text="فامیلی")
        self.tbl.column("#2",width=60)
        self.tbl.heading("#2",text="نام")
        self.tbl.column("#3",width=40)
        self.tbl.heading("#3",text="id")
        self.tbl.bind("<Button-1>",self.selction)

        self.scrolb=ttk.Scrollbar(sc,orient="vertical",command=self.tbl.yview)
        self.tbl.configure(yscrollcommand=self.scrolb.set)
        self.tbl.place(x=500,y=230)
        self.scrolb.place(x=662,y=230,height=325)

        menubar=Menu(sc)
        self.menu1=Menu(menubar,tearoff=0)
        self.menu2=Menu(menubar,tearoff=0)
        self.menu3=Menu(menubar,tearoff=0)
        menubar.add_cascade(label="دسترسی کابران",menu=self.menu1)
        self.menu1.add_command(label="کاربربان جدید")
        self.menu1.add_command(label="کاربران قدیمی")
        menubar.add_cascade(label=" ارتباط با ما",menu=self.menu2)
        self.menu2.add_command(label=" تماس")
        self.menu2.add_command(label=" ایمیل")
        menubar.add_cascade(label="سوالات",menu=self.menu3)
        
        sc.config(menu=menubar)
    
    def AddUser1(self):
        name=self.name1.get()
        family=self.family1.get()
        pasword=self.password1.get()
        if len(pasword)<4 or not name or not family or not pasword:
            messagebox.showwarning("خطا"," لطفا تممام فیلدها را پر کنید.رمز عبور باید 4 رقم باشد.")
            return
        values={"name":name,"family":family}    
        if not  self.exite(values):
            result=self.bl.AddUser(name,family)
            messagebox.showinfo("ثبت نام",result)
            self.name1.delete(0,"end")
            self.family1.delete(0,"end")
            self.password1.delete(0,"end")
            self.search1.delete(0,"end")
            self.name1.focus()
        
    def ShowUser1(self):
        for i in self.tbl.get_children():
            sel=(str(i),)
            self.tbl.delete(sel)
        result=self.bl.ShowUser()
        for i in result:
            self.tbl.insert("","end",text="1",values=[i[2],i[1],i[0]])
            self.name1.delete(0,"end")
            self.family1.delete(0,"end")
            self.password1.delete(0,"end")
            self.search1.delete(0,"end") 

    def Delete(self):
        row=self.tbl.selection()
        mes=messagebox.askquestion("هشدار","آبا از حذف اطلاعات اطمینان دارید؟")
        if mes=="yes":
            item_id=int(self.tbl.item(row[0])["values"][2])
            self.bl.Delete(item_id)
            for i in row:
                self.tbl.delete(i)
                print("deletede")
                self.name1.delete(0,"end")
                self.family1.delete(0,"end")
                self.password1.delete(0,"end")
                self.search1.delete(0,"end")
            
    def Update1(self):
        row=self.tbl.selection()
        if row==():
            messagebox.showwarning("error","لطفا یک سطر را انتخاب کنید")    
        else:
            r=messagebox.askquestion("هشدار","آیا از ویرایش اطلاغات اطمینان دارید؟")
            if r=="yes":
                item_id=int(self.tbl.item(row[0])["values"][2])
                name=self.name1.get()
                family=self.family1.get()
                re=self.bl.Update(name,family,item_id)
                self.tbl.delete(row[0])
                self.tbl.insert("","end",text="1",values=[family,name,item_id])
                messagebox.showinfo("نتیجه",re)
                self.name1.delete(0,"end")
                self.family1.delete(0,"end")
                self.password1.delete(0,"end")
                self.search1.delete(0,"end") 
    def clear(self,list):
        for i in list:
            i.set("")

    def selction(self,ev):
        row=self.tbl.selection()
        if row != ():
            value=self.tbl.item(row[0])["values"]
            self.name1.delete(0,"end")
            self.family1.delete(0,"end")
            self.name1.insert(0,value[1])
            self.family1.insert(0,value[0])

    def exite(self,values):
        users=self.bl.ShowUser()
        for i in users:
            if values["name"]==i[1] and values["family"]==i[2]:
                messagebox.showerror("error","داده تکراری میباشد")
                return True
        return False
    
    def search(self):
        ser=self.search1.get()
        users=self.bl.ShowUser()
        for i in users:
            if i[1]==ser or i[2]==ser:
                for j in self.tbl.get_children():
                    self.tbl.delete(j)
                self.tbl.insert("","end",text="1",values=[i[2],i[1],i[0]])
                self.name1.delete(0,"end")
                self.family1.delete(0,"end")
                self.password1.delete(0,"end")
                self.search1.delete(0,"end")
                return 
            
        messagebox.showerror("خطا","کاربر یافت نشد") 
        
    
if __name__=="__main__":
    sc=ctk.CTk()
    DA=DataAcces()
    BL=BusinessLogic(DA)
    app=App(sc,BL)
    sc.mainloop()