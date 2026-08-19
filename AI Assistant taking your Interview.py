# AI Voice Interview Assistant

import tkinter as tk
from tkinter import *
from tkinter import messagebox, scrolledtext
import speech_recognition as sr
import pyttsx3
from reportlab.pdfgen import canvas



# Text To Speech Engine

engine = pyttsx3.init()
engine.setProperty("rate", 160)
voices = engine.getProperty("voices")

if len(voices) > 0:
    engine.setProperty("voice", voices[0].id)


def speak(text):
    engine.say(text)
    engine.runAndWait()

# Login Function

def login():
    username = en_user.get().strip()
    password = en_pass.get().strip()

    if username == "admin" and password == "1234":
        fr_login.place_forget()
        fr_dashboard.place(x=0, y=0,width=900, height=650)

        messagebox.showinfo("Success","Login Successful")

    else:
        messagebox.showerror("Error","Invalid Username or Password" )


# Show Password

def show_password():
    if en_pass.cget("show") == "*":
        en_pass.config(show="")

    else:
        en_pass.config(show="*")



# Main Window

t = tk.Tk()
t.title("AI Voice Interview Assistant")
t.geometry("900x650")
t.resizable(False, False)
t.config(bg="lightblue")


# Login Frame

fr_login = Frame(t,bg="lightblue", width=900, height=650)
fr_login.place(x=0, y=0)

# Login Title

lb_title = Label(fr_login,text="AI Voice Interview Assistant",font=("Arial", 24, "bold"),bg="white", fg="darkblue")
lb_title.place(x=220, y=50)


# Username

lb_user = Label(fr_login,text="Username",font=("Arial", 14),bg="lightblue")
lb_user.place(x=300, y=180)


en_user = Entry(fr_login,font=("Arial", 14),width=25)
en_user.place(x=300, y=220)


# Password

lb_pass = Label(fr_login,text="Password",font=("Arial", 14),bg="lightblue")
lb_pass.place(x=300, y=280)


en_pass = Entry(fr_login,font=("Arial", 14),width=25,show="*")
en_pass.place(x=300, y=320)



# Show Password Checkbox

cb_show = Checkbutton(fr_login,text="Show Password",font=("Arial", 10),bg="lightblue",command=show_password)
cb_show.place(x=300, y=360)


# Login Button

bt_login = Button(fr_login,text="Login",font=("Arial", 14, "bold"),bg="lightblue",fg="white",width=15,command=login)
bt_login.place(x=350, y=420)

# Login Hint
lb_hint = Label(fr_login,text="Username : admin  Password : 1234",font=("Arial", 10),bg="lightblue",fg="gray")
lb_hint.place(x=310, y=500)


# Dashboard Frame

fr_dashboard = Frame(t,bg="White",width=900,height=650)


# Dashboard Title

lb_dash = Label(fr_dashboard,text="Interview Dashboard", font=("Arial", 22, "bold"),bg="darkblue",fg="white")
lb_dash.place(x=290, y=20)


# Candidate Name

lb_name = Label(fr_dashboard,text="Candidate Name",font=("Arial", 14),bg="White")
lb_name.place(x=80, y=90)


en_name = Entry(fr_dashboard,font=("Arial", 14),width=30)
en_name.place(x=80, y=130)



# Job Role

lb_role = Label(fr_dashboard, text="Job Role",font=("Arial", 14),bg="White")
lb_role.place(x=500, y=90)


en_role = Entry(fr_dashboard,font=("Arial", 14), width=25)
en_role.place(x=500, y=130)


# Status Label

status_lb = Label(fr_dashboard,text="Ready",font=("Arial", 12, "bold"), bg="White",fg="blue")
status_lb.place(x=400, y=180)

# Conversation Box

txt_conversation = scrolledtext.ScrolledText(fr_dashboard,width=90,height=12, font=("Arial", 11))
txt_conversation.place(x=50, y=200)



# Question Label

lb_question = Label(fr_dashboard,text="Press Start Interview", font=("Arial", 12, "bold"),bg="White",fg="purple",wraplength=750,justify="left")
lb_question.place(x=50, y=470)


# Answer Entry

en_answer = Entry(fr_dashboard,font=("Arial", 12), width=55)
en_answer.place(x=50, y=510)



# Start Interview Button

bt_start = Button(fr_dashboard,text="Start Interview",font=("Arial", 12, "bold"),bg="orange",fg="white",width=15)
bt_start.place(x=50, y=560)


# Exit Button

bt_exit = Button(fr_dashboard,text="Exit",font=("Arial", 12, "bold"),bg="red",fg="white", width=12,height=1,command=t.destroy)
bt_exit.place(x=220, y=560)


# Speak Answer Button

bt_voice = Button(fr_dashboard, text="Speak Answer",font=("Arial", 11, "bold"),bg="skyblue", fg="black", width=15)
bt_voice.place(x=550, y=510)


# Submit Text Button

bt_submit = Button(fr_dashboard,text="Submit Text",font=("Arial", 11, "bold"),bg="lightgreen",fg="black",width=15)
bt_submit.place(x=550, y=560)


# Next Question Button

bt_next = Button(fr_dashboard, text="Next Question",font=("Arial", 11, "bold"), bg="orange", fg="white",width=15)
bt_next.place(x=730, y=560)


# Interview Variables
questions = [
    "Tell me about yourself.",
    "What are your strengths?",
    "What are your weaknesses?",
    "Why should we hire you?",
    "Where do you see yourself in five years?",
    "Why do you want this job?",
    "Describe a challenge you faced and how you handled it.",
    "How do you handle pressure?",
    "What motivates you?",
    "Do you have any questions for us?"
]

question_no = 0
answers = []
current_answered = False

