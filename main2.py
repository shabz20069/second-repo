from abc import abstractmethod
from datetime import datetime
import sched

class Transaction:
    def __init__(self, t_type, amount):
        self.type = t_type
        self.amount = amount
        self.date = datetime.now()

    def __str__(self):
        return f"{self.date} | {self.type} | {self.amount}"

class Account:
    def __init__(self, account_number):
        self.account_number = account_number
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        transaction = Transaction("DEPOSIT", amount)
        self.transactions.append(transaction)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
            return False

        self.balance -= amount
        transaction = Transaction("WITHDRAW", amount)
        self.transactions.append(transaction)
        return True

    def show_transactions(self):
        for t in self.transactions:
            print(self.transactions)


class Customer:
    def __init__(self, customer_id, name, credit_score, monthly_income):
        self.customer_id = customer_id
        self.name = name
        self.credit_score = credit_score
        self.monthly_income = monthly_income
        self.accounts = []
        self.loans = []

    def add_account(self, account):
        self.accounts.append(account)



class Loan:
    def __init__(self, loan_id, customer, amount, interest_rate=0.1):
        self.loan_id = loan_id
        self.customer = customer
        self.amount = amount
        self.interest_rate = interest_rate
        self.total_amount = amount * (1 + interest_rate)
        self.balance = self.total_amount
        self.status = "PENDING"
        self.payments = []
        self.created_date = datetime.now()

    def make_payment(self, amount):
        self.balance -= amount
        self.payments.append((datetime.now(), amount))

        if self.balance <= 0:
            self.status = "PAID"

    def show_payments(self):
        for payment in self.payments:
            print(payment)



class LoanApprovalEngine:

    def evaluate_risk(self, loan):

        credit_score = loan.customer.credit_score
        income = loan.customer.monthly_income
        amount = loan.amount

        risk = 0

        if credit_score < 600:
            risk += 50

        if amount > income * 12:
            risk += 40
        elif amount > income * 6:
           risk += 20

        return risk

    def approve(self, loan):

        risk_score = self.evaluate_risk(loan)

        if risk_score > 50:
            loan.status = "REJECTED"
        else:
            loan.status = "APPROVED"

        return loan.status



class Bank:
    def __init__(self, name):
        self.name = name
        self.customers = {}
        self.accounts = {}
        self.loans = {}
        self.loan_engine = LoanApprovalEngine()

    def add_customer(self, customer):
        self.customers[customer.customer_id] = customer

    def create_account(self, customer_id, account_number):

        customer = self.customers[customer_id]

        account = Account(account_number)
        customer.add_account(account)

        self.accounts[account_number] = account

        return account

    def apply_for_loan(self, customer_id, loan_id, amount):

        customer = self.customers[customer_id]

        loan = Loan(loan_id, customer, amount)

        decision = self.loan_engine.approve(loan)

        if decision == "APPROVED":
            self.loans[loan_id] = loan
            customer.loans.append(loan)

        print("Loan Application:", loan_id)
        print("Status:", decision)

        return loan

    def repay_loan(self, loan_id, amount):

        loan = self.loans.get(loan_id)

        if not loan:
            print("Loan not found")
            return

        loan.make_payment(amount)

        print("Payment made:", amount)
        print("Remaining balance:", loan.balance)

    




bank = Bank("Python National Bank")
print("Bank created:", bank.name)

# Create customer
customer1 = Customer(1, "Alice Johnson", 720, 4000)
customer2 = Customer(2, "Bob Smith", 580, 3000)
customers = [customer1, customer2]
bank.add_customer(customer1)
bank.add_customer(customer2)
print("Customer created:", customer1.name)
print("Customer created:", customer2.name)

# Create account
account1 = bank.create_account(1, "ACC1001")
account2 = bank.create_account(2, "ACC1002")
# Transactions
account1.deposit(2000)
account1.withdraw(500)
account2.deposit(1500)
account2.withdraw(200)

print("\nTransaction History")
account1.show_transactions()
account2.show_transactions()

# Loan application
loan1 = bank.apply_for_loan(1, "LN001", 10000)


# Repay loan
if loan1.status == "APPROVED":

    bank.repay_loan("LN001", 2000)
    bank.repay_loan("LN001", 3000)

    print("\nLoan Payments")
    loan1.show_payments()

from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from datetime import datetime

class Currency(Enum):
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"

@dataclass
class Customer:
    customer_id: int
    name: str
    credit_score: int
    monthly_income: Decimal

@dataclass
class Account:  
    id: int
    customer_id: int
    balance: Decimal
    currency: Currency

@dataclass
class Transaction:
    id: int
    account_id: int
    amount: Decimal
    type: str
    date: datetime


import _json
from datetime import datetime

