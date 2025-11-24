import sqlite3, os, datetime

DB = "budgetpal.db"

# ---------- SETUP & HELPERS ----------

def db():
    c = sqlite3.connect(DB)
    c.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY,
            date TEXT, cat TEXT, amt REAL, note TEXT)
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS budgets(
            month TEXT PRIMARY KEY,
            limit_amt REAL)
    """)
    c.commit()
    return c

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\nPress Enter to continue...")

# ---------- CORE FUNCTIONS ----------

def add_expense():
    clear()
    print("💸 Add Expense\n")
    date = input("Date (YYYY-MM-DD, blank=today): ").strip() or datetime.date.today().isoformat()
    cat = input("Category (Food/Travel/etc.): ").strip() or "Misc"
    try:
        amt = float(input("Amount ₹: ").strip())
    except ValueError:
        print("❌ Invalid amount."); pause(); return
    note = input("Note (optional): ").strip()

    c = db()
    c.execute("INSERT INTO expenses(date,cat,amt,note) VALUES(?,?,?,?)",(date,cat,amt,note))
    c.commit(); c.close()
    print("\n✅ Expense saved!")
    check_alert(date)
    pause()

def view_expenses():
    clear()
    print("📋 View Expenses\n1) All  2) By Month  3) By Category")
    ch = input("Choose: ").strip()
    where, params = "", ()
    if ch == "2":
        m = input("Month (YYYY-MM): "); where, params = "WHERE date LIKE ?", (m+"%",)
    elif ch == "3":
        cat = input("Category: "); where, params = "WHERE cat=?", (cat,)

    c=db()
    r=c.execute(f"SELECT id,date,cat,amt,note FROM expenses {where} ORDER BY date DESC,id DESC",params).fetchall()
    c.close()
    if not r: print("\nNo expenses."); pause(); return
    total=0
    print("\nNo | Date       | Category   | Amount  | Note")
    print("-"*55)
    for n,(i,d,cat,amt,note) in enumerate(r,1):
        total+=amt
        print(f"{n:>2} | {d} | {cat:<10} | ₹{amt:>7.2f} | {note}")
    print("-"*55); print(f"Total: ₹{total:.2f}")
    pause()

def pick_expense(msg="Row no: "):
    c=db()
    r=c.execute("SELECT id,date,cat,amt,note FROM expenses ORDER BY date DESC,id DESC").fetchall()
    c.close()
    if not r: print("\nNo data."); pause(); return None
    print("\nNo | Date       | Category   | Amount  | Note")
    print("-"*55)
    for n,(i,d,cat,amt,note) in enumerate(r,1):
        print(f"{n:>2} | {d} | {cat:<10} | ₹{amt:>7.2f} | {note}")
    print("-"*55)
    try: n=int(input(msg))
    except: print("❌ Invalid."); pause(); return None
    if 1<=n<=len(r): return r[n-1]
    print("❌ Out of range."); pause(); return None

def edit_expense():
    clear()
    print("✏️ Edit Expense")
    row=pick_expense("Row to edit: "); 
    if not row: return
    i,d,cat,amt,note=row
    nd=input(f"New date({d}): ").strip() or d
    nc=input(f"New cat({cat}): ").strip() or cat
    na=input(f"New amt({amt}): ").strip()
    if na:
        try: amt=float(na)
        except: print("⚠️ Invalid, keeping old.")
    nn=input(f"New note({note}): ").strip() or note
    c=db(); c.execute("UPDATE expenses SET date=?,cat=?,amt=?,note=? WHERE id=?",(nd,nc,amt,nn,i)); c.commit(); c.close()
    print("✅ Updated."); pause()

def delete_expense():
    clear()
    print("🗑 Delete Expense")
    row=pick_expense("Row to delete: "); 
    if not row: return
    i,d,cat,amt,note=row
    print(f"Delete: {d} | {cat} | ₹{amt:.2f} | {note}")
    if input("Are you sure? (y/n): ").lower()!="y": print("Cancelled."); pause(); return
    c=db(); c.execute("DELETE FROM expenses WHERE id=?",(i,)); c.commit(); c.close()
    print("✅ Deleted."); pause()

def set_budget():
    clear()
    print("🎯 Set Monthly Budget\n")
    m=input("Month (YYYY-MM): ")
    try: limit=float(input("Budget limit ₹: "))
    except: print("❌ Invalid."); pause(); return
    c=db(); c.execute("REPLACE INTO budgets(month,limit_amt) VALUES(?,?)",(m,limit)); c.commit(); c.close()
    print("\n✅ Budget saved."); pause()

def summary():
    clear()
    print("📊 Monthly Summary\n")
    m=input("Month (YYYY-MM): ")
    c=db()
    cat_sum=c.execute("SELECT cat,SUM(amt) FROM expenses WHERE date LIKE ? GROUP BY cat",(m+"%",)).fetchall()
    total=c.execute("SELECT SUM(amt) FROM expenses WHERE date LIKE ?",(m+"%",)).fetchone()[0] or 0
    limit=c.execute("SELECT limit_amt FROM budgets WHERE month=?",(m,)).fetchone()
    c.close()
    if not cat_sum: print("No data."); pause(); return
    print("Category     | Spent"); print("-"*25)
    for cat,val in cat_sum: print(f"{cat:<12} | ₹{val:>7.2f}")
    print("-"*25); print(f"Total spent  : ₹{total:.2f}")
    if limit:
        lim=limit[0]; diff=lim-total
        print(f"Budget limit : ₹{lim:.2f}")
        if diff>0: print(f"Status       : ✅ Under by ₹{diff:.2f}")
        elif diff<0: print(f"Status       : ⚠️ Over by ₹{-diff:.2f}")
        else: print("Status       : ✔️ Exactly on budget")
    else: print("Status       : No budget set.")
    pause()

def check_alert(date):
    m=date[:7]; c=db()
    row=c.execute("SELECT limit_amt FROM budgets WHERE month=?",(m,)).fetchone()
    if not row: c.close(); return
    lim=row[0]
    spent=c.execute("SELECT SUM(amt) FROM expenses WHERE date LIKE ?",(m+"%",)).fetchone()[0] or 0
    c.close()
    if spent>=lim: print(f"\n🚨 Budget exceeded for {m}! (₹{spent:.0f}/{lim:.0f})")
    elif spent>=0.8*lim: print(f"\n⚠️ {int(spent/lim*100)}% of {m} budget used.")

# ---------- MAIN MENU ----------

def main():
    db().close()
    while True:
        clear()
        print("""
========================
      💰 BudgetPal
------------------------
1) Add Expense
2) View Expenses
3) Edit Expense
4) Delete Expense
5) Set Monthly Budget
6) Monthly Summary
0) Exit
========================
""")
        ch=input("Choose: ").strip()
        if ch=="1": add_expense()
        elif ch=="2": view_expenses()
        elif ch=="3": edit_expense()
        elif ch=="4": delete_expense()
        elif ch=="5": set_budget()
        elif ch=="6": summary()
        elif ch=="0": print("👋 Goodbye!"); break
        else: print("❌ Invalid."); pause()

if __name__=="__main__":
    main()
