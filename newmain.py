import streamlit as st
from pathlib import Path
import json
import random
import string

# ------------------- Bank Class -------------------
class Bank:
    database = "data.json"
    data = []

    @classmethod
    def load(cls):
        if Path(cls.database).exists():
            with open(cls.database, 'r') as fs:
                cls.data = json.load(fs)
        else:
            cls.data = []

    @classmethod
    def save_data(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    @staticmethod
    def generateAcc():
        digits = random.choices(string.digits, k=4)
        chars = random.choices(string.ascii_uppercase, k=4)
        acc_id = digits + chars
        random.shuffle(acc_id)
        return "".join(acc_id)

    def create_account(self, name, age, email, pin):
        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "account": Bank.generateAcc(),
            "balance": 0
        }

        if info["age"] < 18 or len(str(info["pin"])) != 4:
            return False, "Account cannot be created (Invalid age or PIN)"
        else:
            Bank.data.append(info)
            Bank.save_data()
            return True, info["account"]

    def deposit(self, account, pin, amount):
        user = [i for i in Bank.data if i["account"] == account and i["pin"] == pin]
        if not user:
            return False, "Invalid user"
        if amount <= 0 or amount > 10000:
            return False, "Invalid amount"
        user[0]["balance"] += amount
        Bank.save_data()
        return True, user[0]["balance"]

    def withdraw(self, account, pin, amount):
        user = [i for i in Bank.data if i["account"] == account and i["pin"] == pin]
        if not user:
            return False, "Invalid user"
        if amount <= 0 or amount > 10000:
            return False, "Invalid amount"
        if user[0]["balance"] < amount:
            return False, "Insufficient balance"
        user[0]["balance"] -= amount
        Bank.save_data()
        return True, user[0]["balance"]

    def details(self, account, pin):
        user = [i for i in Bank.data if i["account"] == account and i["pin"] == pin]
        if not user:
            return False, "Invalid user"
        return True, user[0]

    def delete(self, account, pin):
        user = [i for i in Bank.data if i["account"] == account and i["pin"] == pin]
        if not user:
            return False, "No such user found"
        Bank.data.remove(user[0])
        Bank.save_data()
        return True, "Account deleted successfully"


# ------------------- Streamlit UI -------------------
st.set_page_config(page_title="💳 Simple Bank App", page_icon="🏦", layout="centered")

st.title("🏦 Welcome to Your Digital Bank")
st.markdown("#### Manage your bank account with ease 💰")

Bank.load()
bank = Bank()

menu = st.sidebar.radio(
    "Choose an action:",
    ["Create Account", "Deposit", "Withdraw", "View Details", "Delete Account"]
)

# 💡 Add a sticker/animation
st.image("https://media.giphy.com/media/jLFN5UP1K3na8gHDFN/giphy.gif", width=200)

# ------------------- Create Account -------------------
if menu == "Create Account":
    st.subheader("👤 Create New Account")
    with st.form("create_form"):
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=1)
        email = st.text_input("Email Address")
        pin = st.number_input("4-Digit PIN", min_value=1000, max_value=9999)
        submitted = st.form_submit_button("Create Account")

        if submitted:
            success, result = bank.create_account(name, age, email, pin)
            if success:
                st.success(f"🎉 Account created successfully! Your account number is `{result}`.")
                st.balloons()
            else:
                st.error(result)

# ------------------- Deposit Money -------------------
elif menu == "Deposit":
    st.subheader("💰 Deposit Money")
    account = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    amount = st.number_input("Amount", min_value=1)
    if st.button("Deposit"):
        success, result = bank.deposit(account, pin, amount)
        if success:
            st.success(f"✅ Deposit successful! New balance: ₹{result}")
            st.snow()
        else:
            st.error(result)

# ------------------- Withdraw Money -------------------
elif menu == "Withdraw":
    st.subheader("💸 Withdraw Money")
    account = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    amount = st.number_input("Amount", min_value=1)
    if st.button("Withdraw"):
        success, result = bank.withdraw(account, pin, amount)
        if success:
            st.success(f"✅ Withdrawal successful! Remaining balance: ₹{result}")
        else:
            st.error(result)

# ------------------- View Details -------------------
elif menu == "View Details":
    st.subheader("📜 Account Details")
    account = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    if st.button("View"):
        success, result = bank.details(account, pin)
        if success:
            st.success("✅ Account found!")
            st.json(result)
        else:
            st.error(result)

# ------------------- Delete Account -------------------
elif menu == "Delete Account":
    st.subheader("🗑️ Delete Account")
    account = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    if st.button("Delete"):
        success, result = bank.delete(account, pin)
        if success:
            st.success(result)
            st.snow()
        else:
            st.error(result)
