
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from resume_screening import screen_resume
from faq_bot import answer_faq
root = tk.Tk()
root.title("HR Support System - Resume Screening & FAQ")
root.geometry("700x600")
root.config(bg="#f2f2f2")

title_label = tk.Label(root, text="HR Support System",
                       font=("Arial", 22, "bold"), bg="#f2f2f2")
title_label.pack(pady=15)
# ---------------------- RESUME SCREENING -----------------------
screen_frame = tk.LabelFrame(root, text="Resume Screening",
                             font=("Arial", 14, "bold"), padx=10, pady=10, bg="#ffffff")
screen_frame.pack(padx=20, pady=10, fill="both")
resume_path = tk.StringVar()
job_path = tk.StringVar()
def browse_resume():
    path = filedialog.askopenfilename(title="Select Resume File",
                                      filetypes=[("Text files", "*.txt")])
    resume_path.set(path)
def browse_job():
    path = filedialog.askopenfilename(title="Select Job Description File",
                                      filetypes=[("Text files", "*.txt")])
    job_path.set(path)
# Resume File Selection
tk.Label(screen_frame, text="Select Resume File:", bg="#ffffff", font=("Arial", 12)).grid(row=0, column=0, sticky="w")
tk.Entry(screen_frame, textvariable=resume_path, width=50).grid(row=0, column=1)
tk.Button(screen_frame, text="Browse", command=browse_resume, bg="#4CAF50", fg="white").grid(row=0, column=2, padx=5)
# Job Description File
tk.Label(screen_frame, text="Select Job Description:", bg="#ffffff", font=("Arial", 12)).grid(row=1, column=0, sticky="w")
tk.Entry(screen_frame, textvariable=job_path, width=50).grid(row=1, column=1)
tk.Button(screen_frame, text="Browse", command=browse_job, bg="#4CAF50", fg="white").grid(row=1, column=2, padx=5)
# Result box
result_box = scrolledtext.ScrolledText(screen_frame, width=70, height=5, font=("Arial", 11))
result_box.grid(row=3, columnspan=3, pady=10)
def run_screening():
    if not resume_path.get() or not job_path.get():
        messagebox.showerror("Error", "Please select both files!")
        return
    result = screen_resume(resume_path.get(), job_path.get())
    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, f"Match Score: {result['score']}%\n")
    result_box.insert(tk.END, f"Decision: {result['decision']}\n")
tk.Button(screen_frame, text="Run Screening", command=run_screening,
          bg="#1E88E5", fg="white", font=("Arial", 12, "bold")).grid(row=2, columnspan=3, pady=10)
# ---------------------- FAQ CHATBOT -----------------------
faq_frame = tk.LabelFrame(root, text="HR FAQ Chatbot",
                          font=("Arial", 14, "bold"), padx=10, pady=10, bg="#ffffff")
faq_frame.pack(padx=20, pady=10, fill="both")
# Input
faq_input = tk.Entry(faq_frame, width=60, font=("Arial", 12))
faq_input.grid(row=0, column=0, pady=10, padx=5)
def answer_question():
    question = faq_input.get().strip()
    if question == "":
        messagebox.showerror("Error", "Please enter a question!")
        return
    response = answer_faq(question)
    faq_output.delete(1.0, tk.END)
    faq_output.insert(tk.END, response)
tk.Button(faq_frame, text="Ask", command=answer_question,
          bg="#673AB7", fg="white", font=("Arial", 12, "bold")).grid(row=0, column=1, padx=5)
faq_output = scrolledtext.ScrolledText(faq_frame, width=70, height=6, font=("Arial", 11))
faq_output.grid(row=1, columnspan=2, pady=10)
root.mainloop()
