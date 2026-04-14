import random
import uuid

class Bootstrap:

    def create_users(self, n=5):
        users = []
        for _ in range(n):
            users.append({
                "user_id": str(uuid.uuid4()),
                "name": f"user_{random.randint(1,1000)}",
                "kyc_status": random.choice(["VERIFIED", "PENDING"])
            })
        return users

    def create_accounts(self, users):
        accounts = {}

        for user in users:
            # each user can have 1–2 accounts
            for _ in range(random.randint(1, 2)):
                acc_id = str(uuid.uuid4())
                accounts[acc_id] = {
                    "user_id": user["user_id"],
                    "balance": random.uniform(5000, 20000)
                }

        return accounts