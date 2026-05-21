"""
Task #1: 1 to 100 numbers print karo.
Task #2: 100 to 1 reverse print karo.
Task #3: 1 to 50 even numbers print karo.
Task #4: 1 to 50 odd numbers print karo.
Task #5: 5 ka table print karo.
Task #6: 1 to 100 even numbers ka sum nikalo.
Task #7: List ke all elements index ke saath print karo.
Task #8: Marks list me fail marks ko 40 karo. - make data by urself
Task #9: Students ko pairs me divide karo.- make data by urself
Task #10: 5 rows ka star pattern print karo.- make data by urself

"""
# 1)
# for i in range(1,101):
#     print(i)
#     op=1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 10
# 11
# 12
# 13
# 14
# 15
# 16
# 17
# 18
# 19
# 20
# 21
# 22
# 23
# 24
# 25
# 26
# 27
# 28
# 29
# 30
# 31
# 32
# 33
# 34
# 35
# 36
# 37
# 38
# 39
# 40
# 41
# 42
# 43
# 44
# 45
# 46
# 47
# 48
# 49
# 50
# 51
# 52
# 53
# 54
# 55
# 56
# 57
# 58
# 59
# 60
# 61
# 62
# 63
# 64
# 65
# 66
# 67
# 68
# 69
# 70
# 71
# 72
# 73
# 74
# 75
# 76
# 77
# 78
# 79
# 80
# 81
# 82
# 83
# 84
# 85
# 86
# 87
# 88
# 89
# 90
# 91
# 92
# 93
# 94
# 95
# 96
# 97
# 98
# 99
# 100

# 2)
# for i in range(100,0,-1):
#     print(i)
#     op=100
# 99
# 98
# 97
# 96
# 95
# 94
# 93
# 92
# 91
# 90
# 89
# 88
# 87
# 86
# 85
# 84
# 83
# 82
# 81
# 80
# 79
# 78
# 77
# 76
# 75
# 74
# 73
# 72
# 71
# 70
# 69
# 68
# 67
# 66
# 65
# 64
# 63
# 62
# 61
# 60
# 59
# 58
# 57
# 56
# 55
# 54
# 53
# 52
# 51
# 50
# 49
# 48
# 47
# 46
# 45
# 44
# 43
# 42
# 41
# 40
# 39
# 38
# 37
# 36
# 35
# 34
# 33
# 32
# 31
# 30
# 29
# 28
# 27
# 26
# 25
# 24
# 23
# 22
# 21
# 20
# 19
# 18
# 17
# 16
# 15
# 14
# 13
# 12
# 11
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1

# 3)
# for i in range(1,51):
#     if i % 2 == 0:
#         print(i)

# op=2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
# 22
# 24
# 26
# 28
# 30
# 32
# 34
# 36
# 38
# 40
# 42
# 44
# 46
# 48
# 50

# 4)
# for i in range(1,51):
#     if i % 2 == 1:
#         print(i)

# op=1
# 3
# 5
# 7
# 9
# 11
# 13
# 15
# 17
# 19
# 21
# 23
# 25
# 27
# 29
# 31
# 33
# 35
# 37
# 39
# 41
# 43
# 45
# 47
# 49
 
# 5)
# for i in range(1,11):
#     res= 5*i
#     print(f'5 * {i}== {res}')
#  op=5 * 1== 5
# 5 * 2== 10
# 5 * 3== 15
# 5 * 4== 20
# 5 * 5== 25
# 5 * 6== 30
# 5 * 7== 35
# 5 * 8== 40
# 5 * 9== 45
# 5 * 10== 50 

# 6)
# sum_even = 0
# for i in range(2,101,2):
    
#         sum_even += i
# print("even no ka sum:",sum_even)
# op=even no ka sum: 2550 

# 7)
# fruits = ["Apple", "Banana", "Mango", "Orange"]

# for index, value in enumerate(fruits):
#     print(index, value)

# op=0 Apple
# 1 Banana
# 2 Mango
# 3 Orange

# fruits = ["Apple", "Banana", "Mango", "Orange"]

# for i in range(len(fruits)):
#     print(i, fruits[i])

# 8)
# marks = [25, 67, 39, 80, 20, 45]

# for i in range(len(marks)):
#     if marks[i] < 40:
#         marks[i] = 40

# print("Updated Marks:", marks)
# op=Updated Marks: [40, 67, 40, 80, 40, 45]

# 9)
# students =f ["Aman", "Rahul", "Priya", "Sneha", "Karan", "Neha"]

# for i in range(0, len(students), 2):
#     print(students[i], "&", students[i+1])

# op=Aman & Rahul
# Priya & Sneha
# Karan & Neha

# 10)
# for i in range(1,6):
#     print("*" * i)

# *
# **
# ***
# ****
# *****

