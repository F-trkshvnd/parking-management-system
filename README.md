
# Parking Management System

## Description

This Python program manages a simple parking system.

Users can register new cars, remove cars when they leave,
and calculate the parking fee.

Each car is registered with its license plate number
and entry time.

## Parking Fee Rules

- Entry fee: 20 Toman
- Each hour: 10 Toman
- More than 8 hours: 20% discount on the total fee

Partial hours are rounded up to the next full hour.

## Requirements

- Python 3.x
- No external libraries required.

## How to Run

Open a terminal and navigate to the project directory.

Run:

```bash
python main.py
```

On Linux or macOS:

```bash
python3 main.py
```

## How It Works

1. The main menu is displayed.
2. The user can register a new car.
3. The current date and time are saved using datetime.
4. When a car exits, its license plate is searched.
5. The parking duration is calculated.
6. The parking fee is calculated based on the rules.
7. A 20% discount is applied if the parking duration exceeds 8 hours.
8. The car is removed from the parking list.

## Project Structure

```text
Parking/
├── main.py
├── README.md
└── .gitignore
```
