import os
import pandas as pd
import numpy as np
from tkinter import *
from tkinter import filedialog
import tkinter.font as font
from functools import partial
from sklearn import datasets, linear_model

# Try to import pyresparser; skip if cryptography binding fails
try:
    from pyresparser import ResumeParser
    PYRESPARSER_AVAILABLE = True
except ImportError as e:
    PYRESPARSER_AVAILABLE = False
    print(f"Warning: pyresparser unavailable ({e}). Resume parsing will be skipped.") 

class train_model:
    
    def train(self):
        data =pd.read_csv('training_dataset.csv')
        array = data.values

        for i in range(len(array)):
            if array[i][0]=="Male":
                array[i][0]=1
            else:
                array[i][0]=0


        df=pd.DataFrame(array)

        maindf =df[[0,1,2,3,4,5,6]]
        mainarray=maindf.values

        temp=df[7]
        train_y =temp.values
        
        self.mul_lr = linear_model.LogisticRegression(multi_class='multinomial', solver='newton-cg',max_iter =1000)
        self.mul_lr.fit(mainarray, train_y)
        
    def test(self, test_data):
        try:
            test_predict=list()
            for i in test_data:
                test_predict.append(int(i))
            y_pred = self.mul_lr.predict([test_predict])
            return y_pred
        except:
            print("All Factors For Finding Personality Not Entered!")


def check_type(data):
    if type(data)==str or type(data)==str:
        return str(data).title()
    if type(data)==list or type(data)==tuple:
        str_list=""
        for i,item in enumerate(data):
            str_list+=item+", "
        return str_list
    else:   return str(data)

