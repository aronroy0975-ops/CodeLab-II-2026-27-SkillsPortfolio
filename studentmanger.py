from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Student Manager")
root.geometry("680x460")
root.resizable(0, 0)
root.config(bg="#234567")

codes = []
names = []
cw1 = []
cw2 = []
cw3 = []
exams = []


def is_valid_record(c_val, m1, m2, m3, ex):
    if c_val < 1000 or c_val > 9999:
        messagebox.showerror("Error", "Student code must be between 1000 and 9999!")
        return False
    if m1 < 0 or m1 > 20 or m2 < 0 or m2 > 20 or m3 < 0 or m3 > 20:
        messagebox.showerror("Error", "Each coursework mark must be between 0 and 20!")
        return False
    if ex < 0 or ex > 100:
        messagebox.showerror("Error", "Exam mark must be between 0 and 100!")
        return False
    return True


def load_students():
    global codes, names, cw1, cw2, cw3, exams
    codes = []
    names = []
    cw1 = []
    cw2 = []
    cw3 = []
    exams = []

    try:
        with open("studentMarks.txt", "r") as file_handler:
            lines = file_handler.readlines()
    except FileNotFoundError:
        return

    start_idx = 0
    if len(lines) > 0:
        first_line = lines[0].strip()
        if first_line.isdigit():
            start_idx = 1

    for i in range(start_idx, len(lines)):
        line = lines[i].rstrip()
        if line != "":
            parts = line.split(",")
            if len(parts) >= 6:
                try:
                    c_val = int(parts[0].strip())
                    n_val = parts[1].strip()
                    m1 = int(parts[2].strip())
                    m2 = int(parts[3].strip())
                    m3 = int(parts[4].strip())
                    ex = int(parts[5].strip())
                except ValueError:
                    continue

                codes.append(c_val)
                names.append(n_val)
                cw1.append(m1)
                cw2.append(m2)
                cw3.append(m3)
                exams.append(ex)


def save_students():
    with open("studentMarks.txt", "w") as file_handler:
        file_handler.write(f"{len(names)}\n")
        for i in range(len(names)):
            file_handler.write(
                f"{codes[i]},{names[i]},{cw1[i]},{cw2[i]},{cw3[i]},{exams[i]}\n"
            )


def get_student_info(i):
    total_cw = cw1[i] + cw2[i] + cw3[i]
    total_marks = total_cw + exams[i]
    percentage = (total_marks / 160) * 100

    if percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    info = (
        f"Name: {names[i]} | Code: {codes[i]} | "
        f"CW: {total_cw}/60 | Exam: {exams[i]}/100 | "
        f"Pct: {percentage:.2f}% | Grade: {grade}"
    )
    return info, total_marks, percentage


def show_text(msg):
    txt_out.delete("1.0", END)
    txt_out.insert(END, msg)


def find_student_index(query):
    for i in range(len(names)):
        if str(codes[i]) == query or names[i].lower() == query:
            return i
    for i in range(len(names)):
        if query in names[i].lower():
            return i
    return -1


def view_all():
    load_students()
    if len(names) == 0:
        show_text("No student records found.")
        return

    output = ""
    pct_sum = 0
    for i in range(len(names)):
        info, total_marks, pct = get_student_info(i)
        output = output + info + "\n\n"
        pct_sum = pct_sum + pct

    avg_pct = pct_sum / len(names)
    output = output + f"\nTotal Students: {len(names)}\n"
    output = output + f"Average Percentage: {avg_pct:.2f}%\n"
    show_text(output)


def view_one():
    load_students()
    query = e_search.get().strip().lower()
    if query == "":
        messagebox.showwarning("Warning", "Enter a student name or code!")
        return

    output = ""
    found = False
    for i in range(len(names)):
        if str(codes[i]) == query or query in names[i].lower():
            info, total_marks, pct = get_student_info(i)
            output = output + info + "\n\n"
            found = True

    if not found:
        show_text("No matching student found.")
    else:
        show_text(output)


