class GeneratorValidator:

    def __init__(self, accounts):
        self.accounts = accounts
        self.initial_total = self._compute_total()

    def _compute_total(self):
        return round(sum(acc["balance"] for acc in self.accounts.values()), 2)

    def validate_total_balance(self):
        current_total = self._compute_total()
        assert current_total == self.initial_total, \
            f"Money mismatch! initial={self.initial_total}, current={current_total}"

    def validate_no_negative_balance(self):
        for acc_id, acc in self.accounts.items():
            assert acc["balance"] >= 0, \
                f"Negative balance in account {acc_id}"

    def validate_accounts_exist(self, from_acc, to_acc):
        assert from_acc in self.accounts, f"Invalid from_account {from_acc}"
        assert to_acc in self.accounts, f"Invalid to_account {to_acc}"

    def validate_failed_txn(self, before_state, after_state, status):
        if status == "FAILED":
            assert before_state == after_state, \
                "FAILED txn modified balances!"