class Event:
    def __init__(self, event_type, data):
        self.type = event_type
        self.data = data
        self.timestamp = datetime.now()

    def to_json(self):
        return _json.dumps({
            "type": self.type,
            "data": self.data,
            "timestamp": self.timestamp.isoformat()
        })
    
class ReplayEngine:
    def __init__(self):
        self.events = self.events

    def replay(self):
        account = {}
        for event in self.events:
            if event.type == "DEPOSIT":
                account["balance"] = account.get("balance", 0) + event.data["amount"]
            elif event.type == "WITHDRAW":
                account["balance"] = account.get("balance", 0) - event.data["amount"]
        return account
    
        
import _json
from decimal import Decimal
class CurrencyConverter:
    def __init__(self, exchange_rates):
        self.exchange_rates = exchange_rates

    def convert(self, amount, from_currency, to_currency):
        if from_currency == to_currency:
            return amount
        rate = self.exchange_rates.get((from_currency, to_currency))
        if rate is None:
            raise ValueError("Exchange rate not found")
        return Decimal(amount) * Decimal(rate)
    
import heapq
import time
class FraudEngine:
    def __init__(self):
        self.transactions = []
        self.suspicious_threshold = 10000

    def check_transaction(self, transaction):
        if transaction.amount > self.suspicious_threshold:
            heapq.heappush(self.transactions, (-transaction.amount, transaction))
        if len(self.transactions) > 1000:
            self.transactions = self.transactions[:1000]
        if transaction.amount > 1000000:
            print("High value transaction detected:", transaction.amount)
            return True
        return False

import sched
import time
import threading


class BankScheduler:
    def __init__(self):
        self.scheduler = sched.scheduler(time.time, time.sleep)

    def monthly_interest(self, account, rate):
        interest = account.balance * rate
        account.balance += interest
        print(f"Monthly interest applied: {interest} to account {account.id}")

    def loan_interest(self, loan, rate):
        interest = loan.balance * rate
        loan.balance += interest
        print(f"Loan interest applied: {interest} to loan {loan.id}")

    def run(self):
        self.scheduler.enter(10, 1, self.monthly_interest)
        self.scheduler.enter(20, 1, self.loan_interest)
        self.scheduler.run()

    def start(self):
        thread = threading.Thread(target=self.run)
        thread.__daemon__ = True
        thread.start()

    from abc import ABC, abstractmethod
    
    class LoanRule(ABC):
            @abstractmethod
            def evaluate(self, loan):
                pass

    class LoanRule(ABC):
        @abstractmethod
        def evaluate(self, loan):
            pass

    class CreditScoreRule(LoanRule):
        def evaluate(self, loan):
            if loan.customer.credit_score < 600:
                return False
            return True
    
    from contextlib import contextmanager
    import threading
    @contextmanager
    def audit(action):
        print(f"Audit start: {action}")
        yield
        print(f"Audit end: {action}")
    with audit("Loan Application"):
        print("AUDIT start", "Loan Application")

    with audit("Admin changed loan rule"):
        print("Rule updated")


    import argparse
    # from event_store import EventStore  # Commented out because module not found
    # from replay_engine import ReplayEngine  # Removed because module not found

    # Minimal EventStore implementation to avoid NameError
    class EventStore:
        def __init__(self):
            self.events = []
        def add_event(self, event):
            self.events.append(event)
        def get_events(self):
            return self.events

    store = EventStore()
    Parser = argparse.ArgumentParser(description="Banking System")
    Parser.add_argument("--replay", action="store_true", help="Replay events from store")
    args = Parser.parse_args()
    # Example: handle deposit command (assuming you add a --command argument)
    # Parser.add_argument("--command", choices=["deposit", "replay"], help="Command to execute")
    # args = Parser.parse_args()
    # if args.command == "deposit":
    #     event = {
    #         "type": "DEPOSIT",
    #         "account": "A100",
    #         "amount": 500
    #     }
    #     store.add_event(event)
    # elif args.command == "replay":
    #     replay_engine = ReplayEngine(store.get_events())
    #     state = replay_engine.replay()
    #     print(state)
        
    
    import unittest
        # from event_store import EventStore  # Removed because module not found
    class TestBankingSystem(unittest.TestCase):
        def setUp(self):
            self.bank = Bank("Test Bank")
            self.customer = Customer(1, "Test User", 700, 5000)
            self.bank.add_customer(self.customer)
            self.account = self.bank.create_account(1, "ACC1001")
        
        def test_deposit(self):
            self.account.deposit(1000)
            self.assertEqual(self.account.balance, 1000)
        
        def test_withdraw(self):
            self.account.deposit(1000)
            result = self.account.withdraw(500)
            self.assertTrue(result)
            self.assertEqual(self.account.balance, 500)
    
        def test_overdraft(self):
            result = self.account.withdraw(100)
            self.assertFalse(result)
            self.assertEqual(self.account.balance, 0)

    
        
