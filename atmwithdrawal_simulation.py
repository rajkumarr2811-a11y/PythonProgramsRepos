# Program 4 - ATM Withdrawal Simulation

atm_amount = 1000
withdrawals = [200, 500, 400, 100]

success = 0
failed = 0

for amt in withdrawals:
    if amt <= atm_amount:
        atm_amount -= amt
        success += 1
    else:
        failed += 1

print("\nSuccessful Transactions =", success)
print("Failed Transactions =", failed)
print("Remaining Amount in ATM =", atm_amount)