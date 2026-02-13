# Payment System – SOLID Design in Python

This project demonstrates how to design an extensible payment system in Python using:

- SOLID principles
- Composition Over Inheritance (COI)
- Encapsulate What Changes (EWC)

The goal is to build a flexible architecture where new payment or verification behaviors can be added without modifying existing core logic.

---

## Design Philosophy

This system is designed around three core ideas:

### 1. Encapsulate What Changes (EWC)

Payment methods and verification mechanisms are the parts of the system that are most likely to change.

Instead of hardcoding them inside a payment processor class, they are encapsulated into separate behavior classes.

This allows new payment or verification methods to be introduced without altering the core system.

---

### 2. Composition Over Inheritance (COI)

Rather than creating deep inheritance hierarchies like:

    UPI extends Payment
    Card extends Payment
    NetBanking extends Payment

The system composes behavior dynamically:

    PaymentProcessor
        ├── PaymentBehavior
        └── VerificationBehavior(s)

Behavior is injected into the processor, making the system flexible and modular.

---

### 3. SOLID Principles

#### Single Responsibility Principle (SRP)
Each class has one reason to change:
- Payment behavior classes handle payment logic only.
- Verification behavior classes handle verification logic only.
- The base processor coordinates behavior.

#### Open/Closed Principle (OCP)
New payment or verification types can be added without modifying existing classes.

#### Liskov Substitution Principle (LSP)
All concrete behaviors can replace their abstract base types without breaking functionality.

#### Interface Segregation Principle (ISP)
Payment and verification behaviors are separated into distinct interfaces.

#### Dependency Inversion Principle (DIP)
High-level modules depend on abstractions, not concrete implementations. Behaviors are injected via constructor parameters.

---

## This design ensures:

Extensibility without modification

Reduced coupling

Clear separation of concerns

Runtime flexibility

Maintainable and scalable structure

The system can easily support new payment methods or verification mechanisms by adding new behavior classes that conform to the existing interfaces.

## How to Run

From the project root directory:

python main.py
