# Changi Terminal Management System (C# / OOP)

## Project Overview

This repository contains a **robust terminal management application** developed in **C#** as part of the **Programming 2 (PRG2)** module at **Ngee Ann Polytechnic**. The system automates the daily operations of an airport terminal by managing **high-volume operational data**, including airline schedules, boarding gate logistics, and complex fee calculations.

The project emphasizes **Object-Oriented Programming (OOP) mastery**, accurate modeling of real-world airport workflows, and clean, maintainable system design.

---

## Key Features

### 🧠 Advanced OOP Architecture
- Designed a **hierarchical class structure** representing core airport entities:
  - `Airline`
  - `Flight`
  - `BoardingGate`
  - `Terminal`
- Ensures:
  - Clear separation of responsibilities
  - High maintainability and extensibility
- Applies core OOP principles consistently across the system

### ✈️ Specialized Flight Handling
- Utilized **inheritance and polymorphism** to manage distinct flight types:
  - `NORMFlight` (Normal Flight)
  - `LWTTFlight` (Low Weight / Travel Flight)
- Each subclass encapsulates:
  - Unique operational rules
  - Specialized fee and discount logic

### 🔗 Relational Data Integration
- Implemented an automated **CSV data loader**
- Parses and integrates data from:
  - `flights.csv`
  - `airlines.csv`
- Builds a **real-time operational state** of the terminal at runtime
- Includes validation and error handling to ensure data reliability

### 💰 Dynamic Fee & Discount Engine
- Designed a flexible pricing engine to calculate:
  - Base airport service fees
  - Flight-type-specific discounts
- Accurately computes total charges per airline
- Demonstrates abstraction and encapsulation of business logic

### 🚪 Gate Assignment Logic
- Implemented a dedicated system to:
  - Track boarding gate availability
  - Assign gates dynamically based on flight status
- Models real-world airport gate constraints and scheduling challenges

---

## Technical Stack

- **Language:** C# / .NET Core  
- **Data Handling:** CSV-based data persistence  
- **Core Concepts Applied:**  
  - Inheritance  
  - Polymorphism  
  - Encapsulation  
  - File I/O  

---

## Academic Achievement

This project was developed to meet **A-Grade criteria** for the **PRG2 module**, demonstrating strong technical precision and software engineering discipline.

- **Data Integrity:**  
  Robust CSV parsing with comprehensive error handling to manage external data sources

- **Design Excellence:**  
  Adheres to professional naming conventions, modular design, and clean code principles

- **Problem Solving:**  
  Successfully translated complex real-world airport operations into a functional, object-oriented software solution

---

## How to Run

1. Clone this repository to your local machine  
2. Open the `flight_proj.sln` solution in **Visual Studio**  
3. Ensure `flights.csv` and `airlines.csv` are located in the project root directory  
4. Build and run the project to launch the terminal management console interface
