import time
import uuid
import random
from datetime import datetime
from data_models.transaction import Transaction
from generator.bootstrap import Bootstrap
from generator.scenarios import fraud_spike, is_peak_hour
from generator.validator import GeneratorValidator


class TransactionGenerator:

    def __init__(self):
       bootstrap=Bootstrap()
       self.users = bootstrap.create_users()
       self.seq_id = 0
       self.accounts=bootstrap.create_accounts(self.users)
       self.validator = GeneratorValidator(self.accounts)
    
    def _select_accounts(self):
        acc_ids = list(self.accounts.keys())

        # 70% chance: same user transfer (self accounts)
        if random.random() < 0.7:
            user = random.choice(self.users)
            user_accounts = [
                acc_id for acc_id, acc in self.accounts.items()
                if acc["user_id"] == user["user_id"]
            ]

            if len(user_accounts) > 1:
                return random.sample(user_accounts, 2)

        # fallback: random transfer
        from_acc = random.choice(acc_ids)
        to_acc = random.choice(acc_ids)

        while to_acc == from_acc:
            to_acc = random.choice(acc_ids)

        return from_acc, to_acc
    
    def _generate_amount(self):
        if random.random() < 0.01:
            return fraud_spike()

        if is_peak_hour():
            return round(random.uniform(100, 2000), 2)

        return round(random.uniform(10, 500), 2)

    def _process_transaction(self, from_acc, to_acc, amount):
        from_balance = self.accounts[from_acc]["balance"]
        to_balance = self.accounts[to_acc]["balance"]

        if from_balance < amount:
            return "FAILED"

        # update balances
        self.accounts[from_acc]["balance"] -= amount
        self.accounts[to_acc]["balance"] += amount

        return "SUCCESS"

    def generate_txn(self):
        self.seq_id += 1

        print(f"GENERATED: {self.seq_id}")   # 👈 ADD HERE

        from_acc, to_acc = self._select_accounts()
        amount = self._generate_amount()
        status = self._process_transaction(from_acc, to_acc, amount)

        return Transaction(
            txn_id=str(uuid.uuid4()),
            seq_id=self.seq_id,
            from_account=from_acc,
            to_account=to_acc,
            amount=amount,
            status=status,
            timestamp=datetime.utcnow()
        )
    def run(self):
        counter = 0
        success=0
        failed=0

        while True:
            txn = self.generate_txn()

            counter += 1

            if txn.status == "SUCCESS":
                success += 1
            else:
                failed += 1

            if counter % 20 == 0:
                print("\n--- SYSTEM SNAPSHOT ---")
                for acc_id, acc in list(self.accounts.items())[:3]:
                    print(acc_id, round(acc["balance"], 2))

            print(txn.json())
            time.sleep(0.1)