# Speech Recognition Function
def listen():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            status_lb.config(text="Listening...")
            t.update()

            r.adjust_for_ambient_noise(source, duration=1)

            audio = r.listen(
                source,
                timeout=10,
                phrase_time_limit=15
            )

        status_lb.config(text="Recognizing...")
        t.update()

        text = r.recognize_google(audio)

        status_lb.config(text="Recognized")
        return text

    except sr.WaitTimeoutError:
        status_lb.config(text="No Speech Detected")
        messagebox.showwarning(
            "Voice Error",
            "You did not speak within 10 seconds."
        )
        return "No Answer"

    except sr.UnknownValueError:
        status_lb.config(text="Could not Understand")
        messagebox.showwarning(
            "Voice Error",
            "Could not understand your voice. Please speak clearly."
        )
        return "No Answer"

    except sr.RequestError:
        status_lb.config(text="Internet Error")
        messagebox.showerror(
            "Internet Error",
            "Please check your internet connection."
        )
        return "No Answer"

    except OSError:
        status_lb.config(text="Microphone Error")
        messagebox.showerror(
            "Microphone Error",
            "Microphone not found. Please connect a microphone."
        )
        return "No Answer"

    except Exception as e:
        status_lb.config(text="Error")
        messagebox.showerror(
            "Error",
            f"Voice Error:\n{e}"
        )
        return "No Answer"


# Display Current Question
def show_question():

    global question_no

    if question_no < len(questions):
        lb_question.config(text=f"Q{question_no+1}. {questions[question_no]}")

    else:
        lb_question.config(text="Interview Completed")

# Start Interview
def start_interview():
    global question_no, answers, current_answered

    if en_name.get().strip() == "" or en_role.get().strip() == "":
        messagebox.showwarning("Warning","Please enter Candidate Name and Job Role." )

        return

    question_no = 0
    answers = []
    current_answered = False


    txt_conversation.delete("1.0", END)
    en_answer.delete(0, END)
    show_question()
    speak("Welcome to the interview.")
    speak(questions[question_no])

bt_start.config(command=start_interview)

# Voice Answer
def voice_answer():

    global question_no, current_answered
    if current_answered:
        messagebox.showwarning(
            "Warning",
            "Answer already submitted for this question."
        )
        
        return
    
    answer = listen()

    if answer != "No Answer":
        answers.append(answer)
        current_answered = True

        txt_conversation.insert(END, f"Q{question_no+1}: {questions[question_no]}\n" )
        txt_conversation.insert(END, f"Answer: {answer}\n\n" )
        txt_conversation.see(END)

bt_voice.config(command=voice_answer)

# Text Answer
def submit_text():

    global question_no, current_answered
    if current_answered:
        messagebox.showwarning(
            "Warning",
            "Answer already submitted for this question."
        )
        return
    answer = en_answer.get().strip()
    if answer == "":

        messagebox.showwarning("Warning", "Please enter your answer." )
        
        return

    answers.append(answer)
    current_answered = True
    
    txt_conversation.insert(END,f"Q{question_no+1}: {questions[question_no]}\n" )
    txt_conversation.insert( END,f"Answer: {answer}\n\n")
    txt_conversation.see(END)
    en_answer.delete(0, END)

bt_submit.config(command=submit_text)

# Next Question
def next_question():

    global question_no, current_answered

    if len(answers) <= question_no:
        messagebox.showwarning("Warning","Please answer this question first.")

        return

    question_no += 1
    current_answered = False

    if question_no < len(questions):
        show_question()
        speak(questions[question_no])

    else:

        messagebox.showinfo("Interview","Interview Completed Successfully!")
        show_result()
bt_next.config(command=next_question)

# Generate PDF
def generate_pdf(score, suggestion):
    filename = en_name.get().strip()

    if filename == "":
        filename = "Interview_Report"

    pdf = canvas.Canvas(filename + ".pdf")
    pdf.drawString(50, 800, "Interview Report")
    pdf.drawString(50,770,"Candidate : " + en_name.get())
    pdf.drawString(50, 740,"Role : " + en_role.get() )
    pdf.drawString(50, 710, f"Score : {score}/100")
    pdf.drawString(50, 680,"Suggestion : " + suggestion )
    y = 630

    for i in range(len(answers)):
        pdf.drawString(50,y,f"Q{i+1}: {questions[i]}")
        y -= 20
        pdf.drawString(70,y,"Ans: " + answers[i][:80])
        y -= 40
        if y <= 80:
            pdf.showPage()
            pdf.setFont("Helvetica", 12)
            y = 800
    pdf.save()
    messagebox.showinfo("PDF", filename + ".pdf Saved Successfully")

# Result Window
def show_result():
    score = len(answers) * 10
    if score >= 80:
        suggestion = "Excellent"

    elif score >= 60:
        suggestion = "Good"

    elif score >= 40:
        suggestion = "Average"

    else:
        suggestion = "Needs Improvement"

    result_window = Toplevel(t)
    result_window.title("Interview Result")
    result_window.geometry("500x400")

    Label(result_window,text="Interview Result",font=("Arial", 20, "bold")).pack(pady=20)
    
    Label(result_window,text=f"Candidate : {en_name.get()}",font=("Arial", 12)).pack()

    Label( result_window,text=f"Role : {en_role.get()}",font=("Arial", 12)).pack()

    Label(result_window,text=f"Score : {score}/100",font=("Arial", 14, "bold")).pack(pady=10)

    Label(result_window,text="Suggestion : " + suggestion,font=("Arial", 12)).pack()

    Button(result_window,text="Download PDF",bg="green",fg="white",
        command=lambda: generate_pdf( score, suggestion)).pack(pady=20)

    Button(result_window,text="Close", bg="red", fg="white", command=result_window.destroy).pack()

t.mainloop()

