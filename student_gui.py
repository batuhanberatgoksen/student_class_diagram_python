"""A simple Tkinter GUI for the existing Student class."""
import tkinter as tk
from tkinter import ttk

from student import Student


def add_course(student: Student, course_code: str) -> tuple[bool, str]:
    """Validate a course code, then use the Student class to register it."""
    code = course_code.strip().upper()
    if not code:
        return False, "Enter a course code."

    before = student.get_course_count()
    student.register_course(code)
    if student.get_course_count() == before:
        return False, "This course is already registered."

    return True, f"{code} registered successfully."


class StudentGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.student = Student("1001", "Deniz Kaya", "Computer Information Systems")

        root.title("Student Registration")
        root.geometry("570x510")
        root.minsize(500, 485)
        root.configure(background="#eef2f7")

        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure("Card.TFrame", background="white")
        style.configure("Card.TLabel", background="white", foreground="#253347",
                        font=("Arial", 10))
        style.configure("Heading.TLabel", background="white", foreground="#152b45",
                        font=("Arial", 15, "bold"))
        style.configure("Count.TLabel", background="white", foreground="#165a91",
                        font=("Arial", 11, "bold"))
        style.configure("Accent.TButton", font=("Arial", 10, "bold"), padding=7,
                        foreground="white", background="#2369a1")
        style.map("Accent.TButton", background=[("active", "#18527f")])

        header = tk.Frame(root, bg="#152b45", padx=22, pady=14)
        header.pack(fill="x")
        tk.Label(header, text="STUDENT REGISTRATION", bg="#152b45",
                 fg="white", font=("Arial", 17, "bold")).pack(anchor="w")
        tk.Label(header, text="AII003  |  Software Engineering", bg="#152b45",
                 fg="#cbd8e6", font=("Arial", 10)).pack(anchor="w")

        card = ttk.Frame(root, style="Card.TFrame", padding=18)
        card.pack(fill="both", expand=True, padx=17, pady=16)

        ttk.Label(card, text="Student profile", style="Heading.TLabel").pack(anchor="w")
        self.profile = ttk.Label(card, text=self.student.get_profile(),
                                 style="Card.TLabel", wraplength=480)
        self.profile.pack(anchor="w", fill="x", pady=(6, 12))

        ttk.Separator(card).pack(fill="x", pady=(0, 12))
        ttk.Label(card, text="Register a course", style="Heading.TLabel").pack(anchor="w")
        ttk.Label(card, text="Course code", style="Card.TLabel").pack(anchor="w", pady=(7, 3))

        form = ttk.Frame(card, style="Card.TFrame")
        form.pack(fill="x")
        self.course_entry = ttk.Entry(form, font=("Arial", 11))
        self.course_entry.pack(side="left", fill="x", expand=True, ipady=5)
        self.course_entry.bind("<Return>", self.register)
        ttk.Button(form, text="Register", command=self.register,
                   style="Accent.TButton").pack(side="left", padx=(9, 0))

        self.status = tk.Label(card, text="Enter a code, for example AII003.",
                               bg="white", fg="#526376", font=("Arial", 10), anchor="w")
        self.status.pack(fill="x", pady=(9, 8))
        ttk.Label(card, text="Registered courses", style="Card.TLabel").pack(anchor="w")

        list_frame = ttk.Frame(card, style="Card.TFrame")
        list_frame.pack(fill="both", expand=True, pady=(4, 8))
        self.course_list = tk.Listbox(list_frame, height=5, font=("Arial", 11),
                                      bg="#f5f8fc", fg="#253347", borderwidth=0,
                                      highlightthickness=1, highlightbackground="#dce4ee",
                                      selectbackground="#2369a1")
        scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.course_list.yview)
        self.course_list.configure(yscrollcommand=scroll.set)
        self.course_list.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.count = ttk.Label(card, style="Count.TLabel")
        self.count.pack(anchor="w")
        self.update_count()
        self.course_entry.focus_set()

    def update_count(self) -> None:
        self.count.configure(text=f"Total registered courses: {self.student.get_course_count()}")

    def register(self, event=None) -> None:
        code = self.course_entry.get().strip().upper()
        added, message = add_course(self.student, code)
        if added:
            self.course_list.insert(tk.END, code)
            self.course_entry.delete(0, tk.END)
        self.status.configure(text=message, fg="#207543" if added else "#b14238")
        self.update_count()
        self.course_entry.focus_set()


def main() -> None:
    root = tk.Tk()
    StudentGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
