import customtkinter as ctk
import requests
import threading
from tkinter import ttk, messagebox
import tkinter as tk

# Configuration
API_URL = "http://localhost:8000/tasks"

class TaskClientApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("FastAPI Task Manager")
        self.geometry("900x600")

        # Configure Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Left Side - Form
        self.frame_left = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.frame_left.grid(row=0, column=0, sticky="nswe")

        self.label_title = ctk.CTkLabel(self.frame_left, text="Task Details", font=ctk.CTkFont(size=20, weight="bold"))
        self.label_title.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.entry_title = ctk.CTkEntry(self.frame_left, placeholder_text="Title")
        self.entry_title.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        self.entry_desc = ctk.CTkEntry(self.frame_left, placeholder_text="Description")
        self.entry_desc.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        self.check_completed = ctk.CTkCheckBox(self.frame_left, text="Completed")
        self.check_completed.grid(row=3, column=0, padx=20, pady=10, sticky="w")

        self.btn_add = ctk.CTkButton(self.frame_left, text="Add Task", command=self.add_task_thread)
        self.btn_add.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

        self.btn_update = ctk.CTkButton(self.frame_left, text="Update Selected", fg_color="orange", command=self.update_task_thread)
        self.btn_update.grid(row=5, column=0, padx=20, pady=10, sticky="ew")

        self.btn_delete = ctk.CTkButton(self.frame_left, text="Delete Selected", fg_color="red", command=self.delete_task_thread)
        self.btn_delete.grid(row=6, column=0, padx=20, pady=10, sticky="ew")

        self.label_status = ctk.CTkLabel(self.frame_left, text="Status: Ready", text_color="gray")
        self.label_status.grid(row=7, column=0, padx=20, pady=(20, 10), sticky="ew")

        # Right Side - List
        self.frame_right = ctk.CTkFrame(self)
        self.frame_right.grid(row=0, column=1, sticky="nswe", padx=20, pady=20)
        self.frame_right.grid_rowconfigure(1, weight=1)
        self.frame_right.grid_columnconfigure(0, weight=1)

        self.label_list = ctk.CTkLabel(self.frame_right, text="Task List", font=ctk.CTkFont(size=20, weight="bold"))
        self.label_list.grid(row=0, column=0, padx=20, pady=(0, 10), sticky="w")

        self.btn_refresh = ctk.CTkButton(self.frame_right, text="Refresh", width=100, command=self.fetch_tasks_thread)
        self.btn_refresh.grid(row=0, column=1, padx=20, pady=(0, 10), sticky="e")

        # Treeview Style
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", 
                        background="#2b2b2b", 
                        foreground="white", 
                        fieldbackground="#2b2b2b", 
                        rowheight=25)
        style.map('Treeview', background=[('selected', '#1f538d')])

        self.tree = ttk.Treeview(self.frame_right, columns=("ID", "Title", "Completed"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Completed", text="Completed")
        self.tree.column("ID", width=200)
        self.tree.column("Title", width=300)
        self.tree.column("Completed", width=100)
        
        self.tree.grid(row=1, column=0, columnspan=2, sticky="nsew")
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        # Initial Load
        self.fetch_tasks_thread()

    def set_status(self, message, color="gray"):
        self.label_status.configure(text=f"Status: {message}", text_color=color)

    def fetch_tasks_thread(self):
        threading.Thread(target=self.fetch_tasks, daemon=True).start()

    def fetch_tasks(self):
        self.set_status("Fetching...", "blue")
        try:
            response = requests.get(API_URL)
            if response.status_code == 200:
                tasks = response.json()
                self.after(0, self.update_tree, tasks)
                self.after(0, lambda: self.set_status("Ready", "green"))
            else:
                self.after(0, lambda: self.set_status(f"Error: {response.status_code}", "red"))
        except Exception as e:
            self.after(0, lambda: self.set_status(f"Conn Error", "red"))
            print(e)

    def update_tree(self, tasks):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for task in tasks:
            self.tree.insert("", "end", values=(task["_id"], task["title"], str(task["completed"])))

    def on_tree_select(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return
        item = self.tree.item(selected_item)
        values = item["values"]
        
        # In a real app, we'd fetch full details. Here we rely on the list view data + maybe a fetch if description is needed
        # For simplicity, filling what we have. Description isn't in tree, so we fetch it.
        task_id = values[0]
        threading.Thread(target=self.fetch_single_task, args=(task_id,), daemon=True).start()

    def fetch_single_task(self, task_id):
         try:
            response = requests.get(f"{API_URL}/{task_id}")
            if response.status_code == 200:
                task = response.json()
                self.after(0, self.populate_form, task)
         except Exception as e:
             print(e)

    def populate_form(self, task):
        self.entry_title.delete(0, tk.END)
        self.entry_title.insert(0, task["title"])
        
        self.entry_desc.delete(0, tk.END)
        if task.get("description"):
            self.entry_desc.insert(0, task["description"])
            
        if task["completed"]:
            self.check_completed.select()
        else:
            self.check_completed.deselect()

    def add_task_thread(self):
        title = self.entry_title.get()
        desc = self.entry_desc.get()
        completed = self.check_completed.get() == 1
        
        if not title:
            messagebox.showerror("Error", "Title is required")
            return

        data = {"title": title, "description": desc, "completed": completed}
        threading.Thread(target=self.add_task, args=(data,), daemon=True).start()

    def add_task(self, data):
        self.set_status("Adding...", "blue")
        try:
            response = requests.post(API_URL, json=data)
            if response.status_code == 201:
                self.after(0, self.clear_form)
                self.fetch_tasks()
                self.after(0, lambda: self.set_status("Added", "green"))
            else:
                self.after(0, lambda: self.set_status(f"Error: {response.status_code}", "red"))
        except Exception as e:
             self.after(0, lambda: self.set_status(f"Conn Error", "red"))

    def update_task_thread(self):
        selected_item = self.tree.selection()
        if not selected_item:
             messagebox.showerror("Error", "No task selected")
             return
        
        task_id = self.tree.item(selected_item)["values"][0]
        title = self.entry_title.get()
        desc = self.entry_desc.get()
        completed = self.check_completed.get() == 1
        
        data = {"title": title, "description": desc, "completed": completed}
        threading.Thread(target=self.update_task, args=(task_id, data), daemon=True).start()

    def update_task(self, task_id, data):
        self.set_status("Updating...", "blue")
        try:
            response = requests.put(f"{API_URL}/{task_id}", json=data)
            if response.status_code == 200:
                 self.fetch_tasks()
                 self.after(0, lambda: self.set_status("Updated", "green"))
            else:
                 self.after(0, lambda: self.set_status(f"Update Failed: {response.status_code}", "red"))
        except Exception as e:
            self.after(0, lambda: self.set_status(f"Conn Error", "red"))

    def delete_task_thread(self):
        selected_item = self.tree.selection()
        if not selected_item:
             messagebox.showerror("Error", "No task selected")
             return
        
        task_id = self.tree.item(selected_item)["values"][0]
        if messagebox.askyesno("Confirm", "Delete this task?"):
             threading.Thread(target=self.delete_task, args=(task_id,), daemon=True).start()

    def delete_task(self, task_id):
        self.set_status("Deleting...", "red")
        try:
            response = requests.delete(f"{API_URL}/{task_id}")
            if response.status_code == 204:
                self.after(0, self.clear_form)
                self.fetch_tasks()
                self.after(0, lambda: self.set_status("Deleted", "green"))
            else:
                self.after(0, lambda: self.set_status(f"Delete Failed: {response.status_code}", "red"))
        except Exception as e:
            self.after(0, lambda: self.set_status(f"Conn Error", "red"))

    def clear_form(self):
        self.entry_title.delete(0, tk.END)
        self.entry_desc.delete(0, tk.END)
        self.check_completed.deselect()

if __name__ == "__main__":
    ctk.set_appearance_mode("Dark")
    app = TaskClientApp()
    app.mainloop()
