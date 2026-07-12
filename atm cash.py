while True:
    print("=== ATM Cash Withdrawal ===")
    
    # --- STEP 1: PIN INPUT & VALIDATION ---
    pin = int(input("Enter 4-digit PIN: "))
    
    # If the PIN is less than 1000 or greater than 9999, it means it is not a 4-digit number.
    while pin < 1000 or pin > 9999:
        print("\nInvalid PIN! Try again.")
        print("=== ATM Cash Withdrawal ===")
        pin = int(input("Enter 4-digit PIN: "))
        
    # --- STEP 2: BALANCE & AMOUNT INPUT ---
    balance = int(input("Enter current balance: "))
    amount = int(input("Enter amount to withdraw (multiple of 500): "))
    
    # --- STEP 3: WITHDRAWAL VALIDATION LOGIC ---
    if amount % 500 != 0:
        print("\nOutput:\nInvalid amount! Must be multiple of 500.\n")
        
    elif amount > balance:
        print("\nOutput:\nInsufficient balance!\n")
        
    elif amount > 20000:
        print("\nWarning! Daily withdrawal limit exceeded.")
        print("Thank you for using ATM!\n")
        
    else:
        # --- STEP 4: CURRENCY NOTE CALCULATION ---
        # Calculate 1000 notes using integer division
        notes1000 = amount // 1000
        # Find what is left after giving 1000s
        remainingAfter1000 = amount % 1000
        
        # Calculate 500 notes from the remainder
        notes500 = remainingAfter1000 // 500
        # Calculate 100 notes (Will be 0 here as amount is multiple of 500)
        remainingAfter500 = remainingAfter1000 % 500
        notes100 = remainingAfter500 // 100
        
        # Deduct the withdrawn amount from the total balance
        balance -= amount
        
        # --- STEP 5: OUTPUT SUMMARY ---
        print("\nOutput:\n--- Withdrawal Summary ---")
        print(f"1000 x {notes1000}")
        print(f"500 x {notes500}")
        print(f"100 x {notes100}")
        print(f"Remaining balance: Rs. {balance}.00\n")
        
    # --- STEP 6: REPEAT OR EXIT ---
    choice = input("Do you want another transaction? (y/n): ").strip().lower()
    print()
    
    # Loop continues if user enters 'y'
    if choice != 'y':
        print("Thank you for using ATM!")
        break