"""
User Story

Bank ke paas customers ka transaction data hai.
Har customer ka account number unique hai.

Bank ko ye kaam karna hai:

1. Har customer ka total balance calculate karna hai.
2. Suspicious transactions identify karni hain.
3. Duplicate transaction IDs remove karne hain.
4. Minimum balance maintain nahi karne wale customers find karne hain.
5. Har customer ka last 3 transactions reverse order me print karna hai.

bank_customers = {
    1001: {
        "name": "Amit",
        "account_type": "Savings",
        "branch": ("Pune", "FC Road"),
        "transactions": [5000, -1000, -500, 2000, -7000, 3000],
        "transaction_ids": {"TXN101", "TXN102", "TXN103", "TXN102"}
    },
    1002: {
        "name": "Ravi",
        "account_type": "Current",
        "branch": ("Mumbai", "Andheri"),
        "transactions": [10000, -2000, -1500, -12000, 5000],
        "transaction_ids": {"TXN201", "TXN202", "TXN203", "TXN204"}
    },
    1003: {
        "name": "Sneha",
        "account_type": "Savings",
        "branch": ("Pune", "Kothrud"),
        "transactions": [3000, -500, -700, 1000, -200],
        "transaction_ids": {"TXN301", "TXN302", "TXN301", "TXN303"}
    }
}

"""
bank_customers = {
    1001: {
        "name": "Amit",
        "account_type": "Savings",
        "branch": ("Pune", "FC Road"),
        "transactions": [5000, -1000, -500, 2000, -7000, 3000],
        "transaction_ids": {"TXN101", "TXN102", "TXN103", "TXN102"}
    },
    1002: {
        "name": "Ravi",
        "account_type": "Current",
        "branch": ("Mumbai", "Andheri"),
        "transactions": [10000, -2000, -1500, -12000, 5000],
        "transaction_ids": {"TXN201", "TXN202", "TXN203", "TXN204"}
    },
    1003: {
        "name": "Sneha",
        "account_type": "Savings",
        "branch": ("Pune", "Kothrud"),
        "transactions": [3000, -500, -700, 1000, -200],
        "transaction_ids": {"TXN301", "TXN302", "TXN301", "TXN303"}
    }
}

# 1. Har customer ka total balance calculate karo
print("----- Total Balance -----")

for acc_no, details in bank_customers.items():
    balance = sum(details["transactions"])
    print(details["name"], "ka balance:", balance)

# op=----- Total Balance -----
# Amit ka balance: 1500
# Ravi ka balance: -500
# Sneha ka balance: 2600


# 2. Suspicious transactions identify karo
# (maan lo -5000 se kam transaction suspicious hai)

print("\n----- Suspicious Transactions -----")

for acc_no, details in bank_customers.items():

    for txn in details["transactions"]:

        if txn < -5000:
            print(details["name"], "Suspicious Transaction:", txn)

# op=----- Suspicious Transactions -----
# Amit Suspicious Transaction: -7000
# Ravi Suspicious Transaction: -12000


# 3. Duplicate transaction IDs remove karo
# Set automatically duplicates remove karta hai

print("\n----- Unique Transaction IDs -----")

for acc_no, details in bank_customers.items():

    unique_ids = set(details["transaction_ids"])

    print(details["name"], ":", unique_ids)
#     op=----- Unique Transaction IDs -----
# Amit : {'TXN103', 'TXN102', 'TXN101'}
# Ravi : {'TXN201', 'TXN202', 'TXN204', 'TXN203'}
# Sneha : {'TXN301', 'TXN302', 'TXN303'}


# 4. Minimum balance maintain nahi karne wale customers
# Savings account minimum = 1000

print("\n----- Minimum Balance Not Maintained -----")

for acc_no, details in bank_customers.items():

    balance = sum(details["transactions"])

    if details["account_type"] == "Savings" and balance < 1000:
        print(details["name"], "minimum balance maintain nahi kar raha")
# op=----- Unique Transaction IDs -----
# Amit : {'TXN103', 'TXN102', 'TXN101'}
# Ravi : {'TXN201', 'TXN202', 'TXN204', 'TXN203'}
# Sneha : {'TXN301', 'TXN302', 'TXN303'}

# ----- Minimum Balance Not Maintained -----


# 5. Last 3 transactions reverse order me print karo

print("\n----- Last 3 Transactions Reverse Order -----")

for acc_no, details in bank_customers.items():

    last_3 = details["transactions"][-3:]

    print(details["name"], ":", last_3[::-1])

# op=----- Last 3 Transactions Reverse Order -----
# Amit : [3000, -7000, 2000]
# Ravi : [5000, -12000, -1500]
# Sneha : [-200, 1000, -700]

print["-------total balance-------"]
for acc_no,details in bank_customers.item():
    balance=sum(details["transactions"])
    print(details["name"],"ka balance:",balance)