def prediction_result(top, aplcnt_name, cv_path, personality_values):
    "after applying a job"
    top.withdraw()
    applicant_data={"Candidate Name":aplcnt_name.get(),  "CV Location":cv_path}
    
    age = personality_values[1]
    
    print("\n############# Candidate Entered Data #############\n")
    print(applicant_data, personality_values)
    
    personality = model.test(personality_values)
    print("\n############# Predicted Personality #############\n")
    print(personality)
    
    # Parse resume if pyresparser is available
    if PYRESPARSER_AVAILABLE:
        data = ResumeParser(cv_path).get_extracted_data()
        try:
            del data['name']
            if len(data['mobile_number'])<10:
                del data['mobile_number']
        except:
            pass
    else:
        data = {}
        print("Resume parsing skipped (pyresparser unavailable).")
    
    print("\n############# Resume Parsed Data #############\n")

    for key in data.keys():
        if data[key] is not None:
            print('{} : {}'.format(key,data[key]))
    
    result = Tk()
    result.overrideredirect(False)
    result.geometry("{0}x{1}+0+0".format(result.winfo_screenwidth(), result.winfo_screenheight()))
    result.configure(background='#f0f2f5')
    result.title("Personality Prediction Results")
    
    # Create scrollable frame
    main_canvas = Canvas(result, bg='#f0f2f5', highlightthickness=0)
    scrollbar = Scrollbar(result, orient="vertical", command=main_canvas.yview)
    scrollable_frame = Frame(main_canvas, bg='#f0f2f5')
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
    )
    
    canvas_window = main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    main_canvas.configure(yscrollcommand=scrollbar.set)
    
    # Make frame expand to canvas width
    def on_canvas_configure(event):
        main_canvas.itemconfig(canvas_window, width=event.width)
    
    main_canvas.bind("<Configure>", on_canvas_configure)
    main_canvas.configure(yscrollcommand=scrollbar.set)
    
    # Enable mouse wheel scrolling
    def on_mousewheel(event):
        main_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    main_canvas.bind_all("<MouseWheel>", on_mousewheel)
    
    # Title Section
    title_frame = Frame(scrollable_frame, bg='#2c3e50', height=100)
    title_frame.pack(fill=X, padx=0, pady=0)
    
    titleFont = font.Font(family='Segoe UI', size=36, weight='bold')
    Label(title_frame, text="🎯 Personality Prediction Results", foreground='#3498db', bg='#2c3e50', font=titleFont, pady=20).pack()
    
    # Candidate Info Section
    info_frame = Frame(scrollable_frame, bg='#ffffff', relief=FLAT, bd=1)
    info_frame.pack(fill=X, padx=30, pady=20)
    
    headerFont = font.Font(family='Segoe UI', size=12, weight='bold')
    contentFont = font.Font(family='Segoe UI', size=10)
    
    Label(info_frame, text="📋 Candidate Information", foreground='#2c3e50', bg='#ffffff', font=headerFont).pack(anchor='w', padx=15, pady=(15, 10))
    Label(info_frame, text=f"👤 Name: {aplcnt_name.get()}", foreground='#34495e', bg='#ffffff', font=contentFont, anchor='w').pack(anchor='w', padx=30, pady=5)
    Label(info_frame, text=f"🎂 Age: {age}", foreground='#34495e', bg='#ffffff', font=contentFont, anchor='w').pack(anchor='w', padx=30, pady=5)
    
    # Resume Data Section
    resume_frame = Frame(scrollable_frame, bg='#ffffff', relief=FLAT, bd=1)
    resume_frame.pack(fill=X, padx=30, pady=20)
    
    Label(resume_frame, text="📄 Resume Information", foreground='#2c3e50', bg='#ffffff', font=headerFont).pack(anchor='w', padx=15, pady=(15, 10))
    
    for key in data.keys():
        if data[key] is not None:
            display_key = key.replace('_', ' ').title()
            Label(resume_frame, text=f"  • {display_key}: {check_type(data[key])}", foreground='#34495e', bg='#ffffff', font=contentFont, anchor='w', wraplength=600, justify=LEFT).pack(anchor='w', padx=30, pady=3)
    
    # Personality Prediction Section
    personality_frame = Frame(scrollable_frame, bg='#ecf0f1', relief=FLAT, bd=1)
    personality_frame.pack(fill=X, padx=30, pady=20)
    
    Label(personality_frame, text="🧠 Predicted Personality Type", foreground='#2c3e50', bg='#ecf0f1', font=headerFont).pack(anchor='w', padx=15, pady=(15, 10))
    
    personality_label_font = font.Font(family='Segoe UI', size=16, weight='bold')
    personality_text = str(personality).replace('[', '').replace(']', '').replace("'", '').title()
    Label(personality_frame, text=personality_text, foreground='#e74c3c', bg='#ecf0f1', font=personality_label_font).pack(anchor='center', pady=15)
    
    # Personality Traits Explanation
    explanation_frame = Frame(scrollable_frame, bg='#ffffff', relief=FLAT, bd=1)
    explanation_frame.pack(fill=BOTH, expand=True, padx=30, pady=20)
    
    Label(explanation_frame, text="📚 Understanding the Big Five Traits", foreground='#2c3e50', bg='#ffffff', font=headerFont).pack(anchor='w', padx=15, pady=(15, 15))
    
    traits_info = [
        ("🌟 Openness", "People who like to learn new things and enjoy new experiences usually score high in openness. Traits include being insightful, imaginative, and having wide variety of interests."),
        ("✓ Conscientiousness", "People with high conscientiousness are reliable and prompt. Traits include being organised, methodic, and thorough."),
        ("🎤 Extraversion", "Traits include being energetic, talkative, and assertive. Extraverts get their energy from others, while introverts are self-driven."),
        ("🤝 Agreeableness", "These individuals are warm, friendly, compassionate and cooperative. Traits include being kind, affectionate, and sympathetic."),
        ("😟 Neuroticism", "Relates to degree of negative emotions. People who score high often experience emotional instability. Characteristics include being moody and tense.")
    ]
    
    for trait_name, trait_desc in traits_info:
        trait_label = Label(explanation_frame, text=trait_name, foreground='#3498db', bg='#ffffff', font=font.Font(family='Segoe UI', size=11, weight='bold'))
        trait_label.pack(anchor='w', padx=15, pady=(10, 3))
        
        desc_label = Label(explanation_frame, text=f"  {trait_desc}", foreground='#34495e', bg='#ffffff', font=contentFont, anchor='w', wraplength=700, justify=LEFT)
        desc_label.pack(anchor='w', padx=15, pady=(0, 10))
    
    # Button Frame
    button_frame = Frame(scrollable_frame, bg='#f0f2f5')
    button_frame.pack(fill=X, padx=30, pady=30)
    
    exitBtn = Button(button_frame, text="✓ Close", command=lambda: result.destroy(), bg='#3498db', foreground='white', font=font.Font(family='Segoe UI', size=11, weight='bold'), relief=FLAT, bd=0, padx=30, pady=10, cursor='hand2')
    exitBtn.pack(fill=X)
    
    # Add hover effect
    def on_enter(e):
        exitBtn['bg'] = '#2980b9'
    def on_leave(e):
        exitBtn['bg'] = '#3498db'
    exitBtn.bind("<Enter>", on_enter)
    exitBtn.bind("<Leave>", on_leave)
    
    main_canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    result.mainloop()
    

