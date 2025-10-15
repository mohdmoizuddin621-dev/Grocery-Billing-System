import tkinter as tk
from tkinter import messagebox
import csv
import random
import datetime
import os
import tempfile

# ----------------------
# Grocery items with prices
# ----------------------
grocery_items = {
    "Rice (1kg)": 50,
    "Wheat (1kg)": 45,
    "Sugar (1kg)": 40,
    "Salt (1kg)": 20,
    "Milk (1ltr)": 30,
    "Eggs (12pcs)": 70,
    "Oil (1ltr)": 120,
    "Bread (1 loaf)": 25,
    "Butter (200g)": 80,
    "Tea Powder (250g)": 90,
    "Coffee (200g)": 150,
    "Detergent (1kg)": 70,
    "Toothpaste": 40,
    "Shampoo (200ml)": 120,
    "Soap (1 bar)": 35,
    "Apple (1kg)": 150,
    "Banana (1 dozen)": 60,
    "Tomato (1kg)": 30,
    "Potato (1kg)": 25,
    "Onion (1kg)": 40,
    "Coca Cola (1ltr)": 45,
    "Biscuits (1 pack)": 20,
    "Chips (1 pack)": 25,
    "Paneer (200g)": 90,
    "Cheese (200g)": 120,
    "Dal (1kg)": 80,
    "Maggie (pack of 4)": 50,
    "Ice Cream (500ml)": 180,
}

# ----------------------
# GUI Application
# ----------------------
class GroceryBilling:
    def __init__(self, root):
        self.root = root
        self.root.title("Grocery Mart Billing System & Invoice Generator")
        self.root.geometry("1400x1000")
        self.total = 0.0
        self.items = []
        self.invoice_no = random.randint(1000,9999)

        # Title
        tk.Label(root, text="🛒 Moiz Grocery Mart", font=("Arial", 40, "italic"), bg="#4a7abc", fg="white", pady=10).pack(fill=tk.X)

        # Item Selection Frame
        frame1 = tk.Frame(root, padx=10, pady=10)
        frame1.place(x=20, y=80, width=800, height=600)

        tk.Label(frame1, text="Select Item:", font=("Arial",15)).grid(row=0,column=0,pady=5)
        tk.Label(frame1, text="Quantity:", font=("Arial",15)).grid(row=1,column=0,pady=5)

        self.item_var = tk.StringVar()
        self.qty_var = tk.IntVar()

        tk.OptionMenu(frame1, self.item_var, *grocery_items.keys()).grid(row=0,column=1)
        tk.Entry(frame1, textvariable=self.qty_var).grid(row=1,column=1)

        tk.Button(frame1, text="Add Item", command=self.add_item, bg="#4a7abc", fg="white", width=45,height=2).grid(row=2,columnspan=2, pady=10)

        # Invoice Preview
        frame2 = tk.Frame(root)
        frame2.place(x=360, y=80, width=800, height=450)
        tk.Label(frame2, text="Invoice Preview", font=("Arial",20,"bold")).pack()
        self.textarea = tk.Text(frame2, width=200, height=100)
        self.textarea.pack()

        self.display_header()

        # Buttons
        tk.Button(root, text="Generate Bill", command=self.generate_bill, bg="#2a9d8f", fg="white").place(x=40,y=330,width=150,height=45)
        tk.Button(root, text="Save Bill", command=self.save_bill, bg="#264653", fg="white").place(x=180,y=330,width=150,height=45)
        tk.Button(root, text="Print Bill", command=self.print_bill, bg="#6a4c93", fg="white").place(x=110,y=380,width=150,height=45)
        tk.Button(root, text="Clear All", command=self.clear_all, bg="#e76f51", fg="white").place(x=110,y=430,width=150,height=45)

    def display_header(self):
        self.textarea.delete(1.0, tk.END)
        self.textarea.insert(tk.END, f"Moiz Grocery Mart Pvt. Ltd.\n")
        self.textarea.insert(tk.END, f"Invoice No: {self.invoice_no}\n")
        self.textarea.insert(tk.END, f"Date: {datetime.date.today()}\n")
        self.textarea.insert(tk.END, "-"*40 + "\n")
        self.textarea.insert(tk.END, f"{'Item':<20}{'Qty':<6}{'Price':<8}\n")
        self.textarea.insert(tk.END, "-"*40 + "\n")

    def add_item(self):
        item = self.item_var.get()
        qty = self.qty_var.get()
        if not item or qty <= 0:
            messagebox.showerror("Error", "Please select an item and enter valid quantity!")
            return
        price = grocery_items[item]
        total_price = price * qty
        self.items.append((item, qty, price, total_price))
        self.total += total_price
        self.textarea.insert(tk.END, f"{item:<20}{qty:<6}{price:<8}\n")
        self.qty_var.set(0)

    def generate_bill(self):
        if not self.items:
            messagebox.showerror("Error", "No items added to bill!")
            return
        gst = self.total * 0.05
        grand_total = self.total + gst
        self.textarea.insert(tk.END, "-"*40 + "\n")
        self.textarea.insert(tk.END, f"Subtotal: {self.total:.2f}\n")
        self.textarea.insert(tk.END, f"GST (5%): {gst:.2f}\n")
        self.textarea.insert(tk.END, f"Grand Total: {grand_total:.2f}\n")
        self.textarea.insert(tk.END, "-"*40 + "\n")
        self.textarea.insert(tk.END, "🙏 Thank You! Visit Again 🙏\n")

    def save_bill(self):
        if not self.items:
            messagebox.showerror("Error", "Generate the bill first!")
            return
        with open("grocery_invoices.csv", "a", newline="") as file:
            writer = csv.writer(file)
            for item in self.items:
                writer.writerow([self.invoice_no, str(datetime.date.today()), item[0], item[1], item[2], item[3]])
        messagebox.showinfo("Saved", "Invoice saved successfully!")

    def print_bill(self):
        if not self.items:
            messagebox.showerror("Error", "Generate the bill before printing!")
            return
        # Save bill temporarily and send to printer
        bill_text = self.textarea.get(1.0, tk.END)
        temp_file = tempfile.mktemp(".txt")
        with open(temp_file, "w", encoding="utf-8") as f:
            f.write(bill_text)
        try:
            os.startfile(temp_file, "print")
            messagebox.showinfo("Print", "Bill sent to printer successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Printing failed: {e}")

    def clear_all(self):
        self.items.clear()
        self.total = 0.0
        self.invoice_no = random.randint(1000,9999)
        self.display_header()

# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = GroceryBilling(root)
    root.mainloop()