def show_highest():
    load_students()
    if len(names) == 0:
        show_text("No student records found.")
        return

    best_i = 0
    best_info, best_total, best_pct = get_student_info(0)
    for i in range(len(names)):
        info, total_marks, pct = get_student_info(i)
        if total_marks > best_total:
            best_i = i
            best_total = total_marks

    info, total_marks, pct = get_student_info(best_i)
    show_text("HIGHEST TOTAL SCORE:\n\n" + info)


def show_lowest():
    load_students()
    if len(names) == 0:
        show_text("No student records found.")
        return

    worst_i = 0
    worst_info, worst_total, worst_pct = get_student_info(0)
    for i in range(len(names)):
        info, total_marks, pct = get_student_info(i)
        if total_marks < worst_total:
            worst_i = i
            worst_total = total_marks

    info, total_marks, pct = get_student_info(worst_i)
    show_text("LOWEST TOTAL SCORE:\n\n" + info)


def sort_asc():
    load_students()
    if len(names) == 0:
        show_text("No student records found.")
        return

    idx_list = []
    totals = []
    for i in range(len(names)):
        info, total_marks, pct = get_student_info(i)
        idx_list.append(i)
        totals.append(total_marks)

    for a in range(len(idx_list)):
        for b in range(a + 1, len(idx_list)):
            if totals[b] < totals[a]:
                temp_idx = idx_list[a]
                idx_list[a] = idx_list[b]
                idx_list[b] = temp_idx

                temp_tot = totals[a]
                totals[a] = totals[b]
                totals[b] = temp_tot

    output = "SORTED BY TOTAL (ASCENDING):\n\n"
    for k in range(len(idx_list)):
        info, total_marks, pct = get_student_info(idx_list[k])
        output = output + info + "\n\n"
    show_text(output)


def sort_desc():
    load_students()
    if len(names) == 0:
        show_text("No student records found.")
        return

    idx_list = []
    totals = []
    for i in range(len(names)):
        info, total_marks, pct = get_student_info(i)
        idx_list.append(i)
        totals.append(total_marks)

    for a in range(len(idx_list)):
        for b in range(a + 1, len(idx_list)):
            if totals[b] > totals[a]:
                temp_idx = idx_list[a]
                idx_list[a] = idx_list[b]
                idx_list[b] = temp_idx

                temp_tot = totals[a]
                totals[a] = totals[b]
                totals[b] = temp_tot

    output = "SORTED BY TOTAL (DESCENDING):\n\n"
    for k in range(len(idx_list)):
        info, total_marks, pct = get_student_info(idx_list[k])
        output = output + info + "\n\n"
    show_text(output)


def add_student_window():
    win = Toplevel(root)
    win.title("Add Student")
    win.geometry("350x330")
    win.config(bg="#234567")

    Label(win, text="Code (1000-9999):", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=20)
    ent_code = Entry(win, font=("tahoma", 10), width=18)
    ent_code.place(x=175, y=20)

    Label(win, text="Name:", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=58)
    ent_name = Entry(win, font=("tahoma", 10), width=18)
    ent_name.place(x=175, y=58)

    Label(win, text="Coursework 1 (/20):", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=96)
    ent_c1 = Entry(win, font=("tahoma", 10), width=18)
    ent_c1.place(x=175, y=96)

    Label(win, text="Coursework 2 (/20):", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=134)
    ent_c2 = Entry(win, font=("tahoma", 10), width=18)
    ent_c2.place(x=175, y=134)

    Label(win, text="Coursework 3 (/20):", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=172)
    ent_c3 = Entry(win, font=("tahoma", 10), width=18)
    ent_c3.place(x=175, y=172)

    Label(win, text="Exam (/100):", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=210)
    ent_exam = Entry(win, font=("tahoma", 10), width=18)
    ent_exam.place(x=175, y=210)

    def save_new():
        c_text = ent_code.get().strip()
        n_val = ent_name.get().strip()
        c1_text = ent_c1.get().strip()
        c2_text = ent_c2.get().strip()
        c3_text = ent_c3.get().strip()
        ex_text = ent_exam.get().strip()

        if (
            c_text == ""
            or n_val == ""
            or c1_text == ""
            or c2_text == ""
            or c3_text == ""
            or ex_text == ""
        ):
            messagebox.showerror("Error", "Fill in all fields!")
            return

        try:
            c_val = int(c_text)
            m1 = int(c1_text)
            m2 = int(c2_text)
            m3 = int(c3_text)
            ex = int(ex_text)
        except ValueError:
            messagebox.showerror("Error", "Code and marks must be whole numbers!")
            return

        if not is_valid_record(c_val, m1, m2, m3, ex):
            return

        load_students()
        if c_val in codes:
            messagebox.showerror("Error", f"Student code {c_val} already exists!")
            return

        codes.append(c_val)
        names.append(n_val)
        cw1.append(m1)
        cw2.append(m2)
        cw3.append(m3)
        exams.append(ex)
        save_students()
        messagebox.showinfo("Saved", "Student added!")
        win.destroy()
        view_all()

    Button(
        win,
        text="Save Student",
        font=("tahoma", 11),
        bg="#001111",
        fg="yellow",
        width=16,
        command=save_new,
    ).place(x=100, y=265)