def perdict_person():
    """Predict Personality"""
    
    global loc
    loc = ""  # Initialize loc for resume file path
    
    # Closing The Previous Window
    root.withdraw()
    
    # Creating new window
    top = Toplevel()
    top.geometry('850x800')  # Increased height for better visibility
    top.configure(background='#f0f2f5')
    top.title("Personality Prediction Form")
    top.resizable(False, False)
    
    # Define color scheme
    primary_color = '#2c3e50'
    accent_color = '#3498db'
    text_color = '#2c3e50'
    light_bg = '#f0f2f5'
    entry_bg = '#ffffff'
    
    # Main frame with padding
    main_frame = Frame(top, bg=light_bg)
    main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)
    
    # Title
    titleFont = font.Font(family='Segoe UI', size=24, weight='bold')
    title_label = Label(main_frame, text="📋 Personality Prediction Form", foreground=accent_color, bg=light_bg, font=titleFont)
    title_label.pack(pady=(0, 20))
    
    # Subtitle
    subtitleFont = font.Font(family='Segoe UI', size=10)
    subtitle = Label(main_frame, text="Please fill in your details and personality traits", foreground='#7f8c8d', bg=light_bg, font=subtitleFont)
    subtitle.pack(pady=(0, 20))
    
    # Create form frame with border effect
    form_frame = Frame(main_frame, bg=entry_bg, relief=FLAT, bd=1)
    form_frame.pack(fill=BOTH, expand=False, padx=10, pady=10)
    
    labelFont = font.Font(family='Segoe UI', size=10, weight='bold')
    entryFont = font.Font(family='Segoe UI', size=10)
    
    # Row 1: Applicant Name
    Label(form_frame, text="👤 Applicant Name", foreground=text_color, bg=entry_bg, font=labelFont).grid(row=0, column=0, sticky='w', padx=15, pady=(15, 5))
    sName = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2)
    sName.grid(row=0, column=1, sticky='ew', padx=15, pady=(15, 5))
    
    # Row 2: Age
    Label(form_frame, text="🎂 Age", foreground=text_color, bg=entry_bg, font=labelFont).grid(row=1, column=0, sticky='w', padx=15, pady=5)
    age = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2)
    age.grid(row=1, column=1, sticky='ew', padx=15, pady=5)
    
    # Row 3: Gender
    Label(form_frame, text="⚧ Gender", foreground=text_color, bg=entry_bg, font=labelFont).grid(row=2, column=0, sticky='w', padx=15, pady=5)
    gender_frame = Frame(form_frame, bg=entry_bg)
    gender_frame.grid(row=2, column=1, sticky='w', padx=15, pady=5)
    gender = IntVar()
    R1 = Radiobutton(gender_frame, text="Male", variable=gender, value=1, bg=entry_bg, fg=text_color, font=entryFont, selectcolor='#ecf0f1')
    R1.pack(side=LEFT, padx=(0, 15))
    R2 = Radiobutton(gender_frame, text="Female", variable=gender, value=0, bg=entry_bg, fg=text_color, font=entryFont, selectcolor='#ecf0f1')
    R2.pack(side=LEFT)
    
    # Row 4: Upload Resume
    Label(form_frame, text="📄 Upload Resume", foreground=text_color, bg=entry_bg, font=labelFont).grid(row=3, column=0, sticky='w', padx=15, pady=5)
    cv = Button(form_frame, text="📁 Select File", command=lambda: OpenFile(cv), bg=accent_color, foreground='white', font=entryFont, relief=FLAT, bd=0, padx=10, pady=5, cursor='hand2')
    cv.grid(row=3, column=1, sticky='ew', padx=15, pady=5)
    
    # Separator
    separator = Frame(form_frame, height=2, bg='#ecf0f1')
    separator.grid(row=4, column=0, columnspan=2, sticky='ew', padx=15, pady=15)
    
    # Personality Traits Section
    traits_title = Label(form_frame, text="🧠 Personality Traits (Rate 1-10)", foreground=accent_color, bg=entry_bg, font=font.Font(family='Segoe UI', size=11, weight='bold'))
    traits_title.grid(row=5, column=0, columnspan=2, sticky='w', padx=15, pady=(10, 10))
    
    # Row 6: Openness
    Label(form_frame, text="🌟 Openness\n(Enjoy new experiences)", foreground=text_color, bg=entry_bg, font=entryFont, justify=LEFT).grid(row=6, column=0, sticky='w', padx=15, pady=8)
    openness = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2, width=15)
    openness.insert(0, '1-10')
    openness.grid(row=6, column=1, sticky='ew', padx=15, pady=8)
    
    # Row 7: Neuroticism
    Label(form_frame, text="😟 Neuroticism\n(Feel negativity)", foreground=text_color, bg=entry_bg, font=entryFont, justify=LEFT).grid(row=7, column=0, sticky='w', padx=15, pady=8)
    neuroticism = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2, width=15)
    neuroticism.insert(0, '1-10')
    neuroticism.grid(row=7, column=1, sticky='ew', padx=15, pady=8)
    
    # Row 8: Conscientiousness
    Label(form_frame, text="✓ Conscientiousness\n(Work thoroughly)", foreground=text_color, bg=entry_bg, font=entryFont, justify=LEFT).grid(row=8, column=0, sticky='w', padx=15, pady=8)
    conscientiousness = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2, width=15)
    conscientiousness.insert(0, '1-10')
    conscientiousness.grid(row=8, column=1, sticky='ew', padx=15, pady=8)
    
    # Row 9: Agreeableness
    Label(form_frame, text="🤝 Agreeableness\n(Work with peers)", foreground=text_color, bg=entry_bg, font=entryFont, justify=LEFT).grid(row=9, column=0, sticky='w', padx=15, pady=8)
    agreeableness = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2, width=15)
    agreeableness.insert(0, '1-10')
    agreeableness.grid(row=9, column=1, sticky='ew', padx=15, pady=8)
    
    # Row 10: Extraversion
    Label(form_frame, text="🎤 Extraversion\n(Social interaction)", foreground=text_color, bg=entry_bg, font=entryFont, justify=LEFT).grid(row=10, column=0, sticky='w', padx=15, pady=(8, 15))
    extraversion = Entry(form_frame, font=entryFont, bg='#ffffff', fg=text_color, relief=SOLID, bd=2, width=15)
    extraversion.insert(0, '1-10')
    extraversion.grid(row=10, column=1, sticky='ew', padx=15, pady=(8, 15))
    
    # Configure grid column weights
    form_frame.grid_columnconfigure(1, weight=1)
    
    # Row 11: Submit Button (inside form_frame)
    submit_button_frame = Frame(form_frame, bg=entry_bg)
    submit_button_frame.grid(row=11, column=0, columnspan=2, sticky='ew', padx=15, pady=(20, 15))
    
    submitBtn = Button(submit_button_frame, text="✓ Submit & Predict", command=lambda: prediction_result(top, sName, loc, (gender.get(), age.get(), openness.get(), neuroticism.get(), conscientiousness.get(), agreeableness.get(), extraversion.get())), bg=accent_color, foreground='white', font=font.Font(family='Segoe UI', size=12, weight='bold'), relief=RAISED, bd=2, padx=30, pady=10, cursor='hand2')
    submitBtn.pack(fill=X)
    
    # Add hover effect
    def on_enter(e):
        submitBtn['bg'] = '#2980b9'
    def on_leave(e):
        submitBtn['bg'] = accent_color
    submitBtn.bind("<Enter>", on_enter)
    submitBtn.bind("<Leave>", on_leave)
    
    top.mainloop()

