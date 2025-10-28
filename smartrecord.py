import tkinter as tk
from tkinter import*
from tkinter import ttk
from tkcalendar import DateEntry
#assigning the Tk to mainscreen to the screen
import pymysql    
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
connection=pymysql.connect(host="localhost",user="root",password="sean@_7_8",database="smartrecord")
cursor=connection.cursor()
mainscreen=Tk()
#adding bg to the screen " #C3FBFD"
mainscreen.configure(bg="#C3FBFD")
#this part control the size of the screen and also binded to Escape key
mainscreen.attributes('-fullscreen',True)
mainscreen.bind("<Escape>",lambda event: mainscreen.attributes("-fullscreen",False))
#To help with the arragement to the buttons,labels and many
xs=mainscreen.winfo_screenwidth()
ys=mainscreen.winfo_screenheight()
#Exit button for the mainscreen
def fend():
    mainscreen.destroy()
    sc.destroy()
def End():
    global sc
    sc=Tk()
    l1=Label(sc,text="confrom")
    l1.pack()
    result=False
    b=Button(sc,text="yes",command=fend)
    b.pack()
    fend()
Endbutton=Button(text="X",bg='red',fg='white',height='1',width='2',font=("Arial","10",'bold'),command=End)
Endbutton.place(x=xs-20,y=0)
def tohome():
    for i in backdelete:
        i.destroy()
    homepage()
def fill():
    sc=Tk()
    sc.geometry('300x200')
    label=Label(sc,text="kindly fill it properly",font=('Arial',"20"))
    label.pack()
    button=Button(sc,text="ok",command=lambda:sc.destroy())
    button.pack()