def delete_student():
    load_students()
    query = e_search.get().strip().lower()
    if query == "":
        messagebox.showwarning("Warning", "Enter a student name or code in Search to delete!")
        return

    target_i = find_student_index(query)
    if target_i == -1:
        messagebox.showinfo("Not Found", "No matching student found!")
        return

    answer = messagebox.askyesno("Confirm", f"Delete {names[target_i]} ({codes[target_i]})?")
    if answer:
        codes.pop(target_i)
        names.pop(target_i)
        cw1.pop(target_i)
        cw2.pop(target_i)
        cw3.pop(target_i)
        exams.pop(target_i)
        save_students()
        messagebox.showinfo("Deleted", "Student deleted!")
        view_all()


def update_student_window():
    load_students()
    query = e_search.get().strip().lower()
    if query == "":
        messagebox.showwarning("Warning", "Enter a student name or code in Search to update!")
        return

    target_i = find_student_index(query)
    if target_i == -1:
        messagebox.showinfo("Not Found", "No matching student found!")
        return

    win = Toplevel(root)
    win.title("Update Student")
    win.geometry("350x250")
    win.config(bg="#234567")

    Label(
        win,
        text=f"Updating: {names[target_i]} ({codes[target_i]})",
        font=("tahoma", 11),
        bg="#234567",
        fg="yellow",
    ).place(x=20, y=15)
    Label(
        win,
        text="Field (name, code, c1, c2, c3, exam):",
        font=("tahoma", 10),
        bg="#234567",
        fg="white",
    ).place(x=20, y=50)
    ent_field = Entry(win, font=("tahoma", 10), width=22)
    ent_field.place(x=20, y=75)

    Label(win, text="New Value:", font=("tahoma", 10), bg="#234567", fg="white").place(x=20, y=112)
    ent_val = Entry(win, font=("tahoma", 10), width=22)
    ent_val.place(x=20, y=137)

    def save_update():
        f_choice = ent_field.get().strip().lower()
        new_v = ent_val.get().strip()

        if new_v == "":
            messagebox.showerror("Error", "Enter a new value!")
            return

        try:
            if f_choice == "name":
                names[target_i] = new_v
            elif f_choice == "code":
                new_code = int(new_v)
                if new_code < 1000 or new_code > 9999:
                    messagebox.showerror("Error", "Student code must be between 1000 and 9999!")
                    return
                if new_code != codes[target_i] and new_code in codes:
                    messagebox.showerror("Error", f"Student code {new_code} already exists!")
                    return
                codes[target_i] = new_code
            elif f_choice == "c1":
                new_m1 = int(new_v)
                if new_m1 < 0 or new_m1 > 20:
                    messagebox.showerror("Error", "Coursework 1 must be between 0 and 20!")
                    return
                cw1[target_i] = new_m1
            elif f_choice == "c2":
                new_m2 = int(new_v)
                if new_m2 < 0 or new_m2 > 20:
                    messagebox.showerror("Error", "Coursework 2 must be between 0 and 20!")
                    return
                cw2[target_i] = new_m2
            elif f_choice == "c3":
                new_m3 = int(new_v)
                if new_m3 < 0 or new_m3 > 20:
                    messagebox.showerror("Error", "Coursework 3 must be between 0 and 20!")
                    return
                cw3[target_i] = new_m3
            elif f_choice == "exam":
                new_ex = int(new_v)
                if new_ex < 0 or new_ex > 100:
                    messagebox.showerror("Error", "Exam mark must be between 0 and 100!")
                    return
                exams[target_i] = new_ex
            else:
                messagebox.showerror("Error", "Invalid field name! Use: name, code, c1, c2, c3, exam")
                return
        except ValueError:
            messagebox.showerror("Error", "Code and marks must be whole numbers!")
            return

        save_students()
        messagebox.showinfo("Updated", "Student record updated!")
        win.destroy()
        view_all()

    Button(
        win,
        text="Save Changes",
        font=("tahoma", 11),
        bg="#001111",
        fg="yellow",
        width=16,
        command=save_update,
    ).place(x=100, y=185)


