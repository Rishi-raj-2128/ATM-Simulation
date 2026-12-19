# ATM Simulation

A menu-driven ATM simulation written in Python. It demonstrates basic account operations and transaction tracking within a single program session.

## Features
- Display the current balance.
- Deposit a positive amount.
- Withdraw funds when the balance is sufficient.
- Reject non-positive amounts and withdrawals above the available balance.
- View a transaction statement.
- Exit through the ATM menu.

## Tech stack
Python 3 and the Python standard library.

## Structure
- main.py — ATM menu and application flow
- data.py — session balance and transaction list
- balance.py — balance display
- deposit.py — deposit operation
- withdraw.py — withdrawal operation
- statement.py — transaction history

## Run
Install Python 3, clone the repository, open a terminal in the project folder, and run: python main.py

## How it works
The balance and transaction list are stored in the shared data.py module. Deposits and withdrawals update this in-memory state.

## Limitations
The starting balance is zero. Account data is not persisted between runs. This project is an educational simulation and is not connected to a bank or real payment network.

## Learning outcomes
Python modules, functions, loops, conditionals, input handling, and shared application state.