def plot_graph():
    global chart
    cursor.execute("SELECT abs(SUM(money))FROM smartrecord.record WHERE DATE_FORMAT(date, '%Y-%m') = DATE_FORMAT(CURRENT_DATE(), '%Y-%m') AND category IN ('Academic Expenses', 'Career Development', 'Emergency Fund', 'Health and Well-being', 'Living Expenses','transport')and money<0 GROUP BY DATE_FORMAT(date, '%Y-%m');")
    Important=cursor.fetchall()
    limportant="important"
    if(Important==()):
        Important=((0,),)
        limportant=''
    cursor.execute("SELECT abs(SUM(money))FROM smartrecord.record wHERE DATE_FORMAT(date, '%Y-%m') = DATE_FORMAT(CURRENT_DATE(), '%Y-%m') AND Category IN ('Career Development','Leisure and Entertainment','Pocket Money','Snacks','Socializing','Technology and Gadgets','Leisure and Entertainment''Pocket Money','Snacks','Socializing','Technology and Gadgets')and money<0;")
    personal=cursor.fetchall()
    lpersonal="personal"
    if(personal==((None,),)):
        personal=((0,),)
        lpersonal=''
    cursor.execute("SELECT abs(SUM(money))FROM smartrecord.record wHERE DATE_FORMAT(date, '%Y-%m') = DATE_FORMAT(CURRENT_DATE(), '%Y-%m');")
    saving=cursor.fetchall()
    lsaving="saving"
    if(saving==((None,),)):
        saving=((0,),)
        lsaving=""
    spending=[Important[0][0],personal[0][0],saving[0][0]]
    total=100/sum(spending)
    months=[limportant+" "+str(int(Important[0][0]*total))+"%",lpersonal+" "+str(int(personal[0][0]*total))+"%",lsaving+" "+str(int(saving[0][0]*total))+"%"]
    if(sum(spending)==0):
        spending=[1]
        months=["no record"]
    # Create a Matplotlib figure
    fig = Figure(figsize=(9, 4.5), dpi=120,facecolor='none')
    ax = fig.add_subplot(121)
    ax.pie(spending,labels =months)
    ax.set_title("Monthly Spending", fontsize=16)
    ax = fig.add_subplot(122)
    # data for the bar graph
    cursor.execute("SELECT DATE_FORMAT(date, '%Y-%m'), SUM(abs(money)) AS total_money FROM smartrecord.record where money<0 and category not like 'other' GROUP BY DATE_FORMAT(date, '%Y-%m')ORDER BY DATE_FORMAT(date, '%Y-%m') DESC;")
    list=cursor.fetchmany(4)
    months = []
    spending = []
    for data in list:
        data1,data2=str(data[0]),int(data[1])
        months.append(data1),spending.append(data2)
    ax.bar(months,spending,width=0.4,color="blue")
    ax.set_title("Monthly Spending", fontsize=16)
    ax.tick_params(axis='x', rotation=0)
    # Embed the plot in Tkinter
    canvas = FigureCanvasTkAgg(fig, master=mainscreen)
    canvas.draw()
    chart=canvas.get_tk_widget()
    chart.place(x=xs//6*2,y=ys//7*2-30)
    canvas.get_tk_widget().configure(bg="#C3FBFD")
def details():
    # Destroy existing widgets
    hlabel.destroy(),addButton.destroy(),spendButton.destroy(),loanButton.destroy(),detailsButton.destroy(),Gpbalance.destroy(),cashbalance.destroy(),chart.destroy()
    global backdelete
    backbutton = tk.Button(mainscreen, text="<-", font=("Arial", 15, "bold"), bg="lightblue", fg="white", command=tohome)
    backbutton.pack(side=tk.TOP, anchor="w", padx=10, pady=10)
    frame = tk.Frame(mainscreen, borderwidth=2, relief="groove",bg="black")
    frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    style = ttk.Style(frame)
    style.theme_use("clam")
    style.configure("Treeview", rowheight=25, font=("Helvetica",10))
    style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"), background="lightblue", foreground="black")

    table = ttk.Treeview(frame, columns=("From or For", "date", "medium", "money", "Category"), show="headings", height=15)
    table.heading("From or For", text="From or for")
    table.heading("date", text="Date")
    table.heading("medium", text="Medium")
    table.heading("money", text="Money")
    table.heading("Category", text="Category")

    table.column("From or For", width=150, anchor=tk.CENTER)
    table.column("date", width=120, anchor=tk.CENTER)
    table.column("medium", width=100, anchor=tk.CENTER)
    table.column("money", width=100, anchor=tk.CENTER)
    table.column("Category", width=120, anchor=tk.CENTER)

    scrollbar=Scrollbar(frame,orient="vertical",command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right",fill="y")

    style.map("Treeview", background=[("selected", "blue")])
    table.tag_configure("online", background="#A3F3BA")
    table.tag_configure("offline", background="#FFFDB6")
    table.tag_configure("other",background="lightblue")

    try:
        cursor.execute("SELECT * FROM smartrecord.record")  # Replace with your table name
        data = cursor.fetchall()
        for index, row in enumerate(data):
            tag = "online" if "online"in row else "offline"
            if('other'in row):
                tag="other"
            table.insert("", "end", values=row, tags=(tag,))
    except Exception as e:
        print(f"Error fetching data: {e}")
    
    table.pack(fill=tk.BOTH, expand=True)
    
    backdelete = [frame, table, backbutton]

def loan():
    global backdelete
    global head,reasond,com,task
    head="Record the money"
    reasond="To Whom:"
    com="other"
    task="loan"
    all()
def add():
    global head,reasond,com,task
    head="Save the Money"
    reasond="From Whom:"
    com="Pocket Money"
    task="add"
    all()
def spend():
     global head,reasond,com,task
     head="Save your Spendings"
     reasond="For What:"
     com="Snacks"
     task="minus"
     all()
def updating_record():
    amount=aentry.get()
    aentry.delete(0,END)
    whom=rentry.get()
    rentry.delete(0,END)
    category=combobox.get()
    combobox.set(com)
    Medium=medium.get()
    date=str(date_entry.get_date())
    print(str(date))

    cursor.execute('use smartrecord;')
    if(len(str(amount))!=0 and len(whom)!=0):
        try:
            if(task=="loan"):
                cursor.execute("INSERT INTO loan(reason,money,medium,date,Category)VALUES('"+whom+"',"+amount+",'"+Medium+"','"+date+"','other');")
            elif(task=="add"):
                cursor.execute("INSERT INTO record(reason,money,medium,date,Category)VALUES('"+whom+"',"+amount+",'"+Medium+"','"+date+"','"+category+"');")
            else:
                cursor.execute("INSERT INTO record(reason,money,medium,date,Category)VALUES('"+whom+"',-"+amount+",'"+Medium+"','"+date+"','"+category+"');")
            connection.commit()
            sulabel=Label(mainscreen,text="successfully saved",fg="green",bg="#C3FBFD",font=("Arial","30"))
            sulabel.place(x=xs//6*3+100,y=ys//7*5+50)
            mainscreen.after(3000,lambda:sulabel.destroy())
        except Exception:
            fill()
    else:
        fill()
def all():
    hlabel.destroy(),addButton.destroy(),spendButton.destroy()
    loanButton.destroy(),detailsButton.destroy(),Gpbalance.destroy()
    cashbalance.destroy(),chart.destroy()
    global aentry,rentry,medium,combobox,backdelete,date_entry
    #backbutton
    backbutton=Button(mainscreen,text="<-",font=("Arial",'15','bold'),bg="lightblue",fg="white",command=tohome)
    backbutton.place(x=100,y=50)
    addlabel=Label(mainscreen,text=head,bg='#FFC300',fg='#0C119D',font=("Arial","40",'bold'))
    addlabel.place(x=xs//2-250,y=30)
    #entry for the amount
    amlabel=Label(text="Enter the Amount:",font=("Arial",'30','bold'))
    amlabel.place(x=xs//8*2,y=ys//7*2)
    amount=0
    aentry=Entry(mainscreen,textvariable=amount,font=("Arial",'30','bold'))
    aentry.place(x=xs//6*3,y=ys//7*2)
    #enrty for the reason
    reason=StringVar()
    rlabel=Label(text=reasond,font=("Arial",'30','bold'))
    rlabel.place(x=xs//8*2+90,y=ys//7*3)
    rentry=Entry(mainscreen,textvariable=reason,font=("Arial",'30','bold'))
    rentry.place(x=xs//6*3,y=ys//7*3)
    #selection for medium of tran
    medium=StringVar()
    mlabel=Label(text="select the mode:",font=("Arial",'30','bold'))
    mlabel.place(x=xs//5+50,y=ys//7*5)
    mentry1=Radiobutton(mainscreen,text='online',variable=medium,value="online",font=("Arial","30",'bold'))
    mentry1.place(x=xs//6*3,y=ys//7*5)
    mentry2=Radiobutton(mainscreen,text="offline",variable=medium,value='offline',font=("Arial","30",'bold'))
    mentry2.place(x=xs//6*3+180,y=ys//7*5)
    #entrying the option 
    cursor.execute("SELECT options from smartrecord.option;")
    tuple=cursor.fetchall()
    options=[i[0] for i in tuple]
    dlabel=Label(text="select the mode:",font=("Arial",'30','bold'))
    dlabel.place(x=xs//5+50,y=ys//7*4)
    date_entry = DateEntry(mainscreen, width=19, background='darkblue',font=("Arial", 20),
                       foreground='white', borderwidth=2,
                       date_pattern='y-mm-dd')  # Format: YYYY-MM-DD
    date_entry.place(x=xs//6*3,y=ys//7*4)
    # Create a Combobox
    comlabel=Label(text="select the Category:",font=("Arial",'30','bold'))
    comlabel.place(x=xs//5+50,y=ys//7*6)
    if(task=='loan'):
        options=['']
    combobox = ttk.Combobox(mainscreen, values=options,font=("Arial",'25','bold'))
    combobox.set(com)
    combobox.place(x=xs//6*3,y=ys//7*6)
    #button for done
    button=Button(text='done',background="#9CF0D9",fg="#0900FF",font=("Arial","20",'bold'),width="10",height="1",command=updating_record)
    button.place(x=xs//2+500,y=ys//7*6)
    backdelete=[backbutton,addlabel,amlabel,aentry,rlabel,rentry,mlabel,mentry1,mentry2,combobox,comlabel,button,date_entry,dlabel]
def homepage():   #this the page where all the options available to the 
    button.destroy()
    global hlabel,addButton,spendButton,loanButton,detailsButton,Gpbalance,cashbalance
    hlabel=Label(mainscreen,text="Record your Spending",bg='#FFC300',fg='#0C119D',font=("Arial","40",'bold'))
    hlabel.place(x=xs//2-250,y=30)
    addButton=Button(mainscreen,text="AddMoney",bg='#6FFE97',fg='#2B5837',font=("Arial","20",'bold'),width="15",height="1",command=add)
    addButton.place(x=xs//10,y=ys//7*2)
    spendButton=Button(mainscreen,text="Spended",bg='#6FFE97',fg='#2B5837',font=("Arial","20",'bold'),width="15",height="1",command=spend)
    spendButton.place(x=xs//10,y=ys//7*3)
    loanButton=Button(mainscreen,text="Loan",bg='#6FFE97',fg='#2B5837',font=("Arial","20",'bold'),width="15",height="1",command=loan)
    loanButton.place(x=xs//10,y=ys//7*4)
    detailsButton=Button(mainscreen,text="Details",bg='#6FFE97',fg='#2B5837',font=("Arial","20",'bold'),width="15",height="1",command=details)
    detailsButton.place(x=xs//10,y=ys//7*5)
    cursor.execute("SELECT sum(money)from record where medium like 'online';")
    gpresult=cursor.fetchone()[0]
    cursor.execute("SELECT sum(money)from record where medium like 'offline';")
    cashresult=cursor.fetchone()[0]
    Gpbalance=Label(mainscreen,text="GPBalance:"+str(gpresult),font=("Arial","40",'bold'),width="15",height="1")
    Gpbalance.place(x=xs//10,y=ys//9*8)
    cashbalance=Label(mainscreen,text="CashBalance:"+str(cashresult),font=("Arial","40",'bold'),width="15",height="1")
    cashbalance.place(x=xs//2,y=ys//9*8)
    plot_graph()
button=Button(text='Start',background="#9CF0D9",fg="#0900FF",font=("Arial","40",'bold'),width="10",height="1",command=homepage)
button.place(x=xs//2-200,y=ys//2-20)

mainscreen.mainloop()