# UI
Label(
    root,
    text="STUDENT MANAGER",
    font=("Roboto", 20),
    bg="#234567",
    fg="yellow",
).place(x=230, y=10)

menu_frame = Frame(root, bg="#234567")
menu_frame.place(x=15, y=55, width=215, height=390)

Button(
    menu_frame,
    text="1. View All Records",
    font=("tahoma", 10),
    bg="#001111",
    fg="yellow",
    width=22,
    command=view_all,
).place(x=5, y=5)
Button(
    menu_frame,
    text="2. View Individual",
    font=("tahoma", 10),
    bg="#001111",
    fg="yellow",
    width=22,
    command=view_one,
).place(x=5, y=42)
Button(
    menu_frame,
    text="3. Highest Total Score",
    font=("tahoma", 10),
    bg="#001111",
    fg="yellow",
    width=22,
    command=show_highest,
).place(x=5, y=79)
Button(
    menu_frame,
    text="4. Lowest Total Score",
    font=("tahoma", 10),
    bg="#001111",
    fg="yellow",
    width=22,
    command=show_lowest,
).place(x=5, y=116)
Button(
    menu_frame,
    text="5a. Sort Ascending",
    font=("tahoma", 10),
    bg="#001111",
    fg="white",
    width=22,
    command=sort_asc,
).place(x=5, y=156)
Button(
    menu_frame,
    text="5b. Sort Descending",
    font=("tahoma", 10),
    bg="#001111",
    fg="white",
    width=22,
    command=sort_desc,
).place(x=5, y=193)
Button(
    menu_frame,
    text="6. Add Student Record",
    font=("tahoma", 10),
    bg="#001111",
    fg="white",
    width=22,
    command=add_student_window,
).place(x=5, y=230)
Button(
    menu_frame,
    text="7. Delete Student Record",
    font=("tahoma", 10),
    bg="#001111",
    fg="white",
    width=22,
    command=delete_student,
).place(x=5, y=267)
Button(
    menu_frame,
    text="8. Update Student Record",
    font=("tahoma", 10),
    bg="#001111",
    fg="white",
    width=22,
    command=update_student_window,
).place(x=5, y=304)

Label(
    root,
    text="Search Name / Code:",
    font=("tahoma", 10),
    bg="#234567",
    fg="white",
).place(x=245, y=58)
e_search = Entry(root, font=("tahoma", 10), width=28)
e_search.place(x=385, y=58)

txt_out = Text(root, font=("tahoma", 10), wrap=WORD)
txt_out.place(x=245, y=92, width=395, height=350)

scroll_v = Scrollbar(root, orient="vertical")
scroll_v.place(x=640, y=92, height=350)
scroll_v.config(command=txt_out.yview)
txt_out.config(yscrollcommand=scroll_v.set)

load_students()
root.mainloop()