def OpenFile(b4):
    global loc
    name = filedialog.askopenfilename(initialdir="C:/Users/Batman/Documents/Programming/tkinter/",
                            filetypes =(("Document","*.docx*"),("PDF","*.pdf*"),('All files', '*')),
                           title = "Choose a file."
                           )
    try:
        filename=os.path.basename(name)
        loc=name
    except:
        filename=name
        loc=name
    b4.config(text=filename)
    return



if __name__ == "__main__":
    model = train_model()
    model.train()

    root = Tk()
    root.geometry('900x600')
    root.configure(background='#f0f2f5')
    root.title("Personality Prediction System")
    root.resizable(False, False)
    
    # Get screen dimensions for centering
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - 900) // 2
    y = (screen_height - 600) // 2
    root.geometry(f'900x600+{x}+{y}')
    
    # Create header section
    header_frame = Frame(root, bg='#2c3e50', height=200)
    header_frame.pack(fill=X, padx=0, pady=0)
    header_frame.pack_propagate(False)
    
    # Add title with emoji
    titleFont = font.Font(family='Segoe UI', size=40, weight='bold')
    title_label = Label(header_frame, text="🧠 Personality Prediction", foreground='#3498db', bg='#2c3e50', font=titleFont, pady=20)
    title_label.pack()
    
    # Add subtitle
    subtitleFont = font.Font(family='Segoe UI', size=12)
    subtitle_label = Label(header_frame, text="Analyze personality traits through resume data using AI-powered predictions", foreground='#ecf0f1', bg='#2c3e50', font=subtitleFont, pady=10)
    subtitle_label.pack()
    
    # Create content section
    content_frame = Frame(root, bg='#f0f2f5')
    content_frame.pack(fill=BOTH, expand=True, padx=40, pady=40)
    
    # Info cards
    cards_frame = Frame(content_frame, bg='#f0f2f5')
    cards_frame.pack(fill=BOTH, expand=True, pady=20)
    
    # Card 1
    card1 = Frame(cards_frame, bg='#ffffff', relief=FLAT, bd=1, highlightthickness=1, highlightbackground='#ecf0f1')
    card1.pack(side=LEFT, fill=BOTH, expand=True, padx=10)
    
    cardFont = font.Font(family='Segoe UI', size=11)
    Label(card1, text="📋", foreground='#3498db', bg='#ffffff', font=font.Font(family='Segoe UI', size=28), pady=10).pack()
    Label(card1, text="Easy Form", foreground='#2c3e50', bg='#ffffff', font=font.Font(family='Segoe UI', size=12, weight='bold')).pack()
    Label(card1, text="Fill in your details and\npersonality traits", foreground='#7f8c8d', bg='#ffffff', font=cardFont, justify=CENTER, pady=10).pack()
    
    # Card 2
    card2 = Frame(cards_frame, bg='#ffffff', relief=FLAT, bd=1, highlightthickness=1, highlightbackground='#ecf0f1')
    card2.pack(side=LEFT, fill=BOTH, expand=True, padx=10)
    
    Label(card2, text="📄", foreground='#3498db', bg='#ffffff', font=font.Font(family='Segoe UI', size=28), pady=10).pack()
    Label(card2, text="Resume Parsing", foreground='#2c3e50', bg='#ffffff', font=font.Font(family='Segoe UI', size=12, weight='bold')).pack()
    Label(card2, text="Upload your resume for\nautomated data extraction", foreground='#7f8c8d', bg='#ffffff', font=cardFont, justify=CENTER, pady=10).pack()
    
    # Card 3
    card3 = Frame(cards_frame, bg='#ffffff', relief=FLAT, bd=1, highlightthickness=1, highlightbackground='#ecf0f1')
    card3.pack(side=LEFT, fill=BOTH, expand=True, padx=10)
    
    Label(card3, text="🎯", foreground='#3498db', bg='#ffffff', font=font.Font(family='Segoe UI', size=28), pady=10).pack()
    Label(card3, text="AI Prediction", foreground='#2c3e50', bg='#ffffff', font=font.Font(family='Segoe UI', size=12, weight='bold')).pack()
    Label(card3, text="Get personality type\npredictions instantly", foreground='#7f8c8d', bg='#ffffff', font=cardFont, justify=CENTER, pady=10).pack()
    
    # Create button frame
    button_frame = Frame(content_frame, bg='#f0f2f5')
    button_frame.pack(fill=X, pady=30)
    
    # Main action button
    homeBtnFont = font.Font(family='Segoe UI', size=14, weight='bold')
    action_btn = Button(button_frame, text="🚀 Start Prediction", bg='#3498db', foreground='white', font=homeBtnFont, relief=FLAT, bd=0, padx=40, pady=15, cursor='hand2', command=perdict_person)
    action_btn.pack()
    
    # Add hover effect to button
    def on_enter(e):
        action_btn['bg'] = '#2980b9'
    def on_leave(e):
        action_btn['bg'] = '#3498db'
    action_btn.bind("<Enter>", on_enter)
    action_btn.bind("<Leave>", on_leave)
    
    root.mainloop()