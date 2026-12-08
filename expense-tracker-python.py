import csv                                
from collections import defaultdict      


class ExpenseTracker:
    def __init__(self, filename):
        self.filename = filename          
        self.records = []                 

    # ---------- 1. Read all expenses form file ----------
    def load_expenses(self):
        self.records = []                                    
        with open(self.filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)                     
            for row in reader:
                row["Amount"] = float(row["Amount"])        
                self.records.append(row)

    # ---------- 2. Adding new expense file ----------
    def add_expense(self):
        date = input("Date (YYYY-MM-DD): ").strip()          
        category = input("Category: ").strip()
        description = input("Description: ").strip()
        amount = float(input("Amount (INR): ").strip())
        mode = input("Payment Mode (UPI/Cash/Card): ").strip()

        with open(self.filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, description, amount, mode])
        print("Expense saved.\n")

    # ---------- 3. Monthly report ----------
    def generate_monthly_report(self):
        monthly_totals = defaultdict(float)                         
        category_breakdown = defaultdict(lambda: defaultdict(float))  
        mode_totals = defaultdict(float)                            

        for r in self.records:
            month = r["Date"][:7]                    
            amount = r["Amount"]
            monthly_totals[month] += amount          
            category_breakdown[month][r["Category"]] += amount  
            mode_totals[r["Payment_Mode"]] += amount            

        print("\n=== MONTHLY EXPENSE REPORT ===")
        for month in sorted(monthly_totals):         
            total = monthly_totals[month]
            print(f"\nMonth: {month} | Total Spend: Rs. {total:,.2f}")
            print("-" * 45)
            
            for cat, amt in sorted(category_breakdown[month].items(), key=lambda x: x[1], reverse=True):
                pct = (amt / total) * 100            
                print(f"  {cat:<26} Rs. {amt:>8,.2f} ({pct:5.1f}%)")

        print("\n=== PAYMENT MODE SUMMARY ===")
        for mode, amt in sorted(mode_totals.items(), key=lambda x: x[1], reverse=True):
            print(f"  {mode:<15} Rs. {amt:,.2f}")

    # ---------- 4. Main menu ----------
    def run(self):
        while True:
            print("\n1. View Monthly Reports")
            print("2. Add New Expense")
            print("3. Exit")
            choice = input("Select option (1-3): ").strip()

            if choice == "1":
                self.load_expenses()
                self.generate_monthly_report()
            elif choice == "2":
                self.add_expense()
            elif choice == "3":
                break
            else:
                print("Invalid choice.")


if __name__ == "__main__":
    tracker = ExpenseTracker("daily_expenses_3_months.csv")   
    tracker.run()