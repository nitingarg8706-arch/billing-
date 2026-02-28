from tkinter import*
import math ,random,os,smtplib
from tkinter import messagebox


class Retail_Billing_App:
    def __init__(self,root):
        self.root=root
        self.root.title("Retail Billing App")
        self.root.geometry("1350x750+0+0")
        bg_color="Black"
        title=Label(self.root,text=" Retail BILLING SOFTWARE",bd=12,bg=bg_color,fg="white",font=("times new roman",30,"bold"),pady=2).pack(fill=X)
        # ==============variables==============
        # ==================cosmetics================
        self.soap=IntVar()
        self.Face_cream=IntVar()
        self.Face_wash=IntVar()
        self.Hair_spray=IntVar()
        self.hair_gel=IntVar()
        self.Body_loshan=IntVar()
        # ==================grocery================
        self.Rice=IntVar()
        self.Maggi=IntVar()
        self.Macrooni=IntVar()
        self.Pasta=IntVar()
        self.Oil=IntVar()
        self.Sauce=IntVar()
        # ==================drinks================
        self.Limca=IntVar()
        self.Coke=IntVar()
        self.Maza=IntVar()
        self.Sprite=IntVar()
        self.Frooti=IntVar()
        self.Thumbs_Up=IntVar()
        # ==================total product priceand tax variables=======
        self.cosmetic_price=StringVar()
        self.grocery_price=StringVar()
        self.cold_drinks_price=StringVar()

        self.cosmetic_tax=StringVar()
        self.grocery_tax=StringVar()
        self.cold_drinks_tax=StringVar()

        # ================customer==========
        self.c_name=StringVar()
        self.c_phone=StringVar()
        self.bill_no=StringVar()
        x=random.randint(1000,9999)
        self.bill_no.set(str(x))
        self.search_bill=StringVar()


        # =======================customer detail=================
        F1=LabelFrame(self.root,bd=10,text="Customer details",font=("times new roman",15,"bold"),fg="gold",bg=bg_color)
        F1.place(x=0,y=80,relwidth=1)
        
        cname_lbl=Label(F1,text="Customer Name",bg=bg_color,fg="white",font=("times new roman",18,"bold")).grid(row=0,column=0,padx=20,pady=5)
        cname_text=Entry(F1,width=15,textvariable=self.c_name,font="arial 15",bd=7).grid(row=0,column=1,pady=5,padx=10)
        
        cphn_lbl=Label(F1,text="Phone No.",bg=bg_color,fg="white",font=("times new roman",18,"bold")).grid(row=0,column=2,padx=20,pady=5)
        cphn_text=Entry(F1,width=15,textvariable=self.c_phone,font="arial 15",bd=7).grid(row=0,column=3,pady=5,padx=10)

        c_bill_lbl=Label(F1,text="Bill Number",bg=bg_color,fg="white",font=("times new roman",18,"bold")).grid(row=0,column=4,padx=20,pady=5)
        c_bill_text=Entry(F1,width=15,textvariable=self.search_bill,font="arial 15",bd=7).grid(row=0,column=5,pady=5,padx=10)

        bill_btn=Button(F1,text="Search",width=13,bd=5,fg="black",font=("times new roman" ,15, "bold")).grid(row=0,column=6,pady=10,padx=10)

        # =============================cosmetics Frame
        F2=LabelFrame(self.root,bd=10,relief=GROOVE,text="Cosmetics",font=("times new roman",15,"bold"),fg="gold",bg=bg_color)
        F2.place(x=5,y=180,width=325,height=380)

        bath_lbl=Label(F2,text="Bath Soap",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        bath_txt=Entry(F2,width=10,textvariable=self.soap,font=("times new roman",16,"bold"),bd=5).grid(row=0,column=1,padx=10,pady=10)

        Face_cream_lbl=Label(F2,text="Face Cream",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=1,column=0,padx=10,pady=10,sticky="w")
        Face_cream_txt=Entry(F2,width=10,textvariable=self.Face_cream,font=("times new roman",16,"bold"),bd=5).grid(row=1,column=1,padx=10,pady=10)
        
        Face_w_lbl=Label(F2,text="Face Wash",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        Face_w_txt=Entry(F2,width=10,textvariable=self.Face_wash,font=("times new roman",16,"bold"),bd=5).grid(row=2,column=1,padx=10,pady=10)
        
        Hair_s_lbl=Label(F2,text="Hair Serem",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        Hair_s_txt=Entry(F2,width=10,textvariable=self.Hair_spray,font=("times new roman",16,"bold"),bd=5).grid(row=3,column=1,padx=10,pady=10)
        
        Hair_g_lbl=Label(F2,text="Hair Gel",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        Hair_g_txt=Entry(F2,width=10,textvariable=self.hair_gel,font=("times new roman",16,"bold"),bd=5).grid(row=4,column=1,padx=10,pady=10)
        
        Body_l_lbl=Label(F2,text="Body Loshan",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        Body_l_txt=Entry(F2,width=10,textvariable=self.Body_loshan,font=("times new roman",16,"bold"),bd=5).grid(row=5,column=1,padx=10,pady=10)

     # =======================Grocery Frame
        F3=LabelFrame(self.root,bd=10,relief=GROOVE,text="Grocery",font=("times new roman",15,"bold"),fg="gold",bg=bg_color)
        F3.place(x=340,y=180,width=325,height=380)

        g1_lbl=Label(F3,text="Rice",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        g1_txt=Entry(F3,width=10,textvariable=self.Rice,font=("times new roman",16,"bold"),bd=5).grid(row=0,column=1,padx=10,pady=10)

        g2_lbl=Label(F3,text="maggi",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=1,column=0,padx=10,pady=10,sticky="w")
        g2_txt=Entry(F3,width=10,textvariable=self.Maggi,font=("times new roman",16,"bold"),bd=5).grid(row=1,column=1,padx=10,pady=10)
        
        g3_lbl=Label(F3,text="Macrooni",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        g3_txt=Entry(F3,width=10,textvariable=self.Macrooni,font=("times new roman",16,"bold"),bd=5).grid(row=2,column=1,padx=10,pady=10)
        
        g4_lbl=Label(F3,text="Pasta",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        g4_txt=Entry(F3,width=10,textvariable=self.Pasta,font=("times new roman",16,"bold"),bd=5).grid(row=3,column=1,padx=10,pady=10)
        
        g5_lbl=Label(F3,text="oil",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        g5_txt=Entry(F3,width=10,textvariable=self.Oil,font=("times new roman",16,"bold"),bd=5).grid(row=4,column=1,padx=10,pady=10)
        
        g6_lbl=Label(F3,text="Sauce",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        g6_txt=Entry(F3,width=10,textvariable=self.Sauce,font=("times new roman",16,"bold"),bd=5).grid(row=5,column=1,padx=10,pady=10)
        
         # =======================Cold Drink
        F4=LabelFrame(self.root,bd=10,relief=GROOVE,text="Cold Drink",font=("times new roman",15,"bold"),fg="gold",bg=bg_color)
        F4.place(x=670,y=180,width=325,height=380)

        c1_lbl=Label(F4,text="Limca",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=0,column=0,padx=10,pady=10,sticky="w")
        c1_txt=Entry(F4,width=10,textvariable=self.Limca,font=("times new roman",16,"bold"),bd=5).grid(row=0,column=1,padx=10,pady=10)

        c2_lbl=Label(F4,text="Coke",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=1,column=0,padx=10,pady=10,sticky="w")
        c2_txt=Entry(F4,width=10,textvariable=self.Coke,font=("times new roman",16,"bold"),bd=5).grid(row=1,column=1,padx=10,pady=10)
        
        c3_lbl=Label(F4,text="Maza",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=2,column=0,padx=10,pady=10,sticky="w")
        c3_txt=Entry(F4,width=10,textvariable=self.Maza,font=("times new roman",16,"bold"),bd=5).grid(row=2,column=1,padx=10,pady=10)
        
        c4_lbl=Label(F4,text="Sprite",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=3,column=0,padx=10,pady=10,sticky="w")
        c4_txt=Entry(F4,width=10,textvariable=self.Sprite,font=("times new roman",16,"bold"),bd=5).grid(row=3,column=1,padx=10,pady=10)
        
        c5_lbl=Label(F4,text="Frooti",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=4,column=0,padx=10,pady=10,sticky="w")
        c5_txt=Entry(F4,width=10,textvariable=self.Frooti,font=("times new roman",16,"bold"),bd=5).grid(row=4,column=1,padx=10,pady=10)
        
        c6_lbl=Label(F4,text="Thumbs Up",font=("times new roman",16,"bold"),bg=bg_color,fg="lightgreen").grid(row=5,column=0,padx=10,pady=10,sticky="w")
        c6_txt=Entry(F4,width=10,textvariable=self.Thumbs_Up,font=("times new roman",16,"bold"),bd=5).grid(row=5,column=1,padx=10,pady=10)
       # ==================Bill Area
        F5=Frame(self.root,bd=10,relief=GROOVE)
        F5.place(x=1010,y=180,width=330,height=380)
        bill_title=Label(F5,text="Bill Area",font="arial 15 bold",bd=7,relief=GROOVE).pack(fill=X)
        scroll_y=Scrollbar(F5,orient=VERTICAL)
        self.text_area=Text(F5,yscrollcommand=scroll_y.set)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_y.config(command=self.text_area.yview)
        self.text_area.pack(fill="both",expand=1)

        # ===========================button frame===========
        F6=LabelFrame(self.root,bd=10,relief=GROOVE,text="Bill Menu",font=("times new roman",15,"bold"),fg="gold",bg=bg_color)
        F6.place(x=0,y=560,relwidth=1,height=140)
        m1_lbl=Label(F6,text="Total Cosmetic Price",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=0,column=0,padx=20,pady=1,sticky="w")
        m1_txt=Entry(F6,width=18,textvariable=self.cosmetic_price,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=0,column=1,padx=10,pady=1)
       
        m2_lbl=Label(F6,text="Total Grocery Price",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=1,column=0,padx=20,pady=1,sticky="w")
        m2_txt=Entry(F6,width=18,textvariable=self.grocery_price,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=1,column=1,padx=10,pady=1)
       
        m3_lbl=Label(F6,text="Total Cold Drinks Price",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=2,column=0,padx=20,pady=1,sticky="w")
        m3_txt=Entry(F6,width=18,textvariable=self.cold_drinks_price,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=2,column=1,padx=10,pady=1)
       
        c1_lbl=Label(F6,text="Cosmetic Tax",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=0,column=2,padx=20,pady=1,sticky="w")
        c1_txt=Entry(F6,width=18,textvariable=self.cosmetic_tax,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=0,column=3,padx=10,pady=1)
       
        c2_lbl=Label(F6,text="Grocery Tax",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=1,column=2,padx=20,pady=1,sticky="w")
        c2_txt=Entry(F6,width=18,textvariable=self.grocery_tax,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=1,column=3,padx=10,pady=1)
       
        c3_lbl=Label(F6,text="Cold Drinks Tax",bg=bg_color,fg="white",font=("times new roman",14,"bold")).grid(row=2,column=2,padx=20,pady=1,sticky="w")
        c3_txt=Entry(F6,width=18,textvariable=self.cold_drinks_tax,font="arial 10 bold",bd=7,relief=SUNKEN).grid(row=2,column=3,padx=10,pady=1)
       
        btn_F=Frame(F6,bd=7,relief=GROOVE)
        btn_F.place(x=750,width=580,height=105)

        total_btn=Button(btn_F,text="Total",command=self.total,bg="cadetblue",fg="white",bd=3,pady=15,width=8,font="arial 15 bold").grid(row=0,column=0,padx=2,pady=2)
        GBill_btn=Button(btn_F,text="GBill",command=self.bill_area,bg="cadetblue",fg="white",bd=3,pady=15,width=8,font="arial 15 bold").grid(row=0,column=1,padx=2,pady=2)
        Email_btn=Button(btn_F,text="Email",command=self.send_Email,bg="cadetblue",fg="white",bd=3,pady=15,width=8,font="arial 15 bold").grid(row=0,column=2,padx=2,pady=2)
        Clear_btn=Button(btn_F,text="Clear",command=self.clear_data,bg="cadetblue",fg="white",bd=3,pady=15,width=8,font="arial 15 bold").grid(row=0,column=3,padx=2,pady=2)
        Exit_btn=Button(btn_F,text="Exit",command=self.Exit_app,bg="cadetblue",fg="white",bd=3,pady=15,width=8,font="arial 15 bold").grid(row=0,column=4,padx=2,pady=2)
        self.welcome_bill()


    def total(self):

        self.c_s_p=self.soap.get()*40
        self.c_fc_p=self.Face_cream.get()*120
        self.c_fw_p=self.Face_wash.get()*60
        self.c_hs_p=self.Hair_spray.get()*180
        self.c_hg_p=self.hair_gel.get()*140
        self.c_Bl_p=self.Body_loshan.get()*180

        self.total_cosmetic_price=float(
                                    self.c_s_p+
                                    self.c_fc_p+
                                    self.c_fw_p+
                                    self.c_hs_p+
                                    self.c_hg_p+
                                    self.c_Bl_p
                                    )
        self.cosmetic_price.set("Rs."+str(self.total_cosmetic_price))
        self.c_tax=round((self.total_cosmetic_price*0.05),2)
        self.cosmetic_tax.set("Rs. "+str(self.c_tax))

        self.g_r_p=self.Rice.get()*180
        self.g_M_p=self.Maggi.get()*240
        self.g_m_p=self.Macrooni.get()*60
        self.g_p_p=self.Pasta.get()*30
        self.g_o_p=self.Oil.get()*180
        self.g_s_p=self.Sauce.get()*100
        self.total_grocery_price=float(
                                    self.g_r_p+
                                    self.g_M_p+
                                    self.g_m_p+
                                    self.g_p_p+
                                    self.g_o_p+
                                    self.g_s_p
                                   )
        self.grocery_price.set("Rs."+str(self.total_grocery_price))
        self.g_tax=round((self.total_grocery_price*0.1),2)
        self.grocery_tax.set("Rs. "+str(self.g_tax))
        

        self.cd_c_p=self.Coke.get()*90
        self.cd_f_p=self.Frooti.get()*90
        self.cd_l_p=self.Limca.get()*60
        self.cd_m_p=self.Maza.get()*60
        self.cd_s_p=self.Sprite.get()*60
        self.cd_t_p=self.Thumbs_Up.get()*60
        self.total_Cold_Drink_price=float(
                                    self.cd_c_p+
                                    self.cd_f_p+
                                    self.cd_l_p+
                                    self.cd_m_p+
                                    self.cd_s_p+
                                    self.cd_t_p
                                    )
        self.cold_drinks_price.set("Rs."+str(self.total_Cold_Drink_price))
        self.cd_tax=round((self.total_Cold_Drink_price*0.05),2)
        self.cold_drinks_tax.set("Rs. "+str(self.cd_tax))

        self.Total_bill=float(self.total_cosmetic_price+
                              self.total_grocery_price+
                              self.total_Cold_Drink_price+
                              self.c_tax+
                              self.g_tax+
                              self.cd_tax
                              )

    def welcome_bill(self):
        self.text_area.delete('1.0',END)
        self.text_area.insert(END,"\n\t WELCOME Webcode Retail")
        self.text_area.insert(END,f"\n Bill Number: {self.bill_no.get()}")
        self.text_area.insert(END,f"\n Customer Name:  {self.c_name.get()}")
        self.text_area.insert(END,f"\n Phone Number:  {self.c_phone.get()}")
        self.text_area.insert(END,f"\n====================================")
        self.text_area.insert(END,f"\nProduct\t\tQTY\t    Price")
        self.text_area.insert(END,f"\n====================================")


    def bill_area(self):
       
        if self.c_name.get()=="" or self.c_phone.get()=="":
            messagebox.showerror("Error","Customer details are required")
        elif self.cosmetic_price.get()=="Rs. 0.0" or self.grocery_price.get()=="Rs. 0.0" or self.cold_drinks_price.get()=="Rs. 0.0":
            messagebox.showerror("Error","Please add products to the bill")
        else:     

            self.welcome_bill()
            # ============cosmetics
            if self.soap.get()!=0:
                self.text_area.insert(END,f"\nBath Soap\t\t{self.soap.get()}\t\t{self.c_s_p}")
            if self.Face_cream.get()!=0:
                self.text_area.insert(END,f"\nFace Cream\t\t{self.Face_cream.get()}\t\t{self.c_fc_p}")
            if self.Face_wash.get()!=0:
                self.text_area.insert(END,f"\nFace Wash\t\t{self.Face_wash.get()}\t\t{self.c_fw_p}")
            if self.Hair_spray.get()!=0:
                self.text_area.insert(END,f"\nHair Spray\t\t{self.Hair_spray.get()}\t\t{self.c_hs_p}")
            if self.hair_gel.get()!=0:
                self.text_area.insert(END,f"\nHair gel\t\t{self.hair_gel.get()}\t\t{self.c_hg_p}")
            if self.Body_loshan.get()!=0:
                self.text_area.insert(END,f"\nBody loshan\t\t{self.Body_loshan.get()}\t\t{self.c_Bl_p}")

            # ================grocery
            if self.Rice.get()!=0:
                self.text_area.insert(END,f"\n Rice\t\t{self.Rice.get()}\t\t{self.g_r_p}")
            if self.Maggi.get()!=0:
                self.text_area.insert(END,f"\n Maggi\t\t{self.Maggi.get()}\t\t{self.g_M_p}")
            if self.Macrooni.get()!=0:
                self.text_area.insert(END,f"\n Macrooni\t\t{self.Macrooni.get()}\t\t{self.g_m_p}")
            if self.Pasta.get()!=0:
                self.text_area.insert(END,f"\n Pasta\t\t{self.Pasta.get()}\t\t{self.g_p_p}")
            if self.Oil.get()!=0:
                self.text_area.insert(END,f"\n Oil\t\t{self.Oil.get()}\t\t{self.g_o_p}")
            if self.Sauce.get()!=0:
                self.text_area.insert(END,f"\n Sauce\t\t{self.Sauce.get()}\t\t{self.g_s_p}")

            # ==================cold drinks
            if self.Coke.get()!=0:
                self.text_area.insert(END,f"\n Coke\t\t{self.Coke.get()}\t\t{self.cd_c_p}")
            if self.Frooti.get()!=0:
                self.text_area.insert(END,f"\n Frooti\t\t{self.Frooti.get()}\t\t{self.cd_f_p}")
            if self.Limca.get()!=0:
                self.text_area.insert(END,f"\n Limca\t\t{self.Limca.get()}\t\t{self.cd_l_p}")
            if self.Maza.get()!=0:
                self.text_area.insert(END,f"\n Maza\t\t{self.Maza.get()}\t\t{self.cd_m_p}")
            if self.Sprite.get()!=0:
                self.text_area.insert(END,f"\n Sprite\t\t{self.Sprite.get()}\t\t{self.cd_s_p}")
            if self.Thumbs_Up.get()!=0:
                self.text_area.insert(END,f"\n Thumbs Up\t\t{self.Thumbs_Up.get()}\t\t{self.cd_t_p}")

            self.text_area.insert(END,f"\n------------------------------------")
            if self.cosmetic_tax.get()!="Rs. 0.0":
                self.text_area.insert(END,f"\n Cosmetic Tax:      \t\t\t{self.cosmetic_tax.get()}")
            if self.grocery_tax.get()!="Rs. 0.0":
                self.text_area.insert(END,f"\n Grocery Tax:      \t\t\t{self.grocery_tax.get()}")
            if self.cold_drinks_tax.get()!="Rs. 0.0":
                self.text_area.insert(END,f"\n Cold Drinks Tax:      \t\t\t{self.cold_drinks_tax.get()}")
            
            self.text_area.insert(END,f"\n Total Bill:\t\t\tRs. {str(self.Total_bill)}")
            self.text_area.insert(END,f"\n------------------------------------")
            self.text_area.insert(END,f"\nThank you for shopping with us!!")
            self.save_bill()
    def save_bill(self):
        op=messagebox.askyesno("Save Bill","Do you want to save the bill?")
        if op>0:
            self.bill_data=self.text_area.get('1.0',END)
            f1=open("D:/billing apps/bills/"+str(self.bill_no.get())+".txt","w")
            f1.write(self.bill_data)
            f1.close()
            messagebox.showinfo("Saved",f"Bill no. {self.bill_no.get()} saved successfully")
        else:
            return
    def find_bill(self):
            present="no"
            for i in os.listdir("D:/billing apps/bills/"):
                if i.split('.')[0]==self.search_bill.get():
                    f1=open(f"D:/billing apps/bills/{i}" ,"r")
                    self.text_area.delete('1.0',END)
                    for d in f1:
                        self.text_area.insert(END,d)
                    f1.read()
                    f1.close()
                    present="yes"
            if present=="no":
                messagebox.showerror("Error","Invalid Bill No.")
            else:
                messagebox.showinfo("Info","Bill No. found")
    
    def clear_data(self):
        op = messagebox.askyesno("Clear", "Do you want to clear?")
        if op >0:
           

            # ==================cosmetics================
            self.soap.set(0)
            self.Face_cream.set(0)
            self.Face_wash.set(0)
            self.Hair_spray.set(0)
            self.hair_gel.set(0)
            self.Body_loshan.set(0)
            # ==================grocery================
            self.Rice.set(0)
            self.Maggi.set(0)
            self.Macrooni.set(0)
            self.Pasta.set(0)
            self.Oil.set(0)
            self.Sauce.set(0)
            # ==================drinks================
            self.Limca.set(0)
            self.Coke.set(0)
            self.Maza.set(0)
            self.Sprite.set(0)
            self.Frooti.set(0)
            self.Thumbs_Up.set(0)
            # ==================total product priceand tax variables=======
            self.cosmetic_price.set("")
            self.grocery_price.set("")
            self.cold_drinks_price.set("")

            self.cosmetic_tax.set("")
            self.grocery_tax.set("")
            self.cold_drinks_tax.set("")

            # ================customer==========
            self.c_name.set("")
            self.c_phone.set("")

            self.bill_no.set("")
            x=random.randint(1000,9999)
            self.bill_no.set(str(x))

            self.search_bill.set("")
            self.welcome_bill()

    def Exit_app(self):
        op = messagebox.askyesno("Exit", "Do you want to exit?")
        if op >0:
            self.root.destroy()

    def send_Email(self):
        def send_gmail():
            try:
                ob=smtplib.SMTP('smtp.gmail.com',587)
                ob.starttls()
                ob.login(senderEntry.get(),passwordEntry.get())
                message=email_text_area.get('1.0',END)
                reciever_adress=recieverEntry.get()
                ob.sendmail(senderEntry.get(),reciever_adress,message)
                ob.quit()
                messagebox.showinfo("Success","Email sent successfully")
            except:
                messagebox.showerror("Error","Invalid credentials")

        if self.text_area.get('1.0',END)=='\n':
            messagebox.showerror("Error", "No data to send")
        else:
            root1=Toplevel()
            root1.title("Send Email")
            root1.config(bg='gray20')
            root1.resizable(False,False)

            senderFrame=LabelFrame(root1,text='SENDER',font=("times new roman",16,"bold"),bd=7,bg="gray20",fg="white")
            senderFrame.grid(row=0,column=0,padx=40,pady=20)

            senderLabel=Label(senderFrame,text="SENDER's EMAIL" ,font=("times new roman",14,"bold"),bg="gray20",fg="white")
            senderLabel.grid(row=0,column=0,padx=10,pady=8)

            senderEntry=Entry(senderFrame,font="arial 14 bold",bd=2,width=23)
            senderEntry.grid(row=0,column=1,padx=10,pady=8)

            passwordLabel=Label(senderFrame,text="Password" ,font=("times new roman",14,"bold"),bg="gray20",fg="white")
            passwordLabel.grid(row=1,column=0,padx=10,pady=8)

            passwordEntry=Entry(senderFrame,font="arial 14 bold",bd=2,width=23,show='*')
            passwordEntry.grid(row=1,column=1,padx=10,pady=8)

            recipientFrame=LabelFrame(root1,text='RECIPIENT',font=("times new roman",16,"bold"),bd=6,bg="gray20",fg="white")
            recipientFrame.grid(row=1,column=0,padx=40,pady=20)

            recieverLabel=Label(recipientFrame,text="Email Address" ,font=("times new roman",14,"bold"),bg="gray20",fg="white")
            recieverLabel.grid(row=0,column=0,padx=10,pady=8)

            recieverEntry=Entry(recipientFrame,font="arial 14 bold",bd=2,width=23)
            recieverEntry.grid(row=0,column=1,padx=10,pady=8)

            messageLabel=Label(recipientFrame,text="Message" ,font=("times new roman",14,"bold"),bg="gray20",fg="white")
            messageLabel.grid(row=1,column=0,padx=10,pady=8)

            email_text_area=Text(recipientFrame,font="arial 14 bold",bd=2,width=42,height=11)
            email_text_area.grid(row=2,column=0,columnspan=2,padx=10,pady=8)
            email_text_area.insert(END,self.text_area.get('1.0',END).replace('=','').replace('-',''))

            sendButton=Button(root1,text="SEND",font="arial 16 bold",width=15,command=send_gmail)
            sendButton.grid(row=2,column=0,padx=20,pady=8)





            root1.mainloop()



root=Tk()
obj=Retail_Billing_App(root)
root.mainloop()